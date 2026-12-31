import pandas as pd

from src.quality import clean, find_issues

DF = pd.DataFrame({"city": ["Pune", "Pune", " Goa "], "amount": [1.0, 1.0, None]})


def test_finds_issues():
    found = set(find_issues(DF)["issue"])
    assert {"duplicate rows", "missing values", "extra spaces"} <= found


def test_clean_keeps_original():
    out, log = clean(DF)
    assert list(out["city"]) == ["Pune", "Goa"]
    assert len(log) == 2
    assert DF.loc[2, "city"] == " Goa "
