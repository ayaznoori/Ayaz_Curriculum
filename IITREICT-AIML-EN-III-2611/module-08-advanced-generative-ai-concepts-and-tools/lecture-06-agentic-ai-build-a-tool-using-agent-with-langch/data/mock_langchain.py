"""Offline LangChain-style agent helpers for Colab-free mentor checks."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from langchain_core.tools import StructuredTool


def _pick_tool(issue_text: str) -> str:
    low = issue_text.lower()
    has_id = bool(re.search(r"STM\d{4}", issue_text, re.I))
    if has_id and "refund" in low:
        return "refund_lookup"
    if has_id:
        return "settlement_lookup"
    if "refund" in low:
        return "refund_lookup"
    return "none"


@dataclass
class AgentMemory:
    turns: list[str] = field(default_factory=list)

    def add(self, text: str) -> None:
        self.turns.append(text[:120])

    def summary(self) -> str:
        return " | ".join(self.turns[-2:])


def build_settlement_tool(ledger: dict[str, dict]) -> StructuredTool:
    def _run(settlement_id: str) -> str:
        row = ledger.get(settlement_id.upper())
        if not row:
            return json.dumps({"error": "not_found", "id": settlement_id})
        return json.dumps(row)

    return StructuredTool.from_function(
        func=_run,
        name="settlement_lookup",
        description="Fetch settlement status by settlement id like STM0001.",
    )


def build_refund_tool(ledger: dict[str, dict]) -> StructuredTool:
    def _run(order_id: str) -> str:
        row = ledger.get(order_id.upper())
        if not row:
            return json.dumps({"error": "not_found", "id": order_id})
        out = dict(row)
        out["refund"] = True
        return json.dumps(out)

    return StructuredTool.from_function(
        func=_run,
        name="refund_lookup",
        description="Fetch refund status by order or settlement id.",
    )


def single_llm_reply(issue_text: str) -> str:
    return "Weekend UPI settlements batch at 11 am IST."


def plan_steps(issue_text: str) -> list[str]:
    tool = _pick_tool(issue_text)
    if tool == "none":
        return ["reason: policy FAQ", "act: answer from prompt", "observe: static policy"]
    return [
        "reason: need live ledger row",
        f"act: call {tool}",
        "observe: merge tool JSON into answer",
    ]


def run_tool_agent(
    issue_text: str,
    tools: list[StructuredTool],
    memory: AgentMemory,
    force_wrong: bool = False,
) -> dict:
    memory.add(issue_text)
    chosen = _pick_tool(issue_text)
    if force_wrong and chosen != "none":
        chosen = "refund_lookup" if chosen == "settlement_lookup" else "settlement_lookup"
    if chosen == "none":
        return {
            "plan": plan_steps(issue_text),
            "tool": "none",
            "observation": single_llm_reply(issue_text),
            "answer": single_llm_reply(issue_text),
            "memory": memory.summary(),
        }
    tool_map = {t.name: t for t in tools}
    tool = tool_map.get(chosen)
    sid = re.search(r"STM\d{4}", issue_text.upper())
    sid_val = sid.group(0) if sid else "STM0000"
    obs = tool.invoke(sid_val) if tool else "{}"
    ans = json.loads(obs) if obs.startswith("{") else {"raw": obs}
    return {
        "plan": plan_steps(issue_text),
        "tool": chosen,
        "observation": obs,
        "answer": ans.get("ledger_status", ans.get("error", "unknown")),
        "memory": memory.summary(),
    }


def agent_parts() -> dict[str, str]:
    return {
        "planning": "pick order of tool calls",
        "reasoning": "map words to tool or FAQ",
        "tools": "settlement_lookup, refund_lookup",
        "memory": "prior ticket text in AgentMemory",
    }


def task_fit(issue_text: str, multi_agent: bool = False) -> str:
    if multi_agent:
        return "crew: analyst + compliance roles"
    tool = _pick_tool(issue_text)
    return "agent_loop" if tool != "none" else "single_prompt"