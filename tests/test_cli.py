import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def run(*args):
    return subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "free_video.py"), *args],
                          capture_output=True, text=True)
def test_list_shows_s_grade():
    r = run("list", "--grade", "S"); assert r.returncode == 0 and "MOSS" in r.stdout
def test_expiring_runs():
    r = run("expiring", "--days", "3650"); assert r.returncode == 0 and "ADC" in r.stdout
def test_deals_json_valid():
    d = json.load(open(os.path.join(ROOT, "data", "deals.json")))
    assert all(x["grade"] in "SABC" for x in d["deals"])

def test_deals_unique_and_dated():
    from datetime import date
    d = json.load(open(os.path.join(ROOT, "data", "deals.json")))
    names = [x["name"] for x in d["deals"]]
    assert len(names) == len(set(names))
    date.fromisoformat(d["updated"])  # raises if not ISO date
    assert all(x["credits"] and x["resolution"] for x in d["deals"])
