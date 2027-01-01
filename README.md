<div align="center">
  <img src="frontend/public/alpha-icon-192.png" width="84" height="84" alt="Alpha Electric Cobalt Split Prism logo" />
  <h1>Alpha — Equity Research &amp; Portfolio Terminal</h1>
  <p><strong>Local-first quantitative equity screener, GARP/technical scoring engine, portfolio manager, Target Lock valuation workbench, 6-pillar Macro Horizon, AI Private Credit &amp; AI Diffusion monitors, SEC filing analyzer, Endgame simulator, and Mnemosyne v2.5 AI mentor.</strong></p>

  <p>
    <a href="https://github.com/dkokoska/alpha-two/actions/workflows/ci.yml"><img src="https://github.com/dkokoska/alpha-two/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
    <a href="https://dkokoska.github.io/alpha-two/"><img src="https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-1d4ed8?logo=githubpages&logoColor=white" alt="Live Demo" /></a>
    <a href="https://github.com/dkokoska/alpha-two/pkgs/container/alpha-two"><img src="https://img.shields.io/badge/GHCR-ghcr.io%2Fdkokoska%2Falpha--two-0ea5e9?logo=docker&logoColor=white" alt="GHCR Docker Image" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-0e7490" alt="MIT License" /></a>
  </p>

  <p>
    <a href="https://dkokoska.github.io/alpha-two/"><strong>Launch Live Browser Demo</strong></a> ·
    <a href="#screenshots">Screenshots</a> ·
    <a href="#quick-start">Quick Start</a> ·
    <a href="#features">Features</a> ·
    <a href="#data-sources--feeds">Data Sources</a> ·
    <a href="#configuration--data">Configuration &amp; Data</a>
  </p>
</div>

![Alpha — Quantitative Equity Terminal Home](docs/screenshots/01-alpha-home.png)

---

## Features

| Area | What Alpha Includes |
| --- | --- |
| **Screening Room & Scoring** | Composite GARP + Technical scoring across Valuation, Growth, Health, and Technical pillars with customizable weights and signal tiers |
| **Portfolio Manager** | Sleeves (`core`, `turnaround`, `swing`), target-weight rebalancer, cash/sweep buffer guardrails, Playbook swap simulator, brokerage **CSV import/export**, and one-click consistent **SQLite backup (`.db`)** |
| **Target Lock (PT Builder)** | Multi-method Bear / Base / Bull valuation workbench with peer overrides, cyclical haircuts, margin-of-safety discounts, and calibration audit queue |
| **Research Tearsheets** | Export Stock Detail and Target Lock briefs as **Markdown (`.md`)**, copy to clipboard, or **Print / Save PDF** |
| **Pre-Buy Antechamber** | Stage setups with target entry, stop loss, R/R asymmetry, and buy-zone tracking before committing capital |
| **Macro Horizon & Filings** | **6-pillar Macro Horizon** (Street-calibrated Pillars 1–5 + Labor & Wages), macro regime quadrant & divergences, Market Pulse / extended hours tape, and **SEC Form 4 / 10-Q / 10-K** analysis |
| **AI Private Credit & Diffusion** | **SEC EDGAR BDC X-ray**, live 10-Q mark-to-par parser, Borrower Mini Dossier modal (XBRL financials + Form D), 3-part entrant gate & Track Borrower probe, plus **AI Diffusion Monitor** scoring |
| **Endgame Simulator** | Retirement drawdown, Roth/IRMAA guardrails, Social Security claiming matrix, and scenario comparison |
| **Alpha Academy** | Built-in formula explanations, Ticker Lab, and metric explainers wired directly from Stock Detail |
| **Optional Local & Cloud AI** | On-demand AI memos, portfolio audits, and **Metis** (**Mnemosyne v2.5** — dedicated `metis.db`, bi-temporal memory, Zettelkasten knowledge graph, 4-stage sleep consolidation, Desk Pad Markdown, two-voice debates, unified routing & Live Voice via `Ctrl+K`). Works with local **Ollama / llama-server** or **Gemini 4** |
| **Dark-Native Terminal UX** | **15 dark themes**, Wave 4 InfoTooltip context hints, mobile-ready PWA layout, **`/` or `Ctrl+J`** Quick Jump, `g h/p/s/t/a/e/m/n` chords, and **`?`** Keyboard Shortcuts sheet |

---

## Screenshots

<table>
  <tr>
    <td width="50%" valign="top">
      <strong>Stock Detail &amp; Guardrails</strong><br/>
      <sub>Sticky position badge, falling-knife guardrails, fundamentals, interactive OHLCV candlestick chart &amp; Markdown/PDF tearsheet export</sub><br/><br/>
      <img src="docs/screenshots/02-alpha-detail.png" alt="Alpha Stock Detail and Guardrails" />
    </td>
    <td width="50%" valign="top">
      <strong>Target Lock — PT Valuation Workbench</strong><br/>
      <sub>Multi-method Bear / Base / Bull valuation engine with peer overrides, cyclical haircuts &amp; margin-of-safety calibration</sub><br/><br/>
      <img src="docs/screenshots/03-alpha-target-lock.png" alt="Alpha Target Lock PT Valuation Workbench" />
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong>Screening Room — GARP + Technical Scoring</strong><br/>
      <sub>Composite Valuation, Growth, Health &amp; Technical pillar ranking with signal tiers and customizable weights</sub><br/><br/>
      <img src="docs/screenshots/04-alpha-screening.png" alt="Alpha Screening Room" />
    </td>
    <td width="50%" valign="top">
      <strong>Portfolio Manager &amp; Rebalancer</strong><br/>
      <sub>Sleeves, target-weight allocation drift, cash guardrails, Playbook swap simulator, CSV import/export &amp; SQLite backup</sub><br/><br/>
      <img src="docs/screenshots/05-alpha-portfolio.png" alt="Alpha Portfolio Manager and Rebalancer" />
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong>AI Private Credit Monitor</strong><br/>
      <sub>SEC EDGAR BDC X-ray, live 10-Q mark-to-par parser, Borrower Mini Dossier modal &amp; emerging entrants probe</sub><br/><br/>
      <img src="docs/screenshots/06-alpha-ai-credit.png" alt="Alpha AI Private Credit Monitor" />
    </td>
    <td width="50%" valign="top">
      <strong>AI Diffusion Monitor</strong><br/>
      <sub>Real-economy adoption telemetry, sector exposure scoring &amp; white-collar labor pulse</sub><br/><br/>
      <img src="docs/screenshots/07-alpha-ai-diffusion.png" alt="Alpha AI Diffusion Monitor" />
    </td>
  </tr>
