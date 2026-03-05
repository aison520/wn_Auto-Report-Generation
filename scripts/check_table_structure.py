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
    
    # 查看fact_outp_register表的字段结构
    print("\n查看dwd_inex.fact_outp_register表的字段结构:")
    cursor.execute("SELECT column_name, data_type FROM information_schema.columns WHERE table_schema = 'dwd_inex' AND table_name = 'fact_outp_register';")
    columns = cursor.fetchall()
    for column in columns:
        print(f"  - {column[0]} ({column[1]})")
    
    # 查看相关维度表的字段结构
    print("\n查看dwd_inex.dim_business_unit表的字段结构:")
    cursor.execute("SELECT column_name, data_type FROM information_schema.columns WHERE table_schema = 'dwd_inex' AND table_name = 'dim_business_unit';")
    dept_columns = cursor.fetchall()
    for column in dept_columns:
        print(f"  - {column[0]} ({column[1]})")
    
    print("\n查看dwd_inex.dim_employee表的字段结构:")
    cursor.execute("SELECT column_name, data_type FROM information_schema.columns WHERE table_schema = 'dwd_inex' AND table_name = 'dim_employee';")
    emp_columns = cursor.fetchall()
    for column in emp_columns:
        print(f"  - {column[0]} ({column[1]})")
    
    # 关闭连接
    cursor.close()
    conn.close()
    
    print("\n数据库连接已关闭")
    
except Exception as e:
    print(f"错误: {str(e)}")
