import psycopg2

conn = psycopg2.connect(
    host='172.16.7.196',
    port=5432,
    database='base_dcp_inex',
    user='postgres',
    password='K%mi2c%oe5l'
)

cur = conn.cursor()

print('=== 检查医生ID在维度表中的存在情况 ===\n')

# 获取一个医生ID
cur.execute("""
    SELECT SCHEDULE_DOCT_ID 
    FROM DWD_INEX.FACT_OUTP_REGISTER 
    WHERE BUSINESS_PROCESS_NO = '2031' 
        AND BUSINESS_SET_NO = '2'  
        AND IS_DEL = 0 
        AND DIM_REGISTER_ACTION_ID = 203101
        AND DCDATE_ID BETWEEN '2025-01-01' AND '2025-09-05'
        AND SCHEDULE_DOCT_ID IS NOT NULL
    LIMIT 1
""")
row = cur.fetchone()
if row:
    doctor_id = row[0]
    print(f'测试医生ID: {doctor_id}\n')
    
    # 检查该医生ID是否在dim_employee表中存在
    cur.execute("""
        SELECT DIM_EMPLOYEE_ID, DIM_EMPLOYEE_NAME 
        FROM DWD_INEX.DIM_EMPLOYEE 
        WHERE DIM_EMPLOYEE_ID = %s
    """, (doctor_id,))
    emp_row = cur.fetchone()
    if emp_row:
        print(f'医生ID {doctor_id} 在DIM_EMPLOYEE表中存在:')
        print(f'  员工ID: {emp_row[0]}')
        print(f'  员工姓名: {emp_row[1]}')
    else:
        print(f'医生ID {doctor_id} 在DIM_EMPLOYEE表中不存在')
    
    print()
    
    # 查询该医生ID在事实表中的记录数
    cur.execute("""
        SELECT COUNT(*) 
        FROM DWD_INEX.FACT_OUTP_REGISTER 
        WHERE SCHEDULE_DOCT_ID = %s
    """, (doctor_id,))
    count = cur.fetchone()[0]
    print(f'该医生在事实表中的记录数: {count}')
    
    print()
    
    # 检查操作员ID在dim_employee表中是否存在
    cur.execute("""
        SELECT REGISTER_OPERATOR_ID 
        FROM DWD_INEX.FACT_OUTP_REGISTER 
        WHERE BUSINESS_PROCESS_NO = '2031' 
            AND BUSINESS_SET_NO = '2'  
            AND IS_DEL = 0 
            AND DIM_REGISTER_ACTION_ID = 203101
            AND DCDATE_ID BETWEEN '2025-01-01' AND '2025-09-05'
        LIMIT 1
    """)
    row = cur.fetchone()
    if row:
        operator_id = row[0]
        print(f'测试操作员ID: {operator_id}\n')
        
        cur.execute("""
            SELECT DIM_EMPLOYEE_ID, DIM_EMPLOYEE_NAME 
            FROM DWD_INEX.DIM_EMPLOYEE 
            WHERE DIM_EMPLOYEE_ID = %s
        """, (operator_id,))
        emp_row = cur.fetchone()
        if emp_row:
            print(f'操作员ID {operator_id} 在DIM_EMPLOYEE表中存在:')
            print(f'  员工ID: {emp_row[0]}')
            print(f'  员工姓名: {emp_row[1]}')
        else:
            print(f'操作员ID {operator_id} 在DIM_EMPLOYEE表中不存在')

print('\n=== 验证完成 ===')

conn.close()
