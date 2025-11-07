# UBike 爬蟲程式 - Config 匯入錯誤修正

## 問題說明

您遇到的錯誤訊息：

```
ImportError: cannot import name 'DB_CONFIG' from 'config' (c:\users\admin\appdata\local\programs\python\python37\lib\site-packages\config\__init__.py)
```

### 為什麼會發生這個錯誤？

這個錯誤是因為 Python 從**系統安裝的 config 套件**匯入，而不是從您的**本地 config.py 檔案**匯入。

Python 搜尋模組的順序：
1. 內建模組
2. 當前目錄
3. PYTHONPATH 目錄
4. Site-packages（已安裝的套件）

當您的電腦上已經安裝了名為 `config` 的套件時（位於 `c:\users\admin\appdata\local\programs\python\python37\lib\site-packages\config\`），Python 可能會優先匯入該套件，而不是您的本地 `config.py` 檔案。

## 解決方案

### 方法一：重新命名檔案（推薦）

將 `config.py` 重新命名為更具體的名稱，例如 `ubike_config.py`

**修改前（會出錯）：**
```python
from config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG
```

**修改後（已修正）：**
```python
from ubike_config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG
```

### 詳細步驟

1. **重新命名您的 config.py 檔案**
   ```bash
   # 在您的專案目錄中
   ren config.py ubike_config.py
   ```
   或在 Windows 檔案總管中手動重新命名

2. **修改您的主程式匯入語句**

   開啟您的 Python 檔案（如 `<ipython-input-4-2cf1d2b23815>`），將：
   ```python
   from config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG
   ```

   改為：
   ```python
   from ubike_config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG
   ```

3. **重新執行程式**

### 方法二：移除衝突的套件

如果您不需要系統安裝的 `config` 套件：

```bash
pip uninstall config
```

然後重新執行您的程式。

### 方法三：使用相對匯入

如果您的程式碼在一個套件中，可以使用相對匯入：

```python
from .config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG
```

## 範例檔案

本專案已提供以下檔案供您參考：

### 1. ubike_config.py - 配置檔案

```python
# 資料庫配置
DB_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'your_username',
    'password': 'your_password',
    'database': 'ubike_db',
    'charset': 'utf8mb4'
}

# URL 模板
URL_TEMPLATES = {
    'taipei': 'https://tcgbusfs.blob.core.windows.net/dotapp/youbike/v2/youbike_immediate.json',
    'newtaipei': 'https://data.ntpc.gov.tw/api/datasets/71CD1490-A2DF-4198-BEF1-318479775E8A/json',
}

# 爬蟲配置
SCRAPER_CONFIG = {
    'timeout': 30,
    'retry_times': 3,
    'retry_delay': 5,
    'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

# 日誌配置
LOG_CONFIG = {
    'log_level': 'INFO',
    'log_file': 'ubike_scraper.log',
    'log_format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'log_max_bytes': 10 * 1024 * 1024,
    'log_backup_count': 5
}
```

### 2. ubike_scraper.py - 主程式範例

完整的爬蟲程式範例，展示如何正確匯入配置。

## 在 Jupyter Notebook 中的解決方法

如果您在 Jupyter Notebook 中遇到此問題：

1. **在同一個目錄建立 `ubike_config.py` 檔案**，內容包含所有配置

2. **在您的 Notebook Cell 中修改匯入語句**：
   ```python
   # 原本的（錯誤）
   # from config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG

   # 修改為（正確）
   from ubike_config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG
   ```

3. **重新執行 Cell**

4. **如果仍有問題**，嘗試重新啟動 Kernel：
   - 點選選單：`Kernel` → `Restart & Clear Output`
   - 重新執行所有 Cell

## 快速測試

您可以在 Python 互動環境中測試：

```python
# 測試匯入
import sys
print("Python 路徑：")
for path in sys.path:
    print(f"  {path}")

# 查看 config 模組的位置
import config
print(f"\nconfig 模組位置: {config.__file__}")

# 這應該會顯示系統安裝的 config 套件路徑
# 而不是您的本地檔案
```

## 為什麼使用 ubike_config.py？

使用更具體的檔案名稱有以下優點：

✅ **避免名稱衝突** - 不會與系統套件衝突
✅ **更清楚的用途** - 一眼就知道是 UBike 專案的配置
✅ **更好的維護性** - 在大型專案中更容易識別
✅ **跨環境相容** - 在所有 Python 環境中都能正常運作

## 需要幫助？

如果您仍然遇到問題，請檢查：

1. ✓ 是否已將 `config.py` 重新命名為 `ubike_config.py`
2. ✓ 是否已修改所有匯入語句
3. ✓ 是否在正確的目錄執行程式
4. ✓ 如果使用 Jupyter Notebook，是否已重新啟動 Kernel

## 聯絡資訊

如有問題，請在 GitHub Issues 提出。
