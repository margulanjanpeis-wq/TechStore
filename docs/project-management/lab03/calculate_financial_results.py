#!/usr/bin/env python3
"""
Financial calculations for ЛЗ 3 (Lab 03) - Business Case & Financial Model
Calculates: TCO, ROI, NPV, Payback Period for 4 scenarios
Date: 27 November 2026
"""

import pandas as pd
import numpy as np
from datetime import datetime

# Read financial model data
import os
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'financial-model.csv')
df = pd.read_csv(csv_path)

# Constants
DISCOUNT_RATE = 0.10  # 10% discount rate for NPV
DEV_HOURLY_RATE = 2500  # ТҒ per hour

print("=" * 70)
print("FINANCIAL CALCULATIONS FOR TECHSTORE (ЛЗ 3)")
print(f"Date: {datetime.now().strftime('%Y-%m-%d')}")
print("=" * 70)

# ============================================================================
# BASELINE SCENARIO
# ============================================================================
print("\n" + "=" * 70)
print("SCENARIO 1: BASELINE (ЦЕЛЕВОЙ СЦЕНАРИЙ)")
print("=" * 70)

# Calculate total costs for baseline
dev_cost_baseline = df['development_hours'].sum() * DEV_HOURLY_RATE
infrastructure_cost_baseline = df['infrastructure_cost_tge'].sum()
license_cost_baseline = df['license_cost_tge'].sum()
training_cost_baseline = df['training_cost_tge'].sum()
support_cost_baseline = df['support_cost_tge'].sum()

tco_baseline = (dev_cost_baseline + infrastructure_cost_baseline + 
                license_cost_baseline + training_cost_baseline + support_cost_baseline)

# Economic benefit
econ_benefit_baseline = df['economic_benefit_tge'].sum()

# Net profit
net_profit_baseline = econ_benefit_baseline - tco_baseline

# ROI
roi_baseline = (net_profit_baseline / tco_baseline) * 100

# NPV calculation (monthly discount)
months = len(df)
cash_flows = -df['total_cost_tge'].values + df['economic_benefit_tge'].values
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

print(f"Development Cost:        {dev_cost_baseline:>12,.0f} ТҒ")
print(f"Infrastructure:          {infrastructure_cost_baseline:>12,.0f} ТҒ")
print(f"License:                 {license_cost_baseline:>12,.0f} ТҒ")
print(f"Training:                {training_cost_baseline:>12,.0f} ТҒ")
print(f"Support:                 {support_cost_baseline:>12,.0f} ТҒ")
print(f"{'─' * 70}")
print(f"TCO (3 years):           {tco_baseline:>12,.0f} ТҒ")
print(f"Economic Benefit (3 yr): {econ_benefit_baseline:>12,.0f} ТҒ")
print(f"Net Profit:              {net_profit_baseline:>12,.0f} ТҒ")
print(f"ROI:                     {roi_baseline:>12.1f}%")
print(f"NPV (10% discount):      {npv_baseline:>12,.0f} ТҒ")
print(f"Payback Period:          {payback_months:>12} months")

baseline_metrics = {
    'scenario': 'Baseline',
    'tco': tco_baseline,
    'benefit': econ_benefit_baseline,
    'net_profit': net_profit_baseline,
    'roi': roi_baseline,
    'npv': npv_baseline,
    'payback_months': payback_months
}

# ============================================================================
# SCENARIO 2: HIGH COSTS (+30%)
# ============================================================================
print("\n" + "=" * 70)
print("SCENARIO 2: HIGH COSTS (+30%)")
print("=" * 70)

dev_cost_high = dev_cost_baseline * 1.3
infrastructure_cost_high = infrastructure_cost_baseline * 1.3
license_cost_high = license_cost_baseline * 1.3
training_cost_high = training_cost_baseline * 1.3
support_cost_high = support_cost_baseline * 1.3

tco_high = (dev_cost_high + infrastructure_cost_high + 
            license_cost_high + training_cost_high + support_cost_high)

