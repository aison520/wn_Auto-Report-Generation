#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
麻醉药品报表SQL数据库核查脚本
生成时间：2026-02-24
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
        print("麻醉药品报表SQL数据库核查")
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
            ('dwd_inex', 'fact_inp_cli_order_item'),
            ('dwd_inex', 'dim_inp_encounter_ext'),
        ]
        for schema, table in tables:
            exists = check_table_exists(cursor, schema, table)
            status = "✓" if exists else "✗"
            print(f"   {status} {schema}.{table}")
        
        # 检查关键字段
        print("\n3. 检查关键字段...")
        columns = [
            ('dwd_inex', 'fact_inp_cli_order_item', 'encounter_id'),
            ('dwd_inex', 'fact_inp_cli_order_item', 'goods_name'),
            ('dwd_inex', 'fact_inp_cli_order_item', 'dose'),
            ('dwd_inex', 'fact_inp_cli_order_item', 'prescribed_qty'),
            ('dwd_inex', 'fact_inp_cli_order_item', 'dim_dosage_route_name'),
            ('dwd_inex', 'dim_inp_encounter_ext', 'inp_encounter_id'),
            ('dwd_inex', 'dim_inp_encounter_ext', 'full_name'),
            ('dwd_inex', 'dim_inp_encounter_ext', 'current_dept_name'),
            ('dwd_inex', 'dim_inp_encounter_ext', 'imrn'),
        ]
        for schema, table, column in columns:
            exists = check_column_exists(cursor, schema, table, column)
            status = "✓" if exists else "✗"
            print(f"   {status} {schema}.{table}.{column}")
        
        # 测试执行SQL
        print("\n4. 测试执行SQL...")
        test_sql = """
        SELECT 
            INX_2.full_name AS 姓名,
            INX_2.current_dept_name AS 科室,
            INX_2.imrn AS 病案号,
            INX_1.goods_name AS 药名,
            INX_1.dim_dosage_route_name AS 用法,
            INX_1.dose AS 用量,
            INX_1.prescribed_qty AS 数量
        FROM fact_inp_cli_order_item INX_1
        LEFT JOIN dim_inp_encounter_ext INX_2 
            ON INX_2.inp_encounter_id = INX_1.encounter_id
            AND INX_2.is_del = 0
        WHERE INX_1.dcdate_id BETWEEN '2026-02-01' AND '2026-02-11'
            AND INX_1.is_del = 0
            AND INX_1.business_set_no = '3'
        LIMIT 5;
        """
        
        cursor.execute(test_sql)
        rows = cursor.fetchall()
        print(f"   ✓ SQL执行成功，返回 {len(rows)} 条记录")
        
        if rows:
            print("\n   样本数据：")
            for i, row in enumerate(rows, 1):
                print(f"   {i}. 姓名:{row[0]}, 科室:{row[1]}, 药名:{row[3]}")
        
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
