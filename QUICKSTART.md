# 快速入门指南

## 5分钟开始使用

### 第一步：安装依赖

```bash
pip install -r requirements.txt
```

### 第二步：配置数据库

编辑 `config.py`，修改数据库连接信息：

```python
DB_CONFIG = {
    'server': 'localhost',          # 你的SQL Server地址
    'database': 'StockData',        # 数据库名
    'username': 'sa',               # 用户名
    'password': 'YourPassword',     # 你的密码
    'driver': '{ODBC Driver 17 for SQL Server}',
    'trusted_connection': 'no'      # Windows认证设为'yes'
}
```

### 第三步：初始化数据库

```bash
python setup_database.py
```

这个脚本会自动：
- 创建数据库
- 创建所有必要的表
- 测试连接

### 第四步：测试爬虫（可选）

在不连接数据库的情况下测试爬虫：

```bash
python test_scraper.py
# 或指定股票代码
python test_scraper.py 2330
```

### 第五步：开始爬取数据

```bash
python fubon_scraper.py
```

按提示输入股票代码：
```
请输入股票代码（输入'q'退出）: 1101
✓ 股票 1101 数据已爬取并保存

请输入股票代码（输入'q'退出）: 2330
✓ 股票 2330 数据已爬取并保存

请输入股票代码（输入'q'退出）: q
```

## 常见股票代码

- **1101** - 台泥
- **2330** - 台积电
- **2317** - 鸿海
- **2454** - 联发科
- **2882** - 国泰金

## 查看数据

使用SQL查询爬取的数据：

```sql
-- 查看所有已爬取的股票
SELECT DISTINCT stock_code FROM RawData;

-- 查看某股票的损益表数据
SELECT * FROM IncomeStatement WHERE stock_code = '1101';

-- 查看某股票的财务比率
SELECT * FROM FinancialRatios WHERE stock_code = '1101';
```

## 故障排除

### 问题1: 找不到ODBC驱动

**错误信息**: `[Microsoft][ODBC Driver Manager] Data source name not found`

**解决方法**:
- 安装ODBC Driver 17 for SQL Server
- 或修改 `config.py` 中的 `driver` 参数为你已安装的驱动名称

### 问题2: 无法连接数据库

**检查清单**:
1. SQL Server服务是否运行？
2. 用户名和密码是否正确？
3. 数据库是否已创建？
4. 防火墙是否阻止连接？

### 问题3: 爬取失败

**可能原因**:
1. 网络连接问题
2. 股票代码不存在
3. 网站暂时不可用

**解决方法**:
- 检查网络连接
- 验证股票代码
- 查看 `fubon_scraper.log` 日志文件

## 下一步

- 查看 [README.md](README.md) 了解更多详细信息
- 修改 `config.py` 调整爬虫参数
- 查看日志文件 `fubon_scraper.log` 了解运行状态