econ_benefit_high = econ_benefit_baseline  # Benefit unchanged
net_profit_high = econ_benefit_high - tco_high
roi_high = (net_profit_high / tco_high) * 100

# NPV with +30% costs
df_high = df.copy()
df_high['total_cost_tge'] = df['total_cost_tge'] * 1.3
cash_flows_high = -df_high['total_cost_tge'].values + df_high['economic_benefit_tge'].values
npv_high = np.sum(np.array(cash_flows_high) * np.array(discount_factors))

# Payback
cumulative_cf_high = np.cumsum(cash_flows_high)
payback_months_high = None
for i, cf in enumerate(cumulative_cf_high):
    if cf >= 0:
        payback_months_high = i + 1
        break
payback_months_high = payback_months_high or months

print(f"TCO (3 years):           {tco_high:>12,.0f} ТҒ (+{tco_high - tco_baseline:,.0f})")
print(f"Economic Benefit (3 yr): {econ_benefit_high:>12,.0f} ТҒ")
print(f"Net Profit:              {net_profit_high:>12,.0f} ТҒ")
print(f"ROI:                     {roi_high:>12.1f}%")
print(f"NPV (10% discount):      {npv_high:>12,.0f} ТҒ")
print(f"Payback Period:          {payback_months_high:>12} months")

high_cost_metrics = {
    'scenario': 'High Costs (+30%)',
    'tco': tco_high,
    'benefit': econ_benefit_high,
    'net_profit': net_profit_high,
    'roi': roi_high,
    'npv': npv_high,
    'payback_months': payback_months_high
}

# ============================================================================
# SCENARIO 3: LOW BENEFIT (−50%)
# ============================================================================
print("\n" + "=" * 70)
print("SCENARIO 3: LOW BENEFIT (−50%)")
print("=" * 70)

tco_low_benefit = tco_baseline  # Costs unchanged
econ_benefit_low = econ_benefit_baseline * 0.5
net_profit_low = econ_benefit_low - tco_low_benefit
roi_low = (net_profit_low / tco_low_benefit) * 100

# NPV with −50% benefit
df_low = df.copy()
df_low['economic_benefit_tge'] = df['economic_benefit_tge'] * 0.5
cash_flows_low = -df_low['total_cost_tge'].values + df_low['economic_benefit_tge'].values
npv_low = np.sum(np.array(cash_flows_low) * np.array(discount_factors))

# Payback
cumulative_cf_low = np.cumsum(cash_flows_low)
payback_months_low = None
for i, cf in enumerate(cumulative_cf_low):
    if cf >= 0:
        payback_months_low = i + 1
        break
payback_months_low = payback_months_low or months

print(f"TCO (3 years):           {tco_low_benefit:>12,.0f} ТҒ")
print(f"Economic Benefit (3 yr): {econ_benefit_low:>12,.0f} ТҒ (−{econ_benefit_baseline - econ_benefit_low:,.0f})")
print(f"Net Profit:              {net_profit_low:>12,.0f} ТҒ")
print(f"ROI:                     {roi_low:>12.1f}%")
print(f"NPV (10% discount):      {npv_low:>12,.0f} ТҒ")
print(f"Payback Period:          {payback_months_low:>12} months")

low_benefit_metrics = {
    'scenario': 'Low Benefit (−50%)',
    'tco': tco_low_benefit,
    'benefit': econ_benefit_low,
    'net_profit': net_profit_low,
    'roi': roi_low,
    'npv': npv_low,
    'payback_months': payback_months_low
}

# ============================================================================
# SCENARIO 4: COMBINED CRITICAL (−50% benefit + 30% costs)
# ============================================================================
print("\n" + "=" * 70)
print("SCENARIO 4: COMBINED CRITICAL (+30% costs, −50% benefit)")
print("=" * 70)

dev_cost_combined = dev_cost_baseline * 1.3
infrastructure_cost_combined = infrastructure_cost_baseline * 1.3
license_cost_combined = license_cost_baseline * 1.3
training_cost_combined = training_cost_baseline * 1.3
support_cost_combined = support_cost_baseline * 1.3

