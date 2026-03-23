# Changelog

本文件记录所有项目的显著变更。

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)，
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [Unreleased]

### 计划中
- 支持港股分析
- 支持美股分析
- 增加更多技术指标
- 支持多账户管理
- Web界面展示

## [1.0.0] - 2026-03-23

### 新增
- 🎉 初始版本发布
- 📊 持仓概况分析（总成本、总市值、总浮盈）
- 📈 个股详细分析（价格、涨跌、趋势、关键价位）
- 🤖 AI智能分析（三面共振、操作建议、风险提示）
- ⏰ 自动化任务支持（每个交易日收盘后运行）
- 📝 完整文档（README、INSTALL、配置示例）
- 🔧 一键运行脚本（run_analysis.bat）
- 📤 分享指南（share_instructions.md）

### 特性
- 支持A股沪深两市（主板、创业板、科创板）
- 自动判断交易日，跳过周末
- 数据格式兼容dict和list两种格式
- Windows控制台编码优化（避免乱码）
- 支持结构化JSON和Markdown两种输出格式

### 文档
- SKILL.md - Skill定义文件
- README.md - 完整使用说明
- INSTALL.md - 详细安装指南
- share_instructions.md - 分享给同事的说明
- holdings_example.py - 持仓配置示例
- CHANGELOG.md - 本文件
- CONTRIBUTING.md - 贡献指南
- LICENSE - MIT-0许可证

### 依赖
- Python 3.7+
- finance-data-retrieval API
- WorkBuddy AI

## [0.1.0] - 2026-03-22

### 新增
- 基础数据采集功能
- K线数据获取
- 资金流向获取
- 简单的报告生成

---

**版本说明**：
- **Major** (主版本号): 不兼容的API修改
- **Minor** (次版本号): 向下兼容的功能新增
- **Patch** (修订号): 向下兼容的问题修复
