---
name: winning-auto-report-generation
description: 自动报表生成专家，根据用户需求生成SQL报表查询语句
author: WinNing Team
version: 1.0.0
category: 数据处理
---

# 自动报表生成专家

## 功能概述

本Skill是一个自动报表生成专家，根据用户需求生成SQL报表查询语句。它能够：

- 分析用户的自然语言查询需求
- 生成符合要求的SQL查询语句
- 支持各种报表类型的生成
- 提供报表验证和检查功能

## 目录结构

```
winning-auto-report-generation/
├── SKILL.md                  # 技能定义文件
├── scripts/                  # 可执行代码
│   ├── main.py              # 主程序入口
│   ├── requirements.txt       # Python依赖
│   └── utils.py             # 工具函数
├── references/               # 参考文档
│   ├── USAGE.md             # 使用说明
│   ├── API.md              # API文档
│   └── EXAMPLES.md          # 示例代码
├── assets/                   # 静态资源
│   └── templates/           # 模板文件
└── tests/                    # 测试代码
    ├── test_main.py         # 单元测试
    └── fixtures/            # 测试数据
```

## 核心功能

### 1. 报表验证

- **住院患者押金费用报表核查**：验证住院患者押金费用报表数据的准确性
- **麻醉药品报表核查**：验证麻醉药品报表数据的准确性
- **住院入出院人次报表验证**：验证住院入出院人次报表数据的准确性
- **门诊挂号报表生成**：生成门诊挂号人次、挂号科室、挂号医生、操作员、挂号日期报表

### 2. 数据库检查

- **表结构检查**：检查数据库表结构的完整性
- **维度表检查**：检查维度表数据的完整性
- **字段检查**：检查特定字段的存在性和完整性

### 3. SQL生成

- 根据用户需求生成SQL查询语句
- 支持复杂的报表查询逻辑
- 优化SQL查询性能

## 使用方法

### 基本用法

```python
# 导入技能
from scripts.main import AutoReportGenerator

# 初始化生成器
generator = AutoReportGenerator()

# 生成SQL查询
sql = generator.generate_sql("生成住院患者押金费用报表")
print(sql)

# 验证报表
result = generator.validate_report("住院患者押金费用报表", report_data)
print(result)
```

### 命令行使用

```bash
# 生成SQL查询
python scripts/main.py --generate "生成住院患者押金费用报表"

# 验证报表
python scripts/main.py --validate "住院患者押金费用报表" --data report_data.json
```

## 技术实现

本Skill采用Python语言实现，主要模块包括：

- **main.py**：主程序入口，处理用户请求
- **utils.py**：工具函数，提供辅助功能
- **验证模块**：负责报表数据的验证和检查
- **SQL生成模块**：根据用户需求生成SQL查询语句

## 依赖项

- Python 3.6+
- pandas
- numpy
- sqlalchemy (可选)

## 注意事项

1. **数据安全**：确保处理的数据符合公司数据安全规范
2. **性能优化**：对于大型报表，可能需要优化SQL查询性能
3. **错误处理**：确保在处理过程中能够捕获和处理异常
4. **日志记录**：记录处理过程中的关键信息，便于调试和问题排查

## 版本历史

### 当前版本
- **版本**: 1.0.0
- **发布日期**: 2026-03-04
- **主要变更**: 初始版本，实现自动报表生成和验证功能
