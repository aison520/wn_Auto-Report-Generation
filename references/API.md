# API文档

## 1. AutoReportGenerator类

### 构造函数

```python
AutoReportGenerator()
```

**参数**：无

**返回值**：AutoReportGenerator实例

### 方法

#### generate_sql

```python
def generate_sql(self, user_request):
    """
    根据用户请求生成SQL查询语句
    
    Args:
        user_request (str): 用户的自然语言查询需求
        
    Returns:
        str: 生成的SQL查询语句
    """
```

**参数**：
- `user_request` (str)：用户的自然语言查询需求，例如"生成住院患者押金费用报表"或"门诊挂号人次，挂号科室，挂号医生，操作员，挂号日期"

**返回值**：
- `str`：生成的SQL查询语句

#### validate_report

```python
def validate_report(self, report_type, report_data):
    """
    验证报表数据的准确性
    
    Args:
        report_type (str): 报表类型
        report_data (dict): 报表数据
        
    Returns:
        dict: 验证结果
    """
```

**参数**：
- `report_type` (str)：报表类型，例如"住院患者押金费用报表"
- `report_data` (dict)：报表数据，包含报表的具体内容

**返回值**：
- `dict`：验证结果，包含以下字段：
  - `report_type`：报表类型
  - `validation_status`：验证状态（"success"或"error"）
  - `message`：验证消息

## 2. 命令行接口

### 生成SQL查询

```bash
python scripts/main.py generate "用户查询需求"
```

**参数**：
- `用户查询需求`：用户的自然语言查询需求

**输出**：
- 生成的SQL查询语句

### 验证报表

```bash
python scripts/main.py validate "报表类型" --data "数据文件路径"
```

**参数**：
- `报表类型`：报表类型
- `--data`：报表数据文件路径（可选）

**输出**：
- 验证结果（JSON格式）

## 3. 工具函数

### load_json_file

```python
def load_json_file(file_path):
    """
    加载JSON文件
    
    Args:
        file_path (str): JSON文件路径
        
    Returns:
        dict: JSON文件内容
    """
```

**参数**：
- `file_path` (str)：JSON文件路径

**返回值**：
- `dict`：JSON文件内容

### save_json_file

```python
def save_json_file(data, file_path):
    """
    保存数据到JSON文件
    
    Args:
        data (dict): 要保存的数据
        file_path (str): JSON文件路径
    """
```

**参数**：
- `data` (dict)：要保存的数据
- `file_path` (str)：JSON文件路径

**返回值**：无

### ensure_directory

```python
def ensure_directory(directory):
    """
    确保目录存在，如果不存在则创建
    
    Args:
        directory (str): 目录路径
    """
```

**参数**：
- `directory` (str)：目录路径

**返回值**：无

### validate_sql

```python
def validate_sql(sql):
    """
    验证SQL语句的基本格式
    
    Args:
        sql (str): SQL语句
        
    Returns:
        bool: SQL语句是否有效
    """
```

**参数**：
- `sql` (str)：SQL语句

**返回值**：
- `bool`：SQL语句是否有效

### format_sql

```python
def format_sql(sql):
    """
    格式化SQL语句
    
    Args:
        sql (str): 原始SQL语句
        
    Returns:
        str: 格式化后的SQL语句
    """
```

**参数**：
- `sql` (str)：原始SQL语句

**返回值**：
- `str`：格式化后的SQL语句

## 4. 错误处理

### 常见错误类型

1. **文件读取错误**：当尝试读取不存在或格式不正确的文件时
2. **SQL生成错误**：当无法理解用户请求时
3. **报表验证错误**：当报表数据格式不正确时

### 错误处理建议

- 使用try-except捕获异常
- 查看日志输出以获取详细错误信息
- 确保输入数据格式正确
- 提供清晰的错误提示信息

## 5. 性能考虑

### 优化建议

1. **缓存**：对于频繁生成的SQL查询，可以使用缓存机制
2. **批处理**：对于大量报表验证，使用批处理方式
3. **异步处理**：对于耗时的操作，考虑使用异步处理
4. **数据库优化**：对于复杂SQL查询，优化数据库查询性能

### 性能监控

- 记录SQL生成和报表验证的执行时间
- 监控内存使用情况
- 定期分析性能瓶颈
