# UV Package Manager Tutorial Demo (UV 套件管理教學範例)


## 目錄 (Table of Contents)

* [前置準備 (Prerequisites)](#前置準備-prerequisites)
* [快速開始 (Getting Started)](#快速開始-getting-started)
    * [1. 初始化環境](#1-初始化環境-sync-environment)
    * [2. 執行 Python 腳本](#2-執行-python-腳本-run-script)
    * [3. 執行 Jupyter Notebook](#3-執行-jupyter-notebook)
* [常用指令速查 (Cheatsheet)](#常用指令速查-cheatsheet)
* [深入解析：uv 如何選擇版本？ (Version Resolution)](#深入解析uv-如何選擇版本-version-resolution)
* [遷移指南：從 Conda 到 uv (Migration Guide)](#遷移指南從-conda-到-uv-migration-guide)
    * [步驟 1：建立新環境](#步驟-1建立新環境-initialize)
    * [步驟 2：轉換依賴檔案 (.yaml -> .txt)](#步驟-2轉換依賴檔案-yaml---txt)
    * [步驟 3：寫入 uv 設定檔 (.txt -> .toml)](#步驟-3寫入-uv-設定檔-txt---toml)
    * [步驟 4：執行程式](#步驟-4執行程式-execution)
* [專案結構說明](#專案結構說明)


---
這是一個用於演示 **[uv](https://github.com/astral-sh/uv)** 功能的實作專案。透過這個範例，你將體驗到比傳統 `pip` + `venv` 更快、更現代化的 Python 開發流程。

## 📋 前置準備 (Prerequisites)

在開始之前，請確保你的電腦已經安裝了 `uv`。請根據你的作業系統選擇一種方式安裝：

### MacOS / Linux
使用官方腳本安裝：

```bash
curl -LsSf [https://astral.sh/uv/install.sh](https://astral.sh/uv/install.sh) | sh
```

### Windows

由於 Windows 環境較為複雜，提供以下幾種方式，**請選擇其中一種成功即可**：

**方法一：使用 pip (最推薦，若電腦已有 Python)**

```bash
pip install uv
```

**方法二：使用 Winget (Windows 內建工具)**

```bash
winget install --id astral-sh.uv
```

**方法三：手動下載執行檔**

1. 前往 [GitHub Releases](https://github.com/astral-sh/uv/releases) 頁面。
2. 下載最新版本的 `uv-x86_64-pc-windows-msvc.zip`。
3. 解壓縮後將 `uv.exe` 放置於此專案資料夾中，或是加入系統環境變數 Path 中。

> **⚠️ 重要提示：** 安裝完成後，請務必**關閉並重新開啟**你的終端機 (Terminal/PowerShell)，然後輸入 `uv --version` 確認安裝成功。

---

## 快速開始 (Getting Started)

以往我們需要手動建立虛擬環境 (`python -m venv`) 並啟用它 (`source activate`)，但在 `uv` 的世界裡，這些步驟都被簡化了。

### 1. 初始化環境 (Sync Environment)

當你下載此專案後，只需執行以下指令：

```bash
uv sync
```

> **發生了什麼事？**
> `uv` 會讀取 `uv.lock` 檔案，自動建立一個 `.venv` 虛擬環境，並以驚人的速度安裝所有確切版本的依賴套件。你不需要手動建立環境。

### 2. 執行 Python 腳本 (Run Script)

不需要手動 `activate` 虛擬環境，直接使用 `uv run` 即可執行：

```bash
uv run main.py
```

> **發生了什麼事？**
> `uv` 會自動使用專案環境中的 Python 解譯器來執行程式。如果你的依賴有變動，它甚至會在執行前自動幫你同步。

### 3. 執行 Jupyter Notebook

體驗 `uv` 與 Kernel 的無縫整合。**標準做法 (推薦)：**

由於我們已將 Jupyter 加入開發依賴中，直接執行即可使用專案內的 `.venv` 環境：

```bash
uv run jupyter lab data_analysis.ipynb
```

> **注意：** 啟動後，請確認右上角的 Kernel 顯示為 `.venv` 或專案名稱，代表我們正使用 uv 管理的乾淨環境。

**進階小知識：關於 --with 參數**

```bash
uv run --with jupyter jupyter lab data_analysis.ipynb
```

* **用途**：告訴 uv 建立一個暫時性 (Ephemeral) 的環境來下載並執行工具，而不是使用專案原本的 .venv。
* **現象**：如果你用這種方式跑，檢查 sys.executable 時會發現路徑位於 Cache 資料夾 (例如 AppData/Local/uv/cache/...)，而非專案資料夾。
* **何時使用**：當你想執行一個不在專案依賴列表內的工具 (例如想試用 black 格式化代碼但不想安裝它) 時，--with 就非常好用。

---

## 常用指令速查 (Cheatsheet)

在練習過程中，你可以嘗試以下指令來管理專案：

| 動作 | 傳統指令 (pip/venv) | **uv 指令** | 說明 |
| --- | --- | --- | --- |
| **安裝套件** | `pip install numpy` | **`uv add numpy`** | 安裝並寫入 pyproject.toml |
| **移除套件** | `pip uninstall numpy` | **`uv remove numpy`** | 移除並更新鎖定檔 |
| **安裝開發工具** | (無統一標準) | **`uv add --dev pytest`** | 僅在開發環境安裝 |
| **切換 Python 版本** | (需 pyenv) | **`uv python pin 3.10`** | 輕鬆切換專案 Python 版本 |
| **檢視依賴樹** | `pipdeptree` | **`uv tree`** | 查看套件依賴關係圖 |
| **輸出 requirements** | `pip freeze > req.txt` | **`uv pip compile pyproject.toml -o requirements.txt`** | 匯出標準格式供舊系統使用 |

---

## 深入解析：uv 如何選擇版本？ (Version Resolution)

當你執行 `uv add pandas` 時，你可能會好奇 uv 到底幫你裝了哪個版本？不同於某些工具可能選擇最舊的相容版本，uv 採用了針對現代開發優化的 **解析策略 (Resolution Strategy)**：

1. **優先選擇最新版 (Latest Compatible)**：
預設情況下，uv 會查詢 PyPI 上符合你條件（且支援你當前 Python 版本）的**最新可用版本**。
2. **版本控制策略 (Caret Requirements)**：
它會自動將套件以 Caret (`^`) 符號寫入 `pyproject.toml`。
* 例如：如果 `pandas` 最新版是 2.2.0，uv 會寫入 `pandas = "^2.2.0"`。
* **意義**：「安裝版本 >= 2.2.0，但 < 3.0.0」。這允許了不破壞相容性的小版號更新 (SemVer)，同時阻擋可能造成壞掉的大改版。


3. **嚴格遵守 Python 版本限制**：
uv 會嚴格檢查 `pyproject.toml` 中的 `requires-python` 設定。它絕對不會安裝一個不支援你專案 Python 版本（例如 3.11）的套件版本。

---

## 遷移指南：從 Conda 到 uv (Migration Guide)

如果你是 Conda/Anaconda 的使用者，以下步驟將教你如何將舊專案無痛遷移到 `uv` 管理。

### 步驟 1：建立新環境 (Initialize)

首先，為你的專案建立一個乾淨的 uv 結構：

```bash
# 建立專案資料夾
mkdir my_new_project
cd my_new_project

# 初始化 uv
uv init
```

### 步驟 2：轉換依賴檔案 (.yaml -> .txt)

`uv` 使用標準的 `requirements.txt` 或 `pyproject.toml`，無法直接讀取 Conda 的 `.yaml` 檔 (因為 Conda 的套件名稱與 PyPI 不一定互通)。

**正確做法**：在原本的 Conda 環境中，將套件清單匯出為 pip 格式。

```bash
# 請先在終端機啟動原本的 conda 環境
conda activate my_old_env

# 匯出標準格式的 requirements.txt
pip list --format=freeze > requirements.txt
```

> **為什麼不用 `conda env export`？**
> 因為那樣產出的 yaml 檔包含 Conda 特有的二進位套件資訊，uv 無法辨識。使用 `pip list` 可以確保我們拿到的是標準 PyPI 套件名稱。

### 步驟 3：寫入 uv 設定檔 (.txt -> .toml)

使用 `uv add` 搭配 `-r` 參數，一次性將所有依賴讀入並寫入 `pyproject.toml`：

```bash
uv add -r requirements.txt
```

> 此時 `uv` 會自動解析所有依賴、找出最佳相容版本，並生成 `uv.lock` 鎖定檔。

### 步驟 4：執行程式 (Execution)

遷移完成！你不再需要 `conda activate`，現在可以直接用 uv 跑起來：

```bash
# 同步環境 (第一次執行時)
uv sync

# 執行程式
uv run main.py
```

---

## 專案結構說明

* **`pyproject.toml`**: 專案的核心設定檔。
    * `[project]`: 定義主程式需要的依賴 (如 pandas, numpy)。
    * `[dependency-groups]`: 定義開發或測試用的依賴 (如 pytest, ruff)。這是 Python 新的 PEP 735 標準。
* **`uv.lock`**: 鎖定檔，確保每個人安裝的套件版本完全一致。
* **`.python-version`**: 指定此專案使用的 Python 版本。
* `main.py`: 範例主程式。
* `data_analysis.ipynb`: 範例筆記本。
