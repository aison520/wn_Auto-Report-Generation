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

def check_dim_tables():
    conn = create_connection()
    if conn is None:
        return
    
    cursor = conn.cursor()
    
    # 查看所有维度表
    print("查看dwd_inex schema下的所有维度表:")
    print("-" * 80)
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'dwd_inex' 
        AND table_name LIKE 'dim_%'
        ORDER BY table_name
    """)
    tables = cursor.fetchall()
    
    for table in tables:
        print(f"  - {table[0]}")
    
    print("\n" + "=" * 80)
    
    # 查看科室维度表
    print("\n查看科室维度表 (dim_business_unit) 的字段:")
    cursor.execute("""
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_schema = 'dwd_inex' 
        AND table_name = 'dim_business_unit'
        ORDER BY ordinal_position
    """)
    columns = cursor.fetchall()
    
    for col in columns:
        print(f"  - {col[0]} ({col[1]})")
    
    # 查看科室维度表的数据
    print("\n查看科室维度表的前5条数据:")
    cursor.execute("""
        SELECT * FROM dim_business_unit LIMIT 5
    """)
    results = cursor.fetchall()
    for row in results:
        print(f"  {row}")
    
    cursor.close()
    conn.close()
    print("\n数据库连接已关闭")

if __name__ == "__main__":
    check_dim_tables()
