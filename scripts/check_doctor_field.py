import psycopg2

conn = psycopg2.connect(
    host='172.16.7.196',
    port=5432,
    database='base_dcp_inex',
    user='postgres',
    password='K%mi2c%oe5l'
)

cur = conn.cursor()

print('=== 检查医生字段数据 ===\n')

# 检查SCHEDULE_DOCT_ID字段是否有数据
cur.execute("""
    SELECT 
        COUNT(*) AS TOTAL_COUNT,
        COUNT(SCHEDULE_DOCT_ID) AS HAS_DOCTOR_COUNT,
        COUNT(REGISTER_OPERATOR_ID) AS HAS_OPERATOR_COUNT
    FROM DWD_INEX.FACT_OUTP_REGISTER 
    WHERE BUSINESS_PROCESS_NO = '2031' 
        AND BUSINESS_SET_NO = '2'  
        AND IS_DEL = 0 
        AND DIM_REGISTER_ACTION_ID = 203101
        AND DCDATE_ID BETWEEN '2025-01-01' AND '2025-09-05'
""")
row = cur.fetchone()
print(f'总记录数: {row[0]}')
print(f'有医生ID的记录数: {row[1]}')
print(f'有操作员ID的记录数: {row[2]}\n')

# 查询有医生ID的记录
cur.execute("""
    SELECT SCHEDULE_DOCT_ID, SCHEDULE_DOCT_NAME, COUNT(*) 
    FROM DWD_INEX.FACT_OUTP_REGISTER 
    WHERE BUSINESS_PROCESS_NO = '2031' 
        AND BUSINESS_SET_NO = '2'  
        AND IS_DEL = 0 
        AND DIM_REGISTER_ACTION_ID = 203101
        AND DCDATE_ID BETWEEN '2025-01-01' AND '2025-09-05'
        AND SCHEDULE_DOCT_ID IS NOT NULL
    GROUP BY SCHEDULE_DOCT_ID, SCHEDULE_DOCT_NAME
    LIMIT 10
""")
print('有医生ID的记录（前10条）:')
for row in cur.fetchall():
    print(f'  医生ID: {row[0]}, 医生姓名: {row[1]}, 挂号人次: {row[2]}')
print()

# 查询有操作员ID的记录
cur.execute("""
    SELECT REGISTER_OPERATOR_ID, REGISTER_OPERATOR_NAME, COUNT(*) 
    FROM DWD_INEX.FACT_OUTP_REGISTER 
    WHERE BUSINESS_PROCESS_NO = '2031' 
        AND BUSINESS_SET_NO = '2'  
        AND IS_DEL = 0 
        AND DIM_REGISTER_ACTION_ID = 203101
        AND DCDATE_ID BETWEEN '2025-01-01' AND '2025-09-05'
        AND REGISTER_OPERATOR_ID IS NOT NULL
    GROUP BY REGISTER_OPERATOR_ID, REGISTER_OPERATOR_NAME
    LIMIT 10
""")
print('有操作员ID的记录（前10条）:')
for row in cur.fetchall():
    print(f'  操作员ID: {row[0]}, 操作员姓名: {row[1]}, 挂号人次: {row[2]}')
print()

# 检查是否有其他医生相关字段
cur.execute("""
    SELECT column_name 
    FROM information_schema.columns
    WHERE table_schema = 'dwd_inex'
        AND table_name = 'fact_outp_register'
        AND (column_name LIKE '%DOCT%' OR column_name LIKE '%DOCTOR%')
    ORDER BY column_name
""")
print('医生相关字段:')
for row in cur.fetchall():
    print(f'  {row[0]}')
print()

conn.close()
