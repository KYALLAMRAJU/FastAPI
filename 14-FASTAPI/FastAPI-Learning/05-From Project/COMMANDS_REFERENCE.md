# 🐍 Python, Django & FastAPI — Full Command Reference

<style>
.ct { width:100%; border-collapse:collapse; margin-bottom:20px; }
.ct th { background:#2d2d2d; color:#ffffff; padding:10px 14px; text-align:center; font-weight:bold; border:1px solid #444; }
.ct td { padding:8px 13px; border:1px solid #3a3a3a; color:#d4d4d4; background:#1e1e1e; vertical-align:middle; font-size:13.5px; }
.ct tr:nth-child(even) td { background:#252525; }
.cmd { display:inline-block; background:#2a2a2a; color:#d4d4d4; font-family:'Consolas','Courier New',monospace; font-size:12.5px; padding:3px 9px; border-radius:4px; border:1px solid #444; }
.run { color:#4fc414; font-family:'Consolas','Courier New',monospace; font-size:12.5px; }
.w { color:#ffd700; }
.note { background:#1a2a1a; border-left:3px solid #4fc414; padding:8px 14px; margin:6px 0 16px 0; color:#b0c8b0; font-size:13px; }
.sec-win th { background:#0d3a6e; }
.sec-mac th { background:#1a4731; }
.sec-uv th { background:#6e2d0d; }
.sec-pip th { background:#2d0d6e; }
.sec-db th { background:#1a1a4a; }
.sec-git th { background:#4a1a0d; }
.sec-test th { background:#3a0d3a; }
.sec-gen th { background:#0d3a3a; }
</style>

> 🪟 = Windows &nbsp;|&nbsp; 🍎 = macOS / Linux &nbsp;|&nbsp; <span style="color:#4fc414">▶</span> = runnable command &nbsp;|&nbsp; <span style="color:#ffd700">yellow</span> = important timing note

---

## 📑 TABLE OF CONTENTS

<table class="ct">
<thead><tr><th>#</th><th>Section</th></tr></thead>
<tbody>
<tr><td>1</td><td>Virtual Environment — venv</td></tr>
<tr><td>2</td><td>Package Management — pip</td></tr>
<tr><td>3</td><td>Package Management — uv</td></tr>
<tr><td>3.5</td><td>pip-tools — Dependency Management</td></tr>
<tr><td>4</td><td>pip vs uv Cheatsheet</td></tr>
<tr><td>5</td><td>FastAPI Commands</td></tr>
<tr><td>6</td><td>FastAPI Database Scripts</td></tr>
<tr><td>7</td><td>Alembic — Migrations</td></tr>
<tr><td>8</td><td>Django Commands</td></tr>
<tr><td>9</td><td>Testing</td></tr>
<tr><td>10</td><td>SQLite Database</td></tr>
<tr><td>11</td><td>PostgreSQL Database</td></tr>
<tr><td>12</td><td>Environment Variables</td></tr>
<tr><td>13</td><td>Docker</td></tr>
<tr><td>14</td><td>Git</td></tr>
<tr><td>15</td><td>Python General & Code Quality</td></tr>
</tbody>
</table>

---

## 🔧 1. VIRTUAL ENVIRONMENT — venv

### 🪟 Windows — CMD

<table class="ct sec-win">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">python -m venv .venv</span></td><td>Create a virtual environment named <code>.venv</code></td><td class="w">First time setting up any project</td></tr>
<tr><td><span class="cmd">.venv\Scripts\activate</span></td><td>Activate the virtual environment (CMD)</td><td class="w">Every time you start working</td></tr>
<tr><td><span class="cmd">deactivate</span></td><td>Deactivate current virtual environment</td><td>When switching projects</td></tr>
<tr><td><span class="cmd">.venv\Scripts\python.exe script.py</span></td><td>Run a script without activating venv</td><td>Quick one-off script runs</td></tr>
<tr><td><span class="cmd">D:\PROJECT\.venv\Scripts\python.exe script.py</span></td><td>Run script using absolute path</td><td>When running from any directory</td></tr>
<tr><td><span class="cmd">rmdir /s /q .venv</span></td><td>Delete the virtual environment folder</td><td>Rebuilding from scratch</td></tr>
<tr><td><span class="cmd">where python</span></td><td>Show which Python is currently active</td><td class="w">Confirm you're in the right venv</td></tr>
</tbody>
</table>

### 🪟 Windows — PowerShell

<table class="ct sec-win">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">python -m venv .venv</span></td><td>Create a virtual environment named <code>.venv</code></td><td class="w">First time setting up any project</td></tr>
<tr><td><span class="cmd">.venv\Scripts\Activate.ps1</span></td><td>Activate the virtual environment (PowerShell)</td><td class="w">Every time you start working</td></tr>
<tr><td><span class="cmd">deactivate</span></td><td>Deactivate current virtual environment</td><td>When switching projects</td></tr>
<tr><td><span class="cmd">.venv\Scripts\python.exe script.py</span></td><td>Run a script without activating</td><td>Quick one-off script runs</td></tr>
<tr><td><span class="cmd">Remove-Item -Recurse -Force .venv</span></td><td>Delete the virtual environment folder</td><td>Rebuilding from scratch</td></tr>
<tr><td><span class="cmd">Get-Command python</span></td><td>Show which Python binary is active</td><td class="w">Confirm you're in the right venv</td></tr>
</tbody>
</table>

### 🍎 macOS / Linux

<table class="ct sec-mac">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">python3 -m venv .venv</span></td><td>Create a virtual environment named <code>.venv</code></td><td class="w">First time setting up any project</td></tr>
<tr><td><span class="cmd">source .venv/bin/activate</span></td><td>Activate the virtual environment</td><td class="w">Every time you start working</td></tr>
<tr><td><span class="cmd">deactivate</span></td><td>Deactivate current virtual environment</td><td>When switching projects</td></tr>
<tr><td><span class="cmd">.venv/bin/python script.py</span></td><td>Run a script without activating</td><td>Quick one-off script runs</td></tr>
<tr><td><span class="cmd">rm -rf .venv</span></td><td>Delete the virtual environment folder</td><td>Rebuilding from scratch</td></tr>
<tr><td><span class="cmd">which python</span></td><td>Show which Python binary is active</td><td class="w">Confirm you're in the right venv</td></tr>
</tbody>
</table>

---

## 📦 2. PACKAGE MANAGEMENT — pip

<div class="note">pip commands are <strong>identical on Windows and macOS</strong>. Use <code>pip</code> or <code>pip3</code>.</div>

<table class="ct sec-pip">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">pip install -r requirements.txt</span></td><td>Install all packages from requirements file</td><td class="w">Setting up a project from scratch</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip install django</span></td><td>Install a single package</td><td>Adding any new dependency</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip install django==5.1.0</span></td><td>Install a specific version</td><td class="w">When exact version is needed</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip install "django>=5.0"</span></td><td>Install minimum version or higher</td><td>Flexible version constraint</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip install fastapi uvicorn sqlalchemy</span></td><td>Install multiple packages at once</td><td>Initial project setup</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip install --upgrade django</span></td><td>Upgrade a package to latest</td><td>Updating a dependency</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip uninstall django</span></td><td>Remove a package</td><td>Removing a dependency</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip uninstall -y django</span></td><td>Remove a package without confirmation prompt</td><td>Scripted uninstalls</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip freeze > requirements.txt</span></td><td>Snapshot installed packages to file</td><td class="w">After installing new packages</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip list</span></td><td>Show all installed packages with versions</td><td>Checking what's installed</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip freeze</span></td><td>List packages in requirements format</td><td>Checking pinned versions</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip show django</span></td><td>Show details about a specific package</td><td>Check version, location, dependencies</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python -m pip install --upgrade pip</span></td><td>Upgrade pip itself</td><td class="w">After creating a new venv</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip list --outdated</span></td><td>Show packages with newer versions available</td><td>Before a maintenance update</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip check</span></td><td>Check for dependency conflicts</td><td class="w">After installing multiple packages</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip install -e .</span></td><td>Install package in editable/dev mode</td><td>Developing a local package</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip install git+https://github.com/user/repo.git</span></td><td>Install directly from a GitHub repo</td><td>Testing unreleased versions</td></tr>
</tbody>
</table>

---

## ⚡ 3. PACKAGE MANAGEMENT — uv (Modern & Fast)

<div class="note">uv is a Rust-based package manager — <strong>10–100x faster than pip</strong>. Install once, use everywhere.</div>

### Installing uv

#### 🪟 Windows

<table class="ct sec-win">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">pip install uv</span></td><td>Install uv via pip</td><td class="w">Quickest if Python already installed</td></tr>
<tr><td><span class="cmd">powershell -c "irm https://astral.sh/uv/install.ps1 | iex"</span></td><td>Install uv standalone (no Python needed)</td><td>Fresh machine setup</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv self update</span></td><td>Upgrade uv to latest version</td><td>Keeping uv current</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv --version</span></td><td>Check installed uv version</td><td>Verify installation</td></tr>
</tbody>
</table>

#### 🍎 macOS / Linux

<table class="ct sec-mac">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">pip install uv</span></td><td>Install uv via pip</td><td class="w">Quickest if Python already installed</td></tr>
<tr><td><span class="cmd">curl -LsSf https://astral.sh/uv/install.sh | sh</span></td><td>Install uv standalone (no Python needed)</td><td>Fresh machine setup</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv self update</span></td><td>Upgrade uv to latest version</td><td>Keeping uv current</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv --version</span></td><td>Check installed uv version</td><td>Verify installation</td></tr>
</tbody>
</table>

### uv — Virtual Environment

#### 🪟 Windows

<table class="ct sec-win">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">uv venv</span></td><td>Create a <code>.venv</code> virtual environment</td><td class="w">Start of every new project</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv venv --python 3.12</span></td><td>Create venv with a specific Python version</td><td>When Python version matters</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv venv myenv</span></td><td>Create venv with a custom folder name</td><td>Non-standard venv names</td></tr>
<tr><td><span class="cmd">.venv\Scripts\Activate.ps1</span></td><td>Activate the venv (PowerShell)</td><td>Before manual pip commands</td></tr>
<tr><td><span class="cmd">deactivate</span></td><td>Deactivate current venv</td><td>When switching projects</td></tr>
<tr><td><span class="cmd">Remove-Item -Recurse -Force .venv</span></td><td>Delete the venv folder</td><td>Rebuilding from scratch</td></tr>
</tbody>
</table>

#### 🍎 macOS / Linux

<table class="ct sec-mac">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">uv venv</span></td><td>Create a <code>.venv</code> virtual environment</td><td class="w">Start of every new project</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv venv --python 3.12</span></td><td>Create venv with a specific Python version</td><td>When Python version matters</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv venv myenv</span></td><td>Create venv with a custom folder name</td><td>Non-standard venv names</td></tr>
<tr><td><span class="cmd">source .venv/bin/activate</span></td><td>Activate the venv</td><td>Before manual pip commands</td></tr>
<tr><td><span class="cmd">deactivate</span></td><td>Deactivate current venv</td><td>When switching projects</td></tr>
<tr><td><span class="cmd">rm -rf .venv</span></td><td>Delete the venv folder</td><td>Rebuilding from scratch</td></tr>
</tbody>
</table>

### uv — Package Commands (same on both platforms)

<table class="ct sec-uv">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">uv pip install -r requirements.txt</span></td><td>Install all packages from requirements file</td><td class="w">Setting up a project from scratch</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv pip install fastapi</span></td><td>Install a single package</td><td>Adding a dependency</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv pip install fastapi==0.111.0</span></td><td>Install a specific version</td><td class="w">When exact version is needed</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv pip install --upgrade fastapi</span></td><td>Upgrade a package to latest</td><td>Updating a dependency</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv pip uninstall fastapi</span></td><td>Remove a package</td><td>Removing a dependency</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv pip list</span></td><td>Show all installed packages</td><td>Checking what's installed</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv pip show fastapi</span></td><td>Show details about a specific package</td><td>Check version, location, deps</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv pip freeze > requirements.txt</span></td><td>Snapshot packages to file</td><td class="w">After installing new packages</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv pip sync requirements.txt</span></td><td>Sync env exactly — adds missing, removes extra</td><td class="w">Keep env perfectly in sync</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv pip compile requirements.in -o requirements.txt</span></td><td>Resolve and lock all dependency versions</td><td>Before sharing or deploying</td></tr>
</tbody>
</table>

### uv — Project Workflow / pyproject.toml (same on both platforms)

<table class="ct sec-uv">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">uv init my-project</span></td><td>Create a new project with pyproject.toml</td><td class="w">Starting a brand new project</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv add fastapi</span></td><td>Add dependency — updates pyproject.toml + lock file</td><td>Adding a new package to project</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv add --dev pytest</span></td><td>Add a dev-only dependency</td><td>Test / dev tools</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv remove fastapi</span></td><td>Remove dependency — updates pyproject.toml + lock file</td><td>Removing a package cleanly</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv sync</span></td><td>Install all dependencies from lock file</td><td class="w">After cloning a project</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv run python script.py</span></td><td>Run script inside project venv — no activation needed</td><td>Quick runs without activating</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv run uvicorn main:app --reload</span></td><td>Run uvicorn without activating venv</td><td class="w">Day-to-day FastAPI development</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv lock</span></td><td>Create / update the uv.lock file</td><td>After adding dependencies</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv lock --upgrade</span></td><td>Update all locked dependencies</td><td>Periodic maintenance</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv tree</span></td><td>Show full dependency tree</td><td>Debugging dependency issues</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv python list</span></td><td>List available Python versions</td><td>Before creating a venv</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv python install 3.12</span></td><td>Download and install a Python version</td><td>Setting up a new Python version</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">uv python pin 3.12</span></td><td>Pin Python version for this project</td><td>Locking Python version per project</td></tr>
</tbody>
</table>

---

## 🛠️ 3.5. pip-tools — Dependency Management

<div class="note">
<strong>pip-tools</strong> solves the problem of <code>pip freeze</code> mixing dev and production dependencies. You write simple <code>.in</code> files and <code>pip-compile</code> generates fully pinned <code>.txt</code> files automatically.
</div>

### Step 1 — Install pip-tools

<table class="ct sec-pip">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">pip install pip-tools</span></td><td>Install pip-tools into your virtual environment</td><td class="w">Once per project setup</td></tr>
</tbody>
</table>

### Step 2 — Create Input Files

<div class="note">
Use <code>.in</code> files to list your <strong>top-level</strong> dependencies (no versions needed). pip-compile will resolve and pin everything for you.
</div>

<table class="ct sec-pip">
<thead><tr><th>File</th><th>Contents</th><th>Purpose</th></tr></thead>
<tbody>
<tr><td><span class="cmd">requirements.in</span></td><td>fastapi, uvicorn, sqlalchemy, etc.</td><td>Production/runtime dependencies</td></tr>
<tr><td><span class="cmd">requirements-dev.in</span></td><td><code>-r requirements.in</code> + pytest, isort, black, etc.</td><td>Dev dependencies (includes all production ones too)</td></tr>
</tbody>
</table>

**Example `requirements.in`:**
```
fastapi
uvicorn
sqlalchemy
aiosqlite
alembic
pydantic-settings
passlib
PyJWT
python-multipart
Jinja2
pillow
aiosmtplib
```

**Example `requirements-dev.in`:**
```
-r requirements.in
pytest
isort
black
```

### Step 3 — Compile (Generate pinned .txt files)

<table class="ct sec-pip">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">pip-compile requirements.in</span></td><td>Generates <code>requirements.txt</code> with all pinned versions</td><td class="w">After editing requirements.in</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip-compile requirements-dev.in</span></td><td>Generates <code>requirements-dev.txt</code> with all pinned versions</td><td class="w">After editing requirements-dev.in</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip-compile --upgrade requirements.in</span></td><td>Re-pins all packages to their latest versions</td><td>When you want to update dependencies</td></tr>
</tbody>
</table>

### Step 4 — Install

<table class="ct sec-pip">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">pip install -r requirements.txt</span></td><td>Install production dependencies only</td><td>On production server</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip install -r requirements-dev.txt</span></td><td>Install all dependencies including dev tools</td><td class="w">On your development machine</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip-sync requirements.txt</span></td><td>Install exactly what is in requirements.txt (removes extras)</td><td>For a clean production install</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pip-sync requirements-dev.txt</span></td><td>Sync dev environment exactly</td><td>After pulling changes from git</td></tr>
</tbody>
</table>

### How it all fits together

<table class="ct sec-pip">
<thead><tr><th>File</th><th>You edit?</th><th>Auto-generated?</th><th>Commit to git?</th></tr></thead>
<tbody>
<tr><td><span class="cmd">requirements.in</span></td><td>✅ Yes</td><td>❌ No</td><td>✅ Yes</td></tr>
<tr><td><span class="cmd">requirements-dev.in</span></td><td>✅ Yes</td><td>❌ No</td><td>✅ Yes</td></tr>
<tr><td><span class="cmd">requirements.txt</span></td><td>❌ Never manually</td><td>✅ pip-compile</td><td>✅ Yes</td></tr>
<tr><td><span class="cmd">requirements-dev.txt</span></td><td>❌ Never manually</td><td>✅ pip-compile</td><td>✅ Yes</td></tr>
</tbody>
</table>

<div class="note">
⚠️ <strong>Key rule:</strong> Never run <code>pip freeze &gt; requirements.txt</code> when using pip-tools. Always use <code>pip-compile</code> to regenerate your <code>.txt</code> files from your <code>.in</code> files.
</div>

---

## 🔄 4. pip vs uv — Cheatsheet

<table class="ct">
<thead><tr><th>Task</th><th>pip</th><th>uv</th></tr></thead>
<tbody>
<tr><td>Create virtual env</td><td><span class="cmd">python -m venv .venv</span></td><td><span class="cmd">uv venv</span></td></tr>
<tr><td>Install from file</td><td><span class="cmd">pip install -r requirements.txt</span></td><td><span class="cmd">uv pip install -r requirements.txt</span></td></tr>
<tr><td>Install a package</td><td><span class="cmd">pip install fastapi</span></td><td><span class="cmd">uv pip install fastapi</span></td></tr>
<tr><td>Add to project</td><td><span class="cmd">pip install fastapi</span> then manually add to <span class="cmd">requirements.txt</span></td><td><span class="cmd">uv add fastapi</span> — auto updates file</td></tr>
<tr><td>Uninstall a package</td><td><span class="cmd">pip uninstall fastapi</span></td><td><span class="cmd">uv pip uninstall fastapi</span></td></tr>
<tr><td>Remove from project</td><td><span class="cmd">pip uninstall -y fastapi</span> then manually remove from <span class="cmd">requirements.txt</span></td><td><span class="cmd">uv remove fastapi</span> — auto updates file</td></tr>
<tr><td>Upgrade a package</td><td><span class="cmd">pip install --upgrade fastapi</span></td><td><span class="cmd">uv pip install --upgrade fastapi</span></td></tr>
<tr><td>Save dependencies</td><td><span class="cmd">pip freeze > requirements.txt</span></td><td><span class="cmd">uv pip freeze > requirements.txt</span></td></tr>
<tr><td>Sync env to requirements</td><td><span class="cmd">pip install -r requirements.txt</span> (won't remove extras)</td><td><span class="cmd">uv pip sync requirements.txt</span> — adds + removes</td></tr>
<tr><td>Lock dependency versions</td><td><span class="cmd">pip install pip-tools</span> then <span class="cmd">pip-compile requirements.in</span></td><td><span class="cmd">uv lock</span> — built in, no extra tools</td></tr>
<tr><td>Run a script</td><td><span class="cmd">python script.py</span></td><td><span class="cmd">uv run python script.py</span></td></tr>
<tr><td>Run uvicorn</td><td><span class="cmd">uvicorn main:app --reload</span></td><td><span class="cmd">uv run uvicorn main:app --reload</span></td></tr>
<tr><td>Speed</td><td>Baseline</td><td class="w">⚡ 10–100x faster</td></tr>
<tr><td>Lock file</td><td>❌</td><td>✅ <span class="cmd">uv.lock</span></td></tr>
<tr><td>pyproject.toml support</td><td>❌ partial</td><td>✅ Full</td></tr>
</tbody>
</table>

---

## ⚡ 5. FASTAPI COMMANDS

### Running the App — 🪟 Windows

<table class="ct sec-win">
<thead><tr><th>Task</th><th>📦 pip + venv (Windows)</th><th>⚡ uv (no activation needed)</th><th>When to use</th></tr></thead>
<tbody>
<tr><td>Run with auto-reload</td><td>1️⃣ <span class="cmd">.venv\Scripts\Activate.ps1</span><br>2️⃣ <span class="cmd">uvicorn main:app --reload</span></td><td><span class="run">▶</span> <span class="cmd">uv run uvicorn main:app --reload</span></td><td class="w">Day-to-day development</td></tr>
<tr><td>Run on custom host/port</td><td>1️⃣ <span class="cmd">.venv\Scripts\Activate.ps1</span><br>2️⃣ <span class="cmd">uvicorn main:app --reload --host 0.0.0.0 --port 8080</span></td><td><span class="run">▶</span> <span class="cmd">uv run uvicorn main:app --reload --host 0.0.0.0 --port 8080</span></td><td>LAN access or non-default port</td></tr>
<tr><td>Run specific file/app</td><td>1️⃣ <span class="cmd">.venv\Scripts\Activate.ps1</span><br>2️⃣ <span class="cmd">uvicorn &lt;filename&gt;:&lt;appname&gt; --reload</span></td><td><span class="run">▶</span> <span class="cmd">uv run uvicorn &lt;filename&gt;:&lt;appname&gt; --reload</span></td><td>Multi-file projects</td></tr>
<tr><td>Run multiple workers</td><td>1️⃣ <span class="cmd">.venv\Scripts\Activate.ps1</span><br>2️⃣ <span class="cmd">uvicorn main:app --workers 4</span></td><td><span class="run">▶</span> <span class="cmd">uv run uvicorn main:app --workers 4</span></td><td class="w">Production deployment</td></tr>
<tr><td>Run without activating venv</td><td><span class="run">▶</span> <span class="cmd">.venv\Scripts\uvicorn.exe main:app --reload</span></td><td><span class="run">▶</span> <span class="cmd">uv run uvicorn main:app --reload</span></td><td>Skip activation step</td></tr>
<tr><td>Run via Python module</td><td>1️⃣ <span class="cmd">.venv\Scripts\Activate.ps1</span><br>2️⃣ <span class="cmd">python -m uvicorn main:app --reload</span></td><td><span class="run">▶</span> <span class="cmd">uv run python -m uvicorn main:app --reload</span></td><td>When uvicorn isn't in PATH</td></tr>
</tbody>
</table>

### Running the App — 🍎 macOS / Linux

<table class="ct sec-mac">
<thead><tr><th>Task</th><th>📦 pip + venv (macOS)</th><th>⚡ uv (no activation needed)</th><th>When to use</th></tr></thead>
<tbody>
<tr><td>Run with auto-reload</td><td>1️⃣ <span class="cmd">source .venv/bin/activate</span><br>2️⃣ <span class="cmd">uvicorn main:app --reload</span></td><td><span class="run">▶</span> <span class="cmd">uv run uvicorn main:app --reload</span></td><td class="w">Day-to-day development</td></tr>
<tr><td>Run on custom host/port</td><td>1️⃣ <span class="cmd">source .venv/bin/activate</span><br>2️⃣ <span class="cmd">uvicorn main:app --reload --host 0.0.0.0 --port 8080</span></td><td><span class="run">▶</span> <span class="cmd">uv run uvicorn main:app --reload --host 0.0.0.0 --port 8080</span></td><td>LAN access or non-default port</td></tr>
<tr><td>Run specific file/app</td><td>1️⃣ <span class="cmd">source .venv/bin/activate</span><br>2️⃣ <span class="cmd">uvicorn &lt;filename&gt;:&lt;appname&gt; --reload</span></td><td><span class="run">▶</span> <span class="cmd">uv run uvicorn &lt;filename&gt;:&lt;appname&gt; --reload</span></td><td>Multi-file projects</td></tr>
<tr><td>Run multiple workers</td><td>1️⃣ <span class="cmd">source .venv/bin/activate</span><br>2️⃣ <span class="cmd">uvicorn main:app --workers 4</span></td><td><span class="run">▶</span> <span class="cmd">uv run uvicorn main:app --workers 4</span></td><td class="w">Production deployment</td></tr>
<tr><td>Run without activating venv</td><td><span class="run">▶</span> <span class="cmd">.venv/bin/uvicorn main:app --reload</span></td><td><span class="run">▶</span> <span class="cmd">uv run uvicorn main:app --reload</span></td><td>Skip activation step</td></tr>
<tr><td>Run via Python module</td><td>1️⃣ <span class="cmd">source .venv/bin/activate</span><br>2️⃣ <span class="cmd">python -m uvicorn main:app --reload</span></td><td><span class="run">▶</span> <span class="cmd">uv run python -m uvicorn main:app --reload</span></td><td>When uvicorn isn't in PATH</td></tr>
</tbody>
</table>

### API Docs URLs

<table class="ct sec-gen">
<thead><tr><th>Page</th><th>What it shows</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">http://127.0.0.1:8000/docs</span></td><td>Swagger UI — interactive API testing</td><td class="w">Testing endpoints during development</td></tr>
<tr><td><span class="cmd">http://127.0.0.1:8000/redoc</span></td><td>ReDoc — clean readable API documentation</td><td>Sharing API docs with others</td></tr>
<tr><td><span class="cmd">http://127.0.0.1:8000/openapi.json</span></td><td>Raw OpenAPI JSON schema</td><td>API client generation / tooling</td></tr>
</tbody>
</table>

---

## 🗄️ 6. FASTAPI DATABASE SCRIPTS

### Reset / Recreate Tables

<table class="ct sec-win">
<thead><tr><th>Task</th><th>📦 pip + venv 🪟 Windows</th><th>📦 pip + venv 🍎 macOS</th><th>⚡ uv (both platforms)</th><th>When to use</th></tr></thead>
<tbody>
<tr><td>Drop & recreate all tables</td><td><span class="run">▶</span> <span class="cmd">.venv\Scripts\python.exe reset_db.py</span></td><td><span class="run">▶</span> <span class="cmd">.venv/bin/python reset_db.py</span></td><td><span class="run">▶</span> <span class="cmd">uv run python reset_db.py</span></td><td class="w">After major model changes in dev</td></tr>
</tbody>
</table>

### Admin Seeding

<table class="ct sec-win">
<thead><tr><th>Task</th><th>📦 pip + venv 🪟 Windows</th><th>📦 pip + venv 🍎 macOS</th><th>⚡ uv (both platforms)</th><th>When to use</th></tr></thead>
<tbody>
<tr><td>Create first admin user</td><td><span class="run">▶</span> <span class="cmd">.venv\Scripts\python.exe seed_admin.py</span></td><td><span class="run">▶</span> <span class="cmd">.venv/bin/python seed_admin.py</span></td><td><span class="run">▶</span> <span class="cmd">uv run python seed_admin.py</span></td><td class="w">After reset_db — before any login</td></tr>
</tbody>
</table>

### Faker Data Seeding — `faker_data.py`

<table class="ct sec-win">
<thead><tr><th>Task</th><th>📦 pip + venv 🪟 Windows</th><th>📦 pip + venv 🍎 macOS</th><th>⚡ uv (both platforms)</th><th>When to use</th></tr></thead>
<tbody>
<tr><td>Seed default (10 users × 3 wishes)</td><td><span class="cmd">.venv\Scripts\python.exe faker_data.py</span></td><td><span class="cmd">.venv/bin/python faker_data.py</span></td><td><span class="run">▶</span> <span class="cmd">uv run python faker_data.py</span></td><td class="w">Quick test data for dev</td></tr>
<tr><td>Seed custom users & wishes</td><td><span class="cmd">.venv\Scripts\python.exe faker_data.py --users 20 --wishes 5</span></td><td><span class="cmd">.venv/bin/python faker_data.py --users 20 --wishes 5</span></td><td><span class="run">▶</span> <span class="cmd">uv run python faker_data.py --users 20 --wishes 5</span></td><td>Load testing with more data</td></tr>
<tr><td>Wipe & re-seed (default)</td><td><span class="cmd">.venv\Scripts\python.exe faker_data.py --wipe</span></td><td><span class="cmd">.venv/bin/python faker_data.py --wipe</span></td><td><span class="run">▶</span> <span class="cmd">uv run python faker_data.py --wipe</span></td><td class="w">Clean slate for testing</td></tr>
<tr><td>Wipe & re-seed (custom)</td><td><span class="cmd">.venv\Scripts\python.exe faker_data.py --wipe --users 10 --wishes 4</span></td><td><span class="cmd">.venv/bin/python faker_data.py --wipe --users 10 --wishes 4</span></td><td><span class="run">▶</span> <span class="cmd">uv run python faker_data.py --wipe --users 10 --wishes 4</span></td><td>Custom clean slate</td></tr>
<tr><td>Seed wishes for ALL existing users</td><td><span class="cmd">.venv\Scripts\python.exe faker_data.py --seed-existing</span></td><td><span class="cmd">.venv/bin/python faker_data.py --seed-existing</span></td><td><span class="run">▶</span> <span class="cmd">uv run python faker_data.py --seed-existing</span></td><td>Populate wishes for real accounts</td></tr>
<tr><td>Full reset + seed + seed existing</td><td><span class="cmd">.venv\Scripts\python.exe faker_data.py --wipe --users 10 --wishes 3 --seed-existing</span></td><td><span class="cmd">.venv/bin/python faker_data.py --wipe --users 10 --wishes 3 --seed-existing</span></td><td><span class="run">▶</span> <span class="cmd">uv run python faker_data.py --wipe --users 10 --wishes 3 --seed-existing</span></td><td class="w">Complete dev environment reset</td></tr>
<tr><td>Show help / all options</td><td><span class="cmd">.venv\Scripts\python.exe faker_data.py --help</span></td><td><span class="cmd">.venv/bin/python faker_data.py --help</span></td><td><span class="run">▶</span> <span class="cmd">uv run python faker_data.py --help</span></td><td>When unsure of arguments</td></tr>
</tbody>
</table>


<div class="note"><strong>Faker Notes:</strong> All fake users are prefixed <code>faker_</code>. Default password: <strong>Faker@12345</strong>. <code>--wipe</code> never touches real admin. Safe to run multiple times.</div>

---

## 🗄️ 7. ALEMBIC — Database Migrations

<div class="note"><strong>pip approach:</strong> must activate venv first (<code>.venv\Scripts\Activate.ps1</code> on Windows / <code>source .venv/bin/activate</code> on Mac), then run alembic. <strong>uv approach:</strong> prefix every command with <code>uv run</code> — no activation needed.</div>

<table class="ct sec-db">
<thead><tr><th>Task</th><th>📦 pip + venv 🪟 Windows</th><th>📦 pip + venv 🍎 macOS</th><th>⚡ uv (both platforms)</th><th>When to use</th></tr></thead>
<tbody>
<tr><td>Initialize Alembic</td><td>1️⃣ <span class="cmd">.venv\Scripts\Activate.ps1</span><br>2️⃣ <span class="cmd">alembic init alembic</span></td><td>1️⃣ <span class="cmd">source .venv/bin/activate</span><br>2️⃣ <span class="cmd">alembic init alembic</span></td><td><span class="run">▶</span> <span class="cmd">uv run alembic init alembic</span></td><td class="w">Once at project start</td></tr>
<tr><td>Create migration (auto-detect)</td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic revision --autogenerate -m "describe change"</span></td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic revision --autogenerate -m "describe change"</span></td><td><span class="run">▶</span> <span class="cmd">uv run alembic revision --autogenerate -m "describe change"</span></td><td class="w">Every time you change a model</td></tr>
<tr><td>Create a blank migration</td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic revision -m "describe change"</span></td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic revision -m "describe change"</span></td><td><span class="run">▶</span> <span class="cmd">uv run alembic revision -m "describe change"</span></td><td>Custom data migrations</td></tr>
<tr><td>Apply all pending migrations</td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic upgrade head</span></td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic upgrade head</span></td><td><span class="run">▶</span> <span class="cmd">uv run alembic upgrade head</span></td><td class="w">After every model change + on deploy</td></tr>
<tr><td>Apply next migration only</td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic upgrade +1</span></td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic upgrade +1</span></td><td><span class="run">▶</span> <span class="cmd">uv run alembic upgrade +1</span></td><td>Step-by-step testing</td></tr>
<tr><td>Roll back last migration</td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic downgrade -1</span></td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic downgrade -1</span></td><td><span class="run">▶</span> <span class="cmd">uv run alembic downgrade -1</span></td><td>Undoing the last change</td></tr>
<tr><td>Roll back to specific revision</td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic downgrade &lt;revision_id&gt;</span></td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic downgrade &lt;revision_id&gt;</span></td><td><span class="run">▶</span> <span class="cmd">uv run alembic downgrade &lt;revision_id&gt;</span></td><td>Jumping to a specific version</td></tr>
<tr><td>Roll back ALL migrations</td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic downgrade base</span></td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic downgrade base</span></td><td><span class="run">▶</span> <span class="cmd">uv run alembic downgrade base</span></td><td class="w">Full reset of all migrations</td></tr>
<tr><td>Show migration history</td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic history</span></td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic history</span></td><td><span class="run">▶</span> <span class="cmd">uv run alembic history</span></td><td>Reviewing migration history</td></tr>
<tr><td>Show current DB revision</td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic current</span></td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic current</span></td><td><span class="run">▶</span> <span class="cmd">uv run alembic current</span></td><td>Checking current DB state</td></tr>
<tr><td>Show head revision</td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic heads</span></td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic heads</span></td><td><span class="run">▶</span> <span class="cmd">uv run alembic heads</span></td><td>Checking if DB is up to date</td></tr>
<tr><td>Stamp DB without running migration</td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic stamp head</span></td><td>1️⃣ activate venv<br>2️⃣ <span class="cmd">alembic stamp head</span></td><td><span class="run">▶</span> <span class="cmd">uv run alembic stamp head</span></td><td class="w">DB already has schema but no history</td></tr>
</tbody>
</table>

---

## 🌐 8. DJANGO COMMANDS

<div class="note">All Django commands are <strong>identical on both platforms</strong>. Use <code>python3</code> on macOS if <code>python</code> isn't aliased.</div>

### Project & App Setup

<table class="ct sec-mac">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">django-admin startproject &lt;name&gt;</span></td><td>Create a new Django project folder</td><td class="w">Starting a new Django project</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">django-admin startproject &lt;name&gt; .</span></td><td>Create project in the current directory</td><td>When already inside project folder</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py startapp &lt;appname&gt;</span></td><td>Create a new Django app inside the project</td><td>Adding a new feature module</td></tr>
</tbody>
</table>

### Development Server

<table class="ct sec-mac">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py runserver</span></td><td>Start the Django development server</td><td class="w">Day-to-day development</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py runserver 8080</span></td><td>Start dev server on a custom port</td><td>When port 8000 is busy</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py runserver 0.0.0.0:8000</span></td><td>Start server accessible across the network</td><td>Testing on other devices</td></tr>
</tbody>
</table>

### Database & Migrations

<table class="ct sec-mac">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py makemigrations</span></td><td>Detect model changes, create migration files</td><td class="w">After every model change</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py makemigrations &lt;app&gt;</span></td><td>Create migrations for one specific app</td><td>Targeting one app only</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py migrate</span></td><td>Apply all pending migrations to the DB</td><td class="w">After makemigrations + on deploy</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py migrate &lt;app&gt;</span></td><td>Apply migrations for one specific app</td><td>Targeted migration</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py showmigrations</span></td><td>List all migrations and applied status</td><td>Checking migration state</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py sqlmigrate &lt;app&gt; &lt;number&gt;</span></td><td>Show the SQL that a migration would run</td><td>Auditing before applying</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py migrate &lt;app&gt; &lt;number&gt;</span></td><td>Roll back to a specific migration</td><td>Undoing recent migrations</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py migrate &lt;app&gt; zero</span></td><td>Roll back ALL migrations for an app</td><td class="w">Full app migration reset</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py dbshell</span></td><td>Open DB shell (psql or sqlite3)</td><td>Running raw SQL queries</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py flush</span></td><td>Delete all data from DB (keep tables)</td><td>Resetting data without dropping tables</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py migrate --fake &lt;app&gt; &lt;migration&gt;</span></td><td>Mark migration as done without running it</td><td>DB already has the changes</td></tr>
</tbody>
</table>

### Data, Users, Static & Shell

<table class="ct sec-mac">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py dumpdata --indent 2 > data.json</span></td><td>Export all data to a readable JSON file</td><td>Backup or data transfer</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py loaddata data.json</span></td><td>Import data from a JSON file</td><td>Restoring a backup</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py createsuperuser</span></td><td>Create an admin superuser interactively</td><td class="w">First time setup or new environment</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py changepassword &lt;username&gt;</span></td><td>Change a user's password from terminal</td><td>Password reset without UI</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py collectstatic --noinput</span></td><td>Collect all static files for deployment</td><td class="w">Before every deployment</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py collectstatic --clear --noinput</span></td><td>Clear and recollect all static files</td><td>After static file changes</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py shell</span></td><td>Open interactive Django shell</td><td>Testing ORM queries manually</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py shell -i ipython</span></td><td>Open shell with IPython (better autocomplete)</td><td>Power user shell work</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py check</span></td><td>Check project for configuration errors</td><td>Diagnosing project issues</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py check --deploy</span></td><td>Check for deployment security issues</td><td class="w">Before every production deploy</td></tr>
</tbody>
</table>

---

## 🧪 9. TESTING

### Django Tests

<table class="ct sec-test">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py test</span></td><td>Run all tests in the project</td><td class="w">Before every commit</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py test &lt;appname&gt;</span></td><td>Run tests for a specific app only</td><td>Testing one feature at a time</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py test --verbosity=2</span></td><td>Run with detailed output per test</td><td>Debugging failing tests</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py test --keepdb</span></td><td>Reuse test DB — much faster re-runs</td><td>Repeated test runs during dev</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python manage.py test &lt;app&gt;.tests.MyClass.test_method</span></td><td>Run a single specific test method</td><td>Isolating one failing test</td></tr>
</tbody>
</table>

### pytest

<table class="ct sec-test">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">pytest</span></td><td>Run all tests in the project</td><td class="w">Before every commit</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pytest tests/test_users.py</span></td><td>Run tests in a specific file</td><td>Testing one module</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pytest tests/test_users.py::test_login</span></td><td>Run one specific test function</td><td>Isolating one failing test</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pytest -v</span></td><td>Verbose output — show each test name</td><td>Getting a clear test summary</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pytest -s</span></td><td>Show print() and log output during tests</td><td>Debugging with print statements</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pytest -x</span></td><td>Stop immediately on first failure</td><td>Fixing one thing at a time</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pytest --maxfail=3</span></td><td>Stop after N failures</td><td>Catching first few issues</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pytest -k "login or register"</span></td><td>Run only tests matching a keyword</td><td>Targeted feature testing</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pytest --cov=. --cov-report=term-missing</span></td><td>Coverage report in terminal</td><td class="w">Checking coverage gaps</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pytest --cov=. --cov-report=html</span></td><td>Generate HTML coverage report</td><td>Detailed coverage review</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pytest -v --asyncio-mode=auto</span></td><td>Run async tests (FastAPI endpoints)</td><td>Testing async routes</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">pytest -n auto</span></td><td>Run tests in parallel (requires pytest-xdist)</td><td>Speeding up large test suites</td></tr>
</tbody>
</table>

---

## 🗃️ 10. SQLITE DATABASE

### Opening & Running Queries

#### 🪟 Windows

<table class="ct sec-win">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">sqlite3 fastpi.db</span></td><td>Open interactive SQLite shell</td><td class="w">Inspecting dev database</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">sqlite3 fastpi.db "SELECT * FROM users;"</span></td><td>Run a query directly from terminal</td><td>Quick one-off queries</td></tr>
<tr><td><span class="cmd">Remove-Item fastpi.db</span></td><td>Delete the database file (PowerShell)</td><td>Complete dev reset</td></tr>
<tr><td><span class="cmd">del fastpi.db</span></td><td>Delete the database file (CMD)</td><td>Complete dev reset</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python check_sqlite.py</span></td><td>Run your custom SQLite checker script</td><td>Inspect tables via Python</td></tr>
</tbody>
</table>

#### 🍎 macOS / Linux

<table class="ct sec-mac">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">sqlite3 fastpi.db</span></td><td>Open interactive SQLite shell</td><td class="w">Inspecting dev database</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">sqlite3 fastpi.db "SELECT * FROM users;"</span></td><td>Run a query directly from terminal</td><td>Quick one-off queries</td></tr>
<tr><td><span class="cmd">rm fastpi.db</span></td><td>Delete the database file</td><td>Complete dev reset</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python check_sqlite.py</span></td><td>Run your custom SQLite checker script</td><td>Inspect tables via Python</td></tr>
</tbody>
</table>

### Inside the SQLite Shell — dot commands

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">.tables</span></td><td>List all tables in the database</td><td class="w">First thing to run after opening shell</td></tr>
<tr><td><span class="cmd">.schema &lt;tablename&gt;</span></td><td>Show CREATE TABLE for a table</td><td>Check column definitions</td></tr>
<tr><td><span class="cmd">.schema</span></td><td>Show all table schemas at once</td><td>Full database structure overview</td></tr>
<tr><td><span class="cmd">.headers on</span></td><td>Show column names in results</td><td class="w">Before running SELECT queries</td></tr>
<tr><td><span class="cmd">.mode column</span></td><td>Aligned column display format</td><td>Readable table output</td></tr>
<tr><td><span class="cmd">.mode csv</span></td><td>CSV display format</td><td>Exporting data</td></tr>
<tr><td><span class="cmd">.output file.csv</span></td><td>Redirect output to a file</td><td>Saving query results</td></tr>
<tr><td><span class="cmd">.read script.sql</span></td><td>Execute a .sql file</td><td>Running prepared SQL scripts</td></tr>
<tr><td><span class="cmd">.show</span></td><td>Show current shell settings</td><td>Checking current config</td></tr>
<tr><td><span class="cmd">.exit</span></td><td>Exit the SQLite shell</td><td>When done</td></tr>
</tbody>
</table>

### Common SQLite Queries

<table class="ct sec-db">
<thead><tr><th>Query</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">SELECT name FROM sqlite_master WHERE type='table';</span></td><td>List all tables</td><td>See what tables exist</td></tr>
<tr><td><span class="cmd">SELECT COUNT(*) FROM users;</span></td><td>Count all rows in a table</td><td>Check if data was seeded</td></tr>
<tr><td><span class="cmd">SELECT * FROM users LIMIT 10;</span></td><td>View first 10 rows</td><td class="w">Large tables — always use LIMIT</td></tr>
<tr><td><span class="cmd">SELECT * FROM users WHERE isadmin = 1;</span></td><td>Filter rows by a column value</td><td>Find specific records</td></tr>
<tr><td><span class="cmd">PRAGMA table_info(users);</span></td><td>Show all columns and their types</td><td class="w">Check column names and types</td></tr>
<tr><td><span class="cmd">PRAGMA foreign_keys = ON;</span></td><td>Enable foreign key enforcement</td><td>Before inserting related data</td></tr>
<tr><td><span class="cmd">DELETE FROM users;</span></td><td>Delete all rows but keep the table</td><td>Wiping data without dropping</td></tr>
<tr><td><span class="cmd">DROP TABLE IF EXISTS users;</span></td><td>Delete the entire table</td><td>Full table removal</td></tr>
</tbody>
</table>

---

## 🐘 11. POSTGRESQL DATABASE

<div class="note">All psql commands are <strong>identical on Windows and macOS</strong>. On Windows, psql must be installed and in PATH.</div>

### psql CLI — Connecting to the psql Shell

<div class="note">All commands below open an <strong>interactive psql shell</strong> where you can type SQL and backslash commands. Run them from your terminal (PowerShell / bash). You will be prompted for a password unless a <code>PGPASSWORD</code> env var is set.</div>

#### Basic Connection Commands

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">psql -U postgres</span></td><td>Connect as <strong>postgres</strong> superuser — no specific DB (connects to default <em>postgres</em> DB)</td><td class="w">First thing after installing PostgreSQL — to create users and DBs</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">psql -U postgres -d fastapi_db</span></td><td>Connect as postgres superuser to a specific database</td><td class="w">Inspect your app's DB, run queries, check tables</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">psql -U fastapi_user -d fastapi_db</span></td><td>Connect as your <strong>app user</strong> to the app database</td><td>Test that your app credentials actually work</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">psql -U postgres -d postgres</span></td><td>Connect as superuser to the default <em>postgres</em> maintenance database</td><td>When you want to create/drop other databases</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">psql -U myuser -d mydb -W</span></td><td>Force a password prompt (<code>-W</code>) even if passwordless auth is configured</td><td>Verifying credentials are correct</td></tr>
</tbody>
</table>

#### Connect to a Remote / Cloud Database

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">psql -h localhost -p 5432 -U postgres -d fastapi_db</span></td><td>Connect with explicit host and port (full form)</td><td>Default local setup — makes all options visible</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">psql -h &lt;host&gt; -p 5432 -U &lt;user&gt; -d &lt;dbname&gt;</span></td><td>Connect to a remote PostgreSQL server</td><td>Render, Railway, Supabase, AWS RDS, DigitalOcean</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">psql "postgresql://user:pass@host:5432/dbname"</span></td><td>Connect using a full DATABASE_URL connection string</td><td class="w">When you have a connection URL from a cloud provider</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">psql "postgresql://user:pass@host:5432/dbname?sslmode=require"</span></td><td>Connect with SSL required (production cloud DBs)</td><td>Render, Supabase, Railway, AWS RDS — always use SSL in prod</td></tr>
</tbody>
</table>

#### Connect for Your Specific Project (.env values)

<div class="note">Based on your <code>.env</code>: <code>POSTGRES_URL=postgresql+psycopg://postgres:Passwordtest%4012@localhost:5432/fastapi_db</code></div>

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">psql -U postgres -d fastapi_db</span></td><td>Connect to your project's DB as superuser</td><td class="w">Your go-to command for inspecting the project DB</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">psql -U postgres</span></td><td>Connect as superuser (no DB) — to create/drop DBs</td><td>First-time setup or resetting the database</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">psql "postgresql://postgres:Passwordtest@12@localhost:5432/fastapi_db"</span></td><td>Connect using full URL (decode %40 → @ in the URL)</td><td>When using the connection string directly</td></tr>
</tbody>
</table>

#### Run Commands Without Entering the Shell

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">psql -U postgres -c "SELECT version();"</span></td><td>Run a single SQL query and exit immediately</td><td>Quick one-off queries without opening the shell</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">psql -U postgres -d fastapi_db -c "SELECT * FROM users LIMIT 5;"</span></td><td>Run a query against a specific DB and exit</td><td>Spot-checking data from terminal / scripts</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">psql -U postgres -d fastapi_db -f seed.sql</span></td><td>Run an entire SQL file against the DB and exit</td><td>Applying seed data, SQL scripts, backups</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">psql -U postgres -d fastapi_db -c "\dt"</span></td><td>Run a backslash command without entering the shell</td><td>Quick table listing in scripts / CI</td></tr>
</tbody>
</table>

#### Set Password Without Being Prompted (scripts / CI)

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">$env:PGPASSWORD="yourpassword"; psql -U postgres -d fastapi_db</span></td><td>Set password as env var so psql does not prompt (PowerShell)</td><td class="w">Scripts, CI/CD pipelines — avoid interactive password prompts</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">PGPASSWORD="yourpassword" psql -U postgres -d fastapi_db</span></td><td>Same but for bash/macOS/Linux</td><td>Scripts and automation on Linux/macOS</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">psql -U postgres -d fastapi_db</span> (with <code>~/.pgpass</code> file)</td><td>Connect with no password prompt using a <code>.pgpass</code> credentials file</td><td>Developer machines — store credentials once, never prompted again</td></tr>
</tbody>
</table>

<div class="note">📄 <strong>.pgpass file format</strong> (create at <code>~/.pgpass</code> on Linux/macOS or <code>%APPDATA%\postgresql\pgpass.conf</code> on Windows):<br><code>localhost:5432:fastapi_db:postgres:yourpassword</code><br>Format: <code>hostname:port:database:username:password</code> — set file permissions to 600 on Linux/macOS.</div>

#### psql Flag Reference

<table class="ct sec-db">
<thead><tr><th>Flag</th><th>Full form</th><th>Meaning</th></tr></thead>
<tbody>
<tr><td><span class="cmd">-U</span></td><td><code>--username</code></td><td>Database user to connect as</td></tr>
<tr><td><span class="cmd">-d</span></td><td><code>--dbname</code></td><td>Database name to connect to</td></tr>
<tr><td><span class="cmd">-h</span></td><td><code>--host</code></td><td>Host of the PostgreSQL server (default: localhost)</td></tr>
<tr><td><span class="cmd">-p</span></td><td><code>--port</code></td><td>Port number (default: 5432)</td></tr>
<tr><td><span class="cmd">-W</span></td><td><code>--password</code></td><td>Force password prompt</td></tr>
<tr><td><span class="cmd">-c</span></td><td><code>--command</code></td><td>Run a single SQL command and exit</td></tr>
<tr><td><span class="cmd">-f</span></td><td><code>--file</code></td><td>Run commands from a SQL file and exit</td></tr>
<tr><td><span class="cmd">-l</span></td><td><code>--list</code></td><td>List all databases and exit (no shell)</td></tr>
<tr><td><span class="cmd">-q</span></td><td><code>--quiet</code></td><td>Suppress informational messages (useful in scripts)</td></tr>
<tr><td><span class="cmd">-t</span></td><td><code>--tuples-only</code></td><td>Print only rows, no headers or footers (useful for scripting)</td></tr>
</tbody>
</table>

### 🛠️ First-Time Setup — Create DB, User & Grant Permissions

<div class="note">Run these steps once when setting up a new project. Connect as the <strong>postgres</strong> superuser first.</div>

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">psql -U postgres</span></td><td>Connect to PostgreSQL as superuser (no specific DB)</td><td class="w">First step before any setup</td></tr>
<tr><td><span class="cmd">CREATE DATABASE mydb;</span></td><td>Create a new database</td><td>Once per project</td></tr>
<tr><td><span class="cmd">CREATE DATABASE mydb OWNER myuser;</span></td><td>Create a database and set owner in one step</td><td>When user already exists</td></tr>
<tr><td><span class="cmd">CREATE DATABASE mydb_test;</span></td><td>Create a separate test database</td><td>For running tests without touching dev data</td></tr>
<tr><td><span class="cmd">CREATE USER myuser WITH PASSWORD 'mypassword';</span></td><td>Create a new database user with a password</td><td>Setting up app DB credentials</td></tr>
<tr><td><span class="cmd">CREATE USER myuser WITH PASSWORD 'mypassword' CREATEDB;</span></td><td>Create user and allow them to create databases</td><td>Dev user who needs to create test DBs</td></tr>
<tr><td><span class="cmd">GRANT ALL PRIVILEGES ON DATABASE mydb TO myuser;</span></td><td>Give user full access to the database</td><td class="w">After creating the user and DB</td></tr>
<tr><td><span class="cmd">GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO myuser;</span></td><td>Give user access to all existing tables</td><td>After running migrations</td></tr>
<tr><td><span class="cmd">GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO myuser;</span></td><td>Give user access to all sequences (needed for auto-increment IDs)</td><td>After running migrations</td></tr>
<tr><td><span class="cmd">ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO myuser;</span></td><td>Auto-grant access to future tables too</td><td class="w">So user doesn't lose access after new migrations</td></tr>
<tr><td><span class="cmd">ALTER USER myuser WITH SUPERUSER;</span></td><td>Give superuser privileges to an existing user</td><td>Dev environments only — not for production</td></tr>
<tr><td><span class="cmd">ALTER USER myuser WITH PASSWORD 'newpassword';</span></td><td>Change a user's password</td><td>Password rotation / credential update</td></tr>
<tr><td><span class="cmd">\c mydb</span></td><td>Switch into the newly created database to verify</td><td>After creating the DB</td></tr>
</tbody>
</table>

### 🔁 Complete New Project Setup — Step by Step (copy-paste sequence)

<div class="note">Run these commands inside the <strong>psql shell</strong> after connecting as postgres superuser (<code>psql -U postgres</code>).</div>

<table class="ct sec-db">
<thead><tr><th>Step</th><th>Command</th><th>What it does</th></tr></thead>
<tbody>
<tr><td>1</td><td><span class="cmd">CREATE USER fastapi_user WITH PASSWORD 'yourpassword';</span></td><td>Create the app database user</td></tr>
<tr><td>2</td><td><span class="cmd">CREATE DATABASE fastapi_db OWNER fastapi_user;</span></td><td>Create the app database owned by that user</td></tr>
<tr><td>3</td><td><span class="cmd">GRANT ALL PRIVILEGES ON DATABASE fastapi_db TO fastapi_user;</span></td><td>Give the user full access</td></tr>
<tr><td>4</td><td><span class="cmd">\c fastapi_db</span></td><td>Switch into the database</td></tr>
<tr><td>5</td><td><span class="cmd">GRANT ALL ON SCHEMA public TO fastapi_user;</span></td><td>Grant schema access (required in PostgreSQL 15+)</td></tr>
<tr><td>6</td><td><span class="cmd">ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO fastapi_user;</span></td><td>Auto-grant future table access</td></tr>
<tr><td>7</td><td><span class="cmd">ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO fastapi_user;</span></td><td>Auto-grant future sequence access</td></tr>
<tr><td>8</td><td><span class="cmd">\q</span></td><td>Exit psql, then run your Alembic migrations</td></tr>
</tbody>
</table>

### 🖥️ Terminal Commands — createdb / dropdb / createuser / dropuser

<div class="note">These commands run <strong>directly in your terminal</strong> (PowerShell / bash) — no need to open the psql shell first. They are wrappers around the SQL commands and are ideal for scripts, CI/CD pipelines and quick setup.</div>

#### createdb — Create a database from terminal

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">createdb -U postgres mydb</span></td><td>Create a database as the postgres superuser</td><td class="w">Quickest way to create a DB from terminal</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">createdb -U postgres -O myuser mydb</span></td><td>Create a database and set <strong>myuser</strong> as owner (<code>-O</code> = owner)</td><td class="w">When the app user already exists — DB belongs to them from creation</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">createdb -U postgres -O fastapi_user fastapi_db</span></td><td>Create <code>fastapi_db</code> owned by <code>fastapi_user</code></td><td>Typical FastAPI project DB setup</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">createdb -U postgres -O testuser test_db</span></td><td>Create a dedicated <code>test_db</code> owned by <code>testuser</code></td><td class="w">Setting up an isolated test database (pytest, CI/CD)</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">createdb -U postgres -E UTF8 mydb</span></td><td>Create a database with explicit UTF-8 encoding</td><td>Always recommended for Unicode / international data</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">createdb -U postgres -T template0 mydb</span></td><td>Create DB from <code>template0</code> (clean slate, no default objects)</td><td>When you need a completely empty DB or different encoding than template1</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">createdb -h localhost -p 5432 -U postgres mydb</span></td><td>Create DB on a specific host and port</td><td>Remote PostgreSQL server or non-default port</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">createdb -U postgres -c "COMMENT" mydb</span></td><td>Create DB with a comment/description</td><td>Documenting purpose of the database</td></tr>
</tbody>
</table>

#### dropdb — Delete a database from terminal

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">dropdb -U postgres mydb</span></td><td>Delete a database permanently</td><td>Cleanup after testing / removing old project</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">dropdb -U postgres --if-exists mydb</span></td><td>Delete only if it exists — no error if missing</td><td class="w">Safe to use in scripts without checking first</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">dropdb -U postgres -f mydb</span></td><td>Force drop even with active connections (<code>-f</code> = force, PG 13+)</td><td>When normal drop is blocked by connected users</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">dropdb -U postgres test_db</span></td><td>Drop test database after test run</td><td>CI/CD teardown step after pytest finishes</td></tr>
</tbody>
</table>

#### createuser — Create a DB user from terminal

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">createuser -U postgres myuser</span></td><td>Create a new database user (interactive — prompts for options)</td><td>Quick user creation from terminal</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">createuser -U postgres --pwprompt myuser</span></td><td>Create user and prompt for a password securely</td><td class="w">When you don't want the password visible in terminal history</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">createuser -U postgres -P myuser</span></td><td>Shorthand for <code>--pwprompt</code> — prompts for password</td><td>Same as above, shorter form</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">createuser -U postgres --createdb myuser</span></td><td>Create user with permission to create databases</td><td>Dev user who creates test DBs (e.g. pytest fixtures)</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">createuser -U postgres --superuser myuser</span></td><td>Create a superuser</td><td>Dev / admin environments only — never in production</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">createuser -U postgres --no-createdb --no-superuser myuser</span></td><td>Create a restricted user (no DB creation, no superuser)</td><td class="w">Production app user — least privilege principle</td></tr>
</tbody>
</table>

#### dropuser — Delete a DB user from terminal

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">dropuser -U postgres myuser</span></td><td>Delete a database user</td><td>Cleanup after removing a project or rotating credentials</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">dropuser -U postgres --if-exists myuser</span></td><td>Delete only if exists — no error if missing</td><td class="w">Safe to use in scripts</td></tr>
</tbody>
</table>

<div class="note">⚠️ <strong>dropuser will fail</strong> if the user still owns databases or objects. First run <code>DROP OWNED BY myuser;</code> inside psql, then drop the user.</div>

### 🧪 Real-World Scenarios — When to use which command

<table class="ct sec-db">
<thead><tr><th>Scenario</th><th>Commands to run</th></tr></thead>
<tbody>
<tr><td class="w"><strong>Brand new FastAPI project setup</strong></td><td><span class="cmd">createuser -U postgres -P fastapi_user</span> → <span class="cmd">createdb -U postgres -O fastapi_user fastapi_db</span> → run Alembic migrations</td></tr>
<tr><td class="w"><strong>Setting up a test database for pytest</strong></td><td><span class="cmd">createuser -U postgres --createdb testuser</span> → <span class="cmd">createdb -U postgres -O testuser test_db</span> → use <code>TEST_DATABASE_URL</code> in pytest config</td></tr>
<tr><td class="w"><strong>CI/CD pipeline — fresh DB per run</strong></td><td><span class="cmd">dropdb -U postgres --if-exists test_db</span> → <span class="cmd">createdb -U postgres -O testuser test_db</span> → run migrations → run tests → <span class="cmd">dropdb -U postgres test_db</span></td></tr>
<tr><td class="w"><strong>Reset dev DB (wipe and start fresh)</strong></td><td><span class="cmd">dropdb -U postgres --if-exists fastapi_db</span> → <span class="cmd">createdb -U postgres -O fastapi_user fastapi_db</span> → <span class="cmd">alembic upgrade head</span></td></tr>
<tr><td class="w"><strong>Rotating app DB credentials</strong></td><td>Inside psql: <span class="cmd">ALTER USER fastapi_user WITH PASSWORD 'newpassword';</span> → update <code>.env</code> → restart app</td></tr>
<tr><td class="w"><strong>Cloning a DB for staging</strong></td><td><span class="cmd">createdb -U postgres -T source_db staging_db</span> (uses source DB as template)</td></tr>
</tbody>
</table>

### 🗑️ Drop / Reset Database (inside psql shell)

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">DROP DATABASE mydb;</span></td><td>Delete a database permanently (must be disconnected)</td><td>Cleaning up old environments</td></tr>
<tr><td><span class="cmd">DROP DATABASE IF EXISTS mydb;</span></td><td>Delete only if it exists — no error if missing</td><td>Safe cleanup in scripts</td></tr>
<tr><td><span class="cmd">DROP DATABASE mydb WITH (FORCE);</span></td><td>Force drop even if there are active connections</td><td class="w">PostgreSQL 13+ — when connections block a normal drop</td></tr>
<tr><td><span class="cmd">DROP USER myuser;</span></td><td>Delete a database user</td><td>Cleaning up credentials</td></tr>
<tr><td><span class="cmd">DROP OWNED BY myuser; DROP USER myuser;</span></td><td>Remove all objects owned by user, then drop the user</td><td>When DROP USER fails due to dependencies</td></tr>
</tbody>
</table>

### 🔍 Verify Setup — Check DB, User & Permissions

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">\l</span> or <span class="cmd">\list</span></td><td>List all databases with owner and encoding</td><td>Confirm your DB was created</td></tr>
<tr><td><span class="cmd">\du</span></td><td>List all users and their roles/privileges</td><td>Confirm your user was created</td></tr>
<tr><td><span class="cmd">\c mydb myuser</span></td><td>Connect to DB as a specific user — tests login works</td><td class="w">Verify the user can actually connect</td></tr>
<tr><td><span class="cmd">SELECT current_database(), current_user;</span></td><td>Show which DB and user you are currently using</td><td>Confirm you're connected correctly</td></tr>
<tr><td><span class="cmd">SELECT has_database_privilege('myuser', 'mydb', 'CONNECT');</span></td><td>Check if user has CONNECT privilege on the DB</td><td>Debugging permission issues</td></tr>
<tr><td><span class="cmd">SELECT grantee, privilege_type FROM information_schema.role_table_grants WHERE table_name='users';</span></td><td>Check who has what privilege on a table</td><td>After migrations — verify table access</td></tr>
<tr><td><span class="cmd">SELECT version();</span></td><td>Show PostgreSQL server version</td><td>Confirm installed version</td></tr>
</tbody>
</table>

### 🔗 Connection String Formats (for .env / config.py)

<table class="ct sec-db">
<thead><tr><th>Format</th><th>Example</th><th>When to use</th></tr></thead>
<tbody>
<tr><td>Standard (sync — SQLAlchemy)</td><td><span class="cmd">postgresql://user:password@localhost:5432/mydb</span></td><td>Sync SQLAlchemy (Django, Flask)</td></tr>
<tr><td>Async (asyncpg — FastAPI)</td><td><span class="cmd">postgresql+asyncpg://user:password@localhost:5432/mydb</span></td><td class="w">FastAPI with async SQLAlchemy + asyncpg</td></tr>
<tr><td>With SSL (production)</td><td><span class="cmd">postgresql+asyncpg://user:pass@host:5432/mydb?ssl=require</span></td><td>Render, Supabase, Railway, AWS RDS</td></tr>
<tr><td>Psycopg2 (sync)</td><td><span class="cmd">postgresql+psycopg2://user:password@localhost:5432/mydb</span></td><td>Sync SQLAlchemy with psycopg2 driver</td></tr>
<tr><td>Local Unix socket</td><td><span class="cmd">postgresql:///mydb</span></td><td>Linux/macOS local connection without password</td></tr>
</tbody>
</table>

<div class="note">In your <code>.env</code> file use: <code>DATABASE_URL=postgresql+asyncpg://fastapi_user:yourpassword@localhost:5432/fastapi_db</code></div>

### Inside the psql Shell — backslash commands

<table class="ct sec-db">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">\l</span></td><td>List all databases on this server</td><td class="w">First thing after connecting</td></tr>
<tr><td><span class="cmd">\c &lt;dbname&gt;</span></td><td>Switch to a different database</td><td>Changing target database</td></tr>
<tr><td><span class="cmd">\dt</span></td><td>List all tables in current database</td><td>See what tables exist</td></tr>
<tr><td><span class="cmd">\d &lt;tablename&gt;</span></td><td>Describe a table — columns, types, constraints</td><td class="w">Inspecting table structure</td></tr>
<tr><td><span class="cmd">\dn</span></td><td>List all schemas</td><td>Multi-schema databases</td></tr>
<tr><td><span class="cmd">\du</span></td><td>List all users and roles</td><td>Managing database users</td></tr>
<tr><td><span class="cmd">\x</span></td><td>Toggle expanded (vertical) output mode</td><td>Wide tables — easier to read</td></tr>
<tr><td><span class="cmd">\o output.txt</span></td><td>Save all following output to a file</td><td>Capturing query results</td></tr>
<tr><td><span class="cmd">\i script.sql</span></td><td>Run a SQL file</td><td>Applying prepared scripts</td></tr>
<tr><td><span class="cmd">\conninfo</span></td><td>Show current connection details</td><td>Confirm which DB you're on</td></tr>
<tr><td><span class="cmd">\q</span></td><td>Exit psql shell</td><td>When done</td></tr>
</tbody>
</table>

### Common PostgreSQL Queries

<table class="ct sec-db">
<thead><tr><th>Query</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">SELECT tablename FROM pg_tables WHERE schemaname='public';</span></td><td>List all tables in public schema</td><td class="w">See what tables exist</td></tr>
<tr><td><span class="cmd">SELECT COUNT(*) FROM users;</span></td><td>Count rows in a table</td><td>Check if data was seeded</td></tr>
<tr><td><span class="cmd">SELECT column_name, data_type FROM information_schema.columns WHERE table_name='users';</span></td><td>Show column names and types</td><td>Inspect table structure</td></tr>
<tr><td><span class="cmd">SELECT * FROM users LIMIT 10;</span></td><td>View first 10 rows</td><td class="w">Large tables — always use LIMIT</td></tr>
<tr><td><span class="cmd">CREATE DATABASE mydb;</span></td><td>Create a new database</td><td>Setting up a new environment</td></tr>
<tr><td><span class="cmd">DROP DATABASE mydb;</span></td><td>Delete a database permanently</td><td>Cleaning up old environments</td></tr>
<tr><td><span class="cmd">CREATE USER myuser WITH PASSWORD 'mypassword';</span></td><td>Create a new database user</td><td>Setting up DB credentials</td></tr>
<tr><td><span class="cmd">GRANT ALL PRIVILEGES ON DATABASE mydb TO myuser;</span></td><td>Give user full access to a database</td><td class="w">After creating a new user</td></tr>
<tr><td><span class="cmd">SELECT pid, query, state FROM pg_stat_activity;</span></td><td>Show all currently running queries</td><td>Diagnosing slow / stuck queries</td></tr>
<tr><td><span class="cmd">SELECT pg_size_pretty(pg_database_size('mydb'));</span></td><td>Show database size in human-readable form</td><td>Monitoring database size</td></tr>
</tbody>
</table>

---

## 🔐 12. ENVIRONMENT VARIABLES

### 🪟 Windows — PowerShell

<table class="ct sec-win">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">$env:SECRET_KEY = "value"</span></td><td>Set an env variable for current session</td><td>Temporary testing</td></tr>
<tr><td><span class="cmd">$env:SECRET_KEY</span></td><td>Read an env variable value</td><td>Verify it's set correctly</td></tr>
<tr><td><span class="cmd">Get-ChildItem Env:</span></td><td>List all environment variables</td><td>See all current env vars</td></tr>
<tr><td><span class="cmd">Remove-Item Env:SECRET_KEY</span></td><td>Unset an environment variable</td><td>Removing a temp variable</td></tr>
<tr><td><span class="cmd">[System.Environment]::SetEnvironmentVariable("KEY","val","User")</span></td><td>Set variable permanently for user</td><td class="w">Making it persist across sessions</td></tr>
</tbody>
</table>

### 🪟 Windows — CMD

<table class="ct sec-win">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">set SECRET_KEY=value</span></td><td>Set an env variable for current session</td><td>Temporary testing</td></tr>
<tr><td><span class="cmd">echo %SECRET_KEY%</span></td><td>Read an env variable value</td><td>Verify it's set correctly</td></tr>
<tr><td><span class="cmd">set</span></td><td>List all environment variables</td><td>See all current env vars</td></tr>
<tr><td><span class="cmd">setx KEY "value"</span></td><td>Set variable permanently (new sessions)</td><td class="w">Making it persist across sessions</td></tr>
</tbody>
</table>

### 🍎 macOS / Linux

<table class="ct sec-mac">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">export SECRET_KEY="value"</span></td><td>Set an env variable for current session</td><td>Temporary testing</td></tr>
<tr><td><span class="cmd">echo $SECRET_KEY</span></td><td>Read an env variable value</td><td>Verify it's set correctly</td></tr>
<tr><td><span class="cmd">env</span> or <span class="cmd">printenv</span></td><td>List all environment variables</td><td>See all current env vars</td></tr>
<tr><td><span class="cmd">unset SECRET_KEY</span></td><td>Unset an environment variable</td><td>Removing a temp variable</td></tr>
<tr><td>Add to <span class="cmd">~/.zshrc</span> or <span class="cmd">~/.bashrc</span></td><td>Persist variable across all sessions</td><td class="w">Making it permanent</td></tr>
</tbody>
</table>

### .env File Workflow — python-dotenv

<table class="ct sec-gen">
<thead><tr><th>Command / Code</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">pip install python-dotenv</span></td><td>Install the dotenv library</td><td class="w">Once per project setup</td></tr>
<tr><td><span class="cmd">from dotenv import load_dotenv; load_dotenv()</span></td><td>Load <code>.env</code> variables into the app</td><td>Top of main.py / config.py</td></tr>
<tr><td><span class="cmd">load_dotenv(".env.development")</span></td><td>Load a specific named env file</td><td>Multiple environment configs</td></tr>
<tr><td><span class="cmd">import os; os.getenv("SECRET_KEY")</span></td><td>Read a variable in Python code</td><td>Anywhere you need a secret value</td></tr>
<tr><td><span class="cmd">from dotenv import dotenv_values; print(dotenv_values())</span></td><td>Print all variables loaded from .env</td><td>Debugging env loading issues</td></tr>
</tbody>
</table>

<div class="note">⚠️ <strong>Never commit <code>.env</code> to Git.</strong> Always add <code>.env</code> and <code>.env.*</code> to <code>.gitignore</code>.</div>

---

## 🐳 13. DOCKER

<div class="note">All Docker commands are <strong>identical on Windows and macOS</strong>.</div>

### Images

<table class="ct sec-gen">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">docker build -t &lt;image-name&gt; .</span></td><td>Build a Docker image from current Dockerfile</td><td class="w">After changing Dockerfile or code</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker build -f Dockerfile.prod -t &lt;name&gt; .</span></td><td>Build using a specific Dockerfile</td><td>Multi-stage / production builds</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker images</span></td><td>List all local Docker images</td><td>See what images are built</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker rmi &lt;image-name&gt;</span></td><td>Delete a Docker image</td><td>Cleaning up old images</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker image prune -a</span></td><td>Delete all unused images</td><td>Freeing up disk space</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker pull &lt;image-name&gt;</span></td><td>Download an image from Docker Hub</td><td>Getting official base images</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker tag &lt;image&gt; &lt;new-name&gt;:&lt;tag&gt;</span></td><td>Rename / tag an image</td><td>Before pushing to a registry</td></tr>
</tbody>
</table>

### Containers

<table class="ct sec-gen">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">docker run -p 8000:8000 &lt;image&gt;</span></td><td>Run a container and map port 8000</td><td class="w">Testing a built image</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker run -d -p 8000:8000 &lt;image&gt;</span></td><td>Run container in background (detached)</td><td>Running without blocking terminal</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker run --env-file .env -p 8000:8000 &lt;image&gt;</span></td><td>Run container with .env file injected</td><td>Passing secrets to container</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker ps</span></td><td>List currently running containers</td><td>See what's running</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker ps -a</span></td><td>List all containers including stopped ones</td><td>Finding stopped containers</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker stop &lt;container_id&gt;</span></td><td>Stop a running container gracefully</td><td>Shutting down a service</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker rm &lt;container_id&gt;</span></td><td>Remove a stopped container</td><td>Cleanup after stopping</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker exec -it &lt;container_id&gt; bash</span></td><td>Open a shell inside a running container</td><td>Debugging inside container</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker logs -f &lt;container_id&gt;</span></td><td>Follow container logs live</td><td class="w">Watching app output in real time</td></tr>
</tbody>
</table>

### Docker Compose

<table class="ct sec-gen">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">docker-compose up</span></td><td>Start all services defined in compose file</td><td class="w">Starting the full stack</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker-compose up -d</span></td><td>Start all services in background</td><td>Running without blocking terminal</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker-compose up --build</span></td><td>Rebuild images then start all services</td><td class="w">After code or Dockerfile changes</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker-compose down</span></td><td>Stop and remove all containers</td><td>Shutting down the stack</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker-compose down -v</span></td><td>Stop containers and delete volumes too</td><td>Full data + container reset</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker-compose logs -f</span></td><td>Follow live logs for all services</td><td>Monitoring the full stack</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker-compose logs -f &lt;service&gt;</span></td><td>Follow logs for one specific service</td><td>Debugging one service</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker-compose exec &lt;service&gt; bash</span></td><td>Open shell in a running service container</td><td>Debugging inside a service</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">docker-compose run &lt;service&gt; python seed_admin.py</span></td><td>Run a one-off command in a service</td><td>Database seeding / migrations</td></tr>
</tbody>
</table>

---

## 🌿 14. GIT

### Initial Setup

<table class="ct sec-git">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="cmd">git config --global user.name "Your Name"</span></td><td>Set your git commit name globally</td><td class="w">Once on every new machine</td></tr>
<tr><td><span class="cmd">git config --global user.email "you@email.com"</span></td><td>Set your git commit email globally</td><td class="w">Once on every new machine</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git config --list</span></td><td>Show all git configuration</td><td>Verify git is set up correctly</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git init</span></td><td>Initialize a new git repository</td><td class="w">First time in a new project folder</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git clone &lt;url&gt;</span></td><td>Download a repository from remote</td><td>Getting an existing project</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git clone &lt;url&gt; &lt;folder-name&gt;</span></td><td>Clone into a specific folder name</td><td>Renaming on clone</td></tr>
</tbody>
</table>

### Daily Workflow

<table class="ct sec-git">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">git status</span></td><td>Show changed, staged, and untracked files</td><td class="w">Before and after every action</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git add .</span></td><td>Stage all changed files for commit</td><td>Before committing all changes</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git add &lt;filename&gt;</span></td><td>Stage a specific file only</td><td>Selective / partial commits</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git restore --staged &lt;filename&gt;</span></td><td>Unstage a file (keep changes in working tree)</td><td>Removing a file from commit</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git commit -m "your message"</span></td><td>Commit staged changes with a message</td><td class="w">After staging files</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git commit --amend -m "new message"</span></td><td>Edit the last commit message</td><td>Fixing a typo in last commit</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git push origin main</span></td><td>Push commits to remote main branch</td><td class="w">After committing — share your work</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git push -u origin &lt;branch-name&gt;</span></td><td>Push new branch and set upstream</td><td>First push of a new branch</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git pull</span></td><td>Fetch and merge latest changes from remote</td><td class="w">Before starting any new work</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git pull --rebase</span></td><td>Pull and rebase instead of merge</td><td>Cleaner linear history</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git fetch</span></td><td>Fetch remote changes without merging</td><td>Checking for remote updates first</td></tr>
</tbody>
</table>

### Branches

<table class="ct sec-git">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">git branch</span></td><td>List all local branches</td><td>See which branch you're on</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git branch -r</span></td><td>List all remote branches</td><td>See what's on the remote</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git checkout -b &lt;branch-name&gt;</span></td><td>Create and switch to a new branch</td><td class="w">Starting a new feature</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git switch &lt;branch-name&gt;</span></td><td>Switch to an existing branch</td><td>Moving between features</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git merge &lt;branch-name&gt;</span></td><td>Merge a branch into current branch</td><td>Combining completed feature</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git branch -d &lt;branch-name&gt;</span></td><td>Delete a local branch (safe)</td><td>After merging a feature branch</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git push origin --delete &lt;branch-name&gt;</span></td><td>Delete a remote branch</td><td>Cleaning up remote branches</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git branch -m &lt;new-name&gt;</span></td><td>Rename the current branch</td><td>Fixing a branch name</td></tr>
</tbody>
</table>

### History, Diffs & Undoing

<table class="ct sec-git">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">git diff</span></td><td>Show unstaged changes</td><td class="w">Review changes before staging</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git diff --staged</span></td><td>Show staged changes ready to commit</td><td>Review what you're about to commit</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git log --oneline --graph --all</span></td><td>Visual branch + commit history</td><td>Understanding project history</td></tr>
<tr><td><span class="cmd">git checkout -- &lt;filename&gt;</span></td><td>Discard changes in a specific file</td><td>Reverting one file to last commit</td></tr>
<tr><td><span class="cmd">git checkout -- .</span></td><td>Discard ALL local uncommitted changes</td><td class="w">⚠️ Nuclear — resets all changes</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git reset --soft HEAD~1</span></td><td>Undo last commit — keep changes staged</td><td>Fixing a bad commit</td></tr>
<tr><td><span class="cmd">git reset --hard HEAD~1</span></td><td>Undo last commit AND discard all changes</td><td class="w">⚠️ Nuclear — permanent data loss</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git revert &lt;commit-hash&gt;</span></td><td>Create new commit that undoes a specific commit</td><td>Safe undo on shared branches</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git stash</span></td><td>Temporarily save uncommitted changes</td><td>Switching branches without committing</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git stash pop</span></td><td>Restore the most recent stash</td><td>Getting back stashed work</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">git stash list</span></td><td>List all stashed changesets</td><td>Finding old stashes</td></tr>
</tbody>
</table>

---

## 🐍 15. PYTHON GENERAL & CODE QUALITY

### Running Python

#### 🪟 Windows

<table class="ct sec-win">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">python --version</span></td><td>Show active Python version</td><td class="w">Verify correct version is active</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python</span></td><td>Open interactive Python REPL</td><td>Quick code experiments</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python scriptname.py</span></td><td>Run a Python script</td><td>Running any script</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python -m &lt;module&gt;</span></td><td>Run a module as a script</td><td>Running uvicorn, pytest as modules</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python -c "print('hello')"</span></td><td>Run inline Python from terminal</td><td>Quick one-line tests</td></tr>
<tr><td><span class="cmd">where python</span></td><td>Show which Python is active</td><td class="w">Confirm you're in the right venv</td></tr>
</tbody>
</table>

#### 🍎 macOS / Linux

<table class="ct sec-mac">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">python3 --version</span></td><td>Show active Python version</td><td class="w">Verify correct version is active</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python3</span></td><td>Open interactive Python REPL</td><td>Quick code experiments</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python3 scriptname.py</span></td><td>Run a Python script</td><td>Running any script</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python3 -m &lt;module&gt;</span></td><td>Run a module as a script</td><td>Running uvicorn, pytest as modules</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">python3 -c "print('hello')"</span></td><td>Run inline Python from terminal</td><td>Quick one-line tests</td></tr>
<tr><td><span class="cmd">which python3</span></td><td>Show which Python binary is active</td><td class="w">Confirm you're in the right venv</td></tr>
</tbody>
</table>

### Code Quality Tools (same on both platforms)

<table class="ct sec-gen">
<thead><tr><th>Command</th><th>What it does</th><th>When to use</th></tr></thead>
<tbody>
<tr><td><span class="run">▶</span> <span class="cmd">black .</span></td><td>Auto-format all Python files (Black)</td><td class="w">Before every commit</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">black --check .</span></td><td>Check formatting without making changes</td><td>CI / pre-commit checks</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">isort . --profile black</span></td><td>Sort all imports (Black-compatible)</td><td class="w">Before every commit</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">isort . --profile black --diff</span></td><td>Preview import changes without applying</td><td>Reviewing what isort would change</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">ruff check .</span></td><td>Lint all files for code issues (Ruff)</td><td>Catching bugs and style issues</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">ruff check . --fix</span></td><td>Lint and auto-fix all issues</td><td class="w">Quick auto-fix before commit</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">ruff format .</span></td><td>Format code with Ruff (can replace Black)</td><td>Using Ruff as full formatter</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">mypy .</span></td><td>Run type checking on all files</td><td>Catching type errors</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">mypy &lt;filename&gt;.py</span></td><td>Type check a single file</td><td>Checking one file at a time</td></tr>
<tr><td><span class="run">▶</span> <span class="cmd">bandit -r .</span></td><td>Scan for security vulnerabilities</td><td class="w">Before every deployment</td></tr>
</tbody>
</table>

---

## 💡 Pro Tips

<table class="ct">
<thead><tr><th>Tip</th><th>Detail</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>🪟 Activate venv (PowerShell)</td><td><span class="cmd">.venv\Scripts\Activate.ps1</span></td><td class="w">Must do before pip / python commands</td></tr>
<tr><td>🪟 Activate venv (CMD)</td><td><span class="cmd">.venv\Scripts\activate</span></td><td class="w">Must do before pip / python commands</td></tr>
<tr><td>🍎 Activate venv</td><td><span class="cmd">source .venv/bin/activate</span></td><td class="w">Must do before pip / python commands</td></tr>
<tr><td>Skip activation with uv</td><td><span class="cmd">uv run uvicorn main:app --reload</span></td><td>uv finds and uses the venv automatically</td></tr>
<tr><td>Never hardcode secrets</td><td>Use <span class="cmd">.env</span> + <span class="cmd">python-dotenv</span></td><td class="w">Security — never commit credentials to Git</td></tr>
<tr><td>Django before deploy</td><td><span class="cmd">python manage.py check --deploy</span></td><td>Catches security misconfigurations</td></tr>
<tr><td>Always gitignore these</td><td><span class="cmd">.env</span> · <span class="cmd">.venv/</span> · <span class="cmd">__pycache__/</span> · <span class="cmd">*.db</span></td><td class="w">Never commit secrets or binaries</td></tr>
<tr><td>Use uv over pip</td><td>Same syntax, 10–100x faster installs</td><td>Save time on every dependency install</td></tr>
</tbody>
</table>
