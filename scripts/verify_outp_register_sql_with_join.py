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

def verify_outp_register_sql_with_join():
    conn = create_connection()
    if conn is None:
        return
    
    cursor = conn.cursor()
    
    sql = """
    SELECT r.dcdate_at as 挂号日期, 
           COALESCE(bu.dim_business_unit_name, '未知科室') as 挂号科室, 
           COALESCE(emp.dim_employee_name, '未知医生') as 挂号医生, 
           COALESCE(op.dim_employee_name, '未知操作员') as 操作员, 
           COUNT(*) as 挂号人次 
    FROM fact_outp_register r
    LEFT JOIN dim_business_unit bu ON r.schedule_dept_id = bu.dim_business_unit_id
    LEFT JOIN dim_employee emp ON r.schedule_doct_id = emp.dim_employee_id
    LEFT JOIN dim_employee op ON r.register_operator_id = op.dim_employee_id
    GROUP BY r.dcdate_at, bu.dim_business_unit_name, emp.dim_employee_name, op.dim_employee_name
    ORDER BY r.dcdate_at DESC
    """
    
    print("执行SQL查询:")
    print(sql)
    print()
    
    try:
        cursor.execute(sql)
        results = cursor.fetchall()
        
        print(f"查询成功，共找到 {len(results)} 条记录")
        print()
        print("前10条记录:")
        print("-" * 100)
        print(f"{'挂号日期':<20}{'挂号科室':<20}{'挂号医生':<20}{'操作员':<20}{'挂号人次':<10}")
        print("-" * 100)
        
        for row in results[:10]:
            print(f"{str(row[0]):<20}{str(row[1]):<20}{str(row[2]):<20}{str(row[3]):<20}{str(row[4]):<10}")
        
        if len(results) > 10:
            print(f"... 还有 {len(results) - 10} 条记录")
        
    except Exception as e:
        print(f"执行SQL查询时出错: {str(e)}")
    
    cursor.close()
    conn.close()
    print("\n数据库连接已关闭")

if __name__ == "__main__":
    verify_outp_register_sql_with_join()
