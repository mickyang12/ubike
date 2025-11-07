"""
Fubon Stock Scraper Configuration
配置文件
"""

# 数据库配置
DB_CONFIG = {
    'server': 'localhost',      # 数据库服务器地址
    'database': 'StockData',    # 数据库名称
    'username': 'sa',           # 用户名
    'password': 'your_password', # 密码
    'driver': '{ODBC Driver 17 for SQL Server}',  # ODBC驱动
    'trusted_connection': 'no'  # 是否使用Windows身份验证 (yes/no)
}

# Fubon网站URL模板
URL_TEMPLATES = {
    'income_statement': 'https://fubon-ebrokerdj.fbs.com.tw/z/zc/zcq/zcq_{}.djhtm',  # 损益表
    'balance_sheet': 'https://fubon-ebrokerdj.fbs.com.tw/z/zc/zcp/zcpa/zcpa_{}.djhtm',  # 资产负债表
    'cash_flow': 'https://fubon-ebrokerdj.fbs.com.tw/z/zc/zc3/zc3_{}.djhtm',  # 现金流量表
    'financial_ratios': 'https://fubon-ebrokerdj.fbs.com.tw/z/zc/zcr/zcr_{}.djhtm'  # 财务比率
}

# 爬虫配置
SCRAPER_CONFIG = {
    'timeout': 30,              # 请求超时时间（秒）
    'retry_times': 3,           # 失败重试次数
    'retry_delay': 2,           # 重试间隔（秒）
    'headers': {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-TW,zh;q=0.9,en-US;q=0.8,en;q=0.7',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
    }
}

# 日志配置
LOG_CONFIG = {
    'level': 'INFO',            # DEBUG, INFO, WARNING, ERROR
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'filename': 'fubon_scraper.log'
}
