# 自动报表生成专家

## 项目简介

自动报表生成专家是一个根据用户需求生成SQL报表查询语句的技能。它能够分析用户的自然语言查询需求，生成符合要求的SQL查询语句，并提供报表验证和检查功能。

## 功能特性

- **SQL生成**：根据用户的自然语言需求生成SQL查询语句
- **报表验证**：验证报表数据的准确性
- **数据库检查**：检查数据库表结构和数据完整性
- **多报表类型支持**：支持住院患者押金费用报表、麻醉药品报表、住院入出院人次报表等多种报表类型

## 目录结构

```
winning-auto-report-generation/
├── SKILL.md                  # 技能定义文件
├── README.md                 # 项目说明文件
├── scripts/                  # 可执行代码
│   ├── main.py              # 主程序入口
│   ├── requirements.txt       # Python依赖
│   ├── utils.py             # 工具函数
│   └── [其他验证脚本]        # 各种报表验证脚本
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

## 安装和使用

### 安装依赖

```bash
cd scripts
pip install -r requirements.txt
```

### 基本使用

#### 命令行使用

```bash
# 生成SQL查询
python scripts/main.py generate "生成住院患者押金费用报表"

# 验证报表
python scripts/main.py validate "住院患者押金费用报表" --data report_data.json
```

#### 作为模块导入

```python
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

## 技术实现

- **语言**：Python 3.6+
- **核心模块**：
  - `main.py`：主程序入口，处理用户请求
  - `utils.py`：工具函数，提供辅助功能
  - 各种验证脚本：负责不同类型报表的验证

## 依赖项

- **pandas**：用于数据处理
- **numpy**：用于数值计算
- **sqlalchemy**（可选）：用于数据库连接

## 注意事项

1. **数据安全**：确保处理的数据符合公司数据安全规范
2. **性能优化**：对于大型报表，可能需要优化SQL查询性能
3. **错误处理**：确保在处理过程中能够捕获和处理异常
4. **日志记录**：记录处理过程中的关键信息，便于调试和问题排查

## 版本历史

- **1.0.0** (2026-03-04)：初始版本，实现自动报表生成和验证功能

## 联系方式

- **作者**：WinNing Team
- **邮箱**：team@winning.com
