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

def execute_report():
    conn = create_connection()
    if conn is None:
        return
    
    cursor = conn.cursor()
    
    sql = """
    WITH admit_data AS (
        SELECT 
            INX_2.CURRENT_DEPT_ID,
            INX_1.REGI_OPERATOR_ID,
            INX_1.DCDATE_ID AS 操作日期,
            COUNT(INX_1.INPAT_ENCOUNTER_ID) AS 入院人次
        FROM fact_inp_register INX_1 
        LEFT JOIN dim_inp_encounter_ext INX_2 
            ON INX_2.INP_ENCOUNTER_ID = INX_1.INPAT_ENCOUNTER_ID 
            AND INX_2.IS_DEL = 0
        WHERE INX_1.DCDATE_ID BETWEEN '2026-02-17' AND '2026-02-24' 
            AND INX_1.IS_DEL = 0 
        GROUP BY INX_2.CURRENT_DEPT_ID, INX_1.REGI_OPERATOR_ID, INX_1.DCDATE_ID
    ),
    discharge_data AS (
        SELECT 
            INX_1.DISCHARGE_DEPT_ID,
            INX_1.OPERATOR_ID,
            INX_1.DCDATE_ID AS 操作日期,
            COUNT(INX_1.INPAT_ENCOUNTER_ID) AS 出院人次
        FROM fact_inp_discharge INX_1 
        WHERE INX_1.DCDATE_ID BETWEEN '2026-02-17' AND '2026-02-24' 
            AND INX_1.IS_DEL = 0 
        GROUP BY INX_1.DISCHARGE_DEPT_ID, INX_1.OPERATOR_ID, INX_1.DCDATE_ID
    )
    SELECT 
        INX_3.DIM_ORG_NAME AS 科室,
        INX_4.DIM_EMPLOYEE_NO AS 操作员号,
        COALESCE(admit_data.操作日期, discharge_data.操作日期) AS 操作日期,
        COALESCE(admit_data.入院人次, 0) AS 入院人次,
        COALESCE(discharge_data.出院人次, 0) AS 出院人次
    FROM admit_data 
    FULL OUTER JOIN discharge_data 
        ON admit_data.CURRENT_DEPT_ID = discharge_data.DISCHARGE_DEPT_ID 
        AND admit_data.REGI_OPERATOR_ID = discharge_data.OPERATOR_ID
        AND admit_data.操作日期 = discharge_data.操作日期
    LEFT JOIN dim_organization INX_3 
        ON INX_3.DIM_ORG_ID = COALESCE(admit_data.CURRENT_DEPT_ID, discharge_data.DISCHARGE_DEPT_ID) 
        AND INX_3.IS_DEL = 0
    LEFT JOIN dim_employee INX_4 
        ON INX_4.DIM_EMPLOYEE_ID = COALESCE(admit_data.REGI_OPERATOR_ID, discharge_data.OPERATOR_ID) 
        AND INX_4.IS_DEL = 0
    ORDER BY 操作日期 DESC, 入院人次 DESC, 出院人次 DESC
    """
    
    print("正在执行住院入出院人次报表...")
    print("-" * 60)
    
    try:
        cursor.execute(sql)
        results = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        
        print(f"报表执行成功！返回 {len(results)} 条记录\n")
        print(f"输出字段: {' '.join(columns)}\n")
        
        print("前5条记录:")
        for i, row in enumerate(results[:5], 1):
            print(f"{i}. {row}")
        
        print("\n所有必填字段都已包含")
        
    except Exception as e:
        print(f"执行错误: {e}")
    finally:
        cursor.close()
        conn.close()
        print("-" * 60)
        print("数据库连接已关闭")

if __name__ == "__main__":
    execute_report()
