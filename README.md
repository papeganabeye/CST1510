# CST1510

**Pape Gana Beye** · Lane: AI / Data Science

## Open in VS Code

**Option A — from GitHub (fastest)**  
1. Install the [GitHub Pull Requests and Issues](https://marketplace.visualstudio.com/items?itemName=GitHub.vscode-pull-request-github) extension if needed  
2. In VS Code: `Ctrl+Shift+P` → **Git: Clone** → paste  
   `https://github.com/papeganabeye/CST1510.git`  
3. When asked, choose **Open** / **Open Workspace**  
4. If VS Code offers `CST1510.code-workspace`, open that file

**Option B — already cloned**  
Double-click `CST1510.code-workspace`  
or in VS Code: `File → Open Workspace from File… → CST1510.code-workspace`

**Option C — browser**  
[Open this repo in vscode.dev](https://vscode.dev/github/papeganabeye/CST1510)

When VS Code asks, install the recommended extensions (**Python** + **Jupyter**).

### First-time setup (Week 6 needs packages)

`Terminal → Run Task… → Setup venv + packages`  
or:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Then: `Python: Select Interpreter` → pick `.venv`.

### Run a mini-project

Open any week's `LAB/template.py`, then press `F5` (or Run Python File).

```bash
cd "Week 01 - Values, Types and Input-Output/LAB"
python3 template.py
```

## CW1 — Weeks 1 to 7

| Week | Lab notebook | Mini-project |
|------|--------------|--------------|
| 1 | `LAB/W01_Lab.ipynb` | `LAB/template.py` |
| 2 | `LAB/W02_Lab.ipynb` | `LAB/template.py` |
| 3 | `LAB/W03_Lab.ipynb` | `LAB/template.py` |
| 4 | `LAB/W04_Lab.ipynb` | `LAB/template.py` |
| 5 | `LAB/W05_Lab.ipynb` | `LAB/template.py` |
| 6 | `LAB/W06_Lab.ipynb` | `LAB/template.py` |
| 7 | `LAB/W07_Lab.ipynb` | `LAB/template.py` |

Only each week's `LAB` folder is submitted (see `.gitignore`).
