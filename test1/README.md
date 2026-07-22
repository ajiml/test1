# 🌐 網站健康檢查工具

使用 **Playwright** 自動化瀏覽器，檢查指定網站的 HTTP 狀態、頁面標題與回應時間，
並提供 **tkinter 圖形化介面 (GUI)** 與 **命令列介面 (CLI)** 兩種操作方式。

---

## 📁 專案結構

```
lesson10/
├── pratice5.py   # 核心模組：validate_url / validate_timeout / check_website
├── gui.py        # GUI 入口：tkinter 圖形化介面
└── output/       # 截圖輸出目錄（自動建立）
```

---

## 🔧 安裝方式

使用 [uv](https://docs.astral.sh/uv/) 套件管理器：

```bash
# 1. 進入專案目錄
cd test1

# 2. 安裝依賴（含 Playwright 瀏覽器）
uv sync
uv run playwright install

# 3. （選擇性）安裝開發工具（pytest）
uv sync --all-extras
```

或使用 pip：

```bash
pip install playwright Pillow
playwright install
```

---

## 🚀 執行方式

### CLI 模式

```bash
cd test1/test1/lesson10

# 使用預設設定（chromium, headless, example.com）
python pratice5.py

# 自訂參數
python pratice5.py --url https://github.com --browser firefox --timeout 60000

# 顯示瀏覽器視窗
python pratice5.py --no-headless
```

#### CLI 參數一覽

| 參數 | 說明 | 預設值 |
|------|------|--------|
| `--url` | 要檢查的網址 | `https://example.com/` |
| `--browser` | 瀏覽器引擎 (`chromium` / `firefox` / `webkit`) | `chromium` |
| `--no-headless` | 顯示瀏覽器視窗 | 隱藏 |
| `--timeout` | 逾時時間（毫秒） | `30000` |

### GUI 模式

```bash
cd test1/test1/lesson10
python gui.py
```

GUI 介面功能：
- **左側**：輸入網址、選擇瀏覽器、設定 Headless 與 Timeout
- **右側**：顯示 HTTP 狀態、回應時間、頁面標題、截圖預覽
- **底部**：可滾動執行日誌，支援「開啟輸出資料夾」與「清除結果」

---

## 🧪 執行測試

```bash
cd test1/test1
uv run pytest tests/test_core.py -v
```

測試項目：
- `validate_url()` — URL 格式驗證（正確格式、空白、缺少協定…）
- `validate_timeout()` — 逾時時間驗證（數字、範圍、非數字…）
- `CheckResult` — 結果資料結構預設值
- `check_website()` — 基本 smoke test（需 Playwright + 網路連線）

---

## 🛠 技術重點

### 核心函式 `check_website()`

```python
from pratice5 import check_website

result = check_website(
    url="https://example.com/",
    browser_name="chromium",   # chromium / firefox / webkit
    headless=True,
    timeout=30000,
    log_callback=print,        # 可選：自訂日誌回呼
)
# result.status_code  → 200
# result.page_title   → "Example Domain"
# result.heading      → "Example Domain"
```

### 執行緒安全

GUI 中的 Playwright 操作在**背景執行緒**執行，所有 UI 更新透過
`root.after()` 安全回到 tkinter 主執行緒，避免畫面卡死。

---

## 📝 注意事項

- 截圖預覽功能需要安裝 [Pillow](https://python-pillow.org/)（`pip install Pillow`）
- 首次使用需執行 `playwright install` 下載瀏覽器引擎
- 所有截圖自動儲存至 `lesson10/output/` 目錄
