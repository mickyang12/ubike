# 富邦证券股票数据爬虫

这是一个用于爬取富邦证券网站股票财务数据的Python程序，支持将数据存储到MS-SQL数据库。

## 功能特性

- 爬取富邦证券网站的股票财务数据
- 支持四种类型的财务报表：
  - 损益表 (Income Statement)
  - 资产负债表 (Balance Sheet)
  - 现金流量表 (Cash Flow Statement)
  - 财务比率分析 (Financial Ratios)
- 自动保存原始HTML数据
- 将结构化数据存储到MS-SQL数据库
- 支持手动输入股票代码
- 完整的错误处理和日志记录

## 系统要求

- Python 3.7+
- MS-SQL Server
- ODBC Driver 17 for SQL Server

## 安装步骤

### 1. 安装Python依赖

```bash
pip install -r requirements.txt
```

### 2. 安装ODBC驱动

#### Windows
从微软官网下载并安装 [ODBC Driver 17 for SQL Server](https://docs.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server)

#### Linux (Ubuntu/Debian)
```bash
curl https://packages.microsoft.com/keys/microsoft.asc | apt-key add -
curl https://packages.microsoft.com/config/ubuntu/20.04/prod.list > /etc/apt/sources.list.d/mssql-release.list
sudo apt-get update
sudo ACCEPT_EULA=Y apt-get install -y msodbcsql17
```

#### macOS
```bash
brew install msodbcsql17
```

### 3. 创建数据库

1. 在MS-SQL Server中创建数据库：
```sql
CREATE DATABASE StockData;
```

2. 执行表创建脚本：
```bash
# 在SQL Server Management Studio中执行 create_tables.sql
# 或使用命令行：
sqlcmd -S localhost -d StockData -i create_tables.sql
```

### 4. 配置数据库连接

编辑 `config.py` 文件，修改数据库连接参数：

```python
DB_CONFIG = {
    'server': 'localhost',      # 数据库服务器地址
    'database': 'StockData',    # 数据库名称
    'username': 'sa',           # 用户名
    'password': 'your_password', # 密码（修改为你的密码）
    'driver': '{ODBC Driver 17 for SQL Server}',
    'trusted_connection': 'no'  # 如使用Windows身份验证，改为'yes'
}
```

## 使用方法

### 运行程序

```bash
python fubon_scraper.py
```

### 使用示例

```
请输入股票代码（输入'q'退出）: 1101
# 程序开始爬取股票1101的数据

请输入股票代码（输入'q'退出）: 2330
# 程序开始爬取股票2330的数据

请输入股票代码（输入'q'退出）: q
# 退出程序
```

## 数据库表结构

### 1. IncomeStatement (损益表)
- stock_code: 股票代码
- quarter: 季度
- revenue: 营业收入
- cost: 营业成本
- gross_profit: 营业毛利
- operating_expense: 营业费用
- operating_income: 营业利益
- net_income: 净利益
- eps: 每股收益

### 2. BalanceSheet (资产负债表)
- stock_code: 股票代码
- quarter: 季度
- current_assets: 流动资产
- non_current_assets: 非流动资产
- total_assets: 总资产
- current_liabilities: 流动负债
- total_liabilities: 总负债
- equity: 股东权益

### 3. CashFlowStatement (现金流量表)
- stock_code: 股票代码
- quarter: 季度
- operating_cash_flow: 营业活动现金流
- investing_cash_flow: 投资活动现金流
- financing_cash_flow: 融资活动现金流
- beginning_cash: 期初现金
- ending_cash: 期末现金

### 4. FinancialRatios (财务比率)
- stock_code: 股票代码
- quarter: 季度
- roa: 资产回报率
- roe: 股东权益回报率
- operating_margin: 营业利益率
- net_margin: 净利率
- eps: 每股收益

### 5. RawData (原始数据备份)
- stock_code: 股票代码
- data_type: 数据类型
- html_content: HTML内容
- scrape_time: 爬取时间

## 日志文件

程序运行时会生成日志文件 `fubon_scraper.log`，记录所有操作和错误信息。

## 注意事项

1. 请遵守网站的robots.txt规则和使用条款
2. 建议设置合理的爬取间隔，避免对服务器造成过大压力
3. 确保数据库有足够的存储空间
4. 定期备份数据库
5. 台湾证券交易所的数据可能会有延迟

## 故障排除

### 连接数据库失败
- 检查SQL Server服务是否运行
- 验证config.py中的数据库连接参数
- 确认ODBC驱动已正确安装
- 检查防火墙设置

### 爬取数据失败
- 检查网络连接
- 确认股票代码是否正确
- 查看日志文件获取详细错误信息
- 网站可能暂时不可用，稍后重试

### 编码问题
- 程序已设置为使用Big5编码（台湾网站标准）
- 如遇到乱码，检查数据库的collation设置

## 开发者信息

- 版本: 1.0.0
- 创建日期: 2025-11-07

## 许可证

此项目仅供学习和研究使用。
