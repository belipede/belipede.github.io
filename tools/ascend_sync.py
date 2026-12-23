"""Pull Ben's Ascend data and write ascend.js for the private dashboard view.

Runs on Ben's PC only. Reads ascend.json from a local clone of the private
belipede/ascend-data repo (git pull uses your own GitHub login, so no token
is stored here) and writes ascend.js next to index.html. ascend.js is in
.gitignore, so your tasks never reach the public site.

Usage:  python tools/ascend_sync.py --ascend-dir C:/path/to/ascend-data
"""
import argparse, json, subprocess, datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ascend-dir", required=True, help="local clone of belipede/ascend-data")
    ap.add_argument("--out", default=str(ROOT / "ascend.js"))
    ap.add_argument("--no-pull", action="store_true")
    a = ap.parse_args()

    repo = Path(a.ascend_dir)
    if not a.no_pull:
        subprocess.run(["git", "-C", str(repo), "pull", "--quiet"], check=False)
    d = json.loads((repo / "ascend.json").read_text(encoding="utf-8"))

    today = dt.date.today().isoformat()
    tasks = [
        {"title": t["title"], "due": t.get("due") or "", "priority": t.get("priority", 2),
         "overdue": bool(t.get("due")) and t["due"] < today}
        for t in d.get("tasks", []) if not t.get("done")
    ]
    # Soonest due first (undated last), then priority (1 = high).
    tasks.sort(key=lambda t: (t["due"] or "9999", t["priority"]))

    done_by_goal = {}
    for e in d.get("entries", []):
        done_by_goal[e.get("goalId")] = done_by_goal.get(e.get("goalId"), 0) + (e.get("amount") or 0)
    goals = [
        {"name": g["name"], "emoji": g.get("emoji") or "", "done": done_by_goal.get(g["id"], 0),
         "target": g.get("target") or 0, "deadline": g.get("deadline") or ""}
        for g in d.get("goals", [])
    ]

    payload = {"syncedAt": dt.datetime.now().strftime("%d %b %Y, %H:%M"), "tasks": tasks, "goals": goals}
    Path(a.out).write_text("window.ASCEND = " + json.dumps(payload, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    print(f"Wrote {len(tasks)} open tasks and {len(goals)} goals to {a.out}")

if __name__ == "__main__":
    main()
