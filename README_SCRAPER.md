# YouBike 數據爬蟲

這是一個用於抓取台北市和新北市 YouBike 站點即時資訊的 Python 爬蟲程式。

## 功能特點

- 抓取新北市 YouBike 2.0 站點數據
- 抓取台北市 YouBike 2.0 站點數據
- 根據區域過濾站點資訊
- 支援輸出為 JSON 或 CSV 格式
- 格式化顯示站點摘要

## 安裝依賴

```bash
pip install -r requirements.txt
```

或直接安裝 requests：

```bash
pip install requests
```

## 使用方法

### 基本使用

直接運行腳本查看示例：

```bash
python ubike_scraper.py
```

### 自定義使用

```python
from ubike_scraper import UBikeScraper

# 創建爬蟲實例
scraper = UBikeScraper()

# 抓取新北市數據
ntp_data = scraper.fetch_new_taipei_data()

# 過濾特定區域（例如：板橋區）
banqiao_data = scraper.filter_by_area(ntp_data, "板橋區")

# 顯示摘要
scraper.print_summary(banqiao_data, limit=10)

# 保存為 JSON
scraper.save_to_json(banqiao_data, "output.json")

# 保存為 CSV
scraper.save_to_csv(banqiao_data, "output.csv")
```

### 抓取台北市數據

```python
# 抓取台北市數據
tpe_data = scraper.fetch_taipei_data()

# 過濾信義區
xinyi_data = scraper.filter_by_area(tpe_data, "信義區")
scraper.print_summary(xinyi_data)
```

## 數據欄位說明

抓取的數據包含以下欄位：

- **站名**: 站點名稱（已移除 "YouBike2.0_" 前綴）
- **區域**: 所在行政區
- **地址**: 站點地址
- **可借車輛**: 目前可借的車輛數量
- **可停空位**: 目前可停車的空位數量
- **總車位數**: 該站點的總車位數
- **狀態**: 營運狀態（營運中/暫停）
- **更新時間**: 數據最後更新時間
- **經度**: 站點經度座標
- **緯度**: 站點緯度座標

## API 來源

- **新北市**: https://data.ntpc.gov.tw/api/datasets/010e5b15-3823-4b20-b401-b1cf000550c5/json
- **台北市**: https://tcgbusfs.blob.core.windows.net/dotapp/youbike/v2/youbike_immediate.json

## 注意事項

- API 數據為即時資訊，建議不要過於頻繁請求
- 輸出的 CSV 文件使用 UTF-8-BOM 編碼，可在 Excel 中正常顯示中文
- 網絡請求設置了 10 秒超時時間

## 範例輸出

運行腳本後會生成以下文件：

- `banqiao_stations.json` - 板橋區站點 JSON 數據
- `banqiao_stations.csv` - 板橋區站點 CSV 數據
- `xinyi_stations.json` - 信義區站點 JSON 數據
- `xinyi_stations.csv` - 信義區站點 CSV 數據
- `yonghe_stations.json` - 永和區站點 JSON 數據
- `yonghe_stations.csv` - 永和區站點 CSV 數據
