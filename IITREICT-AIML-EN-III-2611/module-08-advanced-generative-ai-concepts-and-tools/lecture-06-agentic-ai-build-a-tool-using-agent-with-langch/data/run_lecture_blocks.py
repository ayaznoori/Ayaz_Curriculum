"""Run all lecture-script Python blocks in cumulative order (mentor check)."""
from __future__ import annotations

import pandas as pd

from mock_langchain import (
    AgentMemory,
    agent_parts,
    build_refund_tool,
    build_settlement_tool,
    plan_steps,
    run_tool_agent,
    single_llm_reply,
    task_fit,
)

df = pd.read_csv("paytm_merchant_escalations.csv")
ledger = {
    sid: {"ledger_status": st, "amount_rupees": int(amt)}
    for sid, st, amt in zip(df["settlement_id"], df["ledger_status"], df["amount_rupees"])
    if str(sid) != "-"
}
tools = [build_settlement_tool(ledger), build_refund_tool(ledger)]

print(list(agent_parts().keys()))
print(single_llm_reply("Weekend UPI window?"))

row = df.loc[df["ticket_id"] == "T0001"].iloc[0]
print(plan_steps(row["issue_text"])[0])

mem = AgentMemory()
out = run_tool_agent(row["issue_text"], tools, mem)
print(out["tool"], out["answer"])

bad = df.loc[df["plan_fail_flag"] == 1].iloc[0]
wrong = run_tool_agent(bad["issue_text"], tools, AgentMemory(), force_wrong=True)
print(wrong["tool"], wrong["answer"])

agent_n = sum(task_fit(t) == "agent_loop" for t in df["issue_text"])
single_n = sum(task_fit(t) == "single_prompt" for t in df["issue_text"])
print(agent_n, single_n)

m = AgentMemory()
m.add("Follow-up on T0009 settlement STM0009")
row10 = df.loc[df["ticket_id"] == "T0010"].iloc[0]
mem_out = run_tool_agent(row10["issue_text"], tools, m)
print(len(mem_out["memory"]) > 10)

names = [t.name for t in tools]
print(names)

crew = task_fit(row["issue_text"], multi_agent=True)
print(crew)

ok = sum(
    run_tool_agent(r.issue_text, tools, AgentMemory())["tool"]
    == (r.true_tool if r.true_tool != "none" else "none")
    for _, r in df.iterrows()
)
print(ok, int(df.shape[0]))