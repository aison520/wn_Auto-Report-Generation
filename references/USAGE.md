# 使用说明

## 基本用法

### 1. 命令行使用

#### 生成SQL查询语句

```bash
# 基本用法
python scripts/main.py generate "生成住院患者押金费用报表"

# 示例输出
SELECT * FROM inpatient_deposit

# 门诊挂号报表
python scripts/main.py generate "门诊挂号人次，挂号科室，挂号医生，操作员，挂号日期"

# 示例输出
SELECT r.dcdate_at as 挂号日期, COALESCE(bu.dim_business_unit_name, '未知科室') as 挂号科室, COALESCE(emp.dim_employee_name, '未知医生') as 挂号医生, COALESCE(op.dim_employee_name, '未知操作员') as 操作员, COUNT(*) as 挂号人次 FROM fact_outp_register r LEFT JOIN dim_business_unit bu ON r.schedule_dept_id = bu.dim_business_unit_id LEFT JOIN dim_employee emp ON r.schedule_doct_id = emp.dim_employee_id LEFT JOIN dim_employee op ON r.register_operator_id = op.dim_employee_id GROUP BY r.dcdate_at, bu.dim_business_unit_name, emp.dim_employee_name, op.dim_employee_name ORDER BY r.dcdate_at DESC
```

#### 验证报表数据

```bash
# 基本用法
python scripts/main.py validate "住院患者押金费用报表" --data report_data.json

# 示例输出
{
  "report_type": "住院患者押金费用报表",
  "validation_status": "success",
  "message": "报表数据验证通过"
}
```

### 2. 作为模块导入使用

```python
# 导入自动报表生成器
from scripts.main import AutoReportGenerator

# 初始化生成器
generator = AutoReportGenerator()

# 生成SQL查询
sql = generator.generate_sql("生成住院患者押金费用报表")
print(sql)

# 验证报表
report_data = {"data": [...], "metadata": {...}}
result = generator.validate_report("住院患者押金费用报表", report_data)
print(result)
```

## 高级用法

### 1. 自定义SQL生成

可以通过扩展`AutoReportGenerator`类来自定义SQL生成逻辑：

```python
from scripts.main import AutoReportGenerator

class CustomReportGenerator(AutoReportGenerator):
    def generate_sql(self, user_request):
        # 自定义SQL生成逻辑
        if "复杂报表" in user_request:
            return "SELECT * FROM complex_report WHERE condition = 'value'"
        return super().generate_sql(user_request)

# 使用自定义生成器
generator = CustomReportGenerator()
sql = generator.generate_sql("生成复杂报表")
print(sql)
```

### 2. 批量处理报表

```python
from scripts.main import AutoReportGenerator

generator = AutoReportGenerator()

# 批量生成SQL
report_requests = [
    "生成住院患者押金费用报表",
    "生成麻醉药品报表",
    "生成住院入出院人次报表"
]

for request in report_requests:
    sql = generator.generate_sql(request)
    print(f"{request}:\n{sql}\n")
```

## 常见问题

### 1. 生成的SQL语句不正确

- **原因**：用户请求描述不够清晰，或者系统无法理解请求内容
- **解决方案**：提供更详细的请求描述，包含具体的表名、字段名和过滤条件

### 2. 报表验证失败

- **原因**：报表数据格式不正确，或者验证逻辑有问题
- **解决方案**：检查报表数据格式是否符合要求，确保数据结构正确

### 3. 命令行参数错误

- **原因**：命令行参数格式不正确
- **解决方案**：使用 `python scripts/main.py --help` 查看正确的参数格式

## 注意事项

1. **数据安全**：确保处理的数据符合公司数据安全规范，不要处理敏感信息
2. **性能优化**：对于大型报表，可能需要优化SQL查询性能，避免查询时间过长
3. **错误处理**：在使用过程中遇到错误时，查看日志输出以获取详细信息
4. **版本兼容性**：确保使用的Python版本为3.6或更高版本
