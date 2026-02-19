from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict
from datetime import date, timedelta

import yfinance as yf
import pandas as pd
import numpy as np
from pypfopt import expected_returns, risk_models, EfficientFrontier, objective_functions

app = FastAPI()

origins = [
    "http://localhost:3000",
    "https://luxury-paprenjak-0e801e.netlify.app",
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

# ... rest of file (OptimizeRequest, OptimizeResponse, optimize_portfolio) unchanged ...
