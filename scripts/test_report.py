import psycopg2
import sys

# 数据库连接参数
db_config = {
    'host': '172.16.7.196',
    'port': 5432,
    'database': 'base_dcp_inex',
    'user': 'postgres',
    'password': 'K%mi2c%oe5l'
}

# 读取SQL文件
with open('report.sql', 'r', encoding='utf-8') as f:
    sql_query = f.read()

try:
    # 连接数据库
    print("正在连接数据库...")
    conn = psycopg2.connect(**db_config)
    cursor = conn.cursor()
    
    # 测试表是否存在
    print("测试表结构...")
    cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'dwd_inex' AND table_name = 'fact_outp_register';")
    fact_table = cursor.fetchone()
    
    cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'dwd_inex' AND table_name = 'dim_business_unit';")
    dept_table = cursor.fetchone()
    
    cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'dwd_inex' AND table_name = 'dim_employee';")
    emp_table = cursor.fetchone()
    
    print(f"fact_outp_register表存在: {fact_table is not None}")
    print(f"dim_business_unit表存在: {dept_table is not None}")
    print(f"dim_employee表存在: {emp_table is not None}")
    
    # 执行SQL查询（限制返回行数以测试语法）
    print("测试SQL语法...")
    test_sql = sql_query.replace('ORDER BY INX_1.inex_val DESC', 'ORDER BY INX_1.inex_val DESC LIMIT 5')
    cursor.execute(test_sql)
    
    # 获取结果
    columns = [desc[0] for desc in cursor.description]
    rows = cursor.fetchall()
    
    print("\n查询结果列:")
    print(columns)
    
    print("\n查询结果前5行:")
    for row in rows:
        print(row)
    
    print("\nSQL执行成功！")
    
    # 关闭连接
    cursor.close()
    conn.close()
    
    print("\n数据库连接已关闭")
    
    # 写入验证结果
    with open('report_validation.txt', 'w', encoding='utf-8') as f:
        f.write("报表SQL验证结果\n")
        f.write("================\n")
        f.write(f"fact_outp_register表存在: {fact_table is not None}\n")
        f.write(f"dim_business_unit表存在: {dept_table is not None}\n")
        f.write(f"dim_employee表存在: {emp_table is not None}\n")
        f.write("SQL语法: 正确\n")
        f.write(f"返回列数: {len(columns)}\n")
        f.write(f"返回行数: {len(rows)}\n")
        f.write("验证状态: 通过\n")
        
    print("\n验证结果已保存到 report_validation.txt")
    
except Exception as e:
    print(f"错误: {str(e)}")
    
    # 写入错误信息
    with open('report_validation.txt', 'w', encoding='utf-8') as f:
        f.write("报表SQL验证结果\n")
        f.write("================\n")
        f.write(f"错误信息: {str(e)}\n")
        f.write("验证状态: 失败\n")
    
    sys.exit(1)
