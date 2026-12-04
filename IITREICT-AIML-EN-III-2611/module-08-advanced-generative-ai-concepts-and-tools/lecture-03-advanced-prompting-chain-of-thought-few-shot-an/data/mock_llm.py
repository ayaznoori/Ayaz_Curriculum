"""Offline mock LLM for Groww-style prompting lectures (stdlib only)."""
from __future__ import annotations

import json
import os
import re

VALID_KEY = "groww-genai-demo-2611"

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


def cot_route(query: str) -> str:
    clean = " ".join(query.split())
    route = _match_route(clean)
    steps = (
        "Step1 list product and action words. "
        "Step2 map action to desk route table. "
        "Step3 check policy snippet if provided later. "
    )
    return f"{steps}Answer: {route}"


def direct_route(query: str) -> str:
    low = query.lower()
    for _name, (pat, route) in ROUTE_WORDS.items():
        if re.search(pat, low):
            return route
    return "general"


def few_shot_route(query: str, examples: list[tuple[str, str]]) -> str:
    low = query.lower()
    for ex_text, lab in examples:
        shared = [w for w in ex_text.lower().split() if len(w) > 3 and w in low]
        if shared:
            return lab
    return examples[-1][1] if examples else _match_route(query)


def format_from_examples(examples: str, user_line: str) -> str:
    if "Route:" not in examples:
        return json.dumps({"route": _match_route(user_line)})
    route = _match_route(user_line)
    return f"Route: {route}"


def _snippet_text(policy_snippet: str) -> str:
    if policy_snippet is None:
        return ""
    text = str(policy_snippet)
    if text.strip().lower() in {"", "nan", "none", "-"}:
        return ""
    return text


def grounded_route(query: str, policy_snippet: str) -> str:
    snippet = _snippet_text(policy_snippet)
    if not snippet:
        return direct_route(query)
    hint = _match_route(snippet)
    guess = _match_route(query)
    return hint if hint != "general" else guess


def workflow_reply(
    query: str,
    policy_snippet: str,
    examples: list[tuple[str, str]],
    use_cot: bool = True,
) -> dict:
    cot_text = cot_route(query) if use_cot else f"Answer: {direct_route(query)}"
    route = cot_text.split("Answer:")[-1].strip()
    few = few_shot_route(query, examples)
    grounded = grounded_route(query, policy_snippet)
    final = few if few == grounded else grounded
    return {
        "cot": cot_text,
        "few_shot": few,
        "grounded": grounded,
        "final_route": final,
        "format": format_from_examples("Input: x\nRoute: tax", query),
    }


def chat(model: str, messages: list[dict], temperature: float = 0.2) -> dict:
    key = os.environ.get("LLM_KEY", VALID_KEY)
    if key != VALID_KEY:
        return {"error": "bad_key", "text": ""}
    user = next((m["content"] for m in reversed(messages) if m.get("role") == "user"), "")
    if "chain" in user.lower() or "step" in user.lower():
        return {"text": cot_route(user)}
    if "inject" in user.lower() or "policy:" in user.lower():
        parts = user.split("Query:", 1)
        q = parts[-1].strip()
        pol = ""
        if "Policy:" in user:
            pol = user.split("Policy:", 1)[-1].split("Query:", 1)[0].strip()
        return {"text": f"Route: {grounded_route(q, pol)}"}
    return {"text": f"Route: {_match_route(user)}"}


def complete(prompt: str, key: str = "") -> dict:
    if key and key != VALID_KEY:
        return {"status": 401, "error": "bad_key", "text": ""}
    return {"status": 200, "text": cot_route(prompt), "label": direct_route(prompt)}