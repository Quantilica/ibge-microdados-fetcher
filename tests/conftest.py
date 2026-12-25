"""Pytest configuration and fixtures for ibge-microdados-fetcher.

``FakeIbge`` é um servidor HTTP local que imita o FTP do IBGE: índice Apache
(``autoindex``) por pasta, e ``HEAD``/``GET`` dos ZIPs com ``ETag``, ``Last-Modified``,
``Content-Length`` e ``Range``. Os testes não usam a rede.

As fixtures de ``tests/fixtures/pnadc`` são **recortes reais** (a PNAD é pública
e desidentificada): as primeiras 30 linhas de 2023-T3 e 24 de 2012-T1 (registros de
3.478 caracteres, CRLF), o ``input`` oficial (``input_PNADC_trimestral.txt``) e a
listagem real da pasta de microdados (``autoindex_microdados.html``).
"""

from __future__ import annotations

import datetime as dt
import email.utils
import io
import re
import threading
import zipfile
from collections import Counter
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

FIXTURES = Path(__file__).parent / "fixtures" / "pnadc"

#: Caminho, no servidor falso, equivalente a ``.../Trimestral/Microdados/``.
BASE_PATH = "/Trabalho_e_Rendimento/PNADC/Trimestral/Microdados/"


def http_date(year: int, month: int, day: int, hour: int = 12) -> str:
    """``Last-Modified`` no formato HTTP."""
    moment = dt.datetime(year, month, day, hour, 0, tzinfo=dt.UTC)
    return email.utils.format_datetime(moment, usegmt=True)


def montar_zip_input(*, carimbo_input: str = "input_PNADC_trimestral.txt") -> bytes:
    """O ZIP do dicionário e do ``input`` (só o ``input``: o dicionário é ``.xls``)."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr(
            carimbo_input, (FIXTURES / "input_PNADC_trimestral.txt").read_bytes()
        )
    return buffer.getvalue()


def montar_zip_trimestre(fixture: str, membro: str) -> bytes:
    """O ZIP de um trimestre: o ``.txt`` de largura fixa de ``fixtures/pnadc``."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr(membro, (FIXTURES / fixture).read_bytes())
    return buffer.getvalue()


def _linha_autoindex(nome: str, modificado: str, tamanho: str) -> str:
    """Uma linha do índice Apache, no formato do servidor do IBGE."""
    pasta = nome.endswith("/")
    icone = "folder.gif" if pasta else "layout.gif"
    rotulo = "[DIR]" if pasta else "[   ]"
    return (
        f'<tr><td valign="top"><img src="/icons/{icone}" alt="{rotulo}"></td>'
        f'<td><a href="{nome}">{nome}</a>   </td>'
        f'<td align="right">{modificado}  </td><td align="right">{tamanho}</td>'
        "<td>&nbsp;</td></tr>\n"
    )


def autoindex(itens: list[tuple[str, str, str]]) -> bytes:
    """A página de índice Apache (ISO-8859-1) das linhas ``(nome, data, tamanho)``."""
    corpo = (
        "<html><head><title>Index of /x</title></head><body><h1>Index of /x</h1>\n"
        '<table>\n<tr><th><a href="?C=N;O=D">Name</a></th></tr>\n'
        '<tr><td><a href="/Trabalho_e_Rendimento/">Parent Directory</a>   </td>'
        '<td>&nbsp;</td><td align="right">  - </td><td>&nbsp;</td></tr>\n'
        + "".join(_linha_autoindex(*item) for item in itens)
        + "</table></body></html>\n"
    )
    return corpo.encode("latin-1")


@dataclass
class Served:
    """Um recurso servido: corpo, tipo, ``ETag`` e ``Last-Modified``."""

    body: bytes
    etag: str = '"x"'
    last_modified: str = field(default_factory=lambda: http_date(2026, 11, 18))
    content_type: str = "application/zip"


