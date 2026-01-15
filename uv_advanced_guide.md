# UV Advanced Usage Guide (UV 進階指令手冊)

本指南從基礎指令出發，延伸至環境控制、依賴管理、工具執行及輸出整合等進階應用。

## 📑 目錄 (Table of Contents)

* [Phase 1: 基礎指令 (Basics)](#phase-1-基礎指令-basics)
* [Phase 2: Python 版本管理 (Python Version Management)](#phase-2-python-版本管理-python-version-management)
* [Phase 3: 進階依賴管理 (Advanced Dependency)](#phase-3-進階依賴管理-advanced-dependency)
    * [1. 安裝非 PyPI 來源的套件](#1-安裝非-pypi-來源的套件)
    * [2. 管理依賴群組 (Dependency Groups)](#2-管理依賴群組-dependency-groups)
    * [3. 指定平台與標記 (Markers)](#3-指定平台與標記-markers)
* [Phase 4: 全局工具與一次性執行 (Tools & Ephemeral)](#phase-4-全局工具與一次性執行-tools--ephemeral)
    * [1. 全局工具管理 (uv tool)](#1-全局工具管理-uv-tool)
    * [2. 一次性執行 (uv x)](#2-一次性執行-uv-x)
* [Phase 5: 鎖定檔操作與輸出 (Lock & Export)](#phase-5-鎖定檔操作與輸出-lock--export)
    * [1. 鎖定檔維護](#1-鎖定檔維護)
    * [2. 導出 Requirements (CI/CD 整合關鍵)](#2-導出-requirements-cicd-整合關鍵)
* [Phase 6: 快取與自我更新 (Maintenance)](#phase-6-快取與自我更新-maintenance)

---

## Phase 1: 基礎指令 (Basics)

快速回顧最常用的專案操作。

```bash
# 初始化專案
uv init my-project
# 參數:
#   --lib      : 初始化為 Python Library (而非 Application)
#   --no-workspace : 不建立 Workspace 結構

# 同步環境 (根據 lock 檔安裝)
uv sync
# 參數:
#   --frozen   : 嚴格依照 uv.lock 安裝，若 lock 檔過期則報錯 (CI/CD 常用)
#   --all-extras: 安裝所有定義的 optional features

# 新增套件
uv add numpy pandas
# 參數:
#   --dev      : 加入開發依賴 (dev-dependencies)
#   --raw-sources: 保留原始來源路徑

# 移除套件
uv remove numpy

# 執行指令/腳本 (自動載入虛擬環境)
uv run main.py
```

---

## Phase 2: Python 版本管理 (Python Version Management)

UV 可以完全取代 `pyenv`，針對不同專案鎖定不同 Python 版本。

```bash
# 列出可用的 Python 版本 (包含已安裝與可下載)
uv python list

# 安裝特定 Python 版本
uv python install 3.10 3.11 3.12

# [進階] 鎖定當前專案使用的 Python 版本
uv python pin 3.11
# 效果:
#   1. 修改 .python-version 檔案
#   2. 下次 `uv sync` 時會確保 .venv 使用此版本

# 使用特定版本執行腳本 (不切換專案設定)
uv run --python 3.9 script.py
```

---

## Phase 3: 進階依賴管理 (Advanced Dependency)

處理特定來源、Git 依賴、以及依賴分組。

### 1. 安裝非 PyPI 來源的套件

```bash
# 從 Git Repository 安裝
uv add "requests @ git+[https://github.com/psf/requests.git@main](https://github.com/psf/requests.git@main)"

# 從本地檔案安裝 (Wheel/Source)
uv add ./packages/my-lib-1.0.0.whl

# 安裝特定 URL 的 Wheel
uv add "[https://example.com/files/pandas-2.0.0-cp311-win_amd64.whl](https://example.com/files/pandas-2.0.0-cp311-win_amd64.whl)"
```

### 2. 管理依賴群組 (Dependency Groups)

除了 `--dev`，你可以自定義群組 (如 docs, test, lint)。

```bash
# 新增套件到 'docs' 群組
uv add --group docs mkdocs material

# 同步時只安裝特定群組
uv sync --group docs

# 同步時排除特定群組 (例如生產環境不裝 test)
uv sync --no-group test
```

### 3. 指定平台與標記 (Markers)

```bash
# 僅在 Linux 系統下安裝 uvloop
uv add "uvloop; sys_platform == 'linux'"

# 僅在 Python < 3.10 時安裝 backports
uv add "backports.strenum; python_version < '3.10'"
```

---

## Phase 4: 全局工具與一次性執行 (Tools & Ephemeral)

取代 `pipx` 的功能，管理全局 CLI 工具。

### 1. 全局工具管理 (uv tool)

安裝在獨立環境中，供全域使用 (如 ruff, black, mypy)。

```bash
# 安裝全局工具
uv tool install ruff
# 參數:
#   --force : 強制重新安裝
#   --with <pkg> : 安裝工具時同時注入其他套件 (例如安裝 jupyter 時注入 pandas)

# 列出已安裝的工具
uv tool list

# 更新所有工具
uv tool upgrade --all
```

### 2. 一次性執行 (uv x)

類似 `npx`，不需要安裝即可下載並執行工具，執行完即焚。

```bash
# 直接執行 ruff 檢查當前目錄 (不需 pip install)
uv x ruff check .

# 執行需要額外插件的工具
uv x --with formatting-utils black .
```

---

## Phase 5: 鎖定檔操作與輸出 (Lock & Export)

針對 CI/CD 部署或與舊系統 (pip) 相容的操作。

### 1. 鎖定檔維護

```bash
# 更新 uv.lock (不升級套件，僅刷新依賴樹)
uv lock

# 強制升級特定套件及其依賴
uv lock --upgrade-package requests
```

### 2. 導出 Requirements (CI/CD 整合關鍵)

將 `uv` 管理的環境輸出給傳統 `pip` 使用。

```bash
# 導出標準 requirements.txt
uv export --format requirements-txt > requirements.txt

# 參數:
#   --no-hashes    : 不輸出雜湊值 (讓輸出檔更乾淨，但安全性較低)
#   --no-dev       : 排除開發依賴 (生產環境用)
#   --locked       : 嚴格依照 uv.lock 內容導出
#   --output-file  : 直接指定輸出路徑
```

---

## Phase 6: 快取與自我更新 (Maintenance)

```bash
# 清理 uv 快取 (釋放磁碟空間)
uv cache clean

# 清理未使用的 Python 版本
uv python uninstall --all

# 檢查 uv 依賴樹狀圖 (Debug 用)
uv tree
# 參數:
#   --depth 2 : 只顯示兩層深度

# 更新 uv 本身
uv self update
```
