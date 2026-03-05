#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工具函数模块

本模块提供各种辅助功能，包括数据处理、文件操作、日志记录等。
"""

import logging
import os
import json

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def load_json_file(file_path):
    """
    加载JSON文件
    
    Args:
        file_path (str): JSON文件路径
        
    Returns:
        dict: JSON文件内容
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        logger.error(f"加载JSON文件失败: {e}")
        return {}

def save_json_file(data, file_path):
    """
    保存数据到JSON文件
    
    Args:
        data (dict): 要保存的数据
        file_path (str): JSON文件路径
    """
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        logger.info(f"数据已保存到 {file_path}")
    except Exception as e:
        logger.error(f"保存JSON文件失败: {e}")

def ensure_directory(directory):
    """
    确保目录存在，如果不存在则创建
    
    Args:
        directory (str): 目录路径
    """
    if not os.path.exists(directory):
        os.makedirs(directory)
        logger.info(f"创建目录: {directory}")

def validate_sql(sql):
    """
    验证SQL语句的基本格式
    
    Args:
        sql (str): SQL语句
        
    Returns:
        bool: SQL语句是否有效
    """
    # 简单的SQL验证逻辑
    if not sql or not isinstance(sql, str):
        return False
    
    # 检查是否包含基本的SQL关键字
    sql_upper = sql.upper()
    return any(keyword in sql_upper for keyword in ['SELECT', 'INSERT', 'UPDATE', 'DELETE'])

def format_sql(sql):
    """
    格式化SQL语句
    
    Args:
        sql (str): 原始SQL语句
        
    Returns:
        str: 格式化后的SQL语句
    """
    # 简单的SQL格式化逻辑
    return sql.strip()
