import psycopg2

conn = psycopg2.connect(
    host='172.16.7.196',
    port=5432,
    database='base_dcp_inex',
    user='postgres',
    password='K%mi2c%oe5l'
)

cur = conn.cursor()

print('=== 查询实际数据范围 ===\n')

# 查询最早和最晚的挂号日期
cur.execute("""
    SELECT 
        MIN(DCDATE_ID) AS MIN_DATE,
        MAX(DCDATE_ID) AS MAX_DATE,
        COUNT(*) AS TOTAL_COUNT
    FROM DWD_INEX.FACT_OUTP_REGISTER 
    WHERE BUSINESS_PROCESS_NO = '2031' 
        AND BUSINESS_SET_NO = '2'  
        AND IS_DEL = 0 
        AND DIM_REGISTER_ACTION_ID = 203101
""")
row = cur.fetchone()
print(f'数据日期范围: {row[0]} 至 {row[1]}')
print(f'总记录数: {row[2]}\n')

# 查询最近有数据的日期
cur.execute("""
    SELECT DCDATE_ID, COUNT(*) 
    FROM DWD_INEX.FACT_OUTP_REGISTER 
    WHERE BUSINESS_PROCESS_NO = '2031' 
        AND BUSINESS_SET_NO = '2'  
        AND IS_DEL = 0 
        AND DIM_REGISTER_ACTION_ID = 203101
    GROUP BY DCDATE_ID 
    ORDER BY DCDATE_ID DESC
    LIMIT 10
""")
print('最近10个有数据的日期:')
for row in cur.fetchall():
    print(f'  日期: {row[0]}, 挂号人次: {row[1]}')
print()

# 使用实际有数据的时间范围重新验证
if row[0]:
    recent_date = row[0]
    start_date = '2025-01-01'  # 使用一个较早的日期
    print(f'使用实际数据范围验证: {start_date} 至 {recent_date}\n')
    
    # 验证总挂号人次
    cur.execute("""
        SELECT COUNT(*) 
        FROM DWD_INEX.FACT_OUTP_REGISTER 
        WHERE DCDATE_ID BETWEEN %s AND %s 
            AND BUSINESS_PROCESS_NO = '2031' 
            AND BUSINESS_SET_NO = '2'  
            AND IS_DEL = 0 
            AND DIM_REGISTER_ACTION_ID = 203101
    """, (start_date, recent_date))
    total = cur.fetchone()[0]
    print(f'总挂号人次: {total}\n')
    
    # 执行完整报表SQL
    print('执行完整报表SQL（前10条）:')
    cur.execute("""
        SELECT 
            INX_1.SCHEDULE_DEPT_ID AS IDM_DEPT_ID,
            INX_2.DIM_BUSINESS_UNIT_NAME AS IDM_DEPT_VAL,
            INX_1.SCHEDULE_DOCT_ID AS IDM_DOCTOR_ID,
            INX_3.DIM_EMPLOYEE_NAME AS IDM_DOCTOR_VAL,
            INX_1.REGISTER_OPERATOR_ID AS IDM_OPERATOR_ID,
            INX_4.DIM_EMPLOYEE_NAME AS IDM_OPERATOR_VAL,
            INX_1.DCDATE_ID AS IDM_DATE_VAL,
            INX_1.INEX_VAL AS INEX_VAL 
        FROM (
            SELECT 
                INX_1.SCHEDULE_DEPT_ID,
                INX_1.SCHEDULE_DOCT_ID,
                INX_1.REGISTER_OPERATOR_ID,
                INX_1.DCDATE_ID,
                COUNT(INX_1.OUTP_ENCOUNTER_ID) AS INEX_VAL 
            FROM DWD_INEX.FACT_OUTP_REGISTER INX_1 
            WHERE INX_1.DCDATE_ID BETWEEN %s AND %s 
                AND INX_1.BUSINESS_PROCESS_NO = '2031' 
                AND INX_1.BUSINESS_SET_NO = '2'  
                AND INX_1.IS_DEL = 0 
                AND INX_1.DIM_REGISTER_ACTION_ID = 203101 
            GROUP BY 
                INX_1.SCHEDULE_DEPT_ID,
                INX_1.SCHEDULE_DOCT_ID,
                INX_1.REGISTER_OPERATOR_ID,
                INX_1.DCDATE_ID
        ) AS INX_1 
        LEFT JOIN DWD_INEX.DIM_BUSINESS_UNIT INX_2 
            ON INX_2.DIM_BUSINESS_UNIT_ID = INX_1.SCHEDULE_DEPT_ID 
            AND INX_2.IS_DEL = 0
        LEFT JOIN DWD_INEX.DIM_EMPLOYEE INX_3 
            ON INX_3.DIM_EMPLOYEE_ID = INX_1.SCHEDULE_DOCT_ID 
            AND INX_3.IS_DEL = 0
        LEFT JOIN DWD_INEX.DIM_EMPLOYEE INX_4 
            ON INX_4.DIM_EMPLOYEE_ID = INX_1.REGISTER_OPERATOR_ID 
            AND INX_4.IS_DEL = 0
        ORDER BY INX_1.INEX_VAL DESC
        LIMIT 10
    """, (start_date, recent_date))
    
    columns = [desc[0] for desc in cur.description]
    print('   '.join([col[:12] for col in columns]))
    print('-' * 100)
    for row in cur.fetchall():
        print('   '.join([str(val)[:12] if val is not None else 'NULL' for val in row]))

print('\n=== 验证完成 ===')

conn.close()
