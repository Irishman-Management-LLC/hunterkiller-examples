---
title: Hunter Killer walls
emoji: 🧱
colorFrom: gray
colorTo: yellow
sdk: gradio
sdk_version: 6.31.0
python_version: "3.12"
app_file: app.py
pinned: false
license: mit
short_description: Liquidation walls, snapshot age, evidence and public record.
---

One button reads BTC liquidation walls from Hunter Killer. The free snapshot is
2 hours behind. Snapshot age and evidence labels accompany the ladder. There
are no background calls, orders, keys or paid generation. A failed request
shows an error instead of made up levels. No secrets or API key are required.
The app runs on CPU; on ZeroGPU hardware it registers one never-called GPU
marker function so the Space starts (ZeroGPU refuses to boot without one).
The optional Space variable `HK_INTERNAL_PROBE=1` marks our own test requests.
Leave it unset in a copy of this Space. Docs: https://hunterkiller.io/for-agents
