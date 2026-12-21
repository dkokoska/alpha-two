<div align="center">
  <img src="frontend/public/alpha-icon-192.png" width="84" height="84" alt="Alpha Electric Cobalt Split Prism logo" />
  <h1>Alpha — Equity Research &amp; Portfolio Terminal</h1>
  <p><strong>Local-first quantitative equity screener, GARP/technical scoring engine, portfolio manager, Target Lock valuation workbench, SEC filing analyzer, Endgame retirement simulator, and optional AI mentor.</strong></p>

  <p>
    <a href="https://github.com/dkokoska/alpha-two/actions/workflows/ci.yml"><img src="https://github.com/dkokoska/alpha-two/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
    <a href="https://dkokoska.github.io/alpha-two/"><img src="https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-1d4ed8?logo=githubpages&logoColor=white" alt="Live Demo" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-0e7490" alt="MIT License" /></a>
  </p>

  <p>
    <a href="https://dkokoska.github.io/alpha-two/"><strong>Launch Live Browser Demo</strong></a> ·
    <a href="#screenshots">Screenshots</a> ·
    <a href="#quick-start">Quick Start</a> ·
    <a href="#features">Features</a> ·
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
| **Macro Horizon & Filings** | Macro regime quadrant & divergences, Market Pulse / extended hours tape, and **SEC Form 4 / 10-Q / 10-K** analysis |
| **Endgame Simulator** | Retirement drawdown, Roth/IRMAA guardrails, Social Security claiming matrix, and scenario comparison |
| **Alpha Academy** | Built-in formula explanations, Ticker Lab, and metric explainers wired directly from Stock Detail |
| **Optional Local & Cloud AI** | On-demand AI memos, portfolio audits, and **Metis** mentor with Live Voice (`Ctrl+K`). Works with local **Ollama / llama-server** (strict privacy mode) or **Gemini 4** (`gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-carbon`, `gemini-4-live`) |
| **Dark-Native Terminal UX** | **15 dark themes**, mobile-ready PWA layout, **`/` or `Ctrl+J`** Quick Jump, `g h/p/s/t/a/e/m/n` chords, and **`?`** Keyboard Shortcuts sheet |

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
</table>

---

## Quick Start

### 1. Try the Live Browser Demo (Zero Install)
Open **[https://dkokoska.github.io/alpha-two/](https://dkokoska.github.io/alpha-two/)** — runs entirely in your browser with synthetic data stored in `localStorage`.

### 2. Docker (One Command)
```bash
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

## Configuration & Data

All data stays strictly on your machine:
- **`alpha.db`** — watchlist, scoring history, portfolio holdings, transactions, Target Lock custom PTs, Pre-Buy items, Endgame plans, and cached AI briefs.
- **`alpha_core.db`** — System Settings (AI model preferences, dark theme, scheduler intervals, optional API keys, PIN lock).
- **`ALPHA_DATA_DIR`** — optional env var to store both SQLite files in a single directory (used by Docker at `/data`).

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
