# 📦 Stock Portfolio Analysis Skill - 安装包

这是**沪深A股持仓综合分析系统**的完整安装包。

## 🎯 适用人群

- 持有A股的个人投资者
- 需要定期分析持仓的专业人士
- 希望获得AI智能建议的股民

## ⚙️ 系统要求

- **操作系统**: Windows / macOS / Linux
- **Python**: 3.7 或更高版本
- **WorkBuddy**: 已安装并正常运行
- **网络**: 稳定的互联网连接

## 📥 安装步骤

### Step 1: 解压文件

将安装包解压到任意目录，例如：
```
D:\WorkBuddySkills\stock-portfolio-analysis\
```

### Step 2: 复制到WorkBuddy技能目录

**Windows用户**:
```
复制整个文件夹到:
C:\Users\你的用户名\.workbuddy\skills\stock-portfolio-analysis\
```

**macOS/Linux用户**:
```bash
cp -r stock-portfolio-analysis ~/.workbuddy/skills/
```

### Step 3: 重启WorkBuddy

关闭并重新打开WorkBuddy，让系统识别新Skill。

### Step 4: 配置持仓

打开 `stock-portfolio-analysis` 文件夹，你会看到以下文件：

```
stock-portfolio-analysis/
├── SKILL.md              # Skill定义（不要修改）
├── README.md             # 使用说明
├── INSTALL.md            # 本文件
├── deep_analysis.py      # 数据采集脚本（需配置持仓）
├── generate_report.py    # 报告生成脚本
├── run_analysis.bat      # 一键运行（Windows）
└── 示例配置/
    └── holdings_sample.py
```

编辑 `deep_analysis.py` 文件，找到 `holdings` 列表，修改为你的持仓：

```python
# 原始示例（请修改为你的持仓）
holdings = [
    {'code': '300857.SZ', 'name': '协创数据', 'cost': 95.253, 'qty': 100},
    {'code': '603993.SH', 'name': '洛阳钼业', 'cost': 14.168, 'qty': 400},
    # 添加你的持仓...
]
```

### Step 5: 测试运行

在WorkBuddy中输入：
```
分析我的持仓
```

或者直接双击 `run_analysis.bat`（Windows）测试脚本是否正常运行。

## 🎨 使用方法

### 方法1: WorkBuddy自动触发（推荐）

在WorkBuddy对话框中输入以下任意关键词：
- "分析我的持仓"
- "生成持仓报告"
- "股票收盘分析"
- "投资组合分析"
- "深度分析"

WorkBuddy会自动调用此Skill并执行分析。

### 方法2: 手动运行

**Windows**:
```
双击: run_analysis.bat
```

**macOS/Linux**:
```bash
python deep_analysis.py
python generate_report.py
```

## 📊 输出示例

运行后会生成以下文件：

### 1. deep_analysis_data.json（机器可读）
```json
{
  "generated_at": "2026-03-23 15:05:00",
  "summary": {
    "total_cost": 96148.11,
    "total_market": 115738.0,
    "total_pnl": 19589.89
  }
}
```

### 2. deep_analysis_output.txt（人工阅读）
```markdown
# 深度综合分析报告

## 📊 持仓概况
| 总成本 | 96,148 元 |
| 总市值 | 115,738 元 |
| **总浮盈** | **+19,590 元 (+20.4%)** |

## 🤖 AI智能分析
- 协创数据：+153%，🚨 建议部分止盈
- 洛阳钼业：+61%，✅ 继续持有
...
```

## ⚙️ 高级配置

### 自动化任务

如果你希望每个交易日收盘后自动生成报告：

1. 在WorkBuddy中配置自动化任务
2. 设置触发时间：每个交易日 15:05
3. 配置命令：
   ```
   cd your-project-folder
   python deep_analysis.py
   python generate_report.py
   ```

### 自定义分析周期

编辑 `deep_analysis.py` 中的日期参数：

```python
# 获取最近30天的数据
'start_date': (datetime.now() - timedelta(days=30)).strftime('%Y%m%d'),
'end_date': trade_date
```

## 🔧 故障排查

### 问题: "Module not found"
**解决**: 安装所需依赖
```bash
pip install urllib3 certifi
```

### 问题: "无法连接到API"
**解决**: 检查网络连接，确认可以访问 codebuddy.cn

### 问题: "控制台显示乱码"
**解决**: 已在v1.0.0修复，使用英文输出，中文写入日志

### 问题: "持仓数据不准确"
**解决**: 检查 `deep_analysis.py` 中的持仓配置是否正确

## 📞 获取帮助

- **查看日志**: `data_collection.log`
- **阅读文档**: `README.md`
- **示例配置**: `示例配置/holdings_sample.py`

## 📄 许可证

MIT-0 License - 完全开源，可自由使用和分享

## 📦 更新日志

### v1.0.0 (2026-03-23)
- 初始版本发布
- 支持持仓概况分析
- 支持个股详细分析
- 集成AI智能建议
- 自动化任务支持
- Windows一键运行脚本

---

**感谢使用 Stock Portfolio Analysis Skill！**

如有问题或建议，欢迎反馈。
