"""Simula a migração do acervo histórico da PNAD Contínua trimestral (só leitura).

Ferramenta de manutenção (não faz parte do pacote). Lê a pasta do acervo antigo, aplica
a regra de renomeação (``ibge_microdados_fetcher.renomeacoes``) e escreve, **sem tocar
no acervo**:

- ``plano.tsv``: uma linha por arquivo, dado e manifesto (``tipo`` = ``dado`` ou
  ``sidecar``), com origem, destino, ``dataset_id`` e tamanho;
- ``bruto/``: uma "vista" de links simbólicos com os nomes novos apontando para os
  originais, que serve de ``input_dir`` do conversor para testar a conversão antes de
  aplicar a renomeação.

Uso::

    uv run python scripts/simular_migracao.py --acervo <raiz do bruto> --saida <pasta>

``<raiz do bruto>`` é a pasta que contém ``ibge-microdados/pnadc-trimestral/``. A saída
tem de ser outra pasta (nunca dentro do acervo). Sai com código 1 se a regra recusa
algum nome, se há colisão ou se um destino cai fora do plano.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ibge_microdados_fetcher.renomeacoes import PASTA_ATUAL, SOURCE_ID, planejar

SIDECAR = ".manifest.json"


def listar(acervo: Path) -> list[str]:
    """Os arquivos de dado do acervo, como ``ibge-microdados/pnadc-trimestral/...``."""
    base = acervo / SOURCE_ID / PASTA_ATUAL
    if not base.is_dir():
        raise SystemExit(f"não achei {base}")
    return sorted(
        p.relative_to(acervo).as_posix()
        for p in base.rglob("*")
        if p.is_file() and not p.name.endswith(SIDECAR)
    )


def linhas_do_plano(
    acervo: Path, plano: list[tuple[str, str, str]]
) -> list[tuple[str, str, str, str, int]]:
    """``(tipo, origem, destino, dataset_id, tamanho)``: dado e sidecar de cada par."""
    linhas: list[tuple[str, str, str, str, int]] = []
    for origem, destino, dataset_id in plano:
        for tipo, sufixo in (("dado", ""), ("sidecar", SIDECAR)):
            arquivo = acervo / (origem + sufixo)
            if not arquivo.is_file():
                raise SystemExit(f"{tipo} ausente: {origem + sufixo}")
            linhas.append(
                (
                    tipo,
                    origem + sufixo,
                    destino + sufixo,
                    dataset_id,
                    arquivo.stat().st_size,
                )
            )
    return linhas


def criar_vista(
    acervo: Path, vista: Path, linhas: list[tuple[str, str, str, str, int]]
) -> int:
    """Cria os links da vista; devolve quantos criou (idempotente)."""
    criados = 0
    for _, origem, destino, _, _ in linhas:
        alvo = (acervo / origem).resolve()
        link = vista / destino.removeprefix(f"{SOURCE_ID}/")
        link.parent.mkdir(parents=True, exist_ok=True)
        if link.is_symlink():
            if link.resolve() != alvo:
                raise SystemExit(f"{link} já aponta para outro arquivo")
            continue
        if link.exists():
            raise SystemExit(f"{link} já existe e não é um link")
        link.symlink_to(alvo)
        criados += 1
    return criados


def main(argv: list[str] | None = None) -> int:
    """Roda a simulação."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--acervo", type=Path, required=True)
    parser.add_argument("--saida", type=Path, required=True)
    args = parser.parse_args(argv)
    acervo, saida = args.acervo.resolve(), args.saida.resolve()
    if saida == acervo or acervo in saida.parents:
        raise SystemExit("a saída não pode estar dentro do acervo")

    try:
        plano = planejar(listar(acervo))
    except ValueError as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        return 1
    linhas = linhas_do_plano(acervo, plano)
    saida.mkdir(parents=True, exist_ok=True)
    cabecalho = "tipo\torigem\tdestino\tdataset_id\ttamanho_bytes"
    corpo = "\n".join("\t".join(map(str, linha)) for linha in linhas)
    (saida / "plano.tsv").write_text(f"{cabecalho}\n{corpo}\n", encoding="utf-8")
    criados = criar_vista(acervo, saida / "bruto", linhas)
    print(
        f"{len(plano)} arquivos de dado e {len(plano)} manifestos; "
        f"{criados} links criados; sem colisão"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
