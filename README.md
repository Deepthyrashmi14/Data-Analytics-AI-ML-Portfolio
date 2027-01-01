# Deepthy Rashmi R: Data Analytics and AI/ML Portfolio

Computer Science Engineering graduate in Bengaluru with experience in data integrity and SQL-based data management. Seeking Junior AI Engineer and Data Analyst roles.

## Data Quality Copilot
[View the code](data-quality-copilot)

Finds data quality problems in a CSV, cleans it on request, charts it and answers plain-English questions with SQL.

**Features**
- Checks for duplicates, missing values, extra spaces and outliers
- Optional cleaning with a change log and CSV download
- Bar chart dashboard
- Question-to-SQL, with the query shown
- Only single SELECT queries run, with external file and network access disabled

**Tech:** Python, Pandas, DuckDB, Streamlit, Plotly, Groq API, pytest

**Results**
- 8 unit tests passing
- 7 of 7 evaluation questions passed on a small, made-up sample dataset

**What I learned:** correct SQL can still give a wrong answer on dirty data. A search for "Mysuru" missed an order stored with extra spaces until the data was cleaned.

**Run it** (Windows, Python 3.10+)
```
cd data-quality-copilot
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
streamlit run app.py
```
Add your API key and model name to `.env` to use the question feature.
## PDF Question Answering Chatbot
[View the code](pdf-chatbot)

RAG app that answers questions from text PDFs and asks the model to cite page numbers.

**Tech:** Python, Streamlit, pypdf, NumPy, Ollama

## Online Store Sales Analysis
[View the code](sales-analysis)

Cleans and analyses synthetic order data, with charts and a dashboard.

**Tech:** Python, NumPy, Pandas, SQLite, Matplotlib, Streamlit

## Skills
Python, NumPy, Pandas, SQL, Excel, machine learning, NLP, LLMs, RAG, prompt engineering

## Contact
[LinkedIn](https://www.linkedin.com/in/deepthy-rashmi/) | [GitHub](https://github.com/Deepthyrashmi14) | deepthyrashmi@gmail.com
