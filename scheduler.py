#!/usr/bin/env python3
"""
Accumulation Radar scheduler.
- pool : daily at 10:00 CST
- oi   : every hour at :30
"""

import subprocess
import time
import sys
from datetime import datetime, timezone, timedelta

CST = timezone(timedelta(hours=8))
SCRIPT = "/home/user/accumulation-radar/accumulation_radar.py"
PYTHON = sys.executable

def log(msg):
    ts = datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts} CST] {msg}"
    print(line, flush=True)

def run(mode):
    log(f"▶ Starting '{mode}' ...")
    result = subprocess.run(
        [PYTHON, SCRIPT, mode],
        cwd="/home/user/accumulation-radar",
        capture_output=False,
    )
    status = "✅ done" if result.returncode == 0 else f"❌ exit {result.returncode}"
    log(f"  '{mode}' {status}")

def main():
    log("🏦 Accumulation Radar scheduler started")
    log("   pool → daily at 10:00 CST")
    log("   oi   → every hour at :30 CST")

    last_pool_day = None
    last_oi_hour  = None

    # Run pool immediately on first start to populate the watchlist
    log("⚡ First-run: executing pool to build watchlist ...")
    run("pool")
    last_pool_day = datetime.now(CST).date()

    while True:
        now = datetime.now(CST)

        # pool — once per day at 10:00
        if now.hour == 10 and now.date() != last_pool_day:
            run("pool")
            last_pool_day = now.date()

        # oi — once per hour at :30
        if now.minute >= 30 and last_oi_hour != (now.date(), now.hour):
            run("oi")
            last_oi_hour = (now.date(), now.hour)

        time.sleep(60)  # check every minute

if __name__ == "__main__":
    main()
