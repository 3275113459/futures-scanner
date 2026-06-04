#!/usr/bin/env python3
"""Futures Scanner — 期货多空扫描器"""
import urllib.request, json, re
from datetime import datetime

print("=" * 60)
print("  期货多空扫描器 v1.0")
print(f"  {datetime.now().strftime('%Y-%m-%d %H:%M')}")
print("=" * 60)

# 从生意社获取现货数据
url = "https://www.100ppi.com/sf/"
req = urllib.request.Request(url, headers={
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'
})
try:
    resp = urllib.request.urlopen(req, timeout=10)
    html = resp.read().decode('gbk', errors='replace')
    # 找品种价格
    prices = re.findall(r'<tr.*?>\s*<td>(.*?)</td>.*?<td>(.*?)</td>.*?<td>(.*?)</td>', html, re.DOTALL)
    print(f"\n{'品种':<8} {'价格':<10} {'涨跌幅':<10}")
    print("-" * 30)
    count = 0
    for name, price, change in prices[:15]:
        change = re.sub(r'<[^>]+>', '', change).strip()
        price = re.sub(r'<[^>]+>', '', price).strip()
        print(f"{name:<8} {price:<10} {change:<10}")
        count += 1
    print(f"\n共 {count} 个品种")
except Exception as e:
    print(f"数据获取失败: {e}")

print("\n" + "=" * 60)
print("  打赏: 0x53b0957b9d7c86c6c20463e945044cd722227728")
print("  USDT(ERC20) / NEAR")
print("=" * 60)
