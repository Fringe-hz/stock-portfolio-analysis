#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成完整分析报告 - 整合数据收集 + WorkBuddy AI分析
"""

import json
from datetime import datetime
import os
import sys

# Windows控制台编码修复
if sys.platform == 'win32':
    import io
    try:
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    except:
        pass

DATA_FILE = 'deep_analysis_data.json'
REPORT_FILE = 'deep_analysis_output.txt'

def generate_report():
    """生成完整分析报告"""

    # 读取数据
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)

    generated_at = data['generated_at']
    trade_date = data['trade_date']
    holdings = data['holdings']
    summary = data['summary']

    # 计算涨跌分布
    up_count = sum(1 for h in holdings if h['pct_chg'] and h['pct_chg'] > 0)
    down_count = sum(1 for h in holdings if h['pct_chg'] and h['pct_chg'] < 0)

    # 生成报告
    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write("# 深度综合分析报告\n\n")
        f.write(f"**生成时间**: {generated_at}\n")
        f.write(f"**交易日**: {trade_date}\n")
        f.write("\n---\n\n")

        # 持仓概况
        f.write("## 📊 持仓概况\n\n")
        f.write("| 指标 | 数值 |\n")
        f.write("|------|------|\n")
        f.write(f"| 总成本 | {summary['total_cost']:,.0f} 元 |\n")
        f.write(f"| 总市值 | {summary['total_market']:,.0f} 元 |\n")
        f.write(f"| **总浮盈** | **{summary['total_pnl']:+,.0f} 元** |\n")
        f.write(f"| 浮盈比例 | **{summary['total_pnl_pct']:+.1f}%** |\n")
        f.write(f"| 持仓数量 | {summary['stock_count']} 只 |\n")
        f.write(f"| 今日上涨 | {up_count} 只 |\n")
        f.write(f"| 今日下跌 | {down_count} 只 |\n")
        f.write("\n")

        # 个股分析
        f.write("## 📈 个股详细分析\n\n")

        for i, stock in enumerate(holdings, 1):
            f.write(f"### {i}. {stock['name']} ({stock['code']})\n\n")

            # 状态图标
            pnl_pct = stock['pnl_pct']
            if pnl_pct > 100:
                status = "🚀 明星股"
            elif pnl_pct > 50:
                status = "🎯 表现亮眼"
            elif pnl_pct > 0:
                status = "📊 小幅盈利"
            elif pnl_pct > -10:
                status = "⚠️ 小幅亏损"
            else:
                status = "📉 深度亏损"

            f.write(f"**状态**: {status}\n\n")

            f.write("| 指标 | 数值 |\n")
            f.write("|------|------|\n")
            f.write(f"| 成本价 | {stock['cost']:.2f} 元 |\n")
            f.write(f"| 现价 | **{stock['current']:.2f} 元** |\n")
            f.write(f"| 今日涨跌 | {stock['pct_chg']}% |\n")
            f.write(f"| **浮盈** | **{stock['pnl']:+,.0f} 元 ({stock['pnl_pct']:+.1f}%)** |\n")
            f.write(f"| 成交量 | {stock['vol'] if stock['vol'] else '-':.2f} 万手 |\n")
            f.write(f"| 趋势 | {stock['trend']} |\n")
            f.write(f"| 5日均线 | {stock['ma5']:.2f} 元 ({'高于' if stock['above_ma5'] else '低于'}均线) |\n")
            f.write(f"| 关键价位 | 支撑 {stock['support']:.2f} / 压力 {stock['resistance']:.2f} |\n")

            # 资金流向
            if stock['net_buy']:
                net_buy_str = f"{stock['net_buy']:+.2f} 万"
                if stock['net_buy'] > 0:
                    money_status = f"📈 **净流入** {net_buy_str}"
                else:
                    money_status = f"📉 **净流出** {net_buy_str}"
            else:
                money_status = "❓ 无数据"

            f.write(f"| 资金流向 | {money_status} |\n")
            f.write("\n")

        # AI智能分析占位符（WorkBuddy AI会填充）
        f.write("## 🤖 AI智能分析\n\n")
        f.write("---\n\n")
        f.write("*报告生成: WorkBuddy AI + finance-data API*\n")

    return data

def get_data_for_ai():
    """获取用于AI分析的数据摘要"""
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)

    summary = []
    for stock in data['holdings']:
        summary.append(
            f"{stock['name']}({stock['code']}): "
            f"成本{stock['cost']:.2f}/现价{stock['current']:.2f}/涨跌{stock['pct_chg']}%, "
            f"浮盈{stock['pnl']:+.0f}元({stock['pnl_pct']:+.1f}%), "
            f"{stock['trend']}, "
            f"{'净流入' if stock['net_buy'] and stock['net_buy'] > 0 else '净流出' if stock['net_buy'] and stock['net_buy'] < 0 else '无资金数据'}"
        )

    return {
        'summary_text': "\n".join(summary),
        'total_cost': data['summary']['total_cost'],
        'total_market': data['summary']['total_market'],
        'total_pnl': data['summary']['total_pnl'],
        'generated_at': data['generated_at']
    }

if __name__ == '__main__':
    print("Generating analysis report...")
    data = generate_report()
    print(f"Report generated: {REPORT_FILE}")
    print(f"Total P&L: {data['summary']['total_pnl']:+,.0f} yuan")