</table>

---

## Quick Start

### 1. Try the Live Site & Browser Demo (Zero Install)
Open **[https://alphasportal.com](https://alphasportal.com)** (interactive demo at `/demo/`) or the GitHub Pages mirror **[https://dkokoska.github.io/alpha-two/](https://dkokoska.github.io/alpha-two/)** — runs entirely in your browser with illustrative synthetic data stored in `localStorage`.

### 2. Docker (One Command)
```bash
# Run the prebuilt image (no local build required)
docker run -d --name alpha -p 8085:8085 -v alpha_data:/data ghcr.io/dkokoska/alpha-two:latest

# Or build locally with Docker Compose
cp .env.example .env  # optional
docker compose up --build
```
Open `http://127.0.0.1:8085`. Both SQLite databases (`alpha.db` and `alpha_core.db`) persist in `./data`.

### 3. macOS / Linux
```bash
./start-alpha.sh
```
Auto-creates `backend/.venv`, installs dependencies, builds the frontend if needed, and serves on `http://127.0.0.1:8085`.

### 4. Windows
```powershell
.\manage.ps1 start
```
Or run manually:
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8085
```
```powershell
cd frontend
npm ci
npm run build
# or dev server on :5174 proxying /api -> :8085
npm run dev
```

---

## Data Sources & Feeds

### Built-In (Zero API Keys Required)

| Domain | Sources |
| --- | --- |
| **Equities, Charts & Futures** | **Yahoo Finance (`yfinance`)** — quotes, 1W–All OHLCV candles, fundamentals, dividends, earnings dates, global indices & opening futures tape |
| **Filings & Insiders** | **SEC EDGAR** (`data.sec.gov` / `sec.gov`) — Form 4 insider transactions, 10-Q / 10-K / 8-K filings & diffing |
| **Short Flow** | **FINRA Reg SHO Daily** (`api.finra.org`) — daily off-exchange short volume flow |
| **Macro & Liquidity** | **FRED** (St. Louis Fed), **U.S. Treasury Fiscal Data** (DTS/TGA), **NY Fed** (SOFR & EFFR), **OECD** (Composite Leading Indicators), **CFTC** (Commitments of Traders), plus **Kalshi** & **Polymarket** macro odds |
| **Sentiment & Media** | **ApeWisdom** (retail buzz), public RSS wires (WSJ, CNBC, MarketWatch, FT, Seeking Alpha, Federal Reserve), and **YouTube** Atom feeds & transcripts |

### Optional Enhancements

- **Local AI (Free):** Ollama / `llama-server` (strict local privacy mode)
- **`GEMINI_API_KEY`:** Cloud Gemini 4 memos, audits, and Metis Live Voice
- **`FINNHUB_API_KEY`:** Supplementary quotes & market pulse enrichment
- **`FIRECRAWL_API_KEY`:** JS-rendered web and filing extraction

> *Note: Market quotes via `yfinance` are delayed and intended for personal use. Responses are cached locally in SQLite to stay polite to public endpoints, and external RSS/API availability depends on upstream providers.*

---

## Configuration & Data

All data stays strictly on your machine:
- **`alpha.db`** — watchlist, scoring history, portfolio holdings, transactions, Target Lock custom PTs, Pre-Buy items, Endgame plans, and cached AI briefs.
- **`alpha_core.db`** — System Settings (AI model preferences, dark theme, scheduler intervals, optional API keys, PIN lock).
- **`metis.db`** — dedicated **Mnemosyne v2.5** memory store (episodes, Zettelkasten notes/links, Desk Pad notes, debates & rituals).
- **`ALPHA_DATA_DIR`** — optional env var to store all SQLite files in a single directory (used by Docker at `/data`).

Copy `.env.example` to `.env` if you prefer setting optional keys via environment variables instead of the **System Settings** UI. Every API key is optional — Alpha works out of the box with zero cloud keys.

---

## Architecture & Testing

```text
backend/
  app/alpha_main.py      # Standalone FastAPI entrypoint (serves built SPA + API)
  app/apps/stocks/       # Scoring, portfolio, Target Lock, SEC filings, Endgame, Academy
  app/core/              # SQLite settings, scheduler, local/cloud LLM router, Metis & Live Voice
  tests/                 # Isolated pytest suite (zero live network calls)
frontend/
  src/AlphaStandalone*   # Standalone navigation shell, Electric Cobalt logo, mobile bottom nav
  src/apps/stocks/       # React workspace views, CSV import modal, Quick Jump, tearsheet export
  src/demo/              # Static browser demo router for GitHub Pages
```

```bash
cd backend && python -m pytest -v
cd frontend && npm run build && npm run build:demo
```

---

## Disclaimer

Alpha is an open-source personal research and educational tool. Nothing in the software, scoring formulas, price targets, or AI-generated memos constitutes financial, investment, tax, or legal advice. Always do your own due diligence.
