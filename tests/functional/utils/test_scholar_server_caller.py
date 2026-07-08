from data_to_paper.servers.crossref import CROSSREF_SERVER_CALLER
from data_to_paper.servers.semantic_scholar import SEMANTIC_SCHOLAR_SERVER_CALLER
from data_to_paper.utils.scholar_server_caller import ScholarServer


def test_scholar_server_returns_crossref():
    server = ScholarServer("Crossref")
    assert server.get_server_instance() is CROSSREF_SERVER_CALLER


def test_scholar_server_returns_semantic_scholar():
    server = ScholarServer("Other")
    assert server.get_server_instance() is SEMANTIC_SCHOLAR_SERVER_CALLER
