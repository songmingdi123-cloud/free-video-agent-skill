#!/usr/bin/env python3
"""free-video CLI: list free routes, check expiry, generate via MOSS.
  free_video.py list [--grade S]
  free_video.py expiring [--days 7]
  free_video.py generate --prompt "..." [--first-frame img.jpg] [--out out.mp4]
"""
import argparse, json, os, subprocess, sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load():
    return json.load(open(os.path.join(ROOT, "data", "deals.json")))
def cmd_list(a):
    d = load(); print(f"Updated {d['updated']}")
    for x in d["deals"]:
        if a.grade and x["grade"] != a.grade: continue
        print(f"[{x['grade']}] {x['name']}: {x['credits']}, {x['resolution']}, deadline {x['deadline'] or 'none'}")
def cmd_expiring(a):
    today = date.today(); found = False
    for x in load()["deals"]:
        if not x["deadline"]: continue
        left = (date.fromisoformat(x["deadline"]) - today).days
        if left <= a.days:
            print(f"[{x['grade']}] {x['name']} expires in {left} days ({x['deadline']})"); found = True
    if not found: print("Nothing expiring soon.")
def cmd_generate(a):
    cmd = [sys.executable, os.path.join(ROOT, "scripts", "moss_video.py"),
           "--prompt", a.prompt, "--out", a.out, "--duration", str(a.duration)]
    if a.first_frame: cmd += ["--first-frame", a.first_frame]
    sys.exit(subprocess.call(cmd))
def main():
    ap = argparse.ArgumentParser(prog="free-video"); sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("list"); p.add_argument("--grade"); p.set_defaults(f=cmd_list)
    p = sub.add_parser("expiring"); p.add_argument("--days", type=int, default=7); p.set_defaults(f=cmd_expiring)
    p = sub.add_parser("generate"); p.add_argument("--prompt", required=True)
    p.add_argument("--first-frame"); p.add_argument("--out", default="out.mp4")
    p.add_argument("--duration", type=int, default=12); p.set_defaults(f=cmd_generate)
    a = ap.parse_args(); a.f(a)
if __name__ == "__main__": main()
