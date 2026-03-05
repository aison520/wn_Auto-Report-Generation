import psycopg2

# 数据库连接参数
db_config = {
    'host': '172.16.7.196',
    'port': 5432,
    'database': 'base_dcp_inex',
    'user': 'postgres',
    'password': 'K%mi2c%oe5l'
}

try:
    # 连接数据库
    print("正在连接数据库...")
    conn = psycopg2.connect(**db_config)
    cursor = conn.cursor()
    
    # 检查inex schema是否存在
    print("\n检查inex schema是否存在:")
    cursor.execute("SELECT schema_name FROM information_schema.schemata WHERE schema_name = 'inex';")
    inex_schema = cursor.fetchone()
    print(f"inex schema存在: {inex_schema is not None}")
    
    # 如果inex schema存在，查看其中的表
    if inex_schema:
        print("\ninex schema中的表:")
        cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'inex';")
        tables = cursor.fetchall()
        if tables:
            for table in tables:
                print(f"  - {table[0]}")
        else:
            print("  inex schema中没有表")
    
    # 检查是否有其他可能的schema包含挂号相关表
    print("\n检查所有schema中的挂号相关表:")
    cursor.execute("SELECT table_schema, table_name FROM information_schema.tables WHERE table_name LIKE '%register%' OR table_name LIKE '%charge%' OR table_name LIKE '%encounter%';")
    register_tables = cursor.fetchall()
    if register_tables:
        for table in register_tables:
            print(f"  - {table[0]}.{table[1]}")
    else:
        print("  没有找到挂号相关表")
    
    # 关闭连接
    cursor.close()
    conn.close()
    
    print("\n数据库连接已关闭")
    
except Exception as e:
    print(f"错误: {str(e)}")
