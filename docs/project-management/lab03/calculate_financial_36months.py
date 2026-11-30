#!/usr/bin/env python3
"""
Financial calculations for ЛЗ 3 — 36-month horizon (corrected)
Calculates: TCO, ROI, NPV, Payback Period for 4 scenarios over 36 months
Date: 27 November 2026
"""

import numpy as np
import pandas as pd
from datetime import datetime

# Constants
DISCOUNT_RATE = 0.10  # 10% discount rate for NPV (monthly)
DEV_HOURLY_RATE = 2500  # ТҒ per hour

print("=" * 70)
print("FINANCIAL CALCULATIONS FOR TECHSTORE (ЛЗ 3) — 36-MONTH HORIZON")
print(f"Date: {datetime.now().strftime('%Y-%m-%d')}")
print("=" * 70)

# ============================================================================
# CREATE 36-MONTH FINANCIAL MODEL
# ============================================================================

# Months 1-12 (Year 1): Development phase + ramp-up benefits
year1_data = {
    'month': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    'dev_hours': [80, 120, 100, 110, 90, 100, 95, 105, 110, 100, 105, 115],
    'infra_cost': [15000]*12,
    'license_cost': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5000, 5000],
    'training_cost': [0, 0, 5000, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    'support_cost': [5000]*12,
    'econ_benefit': [0, 0, 50000, 100000, 100000, 150000, 200000, 200000, 250000, 300000, 300000, 350000]
}

# Months 13-24 (Year 2): Production phase + optimization
year2_data = {
    'month': list(range(1, 13)),
    'dev_hours': [80, 80, 80, 60, 60, 50, 40, 40, 30, 30, 30, 30],
    'infra_cost': [15000]*12,
    'license_cost': [5000]*12,
    'training_cost': [0]*12,
    'support_cost': [8000]*12,
    'econ_benefit': [400000]*3 + [450000]*2 + [500000]*4 + [550000]*3
}

# Months 25-36 (Year 3): Mature phase + full benefits
year3_data = {
    'month': list(range(1, 13)),
    'dev_hours': [30, 30, 20, 20, 20, 20, 10, 10, 10, 10, 10, 10],
    'infra_cost': [15000]*12,
    'license_cost': [5000]*12,
    'training_cost': [0]*12,
    'support_cost': [10000]*12,
    'econ_benefit': [550000]*12
}

# Combine data
df = pd.DataFrame()
for year, data in [(1, year1_data), (2, year2_data), (3, year3_data)]:
    year_df = pd.DataFrame(data)
    year_df['year'] = year
    df = pd.concat([df, year_df], ignore_index=True)

# Calculate totals
df['dev_cost'] = df['dev_hours'] * DEV_HOURLY_RATE
df['total_cost'] = df['dev_cost'] + df['infra_cost'] + df['license_cost'] + df['training_cost'] + df['support_cost']
df['cash_flow'] = df['econ_benefit'] - df['total_cost']

print(f"\n36-Month Financial Model created with {len(df)} months of data")
print(f"Sample (first 3 months):")
print(df[['year', 'month', 'dev_hours', 'total_cost', 'econ_benefit', 'cash_flow']].head(3).to_string(index=False))

# ============================================================================
# BASELINE SCENARIO CALCULATIONS
# ============================================================================
print("\n" + "=" * 70)
print("SCENARIO 1: BASELINE (ЦЕЛЕВОЙ СЦЕНАРИЙ) — 36 MONTHS")
print("=" * 70)

# Calculate totals
dev_cost_baseline = df['dev_cost'].sum()
infrastructure_cost_baseline = df['infra_cost'].sum()
license_cost_baseline = df['license_cost'].sum()
training_cost_baseline = df['training_cost'].sum()
support_cost_baseline = df['support_cost'].sum()

tco_baseline = dev_cost_baseline + infrastructure_cost_baseline + license_cost_baseline + training_cost_baseline + support_cost_baseline
econ_benefit_baseline = df['econ_benefit'].sum()
net_profit_baseline = econ_benefit_baseline - tco_baseline

# ROI
roi_baseline = (net_profit_baseline / tco_baseline) * 100

# NPV calculation (monthly discount)
months = len(df)
cash_flows = df['cash_flow'].values
monthly_discount_rate = (1 + DISCOUNT_RATE) ** (1/12) - 1
discount_factors = [(1 + monthly_discount_rate) ** (-i) for i in range(len(cash_flows))]
npv_baseline = np.sum(np.array(cash_flows) * np.array(discount_factors))

