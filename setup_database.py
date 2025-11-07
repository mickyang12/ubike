"""
数据库初始化脚本
用于创建数据库和表结构
"""

import pyodbc
import sys
from config import DB_CONFIG

def create_database():
    """创建数据库"""
    try:
        # 连接到master数据库
        conn_str = (
            f"DRIVER={DB_CONFIG['driver']};"
            f"SERVER={DB_CONFIG['server']};"
            f"DATABASE=master;"
        )

        if DB_CONFIG['trusted_connection'].lower() == 'yes':
            conn_str += "Trusted_Connection=yes;"
        else:
            conn_str += f"UID={DB_CONFIG['username']};PWD={DB_CONFIG['password']};"

        conn = pyodbc.connect(conn_str)
        conn.autocommit = True
        cursor = conn.cursor()

        # 检查数据库是否存在
        cursor.execute(f"SELECT database_id FROM sys.databases WHERE Name = '{DB_CONFIG['database']}'")
        if cursor.fetchone():
            print(f"数据库 {DB_CONFIG['database']} 已存在")
            response = input("是否要删除并重新创建？(y/n): ")
            if response.lower() == 'y':
                cursor.execute(f"DROP DATABASE {DB_CONFIG['database']}")
                print(f"已删除数据库 {DB_CONFIG['database']}")
            else:
                print("跳过数据库创建")
                conn.close()
                return True

        # 创建数据库
        cursor.execute(f"CREATE DATABASE {DB_CONFIG['database']}")
        print(f"✓ 数据库 {DB_CONFIG['database']} 创建成功")

        conn.close()
        return True

    except Exception as e:
        print(f"✗ 创建数据库失败: {e}")
        return False

def create_tables():
    """创建表结构"""
    try:
        # 连接到目标数据库
        conn_str = (
            f"DRIVER={DB_CONFIG['driver']};"
            f"SERVER={DB_CONFIG['server']};"
            f"DATABASE={DB_CONFIG['database']};"
        )

        if DB_CONFIG['trusted_connection'].lower() == 'yes':
            conn_str += "Trusted_Connection=yes;"
        else:
            conn_str += f"UID={DB_CONFIG['username']};PWD={DB_CONFIG['password']};"

        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()

        # 读取SQL文件
        with open('create_tables.sql', 'r', encoding='utf-8') as f:
            sql_script = f.read()

        # 分割SQL语句（以GO或分号分隔）
        statements = []
        current_statement = []

        for line in sql_script.split('\n'):
            line = line.strip()
            if line.upper() == 'GO' or line == '':
                if current_statement:
                    statements.append('\n'.join(current_statement))
                    current_statement = []
            elif not line.startswith('--'):
                current_statement.append(line)

        if current_statement:
            statements.append('\n'.join(current_statement))

        # 执行每个语句
        for statement in statements:
            statement = statement.strip()
            if statement and not statement.startswith('--'):
                try:
                    cursor.execute(statement)
                    conn.commit()
                except Exception as e:
                    # 忽略已存在的对象错误
                    if 'already exists' not in str(e) and 'already an object' not in str(e):
                        print(f"警告: {e}")

        print("✓ 数据库表创建成功")

        # 验证表是否创建成功
        cursor.execute("""
            SELECT TABLE_NAME
            FROM INFORMATION_SCHEMA.TABLES
            WHERE TABLE_TYPE = 'BASE TABLE'
            ORDER BY TABLE_NAME
        """)

        tables = cursor.fetchall()
        print("\n已创建的表:")
        for table in tables:
            print(f"  - {table[0]}")

        conn.close()
        return True

    except Exception as e:
        print(f"✗ 创建表失败: {e}")
        return False

def test_connection():
    """测试数据库连接"""
    try:
        conn_str = (
            f"DRIVER={DB_CONFIG['driver']};"
            f"SERVER={DB_CONFIG['server']};"
            f"DATABASE={DB_CONFIG['database']};"
        )

        if DB_CONFIG['trusted_connection'].lower() == 'yes':
            conn_str += "Trusted_Connection=yes;"
        else:
            conn_str += f"UID={DB_CONFIG['username']};PWD={DB_CONFIG['password']};"

        conn = pyodbc.connect(conn_str)
        print(f"✓ 成功连接到数据库 {DB_CONFIG['database']}")
        conn.close()
        return True

    except Exception as e:
        print(f"✗ 连接数据库失败: {e}")
        return False

def main():
    print("=" * 60)
    print("富邦证券股票数据爬虫 - 数据库初始化工具")
    print("=" * 60)
    print()

    print("当前配置:")
    print(f"  服务器: {DB_CONFIG['server']}")
    print(f"  数据库: {DB_CONFIG['database']}")
    print(f"  驱动: {DB_CONFIG['driver']}")
    print()

    response = input("是否继续？(y/n): ")
    if response.lower() != 'y':
        print("取消操作")
        return

    print("\n步骤 1/3: 创建数据库...")
    if not create_database():
        print("初始化失败")
        sys.exit(1)

    print("\n步骤 2/3: 创建表结构...")
    if not create_tables():
        print("初始化失败")
        sys.exit(1)

    print("\n步骤 3/3: 测试连接...")
    if not test_connection():
        print("初始化失败")
        sys.exit(1)

    print("\n" + "=" * 60)
    print("✓ 数据库初始化完成！")
    print("=" * 60)
    print("\n现在可以运行 python fubon_scraper.py 开始爬取数据")

if __name__ == "__main__":
    main()
