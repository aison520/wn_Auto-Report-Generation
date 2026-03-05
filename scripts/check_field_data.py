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

def check_field_data():
    conn = create_connection()
    if conn is None:
        return
    
    cursor = conn.cursor()
    
    # 检查各字段的数据情况
    print("检查fact_outp_register表中关键字段的数据情况:")
    print("-" * 80)
    
    fields_to_check = [
        ('schedule_dept_name', '挂号科室'),
        ('schedule_doct_name', '挂号医生'),
        ('register_operator_name', '挂号操作员'),
        ('schedule_dept_id', '科室ID'),
        ('schedule_doct_id', '医生ID'),
        ('register_operator_id', '操作员ID')
    ]
    
    for field, description in fields_to_check:
        cursor.execute(f"""
            SELECT COUNT(*) as total, 
                   COUNT({field}) as not_null_count,
                   COUNT(DISTINCT {field}) as distinct_count
            FROM fact_outp_register
        """)
        result = cursor.fetchone()
        print(f"{description} ({field}):")
        print(f"  总记录数: {result[0]}")
        print(f"  非空记录数: {result[1]}")
        print(f"  去重后的记录数: {result[2]}")
        print()
    
    # 查看一些有数据的记录
    print("查看前10条有科室信息的记录:")
    print("-" * 100)
    cursor.execute("""
        SELECT dcdate_at, schedule_dept_name, schedule_doct_name, register_operator_name, outp_register_cnt
        FROM fact_outp_register
        WHERE schedule_dept_name IS NOT NULL
        LIMIT 10
    """)
    results = cursor.fetchall()
    
    for row in results:
        print(f"日期: {row[0]}, 科室: {row[1]}, 医生: {row[2]}, 操作员: {row[3]}, 人次: {row[4]}")
    
    cursor.close()
    conn.close()
    print("\n数据库连接已关闭")

if __name__ == "__main__":
    check_field_data()
