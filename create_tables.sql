-- Fubon Stock Data Tables
-- 创建时间: 2025-11-07

-- 1. 财务报表（损益表）- Income Statement
CREATE TABLE IncomeStatement (
    id INT IDENTITY(1,1) PRIMARY KEY,
    stock_code NVARCHAR(10) NOT NULL,
    quarter NVARCHAR(10) NOT NULL,
    revenue DECIMAL(18, 2),              -- 营业收入
    cost DECIMAL(18, 2),                 -- 营业成本
    gross_profit DECIMAL(18, 2),         -- 营业毛利
    operating_expense DECIMAL(18, 2),    -- 营业费用
    operating_income DECIMAL(18, 2),     -- 营业利益
    non_operating_income DECIMAL(18, 2), -- 营业外收入
    pre_tax_income DECIMAL(18, 2),       -- 税前利益
    net_income DECIMAL(18, 2),           -- 净利益
    eps DECIMAL(10, 4),                  -- 每股收益
    created_at DATETIME DEFAULT GETDATE(),
    updated_at DATETIME DEFAULT GETDATE(),
    CONSTRAINT UK_IncomeStatement UNIQUE(stock_code, quarter)
);

-- 2. 资产负债表 - Balance Sheet
CREATE TABLE BalanceSheet (
    id INT IDENTITY(1,1) PRIMARY KEY,
    stock_code NVARCHAR(10) NOT NULL,
    quarter NVARCHAR(10) NOT NULL,
    current_assets DECIMAL(18, 2),       -- 流动资产
    non_current_assets DECIMAL(18, 2),   -- 非流动资产
    total_assets DECIMAL(18, 2),         -- 总资产
    current_liabilities DECIMAL(18, 2),  -- 流动负债
    non_current_liabilities DECIMAL(18, 2), -- 非流动负债
    total_liabilities DECIMAL(18, 2),    -- 总负债
    equity DECIMAL(18, 2),               -- 股东权益
    total_equity_liabilities DECIMAL(18, 2), -- 负债及权益总计
    created_at DATETIME DEFAULT GETDATE(),
    updated_at DATETIME DEFAULT GETDATE(),
    CONSTRAINT UK_BalanceSheet UNIQUE(stock_code, quarter)
);

-- 3. 现金流量表 - Cash Flow Statement
CREATE TABLE CashFlowStatement (
    id INT IDENTITY(1,1) PRIMARY KEY,
    stock_code NVARCHAR(10) NOT NULL,
    quarter NVARCHAR(10) NOT NULL,
    operating_cash_flow DECIMAL(18, 2),  -- 营业活动现金流
    investing_cash_flow DECIMAL(18, 2),  -- 投资活动现金流
    financing_cash_flow DECIMAL(18, 2),  -- 融资活动现金流
    net_cash_flow DECIMAL(18, 2),        -- 现金净变化
    beginning_cash DECIMAL(18, 2),       -- 期初现金余额
    ending_cash DECIMAL(18, 2),          -- 期末现金余额
    created_at DATETIME DEFAULT GETDATE(),
    updated_at DATETIME DEFAULT GETDATE(),
    CONSTRAINT UK_CashFlowStatement UNIQUE(stock_code, quarter)
);

-- 4. 财务比率分析 - Financial Ratios
CREATE TABLE FinancialRatios (
    id INT IDENTITY(1,1) PRIMARY KEY,
    stock_code NVARCHAR(10) NOT NULL,
    quarter NVARCHAR(10) NOT NULL,
    roa DECIMAL(10, 4),                  -- 资产回报率
    roe DECIMAL(10, 4),                  -- 股东权益回报率
    operating_margin DECIMAL(10, 4),     -- 营业利益率
    net_margin DECIMAL(10, 4),           -- 净利率
    eps DECIMAL(10, 4),                  -- 每股收益
    current_ratio DECIMAL(10, 4),        -- 流动比率
    debt_ratio DECIMAL(10, 4),           -- 负债比率
    asset_turnover DECIMAL(10, 4),       -- 资产周转率
    created_at DATETIME DEFAULT GETDATE(),
    updated_at DATETIME DEFAULT GETDATE(),
    CONSTRAINT UK_FinancialRatios UNIQUE(stock_code, quarter)
);

-- 5. 原始HTML数据表（用于备份和调试）
CREATE TABLE RawData (
    id INT IDENTITY(1,1) PRIMARY KEY,
    stock_code NVARCHAR(10) NOT NULL,
    data_type NVARCHAR(50) NOT NULL,     -- zcq/zc3/zcpa/zcr
    html_content NVARCHAR(MAX),
    scrape_time DATETIME DEFAULT GETDATE(),
    INDEX IX_RawData_StockCode (stock_code, data_type)
);

-- 索引优化
CREATE INDEX IX_IncomeStatement_StockCode ON IncomeStatement(stock_code);
CREATE INDEX IX_BalanceSheet_StockCode ON BalanceSheet(stock_code);
CREATE INDEX IX_CashFlowStatement_StockCode ON CashFlowStatement(stock_code);
CREATE INDEX IX_FinancialRatios_StockCode ON FinancialRatios(stock_code);
