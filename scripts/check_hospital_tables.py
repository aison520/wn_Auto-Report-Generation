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

def check_hospital_tables():
    conn = create_connection()
    if conn is None:
        return
    
    cursor = conn.cursor()
    
    print("检查fact_inp_pat_action_log表结构:")
    cursor.execute("""
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_name = 'fact_inp_pat_action_log' 
        ORDER BY ordinal_position
    """)
    columns = cursor.fetchall()
    
    print(f"共找到 {len(columns)} 个字段:")
    for col in columns[:20]:  # 只显示前20个字段
        print(f"  - {col[0]} ({col[1]})")
    if len(columns) > 20:
        print(f"  ... 还有 {len(columns) - 20} 个字段")
    
    print("\n检查fact_inp_discharge表结构:")
    cursor.execute("""
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_name = 'fact_inp_discharge' 
        ORDER BY ordinal_position
    """)
    columns = cursor.fetchall()
    
    print(f"共找到 {len(columns)} 个字段:")
    for col in columns[:20]:  # 只显示前20个字段
        print(f"  - {col[0]} ({col[1]})")
    if len(columns) > 20:
        print(f"  ... 还有 {len(columns) - 20} 个字段")
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    check_hospital_tables()
