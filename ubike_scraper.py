#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YouBike 站點數據爬蟲
可以抓取台北市和新北市的YouBike站點即時資訊
"""

import requests
import json
from datetime import datetime
from typing import List, Dict, Optional
import csv


class UBikeScraper:
    """YouBike 數據爬蟲類"""

    # API 端點
    NEW_TAIPEI_API = "https://data.ntpc.gov.tw/api/datasets/010e5b15-3823-4b20-b401-b1cf000550c5/json?size=10000"
    TAIPEI_API = "https://tcgbusfs.blob.core.windows.net/dotapp/youbike/v2/youbike_immediate.json"

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def fetch_new_taipei_data(self) -> List[Dict]:
        """
        抓取新北市YouBike數據

        Returns:
            List[Dict]: 站點數據列表
        """
        try:
            response = self.session.get(self.NEW_TAIPEI_API, timeout=10)
            response.raise_for_status()
            data = response.json()
            print(f"成功獲取新北市數據，共 {len(data)} 個站點")
            return data
        except requests.exceptions.RequestException as e:
            print(f"獲取新北市數據失敗: {e}")
            return []

    def fetch_taipei_data(self) -> List[Dict]:
        """
        抓取台北市YouBike數據

        Returns:
            List[Dict]: 站點數據列表
        """
        try:
            response = self.session.get(self.TAIPEI_API, timeout=10)
            response.raise_for_status()
            data = response.json()
            print(f"成功獲取台北市數據，共 {len(data)} 個站點")
            return data
        except requests.exceptions.RequestException as e:
            print(f"獲取台北市數據失敗: {e}")
            return []

    def filter_by_area(self, data: List[Dict], area: str) -> List[Dict]:
        """
        根據區域過濾數據

        Args:
            data: 站點數據列表
            area: 區域名稱 (例如: "板橋區", "信義區", "永和區")

        Returns:
            List[Dict]: 過濾後的數據
        """
        filtered = [item for item in data if item.get('sarea') == area]
        print(f"過濾 {area} 的站點，共 {len(filtered)} 個")
        return filtered

    def format_station_data(self, station: Dict) -> Dict:
        """
        格式化單個站點數據

        Args:
            station: 原始站點數據

        Returns:
            Dict: 格式化後的數據
        """
        # 移除 "YouBike2.0_" 前綴
        station_name = station.get('sna', '').replace('YouBike2.0_', '')

        # 格式化更新時間
        mday = station.get('mday', '')
        if len(mday) == 14:  # 格式: YYYYMMDDHHMMSS
            formatted_time = f"{mday[0:4]}-{mday[4:6]}-{mday[6:8]} {mday[8:10]}:{mday[10:12]}:{mday[12:14]}"
        else:
            formatted_time = mday

        return {
            '站名': station_name,
            '區域': station.get('sarea', ''),
            '地址': station.get('ar', ''),
            '可借車輛': station.get('sbi', 0),
            '可停空位': station.get('bemp', 0),
            '總車位數': station.get('tot', 0),
            '狀態': '營運中' if station.get('act') == '1' else '暫停',
            '更新時間': formatted_time,
            '經度': station.get('lng', ''),
            '緯度': station.get('lat', '')
        }

    def save_to_json(self, data: List[Dict], filename: str):
        """
        將數據保存為JSON文件

        Args:
            data: 站點數據列表
            filename: 輸出文件名
        """
        formatted_data = [self.format_station_data(station) for station in data]

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(formatted_data, f, ensure_ascii=False, indent=2)

        print(f"數據已保存到 {filename}")

    def save_to_csv(self, data: List[Dict], filename: str):
        """
        將數據保存為CSV文件

        Args:
            data: 站點數據列表
            filename: 輸出文件名
        """
        if not data:
            print("沒有數據可保存")
            return

        formatted_data = [self.format_station_data(station) for station in data]

        with open(filename, 'w', encoding='utf-8-sig', newline='') as f:
            fieldnames = ['站名', '區域', '地址', '可借車輛', '可停空位', '總車位數', '狀態', '更新時間', '經度', '緯度']
            writer = csv.DictWriter(f, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(formatted_data)

        print(f"數據已保存到 {filename}")

    def print_summary(self, data: List[Dict], limit: int = 10):
        """
        打印數據摘要

        Args:
            data: 站點數據列表
            limit: 顯示的站點數量限制
        """
        if not data:
            print("沒有數據")
            return

        print(f"\n{'='*80}")
        print(f"站點摘要 (顯示前 {limit} 個)")
        print(f"{'='*80}")
        print(f"{'站名':<30} {'可借':<6} {'可停':<6} {'總數':<6} {'狀態':<8}")
        print(f"{'-'*80}")

        for station in data[:limit]:
            formatted = self.format_station_data(station)
            print(f"{formatted['站名']:<30} {formatted['可借車輛']:<6} {formatted['可停空位']:<6} "
                  f"{formatted['總車位數']:<6} {formatted['狀態']:<8}")

        print(f"{'='*80}\n")


def main():
    """主程序示例"""
    scraper = UBikeScraper()

    # 示例 1: 抓取新北市板橋區的數據
    print("\n=== 示例 1: 抓取新北市板橋區數據 ===")
    ntp_data = scraper.fetch_new_taipei_data()
    if ntp_data:
        banqiao_data = scraper.filter_by_area(ntp_data, "板橋區")
        scraper.print_summary(banqiao_data)
        scraper.save_to_json(banqiao_data, "banqiao_stations.json")
        scraper.save_to_csv(banqiao_data, "banqiao_stations.csv")

    # 示例 2: 抓取台北市信義區的數據
    print("\n=== 示例 2: 抓取台北市信義區數據 ===")
    tpe_data = scraper.fetch_taipei_data()
    if tpe_data:
        xinyi_data = scraper.filter_by_area(tpe_data, "信義區")
        scraper.print_summary(xinyi_data)
        scraper.save_to_json(xinyi_data, "xinyi_stations.json")
        scraper.save_to_csv(xinyi_data, "xinyi_stations.csv")

    # 示例 3: 抓取新北市永和區的數據
    print("\n=== 示例 3: 抓取新北市永和區數據 ===")
    if ntp_data:
        yonghe_data = scraper.filter_by_area(ntp_data, "永和區")
        scraper.print_summary(yonghe_data)
        scraper.save_to_json(yonghe_data, "yonghe_stations.json")
        scraper.save_to_csv(yonghe_data, "yonghe_stations.csv")


if __name__ == "__main__":
    main()
