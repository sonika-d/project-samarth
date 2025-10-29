
# Project Samarth – Q&A over data.gov.in (Agriculture × Climate)

A minimal end‑to‑end prototype that answers natural‑language questions about India's **agriculture** and **climate** by querying **data.gov.in** datasets (Ministry of Agriculture & Farmers Welfare and IMD), **combining** results, and **citing** sources.

> ⚠️ This repo ships with small **sample CSVs** so it runs without an API key. Replace them with live API calls using your own data.gov.in API key for the actual demo.

---

## ✨ Features
- Natural‑language question → deterministic dispatcher → dataset queries
- Combines **crop production** and **rainfall** time series
- Computes comparisons, trends, and simple correlations
- **Every answer cites dataset titles + resource links**
- Runs locally via **Streamlit**; deployable on Streamlit Cloud
- Supports **offline demo mode** (ships with tiny CSVs)

---

## 🧱 Architecture (quick view)
- **Frontend:** Streamlit app (`app.py`)
- **Query Layer:** Deterministic intent parser + task router (`qa_engine.py`)
- **Data Layer:** Live **data.gov.in** API clients + CSV fallback (`data_loaders.py`)
- **Cache:** DuckDB (file `cache.duckdb`) for repeat queries
- **Citations:** carried end‑to‑end as metadata

---

## 🔑 Prerequisites
- Python 3.10+
- (Optional) data.gov.in API key — create at https://data.gov.in/user/register
  - Put it in a `.env` file as: `DATA_GOV_IN_API_KEY=YOURKEY`

---

## 🚀 Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
App opens at `http://localhost:8501`.

---

## 🧪 Sample Questions
- Compare the average annual rainfall in Karnataka and Telangana for the last 5 years and list top 3 cereals by production in each.
- Identify the district in Karnataka with the highest production of Rice in the latest year; compare to the lowest in Telangana.
- Analyze the production trend of Pulses in South India over the last decade and correlate with rainfall.
- Give 3 data‑backed arguments to promote Millets over Sugarcane in Maharashtra in the last 10 years.

---

## 🧰 Files
- `app.py` – Streamlit UI
- `qa_engine.py` – intent parsing + orchestration
- `data_loaders.py` – API/CSV loaders + caching
- `utils.py` – helpers (caching, charts, citations)
- `data/sample_rainfall.csv` – demo rainfall data
- `data/sample_crops.csv` – demo crop production data

---

## 📎 Citations (example)
- IMD District Rainfall, data.gov.in (resource: monthly district rainfall)  
- Crop Production (State/District), Ministry of Agriculture & Farmers Welfare, data.gov.in

> Replace sample citations with the exact dataset titles and resource URLs you actually hit in your demo.

---

## 📹 2‑Minute Loom Script (read this while recording)
1. **(0:00–0:15) Problem & Vision** — “Hi, I’m Sonika. Project Samarth answers policy questions by combining agriculture + climate datasets from data.gov.in with accuracy and citations.”
2. **(0:15–0:35) Architecture** — Show the diagram in README gist: UI → Router → Loaders (IMD + Agri) → Aggregator → Answer + Citations. Mention DuckDB cache and privacy‑friendly local deployment.
3. **(0:35–1:25) Live Demo** — Paste the sample question. Show:
   - Data sources automatically selected (chips with dataset titles)
   - Tables + charts rendered
   - Citations with dataset titles + links
4. **(1:25–1:45) Robustness** — Explain schema normalization, code mapping (crop names), missing data handling, and deterministic logic (no hallucinations).
5. **(1:45–2:00) Close** — “This is an end‑to‑end working prototype. With the API key, it runs on live data.gov.in. Thank you.”

After recording, paste your **public Loom link** in the fellowship form.

---

## ☁️ One‑click Deploy (optional)
- Push to GitHub, connect repo on https://streamlit.io/cloud
- Set env var `DATA_GOV_IN_API_KEY`
- Add `PYTHON_VERSION=3.10`

---

## 🔒 Data Sovereignty / Privacy
- Runs entirely on your machine or a private VPC.
- No external LLM calls; all answers come from **verifiable datasets**.