@dataclass
class FakeIbge:
    """Estado do servidor falso (mutável entre as chamadas do teste)."""

    files: dict[str, Served] = field(default_factory=dict)
    requests: Counter[tuple[str, str]] = field(default_factory=Counter)
    base: str = ""

    @property
    def microdados(self) -> str:
        """URL da pasta de microdados do servidor falso."""
        return self.base + BASE_PATH

    def count(self, method: str, path: str) -> int:
        """Quantas requisições ``method`` chegaram a ``path``."""
        return self.requests[(method, path)]

    def indice(self, subpasta: str, itens: list[tuple[str, str, str]]) -> None:
        """Publica o índice de ``Microdados/<subpasta>`` (vazio: a raiz)."""
        self.files[BASE_PATH + subpasta] = Served(
            autoindex(itens), content_type="text/html;charset=ISO-8859-1"
        )

    def zip(self, caminho: str, corpo: bytes, etag: str, modificado: str) -> None:
        """Publica um ZIP em ``Microdados/<caminho>``."""
        self.files[BASE_PATH + caminho] = Served(corpo, etag, modificado)


_RANGE = re.compile(r"bytes=(\d*)-(\d*)")


def _make_handler(state: FakeIbge) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *args: object) -> None:  # silencia o stderr
            return

        def _send(self, status: int, body: bytes, headers: dict[str, str]) -> None:
            self.send_response(status)
            for key, value in headers.items():
                self.send_header(key, value)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)

        def _serve(self) -> None:
            path = self.path.split("?", 1)[0]
            state.requests[(self.command, path)] += 1
            served = state.files.get(path)
            if served is None:
                self._send(404, b"not found", {"Content-Type": "text/plain"})
                return
            headers = {
                "Content-Type": served.content_type,
                "ETag": served.etag,
                "Last-Modified": served.last_modified,
                "Accept-Ranges": "bytes",
            }
            body, status = served.body, 200
            achado = _RANGE.fullmatch(self.headers.get("Range", ""))
            if achado and self.command == "GET":
                ini, fim = achado.groups()
                inicio = int(ini) if ini else max(len(body) - int(fim), 0)
                ultimo = int(fim) if ini and fim else len(body) - 1
                headers["Content-Range"] = f"bytes {inicio}-{ultimo}/{len(body)}"
                body, status = body[inicio : ultimo + 1], 206
            self._send(status, body, headers)

        def do_GET(self) -> None:  # noqa: N802
            self._serve()

        def do_HEAD(self) -> None:  # noqa: N802
            self._serve()

    return Handler


@pytest.fixture
def fake_ibge() -> Iterator[FakeIbge]:
    """Servidor falso do IBGE, em ``127.0.0.1`` numa porta livre."""
    state = FakeIbge()
    server = ThreadingHTTPServer(("127.0.0.1", 0), _make_handler(state))
    state.base = f"http://127.0.0.1:{server.server_address[1]}"
    thread = threading.Thread(
        target=server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True
    )
    thread.start()
    try:
        yield state
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


@pytest.fixture
def cliente():
    """Cliente HTTP do core sem espera entre requisições (servidor local)."""
    from quantilica.core.http import HostPolicy, HttpClient

    client = HttpClient(
        emulate_browser=True, attempts=2, retry_base_delay=0.0, jitter=0.0
    )
    client.host_policies["127.0.0.1"] = HostPolicy(min_interval=0.0)
    return client


@pytest.fixture
def escrever_bruto(tmp_path: Path) -> Callable[..., Path]:
    """Monta um bruto de teste e devolve a raiz.

    ``trimestres`` é ``{(ano, trimestre): (fixture, membro do ZIP)}``; cada ZIP segue a
    convenção do ``DataRepository`` (``pnadc-trimestral/pnadc-trimestral_AAAA-T<n>@
    <carimbo>.zip``) e o ``input`` vai para ``_documentacao/pnadc-trimestral/``.
    """

    def escrever(
        trimestres: dict[tuple[int, int], tuple[str, str]],
        *,
        carimbo: str = "20261118",
        leiaute: bool = True,
    ) -> Path:
        raiz = tmp_path / "raw"
        pasta = raiz / "pnadc-trimestral"
        pasta.mkdir(parents=True, exist_ok=True)
        for (ano, trimestre), (fixture, membro) in trimestres.items():
            nome = f"pnadc-trimestral_{ano}-T{trimestre}@{carimbo}.zip"
            (pasta / nome).write_bytes(montar_zip_trimestre(fixture, membro))
        if leiaute:
            doc = raiz / "_documentacao" / "pnadc-trimestral"
            doc.mkdir(parents=True, exist_ok=True)
            (doc / "pnadc-trimestral_dicionario-e-input@20221031.zip").write_bytes(
                montar_zip_input()
            )
        return raiz

    return escrever
