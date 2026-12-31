"""Turn a question into SQL with an LLM, then run it safely."""
import os

import duckdb
import pandas as pd
from openai import OpenAI


def build_prompt(df: pd.DataFrame, question: str) -> str:
    schema = "\n".join(f'"{c}" {t}' for c, t in df.dtypes.items())
    return (
        "Write one DuckDB SELECT query for the table named data.\n"
        f"Columns:\n{schema}\n"
        "Reply with SQL only, no explanation.\n"
        f"Question: {question}"
    )


def extract_sql(reply: str) -> str:
    text = reply.strip()
    if "```" in text:
        text = text.split("```")[1].removeprefix("sql")
    return text.strip()


def ask_llm(df: pd.DataFrame, question: str) -> str:
    key, model = os.getenv("LLM_API_KEY"), os.getenv("LLM_MODEL")
    if not key or not model:
        raise RuntimeError("Set LLM_API_KEY and LLM_MODEL in your .env file.")
    client = OpenAI(api_key=key, base_url=os.getenv("LLM_BASE_URL") or None)
    reply = client.chat.completions.create(
        model=model,
        temperature=0,
        messages=[{"role": "user", "content": build_prompt(df, question)}],
    )
    return extract_sql(reply.choices[0].message.content or "")


def run_sql(df: pd.DataFrame, sql: str) -> pd.DataFrame:
    """Run a single SELECT with file and network access switched off."""
    con = duckdb.connect(config={"enable_external_access": False})
    try:
        statements = con.extract_statements(sql)
        if len(statements) != 1 or statements[0].type != duckdb.StatementType.SELECT:
            raise ValueError("Only a single SELECT query is allowed.")
        con.register("data", df)
        return con.execute(sql).df()
    finally:
        con.close()
