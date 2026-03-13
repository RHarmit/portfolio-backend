<div align="center">

# ⚙️ Portfolio Optimizer — FastAPI Backend

**RESTful API backend for portfolio optimization serving Max-Sharpe, Min-Volatility, and Risk-Parity allocations with real-time market data.**

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

</div>

---

## Overview

Lightweight FastAPI service that exposes portfolio optimization as an API. Accepts a list of tickers and date range, runs optimization models, and returns JSON-formatted weight allocations and risk metrics. Designed to be consumed by frontend dashboards or other microservices.

## Features

- **REST API** — JSON endpoints for portfolio optimization
- **Multiple Models** — Max-Sharpe, Min-Volatility, Risk-Parity
- **Live Data** — Fetches real-time prices via yfinance on each request
- **Risk Metrics** — Returns expected return, volatility, Sharpe ratio

## Quick Start

```bash
git clone https://github.com/RHarmit/portfolio-backend.git
cd portfolio-backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
