# Stock Portfolio Analysis - 沪深A股持仓综合分析系统

基于WorkBuddy的A股持仓分析工具，提供实时行情查询、智能分析和操作建议。

## ✨ 特性

- 🤖 **AI智能分析** - 基于WorkBuddy AI的三面共振分析
- 📊 **持仓概况** - 总成本、总市值、浮盈统计
- 📈 **个股分析** - 趋势、关键价位、资金流向
- ⏰ **自动化运行** - 每个交易日收盘后自动生成报告
- 🎯 **操作建议** - 持有/加仓/减仓/止损建议
- ⚠️ **风险提示** - 自动识别涨幅过大、跌破支撑位等风险

## 📦 安装

### 前置要求

- Python 3.7+
- 已安装WorkBuddy
- finance-data-retrieval 插件（自动安装）

### 快速开始

1. **下载Skill包**
   ```bash
   # 下载ZIP文件
   # 或使用 git clone
   git clone https://github.com/你的用户名/stock-portfolio-analysis.git
   ```

2. **安装到WorkBuddy**
   ```
   将 stock-portfolio-analysis 文件夹复制到：
   C:\Users\你的用户名\.workbuddy\skills\
   ```

3. **重启WorkBuddy**

4. **配置持仓**
   
   编辑 `deep_analysis.py` 中的 `holdings` 列表：
   ```python
   holdings = [
       {'code': '300857.SZ', 'name': '协创数据', 'cost': 95.253, 'qty': 100},
       {'code': '603993.SH', 'name': '洛阳钼业', 'cost': 14.168, 'qty': 400},
   ]
   ```

5. **测试运行**
   ```
   在WorkBuddy中输入："分析我的持仓"
   ```

## 🎯 使用方法

### 方法1: WorkBuddy自动触发（推荐）

在WorkBuddy对话框中输入：
- "分析我的持仓"
- "生成持仓报告"
- "股票收盘分析"
- "投资组合分析"

### 方法2: 手动运行

```bash
python deep_analysis.py       # 数据采集
python generate_report.py     # 生成报告
```

或者双击：
```
run_analysis.bat             # Windows一键运行
```

## 📊 输出示例

```
# 深度综合分析报告

## 📊 持仓概况
| 总成本 | 96,148 元 |
| 总市值 | 115,738 元 |
| **总浮盈** | **+19,590 元 (+20.4%)** |

## 🤖 AI智能分析
- 协创数据：+153%，🚨 建议部分止盈
- 洛阳钼业：+61%，✅ 继续持有
```

## 🔧 配置说明

### 持仓配置

| 字段 | 类型 | 说明 |
|------|------|------|
| code | string | 股票代码（带交易所后缀） |
| name | string | 股票名称 |
| cost | float | 持仓成本价 |
| qty | int | 持仓数量（股） |

### 交易所后缀

| 后缀 | 市场 | 示例 |
|------|------|------|
| .SH | 上海证券交易所 | 600519.SH 贵州茅台 |
| .SZ | 深圳证券交易所 | 000001.SZ 平安银行 |

## 📁 文件说明

| 文件 | 说明 |
|------|------|
| deep_analysis.py | 数据采集脚本 |
| generate_report.py | 报告生成脚本 |
| run_analysis.bat | 一键运行脚本（Windows） |
| SKILL.md | Skill定义文件 |
| README.md | 本文件 |
| INSTALL.md | 详细安装指南 |
| share_instructions.md | 分享指南 |

## 🚀 自动化任务

每个交易日收盘后（15:05）自动运行分析：

1. 数据采集
2. 生成报告
3. 自动打开
4. 通知用户

## 📞 技术支持

- 查看 `data_collection.log` 日志文件
- 参考 `INSTALL.md` 安装指南
- 参考 `holdings_example.py` 配置示例

## 📄 许可证

MIT-0 License - 完全开源，可自由使用和分享

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📝 更新日志

### v1.0.0 (2026-03-23)
- 初始版本发布
- 支持持仓概况分析
- 支持个股详细分析
- 集成AI智能建议
- 自动化任务支持

---

**作者**: WorkBuddy Team
**版本**: 1.0.0
**更新**: 2026-03-23
