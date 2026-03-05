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

def check_inp_register_table():
    conn = create_connection()
    if conn is None:
        return
    
    cursor = conn.cursor()
    
    print("检查fact_inp_register表结构:")
    cursor.execute("""
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_name = 'fact_inp_register' 
        ORDER BY ordinal_position
    """)
    columns = cursor.fetchall()
    
    print(f"共找到 {len(columns)} 个字段:")
    for col in columns[:30]:  # 只显示前30个字段
        print(f"  - {col[0]} ({col[1]})")
    if len(columns) > 30:
        print(f"  ... 还有 {len(columns) - 30} 个字段")
    
    print("\n查找科室相关字段:")
    cursor.execute("""
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_name = 'fact_inp_register' 
        AND (column_name LIKE '%dept%' OR column_name LIKE '%department%')
        ORDER BY ordinal_position
    """)
    dept_columns = cursor.fetchall()
    
    print(f"共找到 {len(dept_columns)} 个科室相关字段:")
    for col in dept_columns:
        print(f"  - {col[0]} ({col[1]})")
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    check_inp_register_table()
