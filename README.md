# Currency & Stock Market LLM Agent

Streamlit app backed by a **LangChain** agent using **Groq** to return:

- **Official currency** of the given country  
- **Real-time exchange rate** of 1 unit of that currency → USD, INR, GBP, EUR  
- **Major stock exchanges and indices** (e.g. Nikkei 225, Nifty 50, S&P 500)  
- **Current/latest index values** (via Yahoo Finance)  
- **Google Maps link** for stock exchange HQ  

Supported countries: **Japan, India, US, South Korea, China, UK**.

## Setup

1. **Open PowerShell** in the project folder (`E:\RVU\SEM6\FGAI\Currency`).

2. **Create venv** (use only `.venv`, not a path inside it):

   ```powershell
   python -m venv .venv
   ```

3. **Install dependencies** (no need to activate—use the venv’s Python):

   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

4. **Configure environment:**

   - Copy `.env.example` to `.env`
   - Set **GROQ_API_KEY** (required): get a key at [console.groq.com](https://console.groq.com/)
   - Optionally set **EXCHANGERATE_API_KEY** for exchange rates; otherwise the app uses the free Frankfurter API

## Run

**Option A – Run script (easiest):**

```powershell
.\run.ps1
```

**Option B – Manual:**

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

If you get “command not found”, use the full path as above; do **not** run `.venv\Scripts\activate` as a command (that’s a path, not how you activate in PowerShell). To activate first, run: `.\.venv\Scripts\Activate.ps1`

Then use a prompt like:

- *"Give me currency and stock market details for Japan"*
- *"Give me currency and stock market details for India"*

(or US, South Korea, China, UK).

## Stack

| Component   | Choice                |
|------------|------------------------|
| Framework  | LangChain + LangGraph  |
| LLM        | Groq (e.g. Llama 3.3)  |
| Tools      | Yahoo Finance (indices), ExchangeRate-API / Frankfurter (rates), Google Maps (HQ link) |

## Project layout

- `app.py` – Streamlit UI and agent invocation  
- `agent.py` – LangChain/LangGraph ReAct agent with Groq  
- `tools.py` – Tools: currency, exchange rates, indices, map link  
- `config.py` – Country → currency and country → exchanges/indices mapping  
