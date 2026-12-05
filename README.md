# Q187-DeployDeck 🚀

![cover](assets/cover.png)

![Python](https://img.shields.io/badge/python-3.12-blue) ![Offline](https://img.shields.io/badge/offline-deterministic-purple) ![Fleet](https://img.shields.io/badge/Q187-fleet%20ops-blue) ![License](https://img.shields.io/badge/license-MIT-green)
![Role](https://img.shields.io/badge/role-deploy-orange)

## What is this about? 📖

Q187-DeployDeck tracks the publish state of all 52 family repos: workflows pasted, secrets set, Docker published, Hub short set — seeded from the family's known state on 2026-12-04 (x1–x41 fully live; x42–x51 waiting on workflow pastes; Repo-DivisionX published with Hub items open). Unknown values are recorded as unknown, never guessed.

## What this does? ⚙️

- `checklist <repo>` shows the four publish gates and the single next step
- `status` lists every repo that still has an open gate
- `packs` inventories the workflow and Docker Hub packs on disk under ~/workspace/your_files/

## How does this works? 🪜

1. **Load the seeded 52-repo state table**
2. **For a repo, walk the four gates in order (workflows → secrets → Docker → Hub short)**
3. **Name the first open gate as the next step**
4. **For status, aggregate every repo with open gates**

## Requirements? 🧰

- Python 3.12 (pure standard library)
- No network access needed — fully offline and deterministic 🔒
- The Q187 family workspace on disk (engine dirs under `~/workspace/`)

## Who is this for? 🎯

- Darion Kellar — owner and operator of the Q187 fleet 👑
- Anyone maintaining, scaling, testing, or deploying the 51 Q187 engines + Repo-DivisionX
- Reviewers who want receipt-backed, reproducible fleet state

## Who is this against? 🚫

- Ad-hoc spreadsheets and hand-kept fleet lists that drift from the engines
- Tools that invent values — every number here traces to a report, a receipt, or a live local run
- Anything that needs a cloud account, a token, or a network call to answer a fleet question

## Where to install this? 📍

- In the Q187 workspace, next to the engines it serves: `~/workspace/q187-deploydeck/`
- Any machine with Python 3.12 — laptop, VM, or container 🐳

## How to install this? 🛠️

```bash
cd ~/workspace/q187-deploydeck
python main.py checks        # self-verification, prints CHECKS n/n
python main.py checklist Q187x42   # first working mode
docker build -t credkellar/q187-deploydeck .   # optional container
docker run --rm credkellar/q187-deploydeck
```

## Modes 🕹️

| Command | What it does |
|---|---|
| `python main.py checks` | seeded-state self-verification |
| `python main.py checklist Q187x42` | one repo's gates + next step |
| `python main.py status` | every blocked repo at a glance |
| `python main.py packs` | workflow/Hub pack inventory |

## Flowcharts per script 🗺️

### `main.py`

```mermaid
flowchart TD
    A["▶️ Start: python main.py"] --> B["Parse mode + args"]
    B --> C["Load seeded fleet data"]
    C --> D["Run the requested mode"]
    D --> E["Print deterministic output"]
    E --> F["✅ Exit 0"]
```

### `make_cover.py`

```mermaid
flowchart TD
    A["▶️ Start"] --> B["Open 2736×912 canvas"]
    B --> C["Draw panels + grid"]
    C --> D["Render title: Q187-DeployDeck"]
    D --> E["💾 Save assets/cover.png"]
```

### `conftest.py`

```mermaid
flowchart TD
    A["🧪 pytest starts"] --> B["conftest puts repo root on sys.path"]
    B --> C["tests import main"]
    C --> D["✅ Fixtures ready"]
```

### `tests/test_main.py`

```mermaid
flowchart TD
    A["🧪 Collect tests"] --> B["Run checks-mode test"]
    B --> C["Run per-mode tests"]
    C --> D["Assert counts + receipts"]
    D --> E["✅ All passed"]
```

### `Dockerfile`

```mermaid
flowchart TD
    A["🐳 docker build"] --> B["FROM python:3.12-slim"]
    B --> C["COPY the proven file set"]
    C --> D["CMD python main.py checks"]
    D --> E["✅ Container self-verifies"]
```

## Full project structure 🌳

```text
q187-deploydeck/
├── ABOUT.txt            # 📄 exactly-350-char description
├── Dockerfile           # 🐳 container, COPY set proven by checks
├── README.md            # 📖 this file
├── assets/
│   └── cover.png        # 🖼️ 2736×912 cover
├── conftest.py          # 🧪 pytest path setup
├── main.py              # 🐍 the tool (stdlib only)
├── make_cover.py        # 🎨 cover factory (Pillow)
├── requirements.txt     # 📦 dependency note
└── tests/
    └── test_main.py     # 🧪 pytest suite
```

## Verified ✅

- `python main.py checks` — see the live CHECKS line when run; the build report records it
- pytest suite in `tests/` — run with the family venv
- Dockerfile COPY set proven: checks pass in a temp dir holding exactly those files

*Part of Darion Kellar's Q187 fleet-ops deck — 10 tools for 52 engines. 🛰️*