# Payback period (cumulative cash flow)
cumulative_cf = np.cumsum(cash_flows)
payback_months = None
for i, cf in enumerate(cumulative_cf):
    if cf >= 0:
        payback_months = i + 1
        break
payback_months = payback_months or months

print(f"Development Cost (600h @ 2,500 ТҒ/h): {dev_cost_baseline:>12,.0f} ТҒ")
print(f"Infrastructure (36 months):             {infrastructure_cost_baseline:>12,.0f} ТҒ")
print(f"License & Training:                     {license_cost_baseline + training_cost_baseline:>12,.0f} ТҒ")
print(f"Support (36 months):                    {support_cost_baseline:>12,.0f} ТҒ")
print(f"{'─' * 70}")
print(f"TCO (36 months):                        {tco_baseline:>12,.0f} ТҒ")
print(f"Economic Benefit (36 months):           {econ_benefit_baseline:>12,.0f} ТҒ")
print(f"Net Profit:                             {net_profit_baseline:>12,.0f} ТҒ")
print(f"ROI (36 months):                        {roi_baseline:>12.1f}%")
print(f"NPV (10% discount):                     {npv_baseline:>12,.0f} ТҒ")
print(f"Payback Period:                         {payback_months:>12} months")

baseline_metrics = {
    'scenario': 'Baseline',
    'tco': tco_baseline,
    'benefit': econ_benefit_baseline,
    'net_profit': net_profit_baseline,
    'roi': roi_baseline,
    'npv': npv_baseline,
    'payback_months': payback_months,
    'horizon': '36 months'
}

# ============================================================================
# SCENARIO 2: HIGH COSTS (+30%)
# ============================================================================
print("\n" + "=" * 70)
print("SCENARIO 2: HIGH COSTS (+30%) — 36 MONTHS")
print("=" * 70)

tco_high = tco_baseline * 1.3
econ_benefit_high = econ_benefit_baseline  # Benefit unchanged
net_profit_high = econ_benefit_high - tco_high
roi_high = (net_profit_high / tco_high) * 100

# NPV with +30% costs
cash_flows_high = df['econ_benefit'].values - (df['total_cost'].values * 1.3)
npv_high = np.sum(np.array(cash_flows_high) * np.array(discount_factors))

# Payback
cumulative_cf_high = np.cumsum(cash_flows_high)
payback_months_high = None
for i, cf in enumerate(cumulative_cf_high):
    if cf >= 0:
        payback_months_high = i + 1
        break
payback_months_high = payback_months_high or months

print(f"TCO (36 months):                        {tco_high:>12,.0f} ТҒ (+{tco_high - tco_baseline:,.0f})")
print(f"Economic Benefit (36 months):           {econ_benefit_high:>12,.0f} ТҒ")
print(f"Net Profit:                             {net_profit_high:>12,.0f} ТҒ")
print(f"ROI:                                    {roi_high:>12.1f}%")
print(f"NPV (10% discount):                     {npv_high:>12,.0f} ТҒ")
print(f"Payback Period:                         {payback_months_high:>12} months")

high_cost_metrics = {
    'scenario': 'High Costs (+30%)',
    'tco': tco_high,
    'benefit': econ_benefit_high,
    'net_profit': net_profit_high,
    'roi': roi_high,
    'npv': npv_high,
    'payback_months': payback_months_high,
    'horizon': '36 months'
}

# ============================================================================
# SCENARIO 3: LOW BENEFIT (−50%)
# ============================================================================
print("\n" + "=" * 70)
print("SCENARIO 3: LOW BENEFIT (−50%) — 36 MONTHS")
print("=" * 70)

tco_low_benefit = tco_baseline  # Costs unchanged
econ_benefit_low = econ_benefit_baseline * 0.5
net_profit_low = econ_benefit_low - tco_low_benefit
roi_low = (net_profit_low / tco_low_benefit) * 100

# NPV with −50% benefit
cash_flows_low = (df['econ_benefit'].values * 0.5) - df['total_cost'].values
npv_low = np.sum(np.array(cash_flows_low) * np.array(discount_factors))

# Payback
cumulative_cf_low = np.cumsum(cash_flows_low)
payback_months_low = None
for i, cf in enumerate(cumulative_cf_low):
    if cf >= 0:
        payback_months_low = i + 1
        break
payback_months_low = payback_months_low or months

print(f"TCO (36 months):                        {tco_low_benefit:>12,.0f} ТҒ")
print(f"Economic Benefit (36 months):           {econ_benefit_low:>12,.0f} ТҒ (−{econ_benefit_baseline - econ_benefit_low:,.0f})")
print(f"Net Profit:                             {net_profit_low:>12,.0f} ТҒ")
print(f"ROI:                                    {roi_low:>12.1f}%")
print(f"NPV (10% discount):                     {npv_low:>12,.0f} ТҒ")
print(f"Payback Period:                         {payback_months_low:>12} months")

