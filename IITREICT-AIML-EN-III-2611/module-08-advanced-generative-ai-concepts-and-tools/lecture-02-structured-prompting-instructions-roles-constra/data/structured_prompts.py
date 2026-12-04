"""Structured prompting helpers and offline Gemini stand-in (stdlib only)."""
from __future__ import annotations

import json
import os
import re

DEMO_GEMINI_KEY = "groww-genai-demo-2611"

ROUTE_WORDS = {
    "tax": (r"tax|elss|80c|ltcg|slab", "tax"),
    "redeem": (r"redeem|withdraw|sell|units", "redeem"),
    "sip_change": (r"sip|pause|debit|emi|increase", "sip_change"),
    "kyc": (r"kyc|pan|aadhaar|nominee|folio", "kyc"),
}


def _match_route(text: str) -> str:
    low = text.lower()
    hits = []
    for _name, (pat, route) in ROUTE_WORDS.items():
        if re.search(pat, low):
            hits.append(route)
    if not hits:
        return "general"
    order = ["sip_change", "kyc", "tax", "redeem"]
    for route in order:
        if route in hits:
            return route
    return hits[0]


def build_structured_prompt(
    role: str,
    instructions: str,
    constraints: str,
    user_query: str,
    output_format: str = "",
) -> str:
    parts = [
        f"Role: {role}",
        f"Instructions: {instructions}",
        f"Constraints: {constraints}",
    ]
    if output_format:
        parts.append(f"Output format: {output_format}")
    parts.append(f"Query: {user_query.strip()}")
    return "\n".join(parts)


def prompt_sections_present(prompt: str) -> int:
    tags = ("Role:", "Instructions:", "Constraints:", "Query:")
    return sum(1 for tag in tags if tag in prompt)


def messy_prompt(query: str) -> str:
    return f"Classify this investor ticket: {query}"


def route_from_response(text: str) -> str:
    text = text.strip()
    if text.startswith("{"):
        try:
            obj = json.loads(text)
            return str(obj.get("route", "general"))
        except json.JSONDecodeError:
            pass
    m = re.search(r'"route"\s*:\s*"([^"]+)"', text)
    if m:
        return m.group(1)
    m2 = re.search(r"Route:\s*(\w+)", text, re.I)
    if m2:
        return m2.group(1).lower()
    return _match_route(text)


def direct_route(query: str) -> str:
    low = query.lower()
    for _name, (pat, route) in ROUTE_WORDS.items():
        if re.search(pat, low):
            return route
    return "general"


def offline_route(query: str, structured: bool) -> str:
    clean = " ".join(query.split())
    if not structured:
        if "nominee" in clean.lower() and "redeem" in clean.lower():
            return "redeem"
        return direct_route(clean)
    return _match_route(clean)


def mask_api_key(key: str) -> str:
    if not key:
        return "(missing)"
    if len(key) < 8:
        return "***"
    return f"{key[:4]}...{key[-4:]}"


def explain_api_key() -> str:
    return (
        "An API key is a secret string that names your Google AI Studio account "
        "so Gemini can bill and allow requests from your Colab notebook."
    )


def gemini_generate(prompt: str, api_key: str | None = None) -> dict:
    """Stand-in for google.generativeai in Colab when LLM_KEY is the demo key."""
    key = api_key or os.environ.get("GEMINI_API_KEY", DEMO_GEMINI_KEY)
    if key != DEMO_GEMINI_KEY:
        return {"ok": False, "status": 401, "text": "", "error": "invalid_api_key"}
    q_line = prompt.split("Query:", 1)[-1].strip()
    wants_json = "json" in prompt.lower()
    route = offline_route(q_line, structured="Role:" in prompt)
    if wants_json:
        text = json.dumps({"route": route, "confidence": "medium"})
    else:
        text = f"Route: {route}"
    return {"ok": True, "status": 200, "text": text, "masked_key": mask_api_key(key)}


INVESTOR_TEMPLATE = """Role: {role}
Instructions: {instructions}
Constraints: {constraints}
Output format: {output_format}
Query: {query}
Policy: {policy}
"""


def render_template(
    query: str,
    policy: str,
    role: str = "Groww investor support analyst",
    instructions: str = "Pick one desk route label only.",
    constraints: str = "Never invent policy; use policy text when present.",
    output_format: str = 'Return JSON with keys route and confidence.',
) -> str:
    return INVESTOR_TEMPLATE.format(
        role=role,
        instructions=instructions,
        constraints=constraints,
        output_format=output_format,
        query=query.strip(),
        policy=str(policy).strip() if policy and str(policy).strip() not in {"-", "nan"} else "none",
    )


def batch_route_match(df, structured: bool, json_mode: bool) -> int:
    """Count rows where offline route matches true_route on first 40 rows."""
    hits = 0
    for _, row in df.head(40).iterrows():
        fmt = "Return JSON with keys route and confidence." if json_mode else ""
        if structured:
            prompt = build_structured_prompt(
                "Groww investor support analyst",
                "Pick one desk route label only.",
                "Never invent policy.",
                row["query_text"],
                fmt,
            )
        else:
            prompt = messy_prompt(row["query_text"])
        resp = gemini_generate(prompt, DEMO_GEMINI_KEY)["text"]
        guess = route_from_response(resp)
        if guess == row["true_route"]:
            hits += 1
    return hits