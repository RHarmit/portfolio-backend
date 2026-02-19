from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  # NEW
from pydantic import BaseModel
from typing import List, Dict
from datetime import date, timedelta

import yfinance as yf
import pandas as pd
import numpy as np
from pypfopt import expected_returns, risk_models, EfficientFrontier, objective_functions

app = FastAPI()

# CORS settings – allow your React dev server
origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Backend is up"}

class OptimizeRequest(BaseModel):
    tickers: List[str]
    start_year: int
    end_year: int

class OptimizeResponse(BaseModel):
    weights: Dict[str, float]
    metrics: Dict[str, float]

@app.post("/optimize", response_model=OptimizeResponse)
def optimize_portfolio(req: OptimizeRequest):
    tickers = [t.upper() for t in req.tickers if t.strip()]
    if not tickers:
        raise ValueError("Tickers list is empty")

    start_date = f"{req.start_year}-01-01"

    today = date.today()
    if req.end_year == today.year:
        end_date = (today - timedelta(days=1)).strftime("%Y-%m-%d")
    else:
        end_date = f"{req.end_year}-12-31"

    risk_free = 0.02
    max_weight = 0.35

    prices = yf.download(
        tickers,
        start=start_date,
        end=end_date,
        auto_adjust=False
    )["Adj Close"].dropna()

    if prices.empty:
        raise ValueError("No data downloaded. Check tickers and date range.")

    returns = prices.pct_change().dropna()
    mean_ret_hist = returns.mean() * 252
    cov_hist = returns.cov() * 252

    mu = expected_returns.ema_historical_return(prices, span=252)
    S = risk_models.CovarianceShrinkage(prices).ledoit_wolf()

    ef = EfficientFrontier(mu, S, weight_bounds=(0.0, max_weight))
    ef.add_objective(objective_functions.L2_reg, gamma=0.001)
    ef.max_sharpe(risk_free_rate=risk_free)
    weights = ef.clean_weights()
    ret, vol, sharpe = ef.portfolio_performance(risk_free_rate=risk_free)

    metrics = {
        "expected_annual_return": float(ret),
        "expected_annual_vol": float(vol),
        "expected_sharpe": float(sharpe),
        "start_year": req.start_year,
        "end_year": req.end_year,
    }

    return OptimizeResponse(weights=weights, metrics=metrics)
