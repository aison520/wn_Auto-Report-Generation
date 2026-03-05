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
    
    # 查看所有schema
    print("\n查看所有schema:")
    cursor.execute("SELECT schema_name FROM information_schema.schemata;")
    schemas = cursor.fetchall()
    for schema in schemas:
        print(schema[0])
    
    # 查看每个schema中的表
    for schema in schemas:
        schema_name = schema[0]
        if schema_name not in ['information_schema', 'pg_catalog']:
            print(f"\n查看{schema_name} schema中的表:")
            cursor.execute(f"SELECT table_name FROM information_schema.tables WHERE table_schema = '{schema_name}';")
            tables = cursor.fetchall()
            for table in tables:
                print(f"  - {table[0]}")
    
    # 关闭连接
    cursor.close()
    conn.close()
    
    print("\n数据库连接已关闭")
    
except Exception as e:
    print(f"错误: {str(e)}")
