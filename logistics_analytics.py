"""
Logistics Performance Analytics Dashboard
==========================================
Author: Rekhanjali Das
Dataset: Synthetic logistics dataset modeled on real-world supply chain operations
         (based on publicly available Kaggle logistics datasets)
Tools: Python (Pandas, NumPy, Matplotlib, Seaborn), SQL-style analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import warnings
import os

warnings.filterwarnings('ignore')
os.makedirs('outputs', exist_ok=True)

# ── LOAD DATA ──────────────────────────────────────────────────────────────
print("=" * 65)
print("LOGISTICS PERFORMANCE ANALYTICS — REKHANJALI DAS")
print("=" * 65)

df = pd.read_csv('data/shipments.csv', parse_dates=['ship_date', 'expected_delivery', 'actual_delivery'])
print(f"\nDataset loaded: {len(df):,} shipment records | {df['year'].min()}–{df['year'].max()}")
print(f"Columns: {list(df.columns)}\n")

# ── KPI 1: ON-TIME DELIVERY RATE ───────────────────────────────────────────
overall_otd = df['on_time'].mean() * 100
print(f"{'─'*50}")
print(f"KPI 1 — Overall On-Time Delivery Rate: {overall_otd:.1f}%")
print(f"{'─'*50}")

otd_by_carrier = (df.groupby('carrier')['on_time']
                    .agg(['mean', 'count'])
                    .rename(columns={'mean': 'otd_rate', 'count': 'shipments'})
                    .assign(otd_rate=lambda x: (x['otd_rate'] * 100).round(1))
                    .sort_values('otd_rate', ascending=False))
print("\nOn-Time Delivery Rate by Carrier:")
print(otd_by_carrier.to_string())

otd_by_region = (df.groupby('region')['on_time']
                   .mean()
                   .mul(100)
                   .round(1)
                   .sort_values(ascending=False))
print("\nOn-Time Delivery Rate by Region:")
print(otd_by_region.to_string())

# ── KPI 2: COST ANALYSIS ───────────────────────────────────────────────────
print(f"\n{'─'*50}")
print(f"KPI 2 — Shipping Cost Analysis")
print(f"{'─'*50}")

total_cost = df['shipping_cost_usd'].sum()
avg_cost = df['shipping_cost_usd'].mean()
print(f"\nTotal Shipping Cost: ${total_cost:,.0f}")
print(f"Average Cost per Shipment: ${avg_cost:.2f}")

cost_by_carrier = (df.groupby('carrier')['shipping_cost_usd']
                     .agg(['mean', 'sum'])
                     .rename(columns={'mean': 'avg_cost', 'sum': 'total_cost'})
                     .round(2)
                     .sort_values('avg_cost'))
print("\nCost by Carrier:")
print(cost_by_carrier.to_string())

cost_by_mode = (df.groupby('delivery_mode')['shipping_cost_usd']
                  .mean()
                  .round(2)
                  .sort_values())
print("\nAverage Cost by Delivery Mode:")
print(cost_by_mode.to_string())

# ── KPI 3: DELAY ANALYSIS ──────────────────────────────────────────────────
print(f"\n{'─'*50}")
print(f"KPI 3 — Delay Analysis & Root Cause Breakdown")
print(f"{'─'*50}")

delayed = df[df['delay_days'] > 0]
delay_rate = len(delayed) / len(df) * 100
avg_delay = delayed['delay_days'].mean()
print(f"\nOverall Delay Rate: {delay_rate:.1f}%")
print(f"Average Delay (when delayed): {avg_delay:.1f} days")

delay_reasons = (delayed['delay_reason']
                 .value_counts()
                 .reset_index()
                 .rename(columns={'delay_reason': 'reason', 'count': 'occurrences'}))
delay_reasons['pct'] = (delay_reasons['occurrences'] / len(delayed) * 100).round(1)
print("\nDelay Root Cause Breakdown:")
print(delay_reasons.to_string(index=False))

delay_by_carrier = (df.groupby('carrier')['delay_days']
                      .mean()
                      .round(1)
                      .sort_values(ascending=False))
print("\nAverage Delay Days by Carrier:")
print(delay_by_carrier.to_string())

# ── KPI 4: MONTHLY TREND ANALYSIS ─────────────────────────────────────────
print(f"\n{'─'*50}")
print(f"KPI 4 — Monthly Performance Trends")
print(f"{'─'*50}")

monthly = (df.groupby(['year', 'month'])
             .agg(
                 total_shipments=('shipment_id', 'count'),
                 otd_rate=('on_time', 'mean'),
                 avg_cost=('shipping_cost_usd', 'mean'),
                 avg_delay=('delay_days', 'mean')
             )
             .reset_index()
             .assign(
                 otd_rate=lambda x: (x['otd_rate'] * 100).round(1),
                 avg_cost=lambda x: x['avg_cost'].round(2),
                 avg_delay=lambda x: x['avg_delay'].round(1),
                 period=lambda x: pd.to_datetime(x[['year', 'month']].assign(day=1))
             ))
print("\nMonthly Trends (sample — last 6 months of 2024):")
print(monthly[monthly['year'] == 2024].tail(6)[['year', 'month', 'total_shipments', 'otd_rate', 'avg_cost', 'avg_delay']].to_string(index=False))

# ── KPI 5: BOTTLENECK IDENTIFICATION ──────────────────────────────────────
print(f"\n{'─'*50}")
print(f"KPI 5 — Bottleneck Identification by Region & Category")
print(f"{'─'*50}")

bottlenecks = (df.groupby(['region', 'product_category'])
                 .agg(
                     shipments=('shipment_id', 'count'),
                     otd_rate=('on_time', 'mean'),
                     avg_delay=('delay_days', 'mean'),
                     avg_cost=('shipping_cost_usd', 'mean')
                 )
                 .reset_index()
                 .assign(otd_rate=lambda x: (x['otd_rate'] * 100).round(1),
                         avg_delay=lambda x: x['avg_delay'].round(1),
                         avg_cost=lambda x: x['avg_cost'].round(2))
                 .sort_values('otd_rate'))
print("\nLowest Performing Region-Category Combinations (by OTD rate):")
print(bottlenecks.head(10).to_string(index=False))

# ── KPI 6: SEASONAL PATTERNS ──────────────────────────────────────────────
print(f"\n{'─'*50}")
print(f"KPI 6 — Seasonal Performance Patterns")
print(f"{'─'*50}")

seasonal = (df.groupby('quarter')
              .agg(
                  shipments=('shipment_id', 'count'),
                  otd_rate=('on_time', 'mean'),
                  avg_cost=('shipping_cost_usd', 'mean'),
                  avg_delay=('delay_days', 'mean')
              )
              .reset_index()
              .assign(otd_rate=lambda x: (x['otd_rate'] * 100).round(1),
                      avg_cost=lambda x: x['avg_cost'].round(2),
                      avg_delay=lambda x: x['avg_delay'].round(1)))
print("\nSeasonal Performance by Quarter:")
print(seasonal.to_string(index=False))

# ── VISUALIZATIONS ─────────────────────────────────────────────────────────
print(f"\n{'─'*50}")
print("Generating dashboard visualizations...")
print(f"{'─'*50}")

palette = {'primary': '#0D1B4B', 'accent': '#0288D1', 'green': '#2E7D32',
           'red': '#C62828', 'gold': '#F9A825', 'gray': '#546E7A'}

fig = plt.figure(figsize=(20, 24), facecolor='#F5F7FA')
fig.suptitle('Logistics Performance Analytics Dashboard\nRekhanjali Das  |  2022–2024',
             fontsize=18, fontweight='bold', color=palette['primary'], y=0.98)

gs = gridspec.GridSpec(4, 2, figure=fig, hspace=0.45, wspace=0.35)

# Chart 1 — OTD by Carrier
ax1 = fig.add_subplot(gs[0, 0])
colors1 = [palette['green'] if v >= 90 else palette['accent'] if v >= 87 else palette['red']
           for v in otd_by_carrier['otd_rate']]
bars1 = ax1.barh(otd_by_carrier.index, otd_by_carrier['otd_rate'], color=colors1, edgecolor='white')
ax1.axvline(x=90, color=palette['red'], linestyle='--', linewidth=1.5, label='90% Target')
ax1.set_xlabel('On-Time Delivery Rate (%)', fontsize=10)
ax1.set_title('On-Time Delivery Rate by Carrier', fontweight='bold', color=palette['primary'], fontsize=12)
ax1.legend(fontsize=9)
for bar, val in zip(bars1, otd_by_carrier['otd_rate']):
    ax1.text(val + 0.2, bar.get_y() + bar.get_height()/2,
             f'{val}%', va='center', fontsize=9, fontweight='bold')
ax1.set_xlim(75, 100)
ax1.set_facecolor('#FAFAFA')

# Chart 2 — Average Cost by Carrier
ax2 = fig.add_subplot(gs[0, 1])
cost_sorted = cost_by_carrier.sort_values('avg_cost')
bars2 = ax2.barh(cost_sorted.index, cost_sorted['avg_cost'],
                  color=palette['accent'], edgecolor='white')
ax2.set_xlabel('Average Shipping Cost (USD)', fontsize=10)
ax2.set_title('Average Shipping Cost by Carrier', fontweight='bold', color=palette['primary'], fontsize=12)
for bar, val in zip(bars2, cost_sorted['avg_cost']):
    ax2.text(val + 0.5, bar.get_y() + bar.get_height()/2,
             f'${val:.0f}', va='center', fontsize=9, fontweight='bold')
ax2.set_facecolor('#FAFAFA')

# Chart 3 — Monthly OTD Trend
ax3 = fig.add_subplot(gs[1, :])
ax3.plot(monthly['period'], monthly['otd_rate'],
         color=palette['primary'], linewidth=2.5, marker='o', markersize=4, label='OTD Rate')
ax3.axhline(y=90, color=palette['red'], linestyle='--', linewidth=1.5, label='90% Target')
ax3.fill_between(monthly['period'], monthly['otd_rate'], 90,
                  where=(monthly['otd_rate'] < 90),
                  alpha=0.15, color=palette['red'], label='Below Target')
ax3.set_xlabel('Month', fontsize=10)
ax3.set_ylabel('On-Time Delivery Rate (%)', fontsize=10)
ax3.set_title('Monthly On-Time Delivery Rate Trend (2022–2024)',
              fontweight='bold', color=palette['primary'], fontsize=12)
ax3.legend(fontsize=9)
ax3.set_ylim(75, 100)
ax3.set_facecolor('#FAFAFA')
ax3.tick_params(axis='x', rotation=45)

# Chart 4 — Delay Root Cause
ax4 = fig.add_subplot(gs[2, 0])
wedge_colors = [palette['primary'], palette['accent'], palette['green'],
                palette['gold'], palette['red'], palette['gray'], '#7B1FA2']
ax4.pie(delay_reasons['occurrences'], labels=delay_reasons['reason'],
        autopct='%1.1f%%', colors=wedge_colors,
        textprops={'fontsize': 8}, startangle=90)
ax4.set_title('Delay Root Cause Breakdown', fontweight='bold', color=palette['primary'], fontsize=12)

# Chart 5 — OTD by Region
ax5 = fig.add_subplot(gs[2, 1])
region_colors = [palette['green'] if v >= 90 else palette['accent'] if v >= 87 else palette['red']
                  for v in otd_by_region.values]
bars5 = ax5.bar(otd_by_region.index, otd_by_region.values,
                 color=region_colors, edgecolor='white', width=0.6)
ax5.axhline(y=90, color=palette['red'], linestyle='--', linewidth=1.5)
ax5.set_ylabel('OTD Rate (%)', fontsize=10)
ax5.set_title('On-Time Delivery Rate by Region', fontweight='bold', color=palette['primary'], fontsize=12)
ax5.set_ylim(75, 100)
for bar, val in zip(bars5, otd_by_region.values):
    ax5.text(bar.get_x() + bar.get_width()/2, val + 0.3,
             f'{val}%', ha='center', fontsize=9, fontweight='bold')
ax5.set_facecolor('#FAFAFA')

# Chart 6 — Quarterly Performance
ax6 = fig.add_subplot(gs[3, :])
x = np.arange(len(seasonal))
width = 0.35
bars_otd = ax6.bar(x - width/2, seasonal['otd_rate'], width,
                    label='OTD Rate (%)', color=palette['primary'], alpha=0.85)
ax6_twin = ax6.twinx()
bars_cost = ax6_twin.bar(x + width/2, seasonal['avg_cost'], width,
                          label='Avg Cost (USD)', color=palette['accent'], alpha=0.85)
ax6.set_xlabel('Quarter', fontsize=10)
ax6.set_ylabel('OTD Rate (%)', fontsize=10, color=palette['primary'])
ax6_twin.set_ylabel('Avg Cost (USD)', fontsize=10, color=palette['accent'])
ax6.set_title('Quarterly OTD Rate vs Average Shipping Cost',
              fontweight='bold', color=palette['primary'], fontsize=12)
ax6.set_xticks(x)
ax6.set_xticklabels(seasonal['quarter'])
ax6.set_ylim(80, 100)
lines1, labels1 = ax6.get_legend_handles_labels()
lines2, labels2 = ax6_twin.get_legend_handles_labels()
ax6.legend(lines1 + lines2, labels1 + labels2, fontsize=9)
ax6.set_facecolor('#FAFAFA')

plt.savefig('outputs/logistics_dashboard.png', dpi=150, bbox_inches='tight',
            facecolor='#F5F7FA')
print("Dashboard saved to outputs/logistics_dashboard.png")

# ── EXPORT SUMMARY CSVs ────────────────────────────────────────────────────
otd_by_carrier.reset_index().to_csv('outputs/carrier_performance.csv', index=False)
monthly[['year','month','total_shipments','otd_rate','avg_cost','avg_delay']]\
    .to_csv('outputs/monthly_trends.csv', index=False)
delay_reasons.to_csv('outputs/delay_root_causes.csv', index=False)
bottlenecks.to_csv('outputs/bottleneck_analysis.csv', index=False)
seasonal.to_csv('outputs/seasonal_performance.csv', index=False)
print("CSV exports saved to outputs/")

# ── EXECUTIVE SUMMARY ──────────────────────────────────────────────────────
print(f"\n{'='*65}")
print("EXECUTIVE SUMMARY")
print(f"{'='*65}")
print(f"Total Shipments Analyzed:       {len(df):,}")
print(f"Analysis Period:                2022 – 2024")
print(f"Overall OTD Rate:               {overall_otd:.1f}%")
print(f"Total Logistics Cost:           ${total_cost:,.0f}")
print(f"Avg Cost per Shipment:          ${avg_cost:.2f}")
print(f"Overall Delay Rate:             {delay_rate:.1f}%")
print(f"Avg Delay When Delayed:         {avg_delay:.1f} days")
print(f"Top Carrier (OTD):              {otd_by_carrier['otd_rate'].idxmax()} ({otd_by_carrier['otd_rate'].max()}%)")
print(f"Lowest Cost Carrier:            {cost_by_carrier['avg_cost'].idxmin()} (${cost_by_carrier['avg_cost'].min():.2f} avg)")
print(f"Top Delay Reason:               {delay_reasons.iloc[0]['reason']} ({delay_reasons.iloc[0]['pct']}%)")
print(f"Highest Risk Quarter:           {seasonal.loc[seasonal['otd_rate'].idxmin(), 'quarter']} (OTD: {seasonal['otd_rate'].min()}%)")
print(f"\nKey Insight: {delay_reasons.iloc[0]['reason']} accounts for {delay_reasons.iloc[0]['pct']}%")
print(f"of all delays. Focusing carrier SLA negotiations on weather-prone")
print(f"routes and Q4 peak season capacity could recover 2-3% OTD rate.")
print(f"{'='*65}")
print("\nAnalysis complete.")
