# Data Quality Copilot
Upload a CSV, find data quality problems, clean them, chart the data and ask questions in plain English.

## Features
- Checks for duplicates, missing values, extra spaces and outliers
- Opt-in cleaning with a change log
- Bar chart dashboard
- Question to SQL, with the query shown
- Accuracy evaluation script

## Run it
Needs Python 3.10 or newer.

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env             # Windows: copy .env.example .env
    streamlit run app.py

Add your API key and a current model name from your provider to `.env`.
Everything except "Ask your data" works without a key.

## Test and evaluate
    pytest
    python evaluate.py               # needs an API key

## Structure
    app.py                 Streamlit interface
    src/quality.py         checks and cleaning
    src/sql_agent.py       LLM call and safe SQL execution
    data/                  made-up sample data
    tests/                 unit tests
    evaluate.py            accuracy check using eval_questions.json

## Customize
- New check: add it in `find_issues` and write a test.
- New data: replace the sample CSV and the evaluation questions.
- New provider: change the three values in `.env` (any OpenAI-compatible API).

## Deploy (Streamlit Community Cloud)
1. Push this folder to a public GitHub repo. Never commit `.env`.
2. At share.streamlit.io, create an app from the repo with `app.py` as the entry file.
3. In the app's Secrets, add `LLM_API_KEY`, `LLM_MODEL` and `LLM_BASE_URL` as `NAME = "value"` lines.

A public app lets visitors use your API quota, so use a free or capped key.

## Limitations
- The LLM can write wrong SQL; check the query shown.
- Outliers are flagged, not removed.
- Built for small CSV files. No query time limit.
- Do not upload private or employer data to a public deployment.
