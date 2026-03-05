#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
住院患者押金费用一览报表SQL数据库核查脚本
生成时间: 2026-02-24
"""
import psycopg2

DB_CONFIG = {
    'host': '172.16.7.196',
    'port': '5432',
    'database': 'base_dcp_inex',
    'user': 'postgres',
    'password': 'K%mi2c%oe5l'
}

def check_table_exists(cursor, schema, table):
    """检查表是否存在"""
    cursor.execute("""
        SELECT EXISTS (
            SELECT 1 
            FROM information_schema.tables 
            WHERE table_schema = %s 
            AND table_name = %s
        );
    """, (schema, table))
    return cursor.fetchone()[0]

def check_column_exists(cursor, schema, table, column):
    """检查字段是否存在"""
    cursor.execute("""
        SELECT EXISTS (
            SELECT 1 
            FROM information_schema.columns 
            WHERE table_schema = %s 
            AND table_name = %s 
            AND column_name = %s
        );
    """, (schema, table, column))
    return cursor.fetchone()[0]

def main():
    try:
        print("=" * 80)
        print("住院患者押金费用一览报表SQL数据库核查")
        print("=" * 80)
        
        # 连接数据库
        print("\n1. 连接数据库...")
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute("SET search_path TO dwd_inex;")
        print("   ✓ 数据库连接成功")
        
        # 检查表存在性
        print("\n2. 检查表存在性...")
        tables = [
            ('dwd_inex', 'dim_inp_encounter_ext'),
            ('dwd_inex', 'dim_encounter_ext'),
            ('dwd_inex', 'fact_inp_account_tran'),
            ('dwd_inex', 'fact_inp_bill_detail'),
            ('dwd_inex', 'fact_inp_setl_detail'),
        ]
        for schema, table in tables:
            exists = check_table_exists(cursor, schema, table)
            status = "✓" if exists else "✗"
            print(f"   {status} {schema}.{table}")
        
        # 检查关键字段
        print("\n3. 检查关键字段...")
        columns = [
            ('dwd_inex', 'dim_inp_encounter_ext', 'inp_encounter_id'),
            ('dwd_inex', 'dim_inp_encounter_ext', 'imrn'),
            ('dwd_inex', 'dim_inp_encounter_ext', 'current_dept_name'),
            ('dwd_inex', 'dim_inp_encounter_ext', 'admitted_at'),
            ('dwd_inex', 'dim_inp_encounter_ext', 'discharged_at'),
            ('dwd_inex', 'dim_encounter_ext', 'full_name'),
            ('dwd_inex', 'dim_encounter_ext', 'gender_desc'),
            ('dwd_inex', 'dim_encounter_ext', 'age'),
            ('dwd_inex', 'fact_inp_account_tran', 'inpat_encounter_id'),
            ('dwd_inex', 'fact_inp_account_tran', 'txn_amount'),
            ('dwd_inex', 'fact_inp_account_tran', 'dim_txn_type_name'),
            ('dwd_inex', 'fact_inp_bill_detail', 'encounter_id'),
            ('dwd_inex', 'fact_inp_bill_detail', 'retail_amount'),
            ('dwd_inex', 'fact_inp_setl_detail', 'encounter_id'),
            ('dwd_inex', 'fact_inp_setl_detail', 'insur_reim_amount'),
        ]
        for schema, table, column in columns:
            exists = check_column_exists(cursor, schema, table, column)
            status = "✓" if exists else "✗"
            print(f"   {status} {schema}.{table}.{column}")
        
        # 测试执行SQL
        print("\n4. 测试执行SQL...")
        test_sql = """
        SELECT 
            INX_1.imrn AS 住院号,
            INX_2.full_name AS 患者,
            INX_2.gender_desc AS 性别,
            INX_2.age AS 年龄,
            INX_1.current_dept_name AS 所在科室,
            INX_1.admitted_at AS 入区日期,
            COALESCE(INX_3.total_prepayment, 0) AS 累计预交金,
            COALESCE(INX_4.total_fee, 0) AS 总金额,
            COALESCE(INX_5.reimbursement_amount, 0) AS 医保报销金额
        FROM dim_inp_encounter_ext INX_1
        LEFT JOIN dim_encounter_ext INX_2 
            ON INX_2.encounter_id = INX_1.inp_encounter_id
            AND INX_2.is_del = 0
        LEFT JOIN (
            SELECT inpat_encounter_id, SUM(txn_amount) AS total_prepayment
            FROM fact_inp_account_tran
            WHERE is_del = 0 AND dim_txn_type_name = '充值'
            GROUP BY inpat_encounter_id
        ) INX_3 ON INX_3.inpat_encounter_id = INX_1.inp_encounter_id
        LEFT JOIN (
            SELECT encounter_id, SUM(retail_amount) AS total_fee
            FROM fact_inp_bill_detail
            WHERE is_del = 0
            GROUP BY encounter_id
        ) INX_4 ON INX_4.encounter_id = INX_1.inp_encounter_id
        LEFT JOIN (
            SELECT encounter_id, SUM(insur_reim_amount) AS reimbursement_amount
            FROM fact_inp_setl_detail
            WHERE is_del = 0
            GROUP BY encounter_id
        ) INX_5 ON INX_5.encounter_id = INX_1.inp_encounter_id
        WHERE INX_1.is_del = 0
            AND INX_1.discharged_at IS NULL
            AND INX_1.current_ward_id IS NOT NULL
        LIMIT 5;
        """
        
        cursor.execute(test_sql)
        rows = cursor.fetchall()
        print(f"   ✓ SQL执行成功，返回 {len(rows)} 条记录")
        
        if rows:
            print("\n   样本数据：")
            for i, row in enumerate(rows, 1):
                print(f"   {i}. 住院号:{row[0]}, 患者:{row[1]}, 科室:{row[4]}, 累计预交金:{row[6]}, 总金额:{row[7]}")
        
        cursor.close()
        conn.close()
        print("\n5. 数据库连接已关闭")
        print("\n" + "=" * 80)
        print("核查完成")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n✗ 错误: {e}")

if __name__ == "__main__":
    main()
