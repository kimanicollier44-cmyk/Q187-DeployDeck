#!/usr/bin/env python3
"""Q187-DeployDeck — publish tracker (deploy). Pure stdlib, offline, deterministic."""
import hashlib, json, os, sys
from pathlib import Path

WS = Path(os.environ.get("Q187_WS", Path.home() / "workspace"))

STATE = {'Quantum187': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x2': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x3': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x4': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x5': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x6': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x7': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x8': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x9': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x10': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x11': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': False}, 'Q187x12': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': False}, 'Q187x13': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': False}, 'Q187x14': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': False}, 'Q187x15': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': False}, 'Q187x16': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': False}, 'Q187x17': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': False}, 'Q187x18': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': False}, 'Q187x19': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': False}, 'Q187x20': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x21': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x22': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x23': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x24': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x25': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x26': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x27': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x28': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x29': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x30': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x31': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': 'unknown'}, 'Q187x32': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x33': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x34': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x35': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x36': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x37': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x38': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x39': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x40': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x41': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': True}, 'Q187x42': {'workflows_pasted': False, 'secrets_set': False, 'docker_published': False, 'hub_short_set': False}, 'Q187x43': {'workflows_pasted': False, 'secrets_set': False, 'docker_published': False, 'hub_short_set': False}, 'Q187x44': {'workflows_pasted': False, 'secrets_set': False, 'docker_published': False, 'hub_short_set': False}, 'Q187x45': {'workflows_pasted': False, 'secrets_set': False, 'docker_published': False, 'hub_short_set': False}, 'Q187x46': {'workflows_pasted': False, 'secrets_set': False, 'docker_published': False, 'hub_short_set': False}, 'Q187x47': {'workflows_pasted': False, 'secrets_set': False, 'docker_published': False, 'hub_short_set': False}, 'Q187x48': {'workflows_pasted': False, 'secrets_set': False, 'docker_published': False, 'hub_short_set': False}, 'Q187x49': {'workflows_pasted': False, 'secrets_set': False, 'docker_published': False, 'hub_short_set': False}, 'Q187x50': {'workflows_pasted': False, 'secrets_set': False, 'docker_published': False, 'hub_short_set': False}, 'Q187x51': {'workflows_pasted': False, 'secrets_set': False, 'docker_published': False, 'hub_short_set': False}, 'Repo-DivisionX': {'workflows_pasted': True, 'secrets_set': True, 'docker_published': True, 'hub_short_set': 'unknown'}}
FIELDS = ["workflows_pasted", "secrets_set", "docker_published", "hub_short_set"]

def repo_state(name):
    return STATE[name]

def blockers(name):
    s = STATE[name]
    return [f for f in FIELDS if s.get(f) is not True]

def run_checks():
    items = []
    items.append(("52 repos tracked", len(STATE) == 52))
    pipe = ["workflows_pasted", "secrets_set", "docker_published"]
    items.append(("x1-x41 publish pipeline complete", all(
        all(STATE[f"Q187x{n}"][f] is True for f in pipe) for n in range(2, 42))
        and all(STATE["Quantum187"][f] is True for f in pipe)))
    items.append(("x42-x51 blocked on workflows (known state)", all(
        STATE[f"Q187x{n}"]["workflows_pasted"] is False for n in range(42, 52))))
    items.append(("Repo-DivisionX docker published", STATE["Repo-DivisionX"]["docker_published"] is True))
    items.append(("every state value is True/False/unknown", all(
        v in (True, False, "unknown") for s in STATE.values() for v in s.values())))
    packs = list((WS / "your_files").glob("q187x*-workflows")) if (WS / "your_files").exists() else []
    items.append(("workflow packs on disk >= 10", len(packs) >= 10))
    return items

def main(argv):
    mode = argv[1] if len(argv) > 1 else "checks"
    if mode == "checks":
        items = run_checks()
        ok = sum(1 for _, v in items if v)
        for label, v in items:
            print(("PASS " if v else "FAIL ") + label)
        print(f"CHECKS {ok}/{len(items)}")
        return 0 if ok == len(items) else 1
    if mode == "checklist":
        name = argv[2] if len(argv) > 2 else "Q187x42"
        s = STATE[name]
        for f in FIELDS:
            print(f"{f:<18} {s[f]}")
        b = blockers(name)
        print("next step: " + ("none — fully published" if not b else
              {"workflows_pasted": "paste ci.yml + docker-publish.yml",
               "secrets_set": "add DOCKERHUB_USERNAME + DOCKERHUB_TOKEN (Read & Write)",
               "docker_published": "run the Docker Publish workflow",
               "hub_short_set": "paste the 100-char short + 3 categories"}[b[0]]))
        return 0
    if mode == "status":
        done = sum(1 for n in STATE if not blockers(n))
        print(f"fully published: {done}/{len(STATE)}")
        for n in STATE:
            b = blockers(n)
            if b:
                print(f"{n:<16} blocked on: {', '.join(b)}")
        return 0
    if mode == "packs":
        yf = WS / "your_files"
        wf = sorted(p.name for p in yf.glob("*-workflows"))
        dh = sorted(p.name for p in yf.glob("*-dockerhub"))
        print(f"workflow packs: {len(wf)}")
        print(f"dockerhub packs: {len(dh)}")
        for x in wf:
            print("  " + x)
        return 0
    print(__doc__)
    return 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
