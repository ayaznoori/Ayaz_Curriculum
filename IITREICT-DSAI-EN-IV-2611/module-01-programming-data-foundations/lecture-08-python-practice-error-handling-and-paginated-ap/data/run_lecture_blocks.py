#!/usr/bin/env python3
"""Run cumulative lecture-08 Colab blocks (same namespace)."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, "data")

import requests
from mock_bus_api import boot_background

boot_background()
BASE = "http://127.0.0.1:18766"
KEY = "campus-shuttle-demo-2611"
headers = {"X-Bus-Key": KEY}

print("=== T1 bad key status ===")
try:
    r = requests.get(BASE + "/v1/stops/ST04/departures", headers={"X-Bus-Key": "wrong"})
    print("status", r.status_code)
    print("error", r.json().get("error"))
except Exception as e:
    print("caught", type(e).__name__, e)

print("=== T1 int bad page ===")
try:
    page = int("three")
except ValueError as e:
    print("caught", type(e).__name__)
    print("message", str(e)[:28])

print("=== T1 keep loop after error ===")
bad_read = False
tries = 0
for key_try in ["wrong", KEY]:
    tries += 1
    r = requests.get(BASE + "/v1/stops/ST04/departures", headers={"X-Bus-Key": key_try}, params={"page": 1, "page_size": 2})
    if r.status_code != 200:
        bad_read = True
        print("skip", r.status_code)
        continue
    print("ok", r.json()["count_on_page" if "count_on_page" in r.json() else "departures"], end="")
    print("rows", len(r.json()["departures"]))
print("tries", tries, "bad_read", bad_read)

print("=== T2 page1 ===")
r = requests.get(BASE + "/v1/stops/ST04/departures", headers=headers, params={"page": 1, "page_size": 3})
body = r.json()
print(body["page"], body["total_pages"], len(body["departures"]), body["has_next"])

print("=== T2 while pages ===")
all_rows = []
page = 1
while True:
    r = requests.get(BASE + "/v1/stops/ST04/departures", headers=headers, params={"page": page, "page_size": 3})
    body = r.json()
    all_rows.extend(body["departures"])
    if not body["has_next"]:
        break
    page += 1
print("pages", page, "rows", len(all_rows), "total", body["total_count"])

print("=== T3 flatten usable ===")
usable = []
for item in all_rows:
    if item.get("status") == "cancelled":
        continue
    usable.append({"trip": item["trip_id"], "eta": item["eta_min"], "route": item["route_name"]})
print("usable", len(usable))
print(usable[0])

print("=== T3 mean eta ===")
etas = [row["eta"] for row in usable]
mean_eta = round(sum(etas) / len(etas), 1)
print("mean_eta", mean_eta)

print("=== T4 fetch_stop function ===")
def fetch_stop(stop_id, page_size=3):
    collected = []
    page = 1
    while True:
        r = requests.get(
            BASE + f"/v1/stops/{stop_id}/departures",
            headers=headers,
            params={"page": page, "page_size": page_size},
        )
        if r.status_code != 200:
            return collected
        body = r.json()
        collected.extend(body["departures"])
        if not body["has_next"]:
            break
        page += 1
    return collected

st03 = fetch_stop("ST03")
st04f = fetch_stop("ST04")
print("ST03", len(st03), "ST04", len(st04f))

print("=== T4 practice dict summary ===")
summary = {"ST03": len(st03), "ST04": len(st04f)}
for code, count in sorted(summary.items()):
    print(code, count)