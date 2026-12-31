"""Data quality checks and cleaning."""
import pandas as pd


def find_issues(df: pd.DataFrame) -> pd.DataFrame:
    """Return one row per issue found."""
    issues = []

    def add(column, issue, count):
        if count:
            issues.append({"column": column, "issue": issue, "rows": int(count)})

    add("(all)", "duplicate rows", df.duplicated().sum())
    for col in df.columns:
        s = df[col]
        add(col, "missing values", s.isna().sum())
        if pd.api.types.is_numeric_dtype(s):
            q1, q3 = s.quantile([0.25, 0.75])
            spread = 1.5 * (q3 - q1)
            add(col, "possible outliers", ((s < q1 - spread) | (s > q3 + spread)).sum())
        else:
            text = s.dropna().astype(str)
            add(col, "extra spaces", (text != text.str.strip()).sum())
    return pd.DataFrame(issues, columns=["column", "issue", "rows"])


def clean(df: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    """Trim text and drop duplicates. Returns a new frame and a change log."""
    out, log = df.copy(), []
    for col in out.columns:
        if pd.api.types.is_numeric_dtype(out[col]):
            continue
        trimmed = out[col].map(lambda v: v.strip() if isinstance(v, str) else v)
        changed = int((trimmed.fillna("") != out[col].fillna("")).sum())
        if changed:
            out[col] = trimmed
            log.append(f"Trimmed spaces in {changed} values of '{col}'")
    dupes = int(out.duplicated().sum())
    if dupes:
        out = out.drop_duplicates().reset_index(drop=True)
        log.append(f"Removed {dupes} duplicate rows")
    return out, log
