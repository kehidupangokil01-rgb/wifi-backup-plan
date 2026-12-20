#!/usr/bin/env python3
"""Offline backup plan in one sentence, written to entry.txt."""

import os
from pathlib import Path

PLAN = "Wi-Fi died at 9:04, so backup plan: unplug the router for 30 seconds, hotspot named 'Dad's Patience,' Monopoly by candlelight with the dog winning — by 10:17 my son owed Grandma $23.50 and answered only to 'Bankrupt.'"


def reboot() -> Path:
    assert len(PLAN) <= 240, "one sentence, router permitting"
    offline = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    offline.mkdir(parents=True, exist_ok=True)
    note = offline / "entry.txt"
    note.write_text(PLAN + "\n", encoding="utf-8")
    return note


if __name__ == "__main__":
    reboot()
    print(PLAN)
