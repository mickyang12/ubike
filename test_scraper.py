"""
测试爬虫功能（不连接数据库）
用于验证网页爬取和解析是否正常
"""

import requests
from bs4 import BeautifulSoup
from config import URL_TEMPLATES, SCRAPER_CONFIG

def test_fetch(stock_code='1101'):
    """测试获取网页"""
    print(f"测试爬取股票代码: {stock_code}")
    print("=" * 60)

    session = requests.Session()
    session.headers.update(SCRAPER_CONFIG['headers'])

    for data_type, url_template in URL_TEMPLATES.items():
        url = url_template.format(stock_code)
        print(f"\n[{data_type}]")
        print(f"URL: {url}")

        try:
            response = session.get(url, timeout=SCRAPER_CONFIG['timeout'])
            response.encoding = 'big5'

            if response.status_code == 200:
                print(f"✓ 状态码: {response.status_code}")
                print(f"✓ 内容长度: {len(response.text)} 字符")

                # 解析HTML
                soup = BeautifulSoup(response.text, 'html.parser')
                tables = soup.find_all('table')
                print(f"✓ 找到 {len(tables)} 个表格")

                # 显示第一个表格的前几行
                if tables:
                    print("\n表格预览:")
                    first_table = tables[0]
                    rows = first_table.find_all('tr')[:5]  # 只显示前5行
                    for i, row in enumerate(rows):
                        cols = [td.get_text(strip=True) for td in row.find_all(['th', 'td'])]
                        print(f"  行 {i+1}: {' | '.join(cols[:5])}")  # 只显示前5列

            else:
                print(f"✗ 状态码: {response.status_code}")

        except Exception as e:
            print(f"✗ 错误: {e}")

    print("\n" + "=" * 60)

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        stock_code = sys.argv[1]
    else:
        stock_code = input("请输入股票代码（默认1101）: ").strip() or '1101'

    test_fetch(stock_code)
