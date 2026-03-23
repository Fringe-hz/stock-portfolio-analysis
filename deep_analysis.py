#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
深度综合分析 - 整合 TickFlow Assist 分析框架 + WorkBuddy AI
数据来源：finance-data-retrieval API
"""

import urllib.request, json
from datetime import datetime, timedelta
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

# ==================== 配置区域 ====================
DATA_FILE = 'deep_analysis_data.json'
REPORT_FILE = 'deep_analysis_output.txt'
# ===============================================

def fetch_finance_data(api_name, params, fields=''):
    """使用 finance-data-retrieval API 获取数据"""
    body = json.dumps({'api_name': api_name, 'params': params, 'fields': fields}).encode('utf-8')
    req = urllib.request.Request(
        'https://www.codebuddy.cn/v2/tool/financedata',
        data=body,
        headers={'Content-Type': 'application/json; charset=utf-8'}
    )
    try:
        response = urllib.request.urlopen(req, timeout=15)
        result = json.loads(response.read().decode('utf-8'))
        return result
    except Exception as e:
        # 错误信息也写入日志文件
        with open('data_collection.log', 'a', encoding='utf-8') as log:
            log.write(f"[Error] API调用失败: {str(e)}\n")
        return {'code': -1, 'msg': str(e)}

def format_number(num, decimals=2):
    """格式化数字，处理None"""
    if num is None:
        return None
    try:
        return round(float(num), decimals)
    except:
        return None

def analyze_kline_trend(kline_data):
    """分析K线趋势"""
    if not kline_data or len(kline_data) < 5:
        return "数据不足"
    
    closes = [float(d['close']) for d in kline_data[-5:]]
    ma5 = sum(closes[-5:]) / 5
    
    # 简单趋势判断
    if closes[-1] > closes[-2] > closes[-3]:
        trend = "短期上升趋势"
    elif closes[-1] < closes[-2] < closes[-3]:
        trend = "短期下降趋势"
    else:
        trend = "震荡整理"
    
    return {
        'trend': trend,
        'ma5': ma5,
        'above_ma5': closes[-1] > ma5
    }

# 持仓数据
holdings = [
    {'code': '300857.SZ', 'name': '协创数据', 'cost': 95.253, 'qty': 100},
    {'code': '300672.SZ', 'name': '国科微',   'cost': 141.8237, 'qty': 300},
    {'code': '600621.SH', 'name': '华鑫股份', 'cost': 15.738, 'qty': 1900},
    {'code': '603993.SH', 'name': '洛阳钼业', 'cost': 14.168, 'qty': 400},
    {'code': '000901.SZ', 'name': '航天科技', 'cost': 27.585, 'qty': 200},
    {'code': '603612.SH', 'name': '索通发展', 'cost': 29.893, 'qty': 100},
]

def main():
    # 直接写入日志文件，避免控制台乱码
    log_file = 'data_collection.log'
    
    with open(log_file, 'w', encoding='utf-8') as log:
        log.write("[数据收集] 深度分析数据采集启动\n")
        log.write("=" * 60 + "\n")
    
    # 获取最近交易日数据
    today = datetime.now()
    weekday = today.weekday()
    
    if weekday >= 5:  # 周末
        trade_date_obj = today - timedelta(days=weekday - 4)
    else:
        trade_date_obj = today
    
    trade_date = trade_date_obj.strftime('%Y%m%d')
    
    with open(log_file, 'a', encoding='utf-8') as log:
        log.write(f"交易日: {trade_date}\n")
        log.write(f"开始时间: {datetime.now().strftime('%H:%M:%S')}\n")
        log.write("\n")
    
    # 1. 获取日线数据
    with open(log_file, 'a', encoding='utf-8') as log:
        log.write(">>> 正在获取K线数据...\n")
    
    kline_results = fetch_finance_data('daily', {
        'ts_code': ','.join([h['code'] for h in holdings]),
        'start_date': '20260220',
        'end_date': trade_date
    }, 'ts_code,trade_date,close,pct_chg,vol,amount')
    
    # 2. 获取资金流向
    with open(log_file, 'a', encoding='utf-8') as log:
        log.write(">>> 正在获取资金流向...\n")
    
    money_results = fetch_finance_data('moneyflow', {
        'ts_code': ','.join([h['code'] for h in holdings]),
        'start_date': trade_date,
        'end_date': trade_date
    }, 'ts_code,name,net_buy_m')
    
    with open(log_file, 'a', encoding='utf-8') as log:
        log.write("\n")
    
    # 3. 综合分析
    stock_analysis = []
    total_cost = 0
    total_market = 0
    
    for holding in holdings:
        code = holding['code']
        name = holding['name']
        cost = holding['cost']
        qty = holding['qty']
        
        # 查找最新日线数据
        latest_kline = None
        if kline_results.get('code') == 0 and kline_results.get('data', {}).get('items'):
            items = kline_results['data']['items']
            if items and isinstance(items[0], dict):
                for item in items[::-1]:
                    if item.get('ts_code') == code:
                        latest_kline = item
                        break
            elif items and isinstance(items[0], list) and len(items[0]) > 0:
                fields = kline_results['data'].get('fields', [])
                ts_code_idx = fields.index('ts_code') if 'ts_code' in fields else 0
                for item in items[::-1]:
                    if item[ts_code_idx] == code:
                        latest_kline = dict(zip(fields, item))
                        break
        
        # 查找资金流向
        money_flow = None
        if money_results.get('code') == 0 and money_results.get('data', {}).get('items'):
            items = money_results['data']['items']
            if items and isinstance(items[0], dict):
                for item in items:
                    if item.get('ts_code') == code:
                        money_flow = item
                        break
            elif items and isinstance(items[0], list) and len(items[0]) > 0:
                fields = money_results['data'].get('fields', [])
                ts_code_idx = fields.index('ts_code') if 'ts_code' in fields else 0
                for item in items:
                    if item[ts_code_idx] == code:
                        money_flow = dict(zip(fields, item))
                        break
        
        # 分析结果
        if latest_kline:
            current_price = float(latest_kline['close'])
            pct_chg = format_number(latest_kline.get('pct_chg'), 2)
            vol = format_number(latest_kline.get('vol') / 10000, 2)
            amount = format_number(latest_kline.get('amount') / 10000, 2)
            
            market_value = current_price * qty
            pnl = market_value - (cost * qty)
            pnl_pct = pnl / (cost * qty) * 100
            
            total_cost += cost * qty
            total_market += market_value
            
            # 获取历史K线用于趋势分析
            history = []
            if kline_results.get('code') == 0 and kline_results.get('data', {}).get('items'):
                items = kline_results['data']['items']
                fields = kline_results['data'].get('fields', [])
                if items and isinstance(items[0], dict):
                    for item in items:
                        if item.get('ts_code') == code:
                            history.append(item)
                elif items and isinstance(items[0], list) and len(items[0]) > 0:
                    ts_code_idx = fields.index('ts_code') if 'ts_code' in fields else 0
                    for item in items:
                        if item[ts_code_idx] == code:
                            history.append(dict(zip(fields, item)))
            
            trend_analysis = analyze_kline_trend(history)
            
            # 资金流向分析
            net_buy = None
            if money_flow:
                net_buy = format_number(money_flow.get('net_buy_m', 0), 2)
            
            stock_analysis.append({
                'name': name,
                'code': code,
                'cost': cost,
                'current': current_price,
                'pct_chg': pct_chg,
                'pnl': pnl,
                'pnl_pct': pnl_pct,
                'vol': vol,
                'amount': amount,
                'trend': trend_analysis['trend'],
                'ma5': trend_analysis['ma5'],
                'above_ma5': trend_analysis['above_ma5'],
                'net_buy': net_buy,
                'support': current_price * 0.95,
                'resistance': current_price * 1.05
            })
    
    # 构造数据包
    analysis_data = {
        'generated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'trade_date': trade_date,
        'holdings': stock_analysis,
        'summary': {
            'total_cost': total_cost,
            'total_market': total_market,
            'total_pnl': total_market - total_cost,
            'total_pnl_pct': (total_market - total_cost) / total_cost * 100 if total_cost > 0 else 0,
            'stock_count': len(stock_analysis)
        }
    }
    
    # 保存JSON数据
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(analysis_data, f, ensure_ascii=False, indent=2)
    
    # 完成日志
    with open(log_file, 'a', encoding='utf-8') as log:
        log.write("=" * 60 + "\n")
        log.write("[完成] 数据收集成功\n")
        log.write(f"   - 数据文件: {DATA_FILE}\n")
        log.write(f"   - 总成本: {total_cost:,.0f} 元\n")
        log.write(f"   - 总市值: {total_market:,.0f} 元\n")
        log.write(f"   - 总浮盈: {total_market - total_cost:+,.0f} 元 ({(total_market - total_cost) / total_cost * 100:+.1f}%)\n")
        log.write(f"   - 完成时间: {datetime.now().strftime('%H:%M:%S')}\n")
        log.write("=" * 60 + "\n")
        log.write("\n下一步: 使用WorkBuddy AI进行智能分析\n")
    
    # 简单的控制台输出（只显示英文）
    print(f"Data collection completed.")
    print(f"   - Data file: {DATA_FILE}")
    print(f"   - Total P&L: {total_market - total_cost:+,.0f} yuan")
    print(f"   - Log file: {log_file}")

if __name__ == '__main__':
    main()