tco_combined = (dev_cost_combined + infrastructure_cost_combined + 
                license_cost_combined + training_cost_combined + support_cost_combined)

econ_benefit_combined = econ_benefit_baseline * 0.5
net_profit_combined = econ_benefit_combined - tco_combined
roi_combined = (net_profit_combined / tco_combined) * 100

# NPV combined
df_combined = df.copy()
df_combined['total_cost_tge'] = df['total_cost_tge'] * 1.3
df_combined['economic_benefit_tge'] = df['economic_benefit_tge'] * 0.5
cash_flows_combined = -df_combined['total_cost_tge'].values + df_combined['economic_benefit_tge'].values
npv_combined = np.sum(np.array(cash_flows_combined) * np.array(discount_factors))

# Payback
cumulative_cf_combined = np.cumsum(cash_flows_combined)
payback_months_combined = None
for i, cf in enumerate(cumulative_cf_combined):
    if cf >= 0:
        payback_months_combined = i + 1
        break
payback_months_combined = payback_months_combined or months

print(f"TCO (3 years):           {tco_combined:>12,.0f} ТҒ (+{tco_combined - tco_baseline:,.0f})")
print(f"Economic Benefit (3 yr): {econ_benefit_combined:>12,.0f} ТҒ (−{econ_benefit_baseline - econ_benefit_combined:,.0f})")
print(f"Net Profit:              {net_profit_combined:>12,.0f} ТҒ")
print(f"ROI:                     {roi_combined:>12.1f}%")
print(f"NPV (10% discount):      {npv_combined:>12,.0f} ТҒ")
print(f"Payback Period:          {payback_months_combined:>12} months")

combined_metrics = {
    'scenario': 'Combined Critical',
    'tco': tco_combined,
    'benefit': econ_benefit_combined,
    'net_profit': net_profit_combined,
    'roi': roi_combined,
    'npv': npv_combined,
    'payback_months': payback_months_combined
}

# ============================================================================
# SUMMARY TABLE
# ============================================================================
print("\n" + "=" * 70)
print("SUMMARY TABLE - ALL SCENARIOS")
print("=" * 70)

summary_data = [baseline_metrics, high_cost_metrics, low_benefit_metrics, combined_metrics]
summary_df = pd.DataFrame(summary_data)

print("\n" + summary_df.to_string(index=False))

# ============================================================================
# SAVE RESULTS TO CSV
# ============================================================================
results_csv = """scenario,tco_tge,benefit_tge,net_profit_tge,roi_percent,npv_tge,payback_months
Baseline,{:.0f},{:.0f},{:.0f},{:.1f},{:.0f},{:.0f}
High Costs (+30%),{:.0f},{:.0f},{:.0f},{:.1f},{:.0f},{:.0f}
Low Benefit (-50%),{:.0f},{:.0f},{:.0f},{:.1f},{:.0f},{:.0f}
Combined Critical,{:.0f},{:.0f},{:.0f},{:.1f},{:.0f},{:.0f}""".format(
    baseline_metrics['tco'], baseline_metrics['benefit'], baseline_metrics['net_profit'],
    baseline_metrics['roi'], baseline_metrics['npv'], baseline_metrics['payback_months'],
    high_cost_metrics['tco'], high_cost_metrics['benefit'], high_cost_metrics['net_profit'],
    high_cost_metrics['roi'], high_cost_metrics['npv'], high_cost_metrics['payback_months'],
    low_benefit_metrics['tco'], low_benefit_metrics['benefit'], low_benefit_metrics['net_profit'],
    low_benefit_metrics['roi'], low_benefit_metrics['npv'], low_benefit_metrics['payback_months'],
    combined_metrics['tco'], combined_metrics['benefit'], combined_metrics['net_profit'],
    combined_metrics['roi'], combined_metrics['npv'], combined_metrics['payback_months']
)

results_path = os.path.join(script_dir, 'financial-results.csv')
with open(results_path, 'w', encoding='utf-8') as f:
    f.write(results_csv)

print("\n✅ Results saved to financial-results.csv")
print(f"\nTotal execution time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 70)
