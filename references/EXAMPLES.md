# 示例代码

## 1. 基本示例

### 生成SQL查询

```python
from scripts.main import AutoReportGenerator

# 初始化生成器
generator = AutoReportGenerator()

# 生成住院患者押金费用报表的SQL
sql1 = generator.generate_sql("生成住院患者押金费用报表")
print("住院患者押金费用报表SQL:")
print(sql1)
print()

# 生成麻醉药品报表的SQL
sql2 = generator.generate_sql("生成麻醉药品报表")
print("麻醉药品报表SQL:")
print(sql2)
print()

# 生成住院入出院人次报表的SQL
sql3 = generator.generate_sql("生成住院入出院人次报表")
print("住院入出院人次报表SQL:")
print(sql3)
print()

# 生成门诊挂号报表的SQL
sql4 = generator.generate_sql("门诊挂号人次，挂号科室，挂号医生，操作员，挂号日期")
print("门诊挂号报表SQL:")
print(sql4)
```

### 验证报表

```python
from scripts.main import AutoReportGenerator

# 初始化生成器
generator = AutoReportGenerator()

# 模拟报表数据
report_data = {
    "data": [
        {"patient_id": "123", "deposit_amount": 1000, "status": "active"},
        {"patient_id": "456", "deposit_amount": 2000, "status": "active"},
        {"patient_id": "789", "deposit_amount": 1500, "status": "inactive"}
    ],
    "metadata": {
        "report_name": "住院患者押金费用报表",
        "generated_date": "2026-03-04",
        "total_records": 3
    }
}

# 验证报表
result = generator.validate_report("住院患者押金费用报表", report_data)
print("报表验证结果:")
print(result)
```

## 2. 高级示例

### 自定义报表生成器

```python
from scripts.main import AutoReportGenerator

class CustomReportGenerator(AutoReportGenerator):
    """
    自定义报表生成器
    """
    
    def generate_sql(self, user_request):
        """
        自定义SQL生成逻辑
        """
        # 扩展SQL映射
        sql_map = {
            "生成门诊结算报表": "SELECT * FROM outp_setl",
            "生成医生工作量报表": "SELECT * FROM doctor_workload",
            "生成科室收入报表": "SELECT * FROM dept_revenue"
        }
        
        # 先检查自定义映射
        if user_request in sql_map:
            return sql_map[user_request]
        
        # 调用父类方法处理其他请求
        return super().generate_sql(user_request)

# 使用自定义生成器
generator = CustomReportGenerator()

# 测试自定义SQL生成
sql1 = generator.generate_sql("生成门诊结算报表")
print("门诊结算报表SQL:")
print(sql1)
print()

sql2 = generator.generate_sql("生成医生工作量报表")
print("医生工作量报表SQL:")
print(sql2)
print()

# 测试继承的功能
sql3 = generator.generate_sql("生成住院患者押金费用报表")
print("住院患者押金费用报表SQL:")
print(sql3)
```

### 批量处理多个报表

```python
from scripts.main import AutoReportGenerator

# 初始化生成器
generator = AutoReportGenerator()

# 定义需要生成的报表列表
report_requests = [
    "生成住院患者押金费用报表",
    "生成麻醉药品报表",
    "生成住院入出院人次报表",
    "生成门诊结算报表",
    "生成医生工作量报表"
]

# 批量生成SQL
print("批量生成SQL查询:")
print("-" * 60)

for request in report_requests:
    sql = generator.generate_sql(request)
    print(f"报表: {request}")
    print(f"SQL: {sql}")
    print("-" * 60)
```

### 结合工具函数使用

```python
from scripts.main import AutoReportGenerator
from scripts.utils import load_json_file, save_json_file, validate_sql

# 初始化生成器
generator = AutoReportGenerator()

# 从文件加载用户请求
requests_file = "requests.json"
requests = load_json_file(requests_file)

# 生成SQL并验证
results = []
for request in requests.get("requests", []):
    sql = generator.generate_sql(request)
    is_valid = validate_sql(sql)
    results.append({
        "request": request,
        "sql": sql,
        "is_valid": is_valid
    })

# 保存结果到文件
save_json_file(results, "generated_sql.json")
print("SQL生成结果已保存到 generated_sql.json")

# 打印结果
print("SQL生成结果:")
for result in results:
    print(f"请求: {result['request']}")
    print(f"SQL: {result['sql']}")
    print(f"是否有效: {result['is_valid']}")
    print()
```

## 3. 命令行示例

### 生成SQL查询

```bash
# 示例1：生成住院患者押金费用报表
python scripts/main.py generate "生成住院患者押金费用报表"

# 示例2：生成麻醉药品报表
python scripts/main.py generate "生成麻醉药品报表"

# 示例3：生成住院入出院人次报表
python scripts/main.py generate "生成住院入出院人次报表"
```

### 验证报表

```bash
# 示例1：验证住院患者押金费用报表
python scripts/main.py validate "住院患者押金费用报表" --data report_data.json

# 示例2：验证麻醉药品报表
python scripts/main.py validate "麻醉药品报表" --data narcotic_report.json
```

## 4. 实际应用示例

### 报表生成和验证流程

```python
from scripts.main import AutoReportGenerator
from scripts.utils import load_json_file, save_json_file

# 初始化生成器
generator = AutoReportGenerator()

# 步骤1：生成SQL查询
print("步骤1：生成SQL查询")
sql = generator.generate_sql("生成住院患者押金费用报表")
print(f"生成的SQL: {sql}")
print()

# 步骤2：执行SQL查询（假设这里有数据库连接代码）
print("步骤2：执行SQL查询")
# 实际应用中，这里会使用数据库连接执行SQL
# 模拟查询结果
report_data = {
    "data": [
        {"patient_id": "P001", "name": "张三", "deposit": 5000, "balance": 1500},
        {"patient_id": "P002", "name": "李四", "deposit": 3000, "balance": 800},
        {"patient_id": "P003", "name": "王五", "deposit": 8000, "balance": 3000}
    ],
    "summary": {
        "total_patients": 3,
        "total_deposit": 16000,
        "total_balance": 5300
    }
}
print("查询完成，获取到报表数据")
print()

# 步骤3：验证报表数据
print("步骤3：验证报表数据")
validation_result = generator.validate_report("住院患者押金费用报表", report_data)
print(f"验证结果: {validation_result}")
print()

# 步骤4：保存报表数据
print("步骤4：保存报表数据")
save_json_file(report_data, "hospital_deposit_report.json")
save_json_file(validation_result, "validation_result.json")
print("报表数据和验证结果已保存")
```

### 多报表类型处理

```python
from scripts.main import AutoReportGenerator

# 初始化生成器
generator = AutoReportGenerator()

# 定义不同类型的报表
report_types = [
    "住院患者押金费用报表",
    "麻醉药品报表",
    "住院入出院人次报表",
    "门诊结算报表",
    "医生工作量报表"
]

# 为每种报表生成SQL并验证
for report_type in report_types:
    print(f"处理报表: {report_type}")
    
    # 生成SQL
    sql = generator.generate_sql(f"生成{report_type}")
    print(f"生成的SQL: {sql}")
    
    # 模拟报表数据
    report_data = {
        "report_type": report_type,
        "data": [],
        "generated_at": "2026-03-04"
    }
    
    # 验证报表
    result = generator.validate_report(report_type, report_data)
    print(f"验证结果: {result['validation_status']}")
    print("-" * 80)
```
