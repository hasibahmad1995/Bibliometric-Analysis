import pandas as pd

from utils.data_cleaning import drop_exact_duplicates
from utils.visualization.publication_analysis import shorten


def test_exact_copies_are_removed_from_all_three_tables():
    papers = pd.DataFrame({"EID": ["p1", "p1", "p2"], "Title": ["A", "A", "B"]})
    authors = pd.DataFrame({"Author(s) ID": [1, 1], "Affiliations": ["X", "X"]})
    links = pd.DataFrame({"Author(s) ID": [1, 1], "PublicationEID": ["p1", "p1"]})

    papers, authors, links = drop_exact_duplicates(papers, authors, links)

    assert papers["EID"].tolist() == ["p1", "p2"]
    assert len(authors) == 1
    assert len(links) == 1


def test_rows_sharing_an_id_but_differing_are_kept():
    authors = pd.DataFrame({"Author(s) ID": [1, 1], "Affiliations": ["ETH Zurich", "MIT"]})
    empty = pd.DataFrame()

    _, authors, _ = drop_exact_duplicates(empty, authors, empty)

    assert authors["Affiliations"].tolist() == ["ETH Zurich", "MIT"]


def test_shorten_keeps_short_text_and_cuts_long_text():
    assert shorten("Short title") == "Short title"
    cut = shorten("x" * 100, max_length=20)
    assert len(cut) == 20
    assert cut.endswith("...")
