import psycopg2

conn = psycopg2.connect(
    host='172.16.7.196',
    port=5432,
    database='base_dcp_inex',
    user='postgres',
    password='K%mi2c%oe5l'
)

cur = conn.cursor()

print('=== 验证挂号报表SQL ===\n')

# 验证1：检查总挂号人次
cur.execute("""
    SELECT COUNT(*) 
    FROM DWD_INEX.FACT_OUTP_REGISTER 
    WHERE DCDATE_ID BETWEEN '2026-02-17' AND '2026-02-24' 
        AND BUSINESS_PROCESS_NO = '2031' 
        AND BUSINESS_SET_NO = '2'  
        AND IS_DEL = 0 
        AND DIM_REGISTER_ACTION_ID = 203101
""")
total = cur.fetchone()[0]
print(f'1. 总挂号人次: {total}\n')

# 验证2：检查科室维度数据
cur.execute("""
    SELECT SCHEDULE_DEPT_ID, COUNT(*) 
    FROM DWD_INEX.FACT_OUTP_REGISTER 
    WHERE DCDATE_ID BETWEEN '2026-02-17' AND '2026-02-24' 
        AND BUSINESS_PROCESS_NO = '2031' 
        AND BUSINESS_SET_NO = '2'  
        AND IS_DEL = 0 
        AND DIM_REGISTER_ACTION_ID = 203101
    GROUP BY SCHEDULE_DEPT_ID 
    LIMIT 5
""")
print('2. 科室挂号统计（前5条）:')
for row in cur.fetchall():
    print(f'   科室ID: {row[0]}, 挂号人次: {row[1]}')
print()

# 验证3：检查医生维度数据
cur.execute("""
    SELECT SCHEDULE_DOCT_ID, COUNT(*) 
    FROM DWD_INEX.FACT_OUTP_REGISTER 
    WHERE DCDATE_ID BETWEEN '2026-02-17' AND '2026-02-24' 
        AND BUSINESS_PROCESS_NO = '2031' 
        AND BUSINESS_SET_NO = '2'  
        AND IS_DEL = 0 
        AND DIM_REGISTER_ACTION_ID = 203101
    GROUP BY SCHEDULE_DOCT_ID 
    LIMIT 5
""")
print('3. 医生挂号统计（前5条）:')
for row in cur.fetchall():
    print(f'   医生ID: {row[0]}, 挂号人次: {row[1]}')
print()

# 验证4：检查操作员维度数据
cur.execute("""
    SELECT REGISTER_OPERATOR_ID, COUNT(*) 
    FROM DWD_INEX.FACT_OUTP_REGISTER 
    WHERE DCDATE_ID BETWEEN '2026-02-17' AND '2026-02-24' 
        AND BUSINESS_PROCESS_NO = '2031' 
        AND BUSINESS_SET_NO = '2'  
        AND IS_DEL = 0 
        AND DIM_REGISTER_ACTION_ID = 203101
    GROUP BY REGISTER_OPERATOR_ID 
    LIMIT 5
""")
print('4. 操作员挂号统计（前5条）:')
for row in cur.fetchall():
    print(f'   操作员ID: {row[0]}, 挂号人次: {row[1]}')
print()

# 验证5：检查日期维度数据
cur.execute("""
    SELECT DCDATE_ID, COUNT(*) 
    FROM DWD_INEX.FACT_OUTP_REGISTER 
    WHERE DCDATE_ID BETWEEN '2026-02-17' AND '2026-02-24' 
        AND BUSINESS_PROCESS_NO = '2031' 
        AND BUSINESS_SET_NO = '2'  
        AND IS_DEL = 0 
        AND DIM_REGISTER_ACTION_ID = 203101
    GROUP BY DCDATE_ID 
    ORDER BY DCDATE_ID
""")
print('5. 日期挂号统计:')
for row in cur.fetchall():
    print(f'   日期: {row[0]}, 挂号人次: {row[1]}')
print()

# 验证6：执行完整报表SQL
print('6. 执行完整报表SQL（前10条）:')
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
        WHERE INX_1.DCDATE_ID BETWEEN '2026-02-17' AND '2026-02-24' 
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
""")

columns = [desc[0] for desc in cur.description]
print('   '.join([col[:12] for col in columns]))
print('-' * 100)
for row in cur.fetchall():
    print('   '.join([str(val)[:12] if val is not None else 'NULL' for val in row]))

print('\n=== 验证完成 ===')

conn.close()
