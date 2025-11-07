"""
Fubon Stock Data Scraper
富邦证券股票数据爬虫
"""

import requests
import pyodbc
import logging
import time
from bs4 import BeautifulSoup
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG

# 配置日志
logging.basicConfig(
    level=getattr(logging, LOG_CONFIG['level']),
    format=LOG_CONFIG['format'],
    handlers=[
        logging.FileHandler(LOG_CONFIG['filename'], encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class DatabaseManager:
    """数据库管理类"""

    def __init__(self, config: Dict):
        self.config = config
        self.connection = None

    def connect(self) -> bool:
        """建立数据库连接"""
        try:
            if self.config['trusted_connection'].lower() == 'yes':
                conn_str = (
                    f"DRIVER={self.config['driver']};"
                    f"SERVER={self.config['server']};"
                    f"DATABASE={self.config['database']};"
                    f"Trusted_Connection=yes;"
                )
            else:
                conn_str = (
                    f"DRIVER={self.config['driver']};"
                    f"SERVER={self.config['server']};"
                    f"DATABASE={self.config['database']};"
                    f"UID={self.config['username']};"
                    f"PWD={self.config['password']};"
                )

            self.connection = pyodbc.connect(conn_str)
            logger.info("数据库连接成功")
            return True
        except Exception as e:
            logger.error(f"数据库连接失败: {e}")
            return False

    def disconnect(self):
        """关闭数据库连接"""
        if self.connection:
            self.connection.close()
            logger.info("数据库连接已关闭")

    def execute_query(self, query: str, params: Tuple = None) -> bool:
        """执行SQL查询"""
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            self.connection.commit()
            return True
        except Exception as e:
            logger.error(f"SQL执行失败: {e}")
            self.connection.rollback()
            return False

    def save_raw_data(self, stock_code: str, data_type: str, html_content: str):
        """保存原始HTML数据"""
        query = """
            INSERT INTO RawData (stock_code, data_type, html_content, scrape_time)
            VALUES (?, ?, ?, ?)
        """
        params = (stock_code, data_type, html_content, datetime.now())
        return self.execute_query(query, params)

    def upsert_income_statement(self, stock_code: str, data: Dict):
        """插入或更新损益表数据"""
        query = """
            MERGE INTO IncomeStatement AS target
            USING (SELECT ? AS stock_code, ? AS quarter) AS source
            ON (target.stock_code = source.stock_code AND target.quarter = source.quarter)
            WHEN MATCHED THEN
                UPDATE SET
                    revenue = ?, cost = ?, gross_profit = ?,
                    operating_expense = ?, operating_income = ?,
                    non_operating_income = ?, pre_tax_income = ?,
                    net_income = ?, eps = ?, updated_at = GETDATE()
            WHEN NOT MATCHED THEN
                INSERT (stock_code, quarter, revenue, cost, gross_profit,
                        operating_expense, operating_income, non_operating_income,
                        pre_tax_income, net_income, eps)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        params = (
            stock_code, data['quarter'],
            data.get('revenue'), data.get('cost'), data.get('gross_profit'),
            data.get('operating_expense'), data.get('operating_income'),
            data.get('non_operating_income'), data.get('pre_tax_income'),
            data.get('net_income'), data.get('eps'),
            stock_code, data['quarter'],
            data.get('revenue'), data.get('cost'), data.get('gross_profit'),
            data.get('operating_expense'), data.get('operating_income'),
            data.get('non_operating_income'), data.get('pre_tax_income'),
            data.get('net_income'), data.get('eps')
        )
        return self.execute_query(query, params)

    def upsert_balance_sheet(self, stock_code: str, data: Dict):
        """插入或更新资产负债表数据"""
        query = """
            MERGE INTO BalanceSheet AS target
            USING (SELECT ? AS stock_code, ? AS quarter) AS source
            ON (target.stock_code = source.stock_code AND target.quarter = source.quarter)
            WHEN MATCHED THEN
                UPDATE SET
                    current_assets = ?, non_current_assets = ?, total_assets = ?,
                    current_liabilities = ?, non_current_liabilities = ?,
                    total_liabilities = ?, equity = ?,
                    total_equity_liabilities = ?, updated_at = GETDATE()
            WHEN NOT MATCHED THEN
                INSERT (stock_code, quarter, current_assets, non_current_assets,
                        total_assets, current_liabilities, non_current_liabilities,
                        total_liabilities, equity, total_equity_liabilities)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        params = (
            stock_code, data['quarter'],
            data.get('current_assets'), data.get('non_current_assets'),
            data.get('total_assets'), data.get('current_liabilities'),
            data.get('non_current_liabilities'), data.get('total_liabilities'),
            data.get('equity'), data.get('total_equity_liabilities'),
            stock_code, data['quarter'],
            data.get('current_assets'), data.get('non_current_assets'),
            data.get('total_assets'), data.get('current_liabilities'),
            data.get('non_current_liabilities'), data.get('total_liabilities'),
            data.get('equity'), data.get('total_equity_liabilities')
        )
        return self.execute_query(query, params)

    def upsert_cash_flow(self, stock_code: str, data: Dict):
        """插入或更新现金流量表数据"""
        query = """
            MERGE INTO CashFlowStatement AS target
            USING (SELECT ? AS stock_code, ? AS quarter) AS source
            ON (target.stock_code = source.stock_code AND target.quarter = source.quarter)
            WHEN MATCHED THEN
                UPDATE SET
                    operating_cash_flow = ?, investing_cash_flow = ?,
                    financing_cash_flow = ?, net_cash_flow = ?,
                    beginning_cash = ?, ending_cash = ?, updated_at = GETDATE()
            WHEN NOT MATCHED THEN
                INSERT (stock_code, quarter, operating_cash_flow, investing_cash_flow,
                        financing_cash_flow, net_cash_flow, beginning_cash, ending_cash)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?);
        """
        params = (
            stock_code, data['quarter'],
            data.get('operating_cash_flow'), data.get('investing_cash_flow'),
            data.get('financing_cash_flow'), data.get('net_cash_flow'),
            data.get('beginning_cash'), data.get('ending_cash'),
            stock_code, data['quarter'],
            data.get('operating_cash_flow'), data.get('investing_cash_flow'),
            data.get('financing_cash_flow'), data.get('net_cash_flow'),
            data.get('beginning_cash'), data.get('ending_cash')
        )
        return self.execute_query(query, params)

    def upsert_financial_ratios(self, stock_code: str, data: Dict):
        """插入或更新财务比率数据"""
        query = """
            MERGE INTO FinancialRatios AS target
            USING (SELECT ? AS stock_code, ? AS quarter) AS source
            ON (target.stock_code = source.stock_code AND target.quarter = source.quarter)
            WHEN MATCHED THEN
                UPDATE SET
                    roa = ?, roe = ?, operating_margin = ?, net_margin = ?,
                    eps = ?, current_ratio = ?, debt_ratio = ?,
                    asset_turnover = ?, updated_at = GETDATE()
            WHEN NOT MATCHED THEN
                INSERT (stock_code, quarter, roa, roe, operating_margin,
                        net_margin, eps, current_ratio, debt_ratio, asset_turnover)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        params = (
            stock_code, data['quarter'],
            data.get('roa'), data.get('roe'), data.get('operating_margin'),
            data.get('net_margin'), data.get('eps'), data.get('current_ratio'),
            data.get('debt_ratio'), data.get('asset_turnover'),
            stock_code, data['quarter'],
            data.get('roa'), data.get('roe'), data.get('operating_margin'),
            data.get('net_margin'), data.get('eps'), data.get('current_ratio'),
            data.get('debt_ratio'), data.get('asset_turnover')
        )
        return self.execute_query(query, params)


class FubonScraper:
    """富邦证券数据爬虫类"""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(SCRAPER_CONFIG['headers'])

    def fetch_page(self, url: str) -> Optional[str]:
        """获取网页内容"""
        for attempt in range(SCRAPER_CONFIG['retry_times']):
            try:
                logger.info(f"正在获取: {url} (尝试 {attempt + 1}/{SCRAPER_CONFIG['retry_times']})")
                response = self.session.get(url, timeout=SCRAPER_CONFIG['timeout'])
                response.encoding = 'big5'  # 台湾网站通常使用Big5编码

                if response.status_code == 200:
                    logger.info(f"成功获取页面: {url}")
                    return response.text
                else:
                    logger.warning(f"HTTP状态码: {response.status_code}")

            except Exception as e:
                logger.error(f"获取页面失败: {e}")

            if attempt < SCRAPER_CONFIG['retry_times'] - 1:
                time.sleep(SCRAPER_CONFIG['retry_delay'])

        return None

    def parse_table(self, html: str) -> List[Dict]:
        """解析HTML表格数据"""
        try:
            soup = BeautifulSoup(html, 'html.parser')
            tables = soup.find_all('table')

            data_list = []

            for table in tables:
                # 提取表头
                headers = []
                header_row = table.find('tr')
                if header_row:
                    headers = [th.get_text(strip=True) for th in header_row.find_all(['th', 'td'])]

                # 提取数据行
                rows = table.find_all('tr')[1:]  # 跳过表头
                for row in rows:
                    cols = row.find_all('td')
                    if len(cols) > 0:
                        row_data = {}
                        for i, col in enumerate(cols):
                            if i < len(headers):
                                value = col.get_text(strip=True)
                                # 清理数值（移除逗号等）
                                if value and value.replace(',', '').replace('-', '').replace('.', '').isdigit():
                                    value = value.replace(',', '')
                                row_data[headers[i]] = value
                        data_list.append(row_data)

            return data_list

        except Exception as e:
            logger.error(f"解析表格失败: {e}")
            return []

    def scrape_stock_data(self, stock_code: str) -> Dict[str, str]:
        """爬取指定股票的所有数据"""
        results = {}

        for data_type, url_template in URL_TEMPLATES.items():
            url = url_template.format(stock_code)
            html = self.fetch_page(url)

            if html:
                results[data_type] = html
                logger.info(f"成功获取 {stock_code} 的 {data_type} 数据")
            else:
                logger.error(f"获取 {stock_code} 的 {data_type} 数据失败")
                results[data_type] = None

        return results


def main():
    """主函数"""
    logger.info("=" * 50)
    logger.info("富邦证券股票数据爬虫启动")
    logger.info("=" * 50)

    # 创建爬虫实例
    scraper = FubonScraper()

    # 创建数据库管理实例
    db = DatabaseManager(DB_CONFIG)

    # 连接数据库
    if not db.connect():
        logger.error("无法连接数据库，程序退出")
        return

    try:
        while True:
            stock_code = input("\n请输入股票代码（输入'q'退出）: ").strip()

            if stock_code.lower() == 'q':
                logger.info("用户选择退出")
                break

            if not stock_code:
                print("股票代码不能为空！")
                continue

            logger.info(f"开始爬取股票代码: {stock_code}")

            # 爬取数据
            data = scraper.scrape_stock_data(stock_code)

            # 保存原始数据到数据库
            for data_type, html in data.items():
                if html:
                    db.save_raw_data(stock_code, data_type, html)
                    logger.info(f"已保存 {data_type} 原始数据到数据库")

                    # 解析并保存结构化数据
                    parsed_data = scraper.parse_table(html)
                    if parsed_data:
                        logger.info(f"解析到 {len(parsed_data)} 条 {data_type} 数据")
                        # 这里可以根据实际需要调用相应的upsert方法
                        # 由于每个页面的表格结构不同，需要针对性解析
                    else:
                        logger.warning(f"{data_type} 数据解析结果为空")

            print(f"\n✓ 股票 {stock_code} 数据已爬取并保存")

    except KeyboardInterrupt:
        logger.info("程序被用户中断")
    except Exception as e:
        logger.error(f"程序异常: {e}")
    finally:
        db.disconnect()
        logger.info("程序结束")


if __name__ == "__main__":
    main()
