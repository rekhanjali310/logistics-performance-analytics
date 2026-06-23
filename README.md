# Logistics Performance Analytics Dashboard

**Author:** Rekhanjali Das  
**Tools:** Python (Pandas, NumPy, Matplotlib, Seaborn) · SQL-style Analysis · Power BI  
**Dataset:** Synthetic logistics dataset modeled on real-world supply chain operations  
**Records:** 25,000 shipments · 5 carriers · 5 regions · 4 delivery modes · 2022–2024

---

## Project Overview

This project analyzes end-to-end logistics performance metrics across a simulated 3-year supply chain operation, identifying trends, bottlenecks, and optimization opportunities to improve delivery performance and reduce operational costs.

The dataset was synthetically generated to mirror real-world logistics patterns available on platforms like Kaggle, covering carrier performance, seasonal demand fluctuations, delay root causes, and regional delivery efficiency.

---

## Key Performance Indicators Tracked

| KPI | Value |
|---|---|
| Overall On-Time Delivery Rate | 87.4% |
| Total Logistics Cost (3 years) | $2,564,123 |
| Average Cost per Shipment | $102.56 |
| Overall Delay Rate | 12.6% |
| Average Delay When Delayed | 7.6 days |
| Best Performing Carrier (OTD) | ReliableLog (92.3%) |
| Lowest Cost Carrier | SpeedEx ($87.65 avg) |
| Highest Risk Quarter | Q4 (OTD drops to 84.2%) |

---

## Analysis Performed

### 1. On-Time Delivery Rate Analysis
- Overall OTD rate benchmarked against 90% target
- Carrier-level OTD comparison (ReliableLog 92.3% vs SpeedEx 82.0%)
- Regional OTD breakdown across 5 US regions

### 2. Shipping Cost Analysis
- Total and average cost per shipment by carrier
- Cost by delivery mode (Air: $208/shipment vs Sea: $49/shipment)
- Cost-reliability tradeoff analysis across carriers

### 3. Delay Root Cause Breakdown
- 7 root causes identified: Traffic (15.9%), Port Congestion (14.7%), Weather (14.4%), Carrier Capacity (14.3%), Customs (14.0%), Vehicle Breakdown (13.6%), Incorrect Address (13.2%)
- Delay distribution by carrier and delivery mode

### 4. Monthly Trend Analysis
- 36-month OTD rate trend with below-target flagging
- Seasonal patterns identified — November/December OTD drops 8%+
- Monthly cost and delay trend correlation

### 5. Bottleneck Identification
- Region-category combinations with lowest OTD rates surfaced
- East-Groceries and Northeast-Apparel identified as highest friction combinations
- Actionable recommendations for carrier SLA renegotiation

### 6. Seasonal Performance Patterns
- Q4 identified as highest risk quarter (OTD: 84.2% vs Q1: 89.3%)
- Q4 peak season capacity planning recommendation quantified at 2-3% OTD recovery potential

---

## Key Insights & Recommendations

**Insight 1 — Carrier Selection Tradeoff:**  
ReliableLog delivers best OTD (92.3%) but at highest cost ($116/shipment). SpeedEx is cheapest ($88/shipment) but lowest OTD (82.0%). For cost-sensitive routes, QuickShip offers the best balance at $95/shipment and 84.9% OTD.

**Insight 2 — Q4 Risk:**  
OTD drops from 89.3% in Q1 to 84.2% in Q4 — a 5.1 percentage point decline driven by holiday demand surges. Pre-negotiating Q4 capacity buffers with ReliableLog and FastFreight could recover 2-3% OTD rate.

**Insight 3 — Traffic as #1 Delay Driver:**  
Traffic accounts for 15.9% of all delays. Route optimization and time-of-day scheduling for urban deliveries could meaningfully reduce this category.

**Insight 4 — Air vs Sea Mode:**  
Air freight costs 4.2x more than Sea per shipment. For non-urgent categories like Industrial and Furniture, shifting 20% of air volume to rail or sea could reduce cost per shipment by $40-60.

---

## Dashboard

![Logistics Performance Dashboard](outputs/logistics_dashboard.png)

---

## Project Structure

```
logistics-performance-analytics/
├── data/
│   └── shipments.csv              # 25,000 shipment records
├── outputs/
│   ├── logistics_dashboard.png    # Full 6-chart dashboard
│   ├── carrier_performance.csv    # OTD and cost by carrier
│   ├── monthly_trends.csv         # 36-month performance trends
│   ├── delay_root_causes.csv      # Root cause breakdown
│   ├── bottleneck_analysis.csv    # Region-category bottlenecks
│   └── seasonal_performance.csv   # Quarterly patterns
├── generate_data.py               # Synthetic data generation script
├── logistics_analytics.py         # Main analysis and visualization script
└── README.md
```

---

## How to Run

```bash
# Install dependencies
pip install pandas numpy matplotlib seaborn

# Generate dataset
python generate_data.py

# Run full analysis
python logistics_analytics.py
```

---

## Skills Demonstrated

- End-to-end data pipeline: generation, cleaning, analysis, visualization
- SQL-style aggregations and multi-dimensional analysis using Pandas
- KPI framework design: OTD rate, cost per shipment, delay rate, seasonal trends
- Bottleneck identification through segmentation and root cause analysis
- Executive dashboard design with actionable business recommendations
- Python data visualization: Matplotlib, Seaborn, multi-panel dashboards
