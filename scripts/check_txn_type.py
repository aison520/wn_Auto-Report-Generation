#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
检查交易类型
"""
import psycopg2

DB_CONFIG = {
    'host': '172.16.7.196',
    'port': '5432',
    'database': 'base_dcp_inex',
    'user': 'postgres',
    'password': 'K%mi2c%oe5l'
}

try:
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute("SET search_path TO dwd_inex;")
    
    # 查看交易类型分布
    print("=" * 80)
    print("dim_txn_type_name 交易类型分布")
    print("=" * 80)
    cursor.execute("""
        SELECT 
            dim_txn_type_name,
            COUNT(*) as cnt,
            SUM(txn_amount) as total_amount
        FROM fact_inp_account_tran
        WHERE is_del = 0
        GROUP BY dim_txn_type_name
        ORDER BY cnt DESC;
    """)
    rows = cursor.fetchall()
    for row in rows:
        print(f"  {row[0]}: {row[1]}条, 总金额:{row[2]}")
    
    # 查看业务流程编码分布
    print("\n" + "=" * 80)
    print("business_process_no 业务流程编码分布")
    print("=" * 80)
    cursor.execute("""
        SELECT 
            business_process_no,
            COUNT(*) as cnt,
            SUM(txn_amount) as total_amount
        FROM fact_inp_account_tran
        WHERE is_del = 0
        GROUP BY business_process_no
        ORDER BY cnt DESC;
    """)
    rows = cursor.fetchall()
    for row in rows:
        print(f"  {row[0]}: {row[1]}条, 总金额:{row[2]}")
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"错误: {e}")
