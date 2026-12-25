"""Testes-padrão do molde de fetcher (identidade, CLI autônoma, convert, docs)."""

from quantilica.core.testing import FetcherKitTests


class TestKit(FetcherKitTests):
    package = "ibge_microdados_fetcher"
    source_id = "ibge-microdados"
    docs_strict = True