low_benefit_metrics = {
    'scenario': 'Low Benefit (−50%)',
    'tco': tco_low_benefit,
    'benefit': econ_benefit_low,
    'net_profit': net_profit_low,
    'roi': roi_low,
    'npv': npv_low,
    'payback_months': payback_months_low,
    'horizon': '36 months'
}

# ============================================================================
# SCENARIO 4: COMBINED CRITICAL (−50% benefit + 30% costs)
# ============================================================================
print("\n" + "=" * 70)
print("SCENARIO 4: COMBINED CRITICAL (+30% costs, −50% benefit) — 36 MONTHS")
print("=" * 70)

tco_combined = tco_baseline * 1.3
econ_benefit_combined = econ_benefit_baseline * 0.5
net_profit_combined = econ_benefit_combined - tco_combined
roi_combined = (net_profit_combined / tco_combined) * 100

# NPV combined
cash_flows_combined = (df['econ_benefit'].values * 0.5) - (df['total_cost'].values * 1.3)
npv_combined = np.sum(np.array(cash_flows_combined) * np.array(discount_factors))

# Payback
cumulative_cf_combined = np.cumsum(cash_flows_combined)
payback_months_combined = None
for i, cf in enumerate(cumulative_cf_combined):
    if cf >= 0:
        payback_months_combined = i + 1
        break
payback_months_combined = payback_months_combined or months

print(f"TCO (36 months):                        {tco_combined:>12,.0f} ТҒ (+{tco_combined - tco_baseline:,.0f})")
print(f"Economic Benefit (36 months):           {econ_benefit_combined:>12,.0f} ТҒ (−{econ_benefit_baseline - econ_benefit_combined:,.0f})")
print(f"Net Profit:                             {net_profit_combined:>12,.0f} ТҒ")
print(f"ROI:                                    {roi_combined:>12.1f}%")
print(f"NPV (10% discount):                     {npv_combined:>12,.0f} ТҒ")
print(f"Payback Period:                         {payback_months_combined:>12} months")

combined_metrics = {
    'scenario': 'Combined Critical',
    'tco': tco_combined,
    'benefit': econ_benefit_combined,
    'net_profit': net_profit_combined,
    'roi': roi_combined,
    'npv': npv_combined,
    'payback_months': payback_months_combined,
    'horizon': '36 months'
}

# ============================================================================
# SAVE RESULTS
# ============================================================================
results_csv = """scenario,tco_tge,benefit_tge,net_profit_tge,roi_percent,npv_tge,payback_months,horizon
Baseline,{:.0f},{:.0f},{:.0f},{:.1f},{:.0f},{:.0f},36 months
High Costs (+30%),{:.0f},{:.0f},{:.0f},{:.1f},{:.0f},{:.0f},36 months
Low Benefit (-50%),{:.0f},{:.0f},{:.0f},{:.1f},{:.0f},{:.0f},36 months
Combined Critical,{:.0f},{:.0f},{:.0f},{:.1f},{:.0f},{:.0f},36 months""".format(
    baseline_metrics['tco'], baseline_metrics['benefit'], baseline_metrics['net_profit'],
    baseline_metrics['roi'], baseline_metrics['npv'], baseline_metrics['payback_months'],
    high_cost_metrics['tco'], high_cost_metrics['benefit'], high_cost_metrics['net_profit'],
    high_cost_metrics['roi'], high_cost_metrics['npv'], high_cost_metrics['payback_months'],
    low_benefit_metrics['tco'], low_benefit_metrics['benefit'], low_benefit_metrics['net_profit'],
    low_benefit_metrics['roi'], low_benefit_metrics['npv'], low_benefit_metrics['payback_months'],
    combined_metrics['tco'], combined_metrics['benefit'], combined_metrics['net_profit'],
    combined_metrics['roi'], combined_metrics['npv'], combined_metrics['payback_months']
)

import os
os.makedirs('docs/project-management/lab03', exist_ok=True)
with open('docs/project-management/lab03/financial-results-36months.csv', 'w', encoding='utf-8') as f:
    f.write(results_csv)

# Save 36-month model
df.to_csv('docs/project-management/lab03/financial-model-36months.csv', index=False)

print("\n✅ Results saved:")
print("   - financial-results-36months.csv")
print("   - financial-model-36months.csv")
print(f"\nExecution time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 70)
