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

def check_outp_setl_dept_fields():
    conn = create_connection()
    if conn is None:
        return
    
    cursor = conn.cursor()
    
    print("查找fact_outp_setl_detail表中科室相关字段:")
    cursor.execute("""
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_name = 'fact_outp_setl_detail' 
        AND (column_name LIKE '%dept%' OR column_name LIKE '%department%')
        ORDER BY ordinal_position
    """)
    columns = cursor.fetchall()
    
    print(f"共找到 {len(columns)} 个字段:")
    for col in columns:
        print(f"  - {col[0]} ({col[1]})")
    
    print("\n查找与收费大项目相关的字段:")
    cursor.execute("""
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_name = 'fact_outp_setl_detail' 
        AND column_name LIKE '%chrg_item_category%'
        ORDER BY ordinal_position
    """)
    columns = cursor.fetchall()
    
    print(f"共找到 {len(columns)} 个字段:")
    for col in columns:
        print(f"  - {col[0]} ({col[1]})")
    
    print("\n查找与处方相关的字段:")
    cursor.execute("""
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_name = 'fact_outp_setl_detail' 
        AND column_name LIKE '%prescription%'
        ORDER BY ordinal_position
    """)
    columns = cursor.fetchall()
    
    print(f"共找到 {len(columns)} 个字段:")
    for col in columns:
        print(f"  - {col[0]} ({col[1]})")
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    check_outp_setl_dept_fields()
