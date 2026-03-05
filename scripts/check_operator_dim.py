import psycopg2
from psycopg2 import OperationalError

def create_connection():
    conn = None
    try:
        conn = psycopg2.connect(
            host="172.16.7.196",
            port=5432,
            database="base_dcp_inex",
            user="postgres",
            password="K%mi2c%oe5l",
            options="-c search_path=dwd_inex"
        )
        print("成功连接到数据库")
    except OperationalError as e:
        print(f"连接错误: '{e}'")
    return conn

def check_operator_tables():
    conn = create_connection()
    if conn is None:
        return
    
    cursor = conn.cursor()
    
    print("查找操作员相关的维度表:")
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'dwd_inex' 
        AND (table_name LIKE '%employee%' OR table_name LIKE '%operator%')
        ORDER BY table_name
    """)
    tables = cursor.fetchall()
    
    print(f"共找到 {len(tables)} 个表:")
    for table in tables:
        print(f"  - {table[0]}")
    
    print("\n检查fact_outp_register表中操作员相关字段:")
    cursor.execute("""
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_name = 'fact_outp_register' 
        AND column_name LIKE '%operator%' 
        ORDER BY ordinal_position
    """)
    columns = cursor.fetchall()
    
    print(f"共找到 {len(columns)} 个字段:")
    for col in columns:
        print(f"  - {col[0]} ({col[1]})")
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    check_operator_tables()
