"""Measure how often the LLM's SQL returns the expected result."""
import json

import pandas as pd
from dotenv import load_dotenv

from src.quality import clean
from src.sql_agent import ask_llm, run_sql

load_dotenv()
df, _ = clean(pd.read_csv("data/sample_orders.csv"))
with open("eval_questions.json") as f:
    cases = json.load(f)

passed = 0
for case in cases:
    try:
        expected = run_sql(df, case["sql"]).values.tolist()
        actual = run_sql(df, ask_llm(df, case["question"])).values.tolist()
        ok = actual == expected
    except Exception as error:
        print("ERROR:", error)
        ok = False
    passed += ok
    print("PASS" if ok else "FAIL", case["question"])

print(f"\nAccuracy: {passed}/{len(cases)}")
