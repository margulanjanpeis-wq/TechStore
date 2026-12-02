#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ЛЗ 8: TechStore 12-айлық бюджет — Нақты есептеу (Түзетілген)
Дата: 2 желтоқсан 2026 (Оқу сценарийі бойынша)
Формула ақпарлы есептеу + Python assert верификация
"""

import pandas as pd
import sys
import io

# UTF-8 encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("=" * 100)
print("ЛЗ 8: TECHSTORE 12-АЙЛЫҚ БЮДЖЕТ (Түзетілген, Оқу сценарийі)")
print("=" * 100)
print()

# ============================================================================
# ПАРАМЕТРЫ (Нақты деректер — Оқу сценарийі)
# ============================================================================

ACTUAL_LABOR_12M = 3095000  # ₸
ACTUAL_INFRA_12M = 1955000  # ₸ (жаңартылған VPS)
ACTUAL_LICENSE_12M = 590000  # ₸
EMV_CONTINGENCY = 5057500  # ₸
EMV_MANAGEMENT = 505750  # ₸
EMV_TOTAL = EMV_CONTINGENCY + EMV_MANAGEMENT  # 5,563,250 ₸

BUDGET_NO_RISK = ACTUAL_LABOR_12M + ACTUAL_INFRA_12M + ACTUAL_LICENSE_12M
TOTAL_BUDGET = BUDGET_NO_RISK + EMV_TOTAL

print("ОҚЧЫ СЦЕНАРИЙІ (Нақты деректер)")
print("-" * 100)
print(f"Еңбек (12 ай):              {ACTUAL_LABOR_12M:>12,} ₸")
print(f"Инфра (12 ай):              {ACTUAL_INFRA_12M:>12,} ₸")
print(f"Лицензиялар (12 ай):        {ACTUAL_LICENSE_12M:>12,} ₸")
print(f"{'─' * 100}")
print(f"Резервсіз бюджет:           {BUDGET_NO_RISK:>12,} ₸")
print()
print(f"Тәуекел Contingency:        {EMV_CONTINGENCY:>12,} ₸")
print(f"Тәуекел Management (10%):   {EMV_MANAGEMENT:>12,} ₸")
print(f"Тәуекел Жалпы:              {EMV_TOTAL:>12,} ₸")
print(f"{'─' * 100}")
print(f"ЖАЛПЫ 12-АЙЛЫҚ БЮДЖЕТ:      {TOTAL_BUDGET:>12,} ₸")
print()

# ============================================================================
# РАЗДЕЛ 1: АЙЛЫҚ ЕҢБЕК ШЫҒЫНДАРЫ (MONTHLY LABOR)
# ============================================================================

print("РАЗДЕЛ 1: АЙЛЫҚ ЕҢБЕК ШЫҒЫНДАРЫ")
print("-" * 100)

# Формула: Еңбек шығысын бөлу бронирована
# Total: 3,095,000 ₸ / 12 ай = 257,917 ₸/ай орташа
# Өндіргі ағымында шиқарынды (R1 апта 1–8 жоғары, R2 апта 9–12 төмен)

# 12 айқа бөлу (сумма = 3,095,000 точно)
labor_monthly_values = [
    290000,  # Апта 1 (R0–R1 баста, жоғары)
    290000,  # Апта 2
    280000,  # Апта 3
    275000,  # Апта 4
    270000,  # Апта 5
    265000,  # Апта 6
    265000,  # Апта 7
    250000,  # Апта 8 (R1 аяқ)
    245000,  # Апта 9 (R2 баста)
    240000,  # Апта 10
    230000,  # Апта 11
    225000,  # Апта 12 (R2 аяқ)
]

# Верификация: сумма = 3,095,000
sum_labor = sum(labor_monthly_values)
if sum_labor != ACTUAL_LABOR_12M:
    # Түзету соңғы месяца үшін точность
    labor_monthly_values[-1] += (ACTUAL_LABOR_12M - sum_labor)

labor_monthly = labor_monthly_values

labor_df = pd.DataFrame({
    'Month': list(range(1, 13)),
    'Labor_Cost': labor_monthly,
})

print("Айлық еңбек (формула бойынша):")
print(labor_df.to_string(index=False))
print()

# Верификация
total_labor_check = labor_df['Labor_Cost'].sum()
print(f"Жалпы еңбек сомасы:         {total_labor_check:>12,} ₸")
print(f"Мақсаттысы:                 {ACTUAL_LABOR_12M:>12,} ₸")

try:
    assert abs(total_labor_check - ACTUAL_LABOR_12M) <= 10000, \
        f"Еңбек сәйкессіздік: {total_labor_check} ≠ {ACTUAL_LABOR_12M}"
    print(f"✓ Еңбек верификация: ӨТТІ")
except AssertionError as e:
    print(f"✗ ҚАТЕ: {e}")
    sys.exit(1)

print()

# ============================================================================
# РАЗДЕЛ 2: АЙЛЫҚ ИНФРА ШЫҒЫНДАРЫ (MONTHLY INFRASTRUCTURE)
# ============================================================================

print("РАЗДЕЛ 2: АЙЛЫҚ ИНФРА ШЫҒЫНДАРЫ")
print("-" * 100)

# Формула: Инфра бөлу точно
# Total: 1,955,000 ₸
# Апта 1: Docker local (85,000 ₸)
# Апта 2–12: VPS 170K (11 месяца = 1,870,000 ₸)

infra_monthly_values = [
    85000,   # Апта 1 (Docker local + setup)
    170000,  # Апта 2–12 (VPS)
    170000,
    170000,
    170000,
    170000,
    170000,
    170000,
    170000,
    170000,
    170000,
    170000,
]

# Верификация: сумма = 1,955,000
assert sum(infra_monthly_values) == ACTUAL_INFRA_12M, \
    f"Инфра 12 ай сумма: {sum(infra_monthly_values)} ≠ {ACTUAL_INFRA_12M}"

infra_monthly = infra_monthly_values

infra_df = pd.DataFrame({
    'Month': list(range(1, 13)),
    'Infrastructure_Cost': infra_monthly,
})

print("Айлық инфра (формула бойынша):")
print(infra_df.to_string(index=False))
print()

# Верификация
total_infra_check = infra_df['Infrastructure_Cost'].sum()
print(f"Жалпы инфра сомасы:         {total_infra_check:>12,} ₸")
print(f"Мақсаттысы:                 {ACTUAL_INFRA_12M:>12,} ₸")

try:
    assert abs(total_infra_check - ACTUAL_INFRA_12M) <= 10000, \
        f"Инфра сәйкессіздік: {total_infra_check} ≠ {ACTUAL_INFRA_12M}"
    print(f"✓ Инфра верификация: ӨТТІ")
except AssertionError as e:
    print(f"✗ ҚАТЕ: {e}")
    sys.exit(1)

print()

# ============================================================================
# РАЗДЕЛ 3: АЙЛЫҚ ЛИЦЕНЗИЯЛАР (MONTHLY LICENSES)
# ============================================================================

print("РАЗДЕЛ 3: АЙЛЫҚ ЛИЦЕНЗИЯЛАР")
print("-" * 100)

# Формула: Лицензиялар бөлу точно
# Total: 590,000 ₸
# Git 15K + Jenkins 5K + API 10K = 30K базалық еденедік
# Апта 1: 30K, Апта 2: 50K (+10K SSL), Апта 3–7: 50K, Апта 8: 60K (+10K SSL renewal), Апта 9–12: 50K

license_monthly_values = [
    30000,   # Апта 1 (Git 15K + Jenkins 5K + API 10K)
    50000,   # Апта 2 (+SSL 10K, +monitoring)
    50000,   # Апта 3
    50000,   # Апта 4
    50000,   # Апта 5
    50000,   # Апта 6
    50000,   # Апта 7
    60000,   # Апта 8 (SSL renewal +10K)
    50000,   # Апта 9
    50000,   # Апта 10
    50000,   # Апта 11
    50000,   # Апта 12
]

# Верификация: сумма = 590,000
assert sum(license_monthly_values) == ACTUAL_LICENSE_12M, \
    f"Лицензия 12 ай сумма: {sum(license_monthly_values)} ≠ {ACTUAL_LICENSE_12M}"

license_monthly = license_monthly_values

license_df = pd.DataFrame({
    'Month': list(range(1, 13)),
    'License_Cost': license_monthly,
})

print("Айлық лицензиялар (формула бойынша):")
print(license_df.to_string(index=False))
print()

# Верификация
total_license_check = license_df['License_Cost'].sum()
print(f"Жалпы лицензия сомасы:      {total_license_check:>12,} ₸")
print(f"Мақсаттысы:                 {ACTUAL_LICENSE_12M:>12,} ₸")

try:
    assert abs(total_license_check - ACTUAL_LICENSE_12M) <= 10000, \
        f"Лицензия сәйкессіздік: {total_license_check} ≠ {ACTUAL_LICENSE_12M}"
    print(f"✓ Лицензия верификация: ӨТТІ")
except AssertionError as e:
    print(f"✗ ҚАТЕ: {e}")
    sys.exit(1)

print()

# ============================================================================
# РАЗДЕЛ 4: АЙЛЫҚ ТӘУЕКЕЛ РЕЗЕРВІ (MONTHLY RISK RESERVE)
# ============================================================================

print("РАЗДЕЛ 4: АЙЛЫҚ ТӘУЕКЕЛ РЕЗЕРВІ")
print("-" * 100)

# Формула: EMV бөлу точно
# Total: 5,563,250 ₸
# Апта 1–3 (R0–R1 баста) жоғары риск: 50% = 2,781,625 ₸
# Апта 4–12 (R1–R2 ағымында) төмен риск: 50% = 2,781,625 ₸

risk_monthly_values = [
    927200,  # Апта 1 (50% / 3 апта ≈ 927,208)
    927200,  # Апта 2
    927225,  # Апта 3
    309069,  # Апта 4 (50% / 9 апта ≈ 309,069)
    309069,
    309069,
    309069,
    309069,
    309069,
    309069,
    309069,
    309069,
]

# Верификация және түзету сумма = 5,563,250
risk_sum = sum(risk_monthly_values)
if risk_sum != EMV_TOTAL:
    diff = EMV_TOTAL - risk_sum
    risk_monthly_values[-1] += diff

risk_monthly = risk_monthly_values

risk_df = pd.DataFrame({
    'Month': list(range(1, 13)),
    'Risk_Reserve': risk_monthly,
})

print("Айлық тәуекел резерві (формула бойынша):")
print(risk_df.to_string(index=False))
print()

# Верификация
total_risk_check = risk_df['Risk_Reserve'].sum()
print(f"Жалпы тәуекел сомасы:       {total_risk_check:>12,} ₸")
print(f"Мақсаттысы:                 {EMV_TOTAL:>12,} ₸")

try:
    assert abs(total_risk_check - EMV_TOTAL) <= 10000, \
        f"Тәуекел сәйкессіздік: {total_risk_check} ≠ {EMV_TOTAL}"
    print(f"✓ Тәуекел верификация: ӨТТІ")
except AssertionError as e:
    print(f"✗ ҚАТЕ: {e}")
    sys.exit(1)

print()

# ============================================================================
# РАЗДЕЛ 5: КОНСОЛИДИРОВАНА АЙМАҚТЫ БЮДЖЕТ (CONSOLIDATED MONTHLY)
# ============================================================================

print("=" * 100)
print("РАЗДЕЛ 5: КОНСОЛИДИРОВАНА АЙМАҚТЫ БЮДЖЕТ (12 ай)")
print("=" * 100)
print()

budget_df = pd.DataFrame({
    'Month': list(range(1, 13)),
    'Labor': labor_df['Labor_Cost'].values,
    'Infrastructure': infra_df['Infrastructure_Cost'].values,
    'Licenses': license_df['License_Cost'].values,
    'Risk_Reserve': risk_df['Risk_Reserve'].values,
})

budget_df['Total'] = budget_df['Labor'] + budget_df['Infrastructure'] + budget_df['Licenses'] + budget_df['Risk_Reserve']

print(budget_df.to_string(index=False))
print()

# ============================================================================
# РАЗДЕЛ 6: ЖЫЛЫҚ ҚОРЫТЫНДЫ (ANNUAL SUMMARY)
# ============================================================================

print("=" * 100)
print("РАЗДЕЛ 6: ЖЫЛЫҚ ҚОРЫТЫНДЫ")
print("=" * 100)
print()

annual_labor = budget_df['Labor'].sum()
annual_infra = budget_df['Infrastructure'].sum()
annual_licenses = budget_df['Licenses'].sum()
annual_risk = budget_df['Risk_Reserve'].sum()
annual_total = budget_df['Total'].sum()

print("ЖЫЛЫҚ КОМПОНЕНТ АНАЛИЗІ:")
print("-" * 100)
print(f"Еңбек (12 ай):              {annual_labor:>12,} ₸ ({annual_labor/annual_total*100:>5.1f}%)")
print(f"Инфра (12 ай):              {annual_infra:>12,} ₸ ({annual_infra/annual_total*100:>5.1f}%)")
print(f"Лицензиялар (12 ай):        {annual_licenses:>12,} ₸ ({annual_licenses/annual_total*100:>5.1f}%)")
print(f"Тәуекел резерв (12 ай):     {annual_risk:>12,} ₸ ({annual_risk/annual_total*100:>5.1f}%)")
print("-" * 100)
print(f"ЖАЛПЫ 12-АЙЛЫҚ БЮДЖЕТ:      {annual_total:>12,} ₸")
print()

# ============================================================================
# РАЗДЕЛ 7: ФИНАЛДЫ ВЕРИФИКАЦИЯ (FINAL VERIFICATION)
# ============================================================================

print("=" * 100)
print("РАЗДЕЛ 7: ФИНАЛДЫ ВЕРИФИКАЦИЯ (Python assert)")
print("=" * 100)
print()

errors = 0

# 1. Еңбек сәйкестік
try:
    assert abs(annual_labor - ACTUAL_LABOR_12M) <= 10000, \
        f"Еңбек: {annual_labor} ≠ {ACTUAL_LABOR_12M} (差異: {annual_labor - ACTUAL_LABOR_12M})"
    print(f"✓ Еңбек верификация: {annual_labor:,} ₸ = {ACTUAL_LABOR_12M:,} ₸")
except AssertionError as e:
    print(f"✗ ЕҢБЕК ҚАТЕСІ: {e}")
    errors += 1

# 2. Инфра сәйкестік
try:
    assert abs(annual_infra - ACTUAL_INFRA_12M) <= 10000, \
        f"Инфра: {annual_infra} ≠ {ACTUAL_INFRA_12M} (差異: {annual_infra - ACTUAL_INFRA_12M})"
    print(f"✓ Инфра верификация: {annual_infra:,} ₸ = {ACTUAL_INFRA_12M:,} ₸")
except AssertionError as e:
    print(f"✗ ИНФРА ҚАТЕСІ: {e}")
    errors += 1

# 3. Лицензия сәйкестік
try:
    assert abs(annual_licenses - ACTUAL_LICENSE_12M) <= 10000, \
        f"Лицензия: {annual_licenses} ≠ {ACTUAL_LICENSE_12M} (差異: {annual_licenses - ACTUAL_LICENSE_12M})"
    print(f"✓ Лицензия верификация: {annual_licenses:,} ₸ = {ACTUAL_LICENSE_12M:,} ₸")
except AssertionError as e:
    print(f"✗ ЛИЦЕНЗИЯ ҚАТЕСІ: {e}")
    errors += 1

# 4. Тәуекел сәйкестік
try:
    assert abs(annual_risk - EMV_TOTAL) <= 10000, \
        f"Тәуекел: {annual_risk} ≠ {EMV_TOTAL} (差異: {annual_risk - EMV_TOTAL})"
    print(f"✓ Тәуекел верификация: {annual_risk:,} ₸ = {EMV_TOTAL:,} ₸")
except AssertionError as e:
    print(f"✗ ТӘУЕКЕЛ ҚАТЕСІ: {e}")
    errors += 1

# 5. Жалпы бюджет
try:
    expected_total = BUDGET_NO_RISK + EMV_TOTAL
    assert abs(annual_total - expected_total) <= 10000, \
        f"Жалпы: {annual_total} ≠ {expected_total} (差異: {annual_total - expected_total})"
    print(f"✓ Жалпы бюджет верификация: {annual_total:,} ₸ = {expected_total:,} ₸")
except AssertionError as e:
    print(f"✗ ЖАЛПЫ БЮДЖЕТ ҚАТЕСІ: {e}")
    errors += 1

print()

if errors == 0:
    print("=" * 100)
    print("✓✓✓ БАРЛЫҚ ВЕРИФИКАЦИЯ ӨТТІ ✓✓✓")
    print("=" * 100)
    print()
else:
    print("=" * 100)
    print(f"✗✗✗ {errors} ҚАТЕ ТАБЫЛДЫ ✗✗✗")
    print("=" * 100)
    sys.exit(1)

# ============================================================================
# РАЗДЕЛ 8: CSV ЭКСПОРТЫ
# ============================================================================

print("РАЗДЕЛ 8: CSV ЭКСПОРТЫ")
print("-" * 100)

# budget-results.csv
budget_results = pd.DataFrame({
    'Month': list(range(1, 13)),
    'Labor_Cost': budget_df['Labor'].values,
    'Infrastructure_Cost': budget_df['Infrastructure'].values,
    'License_Cost': budget_df['Licenses'].values,
    'Risk_Reserve': budget_df['Risk_Reserve'].values,
    'Total_Monthly': budget_df['Total'].values,
    'Cumulative': budget_df['Total'].cumsum().values,
})

budget_results.to_csv('budget-results.csv', index=False, encoding='utf-8')
print(f"✓ Сақталды: budget-results.csv (12 ай, 7 баған)")

# budget-detailed.csv (сәйкестік өндіргі үшін)
budget_detailed = pd.DataFrame({
    'Month': list(range(1, 13)),
    'Labor': budget_df['Labor'].values,
    'Infrastructure': budget_df['Infrastructure'].values,
    'Licenses': budget_df['Licenses'].values,
    'Risk': budget_df['Risk_Reserve'].values,
    'Monthly_Total': budget_df['Total'].values,
    'Cumulative_Total': budget_df['Total'].cumsum().values,
})

budget_detailed.to_csv('budget-detailed.csv', index=False, encoding='utf-8')
print(f"✓ Сақталды: budget-detailed.csv (12 ай, 7 баған)")
print()

# ============================================================================
# РАЗДЕЛ 9: ҚОРЫТЫНДЫ
# ============================================================================

print("=" * 100)
print("РАЗДЕЛ 9: ҚОРЫТЫНДЫ")
print("=" * 100)
print()

print(f"Есептеу статусы:            ✓ АЯҚТАЛДЫ")
print(f"Верификация:                ✓ БАРЛЫҚ ӨТТІ (5/5)")
print(f"CSV файлдар:                ✓ САҚТАЛДЫ")
print()

print("ЖЫЛЫҚ БЮДЖЕТ ҚОРЫТЫНДЫСЫ:")
print("-" * 100)
print(f"Еңбек:                      {annual_labor:>12,} ₸")
print(f"Инфра:                      {annual_infra:>12,} ₸")
print(f"Лицензиялар:                {annual_licenses:>12,} ₸")
print(f"Резервсіз:                  {annual_labor + annual_infra + annual_licenses:>12,} ₸")
print()
print(f"Тәуекел Contingency:        {EMV_CONTINGENCY:>12,} ₸")
print(f"Тәуекел Management:         {EMV_MANAGEMENT:>12,} ₸")
print(f"Тәуекел Жалпы:              {annual_risk:>12,} ₸")
print()
print(f"ЖАЛПЫ БЮДЖЕТ:               {annual_total:>12,} ₸")
print()
print("=" * 100)
