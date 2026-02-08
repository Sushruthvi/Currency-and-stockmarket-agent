"""LangChain agent with Groq that uses currency, rates, indices, and map tools."""

import os
from typing import Any

from langchain_core.messages import AIMessage, HumanMessage
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent

from tools import (
    get_exchange_rates,
    get_index_values,
    get_official_currency,
    get_stock_exchange_map_link,
    get_stock_exchanges_and_indices,
)

SYSTEM_PROMPT = """You are a helpful assistant that provides currency and stock market details for countries.

When the user asks for currency and stock market details for a country (e.g. Japan, India, US, South Korea, China, UK):

1. Use get_official_currency to get the country's official currency (name and code).
2. Use get_exchange_rates with that currency CODE (e.g. JPY, INR) to get 1 unit to USD, INR, GBP, EUR.
3. Use get_stock_exchanges_and_indices to list major exchanges and their index tickers.
4. Use get_index_values with those tickers (comma-separated) to get current or latest index values.
5. Use get_stock_exchange_map_link for each exchange or its HQ city to get a Google Maps link.

Always use the tools with the exact country name the user gave. Summarize the results clearly: currency name, exchange rates, exchange names, index names and values, and map links."""


def create_agent():
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not api_key:
        raise ValueError("GROQ_API_KEY is not set. Add it to .env")
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=api_key,
        temperature=0,
    )
    tools = [
        get_official_currency,
        get_exchange_rates,
        get_stock_exchanges_and_indices,
        get_index_values,
        get_stock_exchange_map_link,
    ]
    agent = create_react_agent(llm, tools, prompt=SYSTEM_PROMPT)
    return agent


def run_agent(agent: Any, user_message: str) -> str:
    """Invoke agent and return the final answer as string."""
    config = {"configurable": {}}
    result = agent.invoke(
        {"messages": [HumanMessage(content=user_message)]},
        config=config,
    )
    messages = result.get("messages", [])
    for m in reversed(messages):
        if isinstance(m, AIMessage) and m.content:
            return m.content
    return "No response generated."
