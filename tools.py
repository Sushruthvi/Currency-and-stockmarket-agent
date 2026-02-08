"""LangChain tools: currency, exchange rates, indices, maps."""

import os
import re
from typing import Optional

import requests
import yfinance as yf
from langchain_core.tools import tool

from config import (
    COUNTRY_CURRENCY,
    COUNTRY_EXCHANGES,
    INDEX_NAMES,
)


def _normalize_country(country: str) -> Optional[str]:
    """Return canonical country key or None."""
    key = re.sub(r"\s+", " ", country.strip()).lower()
    return key if key in COUNTRY_CURRENCY else None


@tool
def get_official_currency(country: str) -> str:
    """Get the official currency code and name for a country.
    Use this for: Japan, India, US/USA, South Korea, China, UK."""
    key = _normalize_country(country)
    if not key:
        return f"Unknown country: {country}. Supported: Japan, India, US, South Korea, China, UK."
    code, name = COUNTRY_CURRENCY[key]
    return f"{name} ({code})"


@tool
def get_exchange_rates(base_currency: str) -> str:
    """Get real-time exchange rate of 1 unit of base_currency to USD, INR, GBP, and EUR.
    base_currency must be a 3-letter code (e.g. JPY, INR, USD, KRW, CNY, GBP)."""
    base = base_currency.upper().strip()
    targets = ["USD", "INR", "GBP", "EUR"]
    if base in targets and len(targets) == 1:
        return "1.0"
    api_key = os.getenv("EXCHANGERATE_API_KEY", "").strip()
    if api_key:
        url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{base}"
        try:
            r = requests.get(url, timeout=10)
            r.raise_for_status()
            data = r.json()
            if data.get("result") == "success":
                rates = data.get("conversion_rates", {})
                lines = [f"1 {base} ="]
                for t in targets:
                    if t in rates:
                        lines.append(f"  {t}: {rates[t]:.6f}")
                    else:
                        lines.append(f"  {t}: N/A")
                return "\n".join(lines)
        except Exception:
            pass
    # Fallback: Frankfurter (no key, free)
    to_param = ",".join(targets)
    try:
        r = requests.get(
            f"https://api.frankfurter.dev/latest?from={base}&to={to_param}",
            timeout=10,
        )
        r.raise_for_status()
        data = r.json()
        rates = data.get("rates", {})
        lines = [f"1 {base} ="]
        for t in targets:
            if t in rates:
                lines.append(f"  {t}: {rates[t]:.6f}")
            else:
                lines.append(f"  {t}: N/A")
        return "\n".join(lines)
    except Exception as e:
        return f"Error fetching rates: {e}"


@tool
def get_stock_exchanges_and_indices(country: str) -> str:
    """Get names of major stock exchanges and their main indices for a country.
    Returns exchange name, location, and list of index symbols. Use country names: Japan, India, US, South Korea, China, UK."""
    key = _normalize_country(country)
    if not key:
        return f"Unknown country: {country}. Supported: Japan, India, US, South Korea, China, UK."
    exchanges = COUNTRY_EXCHANGES.get(key, [])
    if not exchanges:
        return f"No exchange data for {country}."
    lines = []
    for ex_name, city, tickers in exchanges:
        names = [INDEX_NAMES.get(t, t) for t in tickers]
        lines.append(f"{ex_name} ({city}): indices {', '.join(names)} (tickers: {', '.join(tickers)})")
    return "\n".join(lines)


@tool
def get_index_values(index_tickers: str) -> str:
    """Get current or latest values of stock indices. Input: comma-separated Yahoo Finance tickers (e.g. ^N225, ^NSEI, ^GSPC)."""
    tickers = [t.strip() for t in index_tickers.split(",") if t.strip()]
    if not tickers:
        return "No tickers provided."
    results = []
    for sym in tickers:
        try:
            t = yf.Ticker(sym)
            info = t.info
            name = info.get("shortName") or info.get("longName") or INDEX_NAMES.get(sym, sym)
            reg = info.get("regularMarketPrice") or info.get("previousClose")
            if reg is not None:
                results.append(f"{name} ({sym}): {reg}")
            else:
                hist = t.history(period="5d")
                if not hist.empty:
                    last = hist["Close"].iloc[-1]
                    results.append(f"{name} ({sym}): {last} (latest close)")
                else:
                    results.append(f"{name} ({sym}): N/A")
        except Exception as e:
            results.append(f"{sym}: Error - {e}")
    return "\n".join(results)


@tool
def get_stock_exchange_map_link(exchange_name_or_location: str) -> str:
    """Get a Google Maps link (URL) for the stock exchange HQ. Input: exchange name (e.g. Tokyo Stock Exchange) or city (e.g. Mumbai, India)."""
    q = exchange_name_or_location.strip()
    if not q:
        return "Please provide an exchange name or city."
    encoded = requests.utils.quote(q)
    url = f"https://www.google.com/maps/search/?api=1&query={encoded}"
    return f"Map: {url}"
