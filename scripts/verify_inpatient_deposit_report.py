import psycopg2
from datetime import datetime

db_config = {
    'host': '172.16.7.196',
    'port': 5432,
    'database': 'base_dcp_inex',
    'user': 'postgres',
    'password': 'K%mi2c%oe5l',
    'options': '-c search_path=dwd_inex'
}

sql = """
WITH 
prepayment AS (
    SELECT 
        inpat_encounter_id,
        SUM(txn_amount) AS total_prepayment
    FROM fact_inp_account_tran 
    WHERE is_del = 0 
        AND dim_txn_type_id = 307261
    GROUP BY inpat_encounter_id
),
bill_fee AS (
    SELECT 
        encounter_id,
        SUM(retail_amount) AS total_fee
    FROM fact_inp_bill_detail 
    WHERE is_del = 0
    GROUP BY encounter_id
),
insurance_reim AS (
    SELECT 
        encounter_id,
        SUM(insur_reim_amount) AS reimbursement_amount
    FROM fact_inp_bill_detail 
    WHERE is_del = 0
    GROUP BY encounter_id
),
insur_type AS (
    SELECT DISTINCT ON (encounter_id)
        encounter_id,
        insur_type_desc
    FROM fact_inp_settlement 
    WHERE is_del = 0
    ORDER BY encounter_id, settled_at DESC NULLS LAST
),
inpatient_base AS (
    SELECT 
        t1.inpat_encounter_id,
        t1.imrn,
        t1.full_name,
        t1.inp_register_at,
        t1.admitted_to_ward_at,
        t1.discharged_from_ward_at,
        t1.current_dept_id,
        t1.current_dept_name,
        t1.current_ward_id,
        t1.current_ward_name,
        t2.gender_desc,
        t2.full_age,
        CASE 
            WHEN t1.discharged_from_ward_at IS NOT NULL AND t1.admitted_to_ward_at IS NOT NULL 
            THEN (t1.discharged_from_ward_at::date - t1.admitted_to_ward_at::date) + 1
            WHEN t1.admitted_to_ward_at IS NOT NULL 
            THEN (CURRENT_DATE - t1.admitted_to_ward_at::date) + 1
            ELSE NULL
        END AS hospital_days
    FROM fact_inp_encounter t1
    LEFT JOIN dim_inp_encounter_ext t2 
        ON t2.dim_inp_encounter_ext_id = t1.dim_inp_encounter_ext_id 
        AND t2.is_del = 0
    WHERE t1.is_del = 0
        AND t1.dim_inpat_status_id NOT IN (
            SELECT dim_inpat_status_id 
            FROM dim_inpat_status 
            WHERE dim_inpat_status_name IN ('已出院', '已结算')
        )
),
detail_data AS (
    SELECT 
        t1.imrn AS "住院号",
        t1.full_name AS "患者",
        t1.gender_desc AS "性别",
        t1.full_age AS "年龄",
        COALESCE(t2.insur_type_desc, '自费') AS "医保类型",
        t1.inp_register_at AS "入院登记日期",
        t1.admitted_to_ward_at AS "入区日期",
        t1.discharged_from_ward_at AS "出区日期",
        t1.hospital_days AS "住院天数",
        COALESCE(t3.total_prepayment, 0) AS "累计预交金",
        COALESCE(t4.total_fee, 0) AS "总金额",
        COALESCE(t5.reimbursement_amount, 0) AS "医保报销金额",
        COALESCE(t3.total_prepayment, 0) - COALESCE(t4.total_fee, 0) AS "预交金余额",
        t1.current_dept_name AS "所在科室",
        1 AS sort_order
    FROM inpatient_base t1
    LEFT JOIN insur_type t2 ON t2.encounter_id = t1.inpat_encounter_id
    LEFT JOIN prepayment t3 ON t3.inpat_encounter_id = t1.inpat_encounter_id
    LEFT JOIN bill_fee t4 ON t4.encounter_id = t1.inpat_encounter_id
    LEFT JOIN insurance_reim t5 ON t5.encounter_id = t1.inpat_encounter_id
),
total_data AS (
    SELECT 
        '合计' AS "住院号",
        '' AS "患者",
        '' AS "性别",
        NULL::varchar AS "年龄",
        '' AS "医保类型",
        NULL::timestamp AS "入院登记日期",
        NULL::timestamp AS "入区日期",
        NULL::timestamp AS "出区日期",
        NULL::integer AS "住院天数",
        SUM("累计预交金") AS "累计预交金",
        SUM("总金额") AS "总金额",
        SUM("医保报销金额") AS "医保报销金额",
        SUM("预交金余额") AS "预交金余额",
        '' AS "所在科室",
        2 AS sort_order
    FROM detail_data
)

SELECT 
    "住院号", "患者", "性别", "年龄", "医保类型", 
    "入院登记日期", "入区日期", "出区日期", "住院天数",
    "累计预交金", "总金额", "医保报销金额", "预交金余额", "所在科室"
FROM (
    SELECT * FROM detail_data
    UNION ALL
    SELECT * FROM total_data
) combined
ORDER BY sort_order, "预交金余额" ASC
LIMIT 10;
"""

try:
    print("正在连接数据库...")
    conn = psycopg2.connect(**db_config)
    cursor = conn.cursor()
    
    print("正在执行SQL查询...")
    start_time = datetime.now()
    cursor.execute(sql)
    rows = cursor.fetchall()
    end_time = datetime.now()
    
    print(f"\n✅ SQL执行成功！")
    print(f"⏱️  执行时间: {(end_time - start_time).total_seconds():.2f} 秒")
    print(f"📊 返回记录数: {len(rows)} 条\n")
    
    if rows:
        print("=" * 120)
        print(f"{'住院号':<15} {'患者':<10} {'性别':<6} {'年龄':<8} {'医保类型':<15} {'累计预交金':>12} {'总金额':>12} {'医保报销金额':>12} {'预交金余额':>12} {'所在科室':<20}")
        print("=" * 120)
        for row in rows:
            print(f"{str(row[0]):<15} {str(row[1]):<10} {str(row[2]):<6} {str(row[3]):<8} {str(row[4]):<15} {row[9]:>12,.2f} {row[10]:>12,.2f} {row[11]:>12,.2f} {row[12]:>12,.2f} {str(row[13]):<20}")
        print("=" * 120)
    
    cursor.close()
    conn.close()
    print("\n✅ 数据库连接已关闭")
    
except Exception as e:
    print(f"❌ 错误: {str(e)}")
    import traceback
    traceback.print_exc()
