#!/usr/bin/env python3
"""
ЛЗ 7: EMV (Expected Monetary Value) қайта есептеу
20 тәуекел × ықтималдық × әсер = EMV
"""

import pandas as pd
from datetime import datetime

# ==================== 20 RISK DEFINITIONS ====================

risks = [
    # risk_id, risk_name, probability, financial_impact_tge, category, notes
    ("R01", "Deployment қателері", 0.60, 500000, "Техникалық", "Docker орнату қателігі"),
    ("R02", "Өндіру қырсығы", 0.50, 750000, "Өндіру", "Python/FastAPI білік аз"),
    ("R03", "API интеграция қиындығы", 0.40, 400000, "Өндіру", "Database query slow"),
    ("R04", "Database backup/recovery", 0.35, 600000, "Технолог", "Деректер қайта құру"),
    ("R05", "R3 scope өндіргін", 0.30, 300000, "Құрылым", "MVP+R2 ғана"),
    ("R06", "Python requirements конфликті", 0.55, 500000, "Өндіру", "pip conflicts"),
    ("R07", "Құпия кілттер Git-те", 0.60, 1000000, "Қауіпсіздік", "Private key nginx/ssl/key.pem (Gitleaks)"),
    ("R08", "Коммуникация/требования ауысуы", 0.25, 400000, "Коммуникация", "Stakeholder өндіргі ауысуы"),
    ("R09", "React компонент сыйымдылығы", 0.50, 350000, "Технолог", "UI/UX реализация 2+ апта"),
    ("R10", "Талаптар өзгеруі", 0.35, 500000, "Құрылым", "PO деректер ауысуы"),
    ("R11", "FastAPI білік жеткіліксіз", 0.40, 450000, "Өндіру", "Backend разработчи оқу"),
    ("R12", "Өндіргін сыйымдылығы жоқ", 0.30, 300000, "Технолог", "Test данных жоқ"),
    ("R13", "Database query performance", 0.45, 600000, "Өндіру", "1000+ өндіктерінің нәтиненің"),
    ("R14", "CSRF/XSS атакасы", 0.50, 800000, "Қауіпсіздік", "Қауіпсіздік уязвимость"),
    ("R15", "Курс ауысуы/мерзім өндіргін", 0.20, 200000, "Коммуникация", "15 апта => 18 апта"),
    ("R16", "CSS framework өндіргін", 0.35, 250000, "Өндіру", "Tailwind CSS ітеме ауысу"),
    ("R17", "Docker registry push қателігі", 0.40, 500000, "Технолог", "Образ өндіргі"),
    ("R18", "Test coverage < 70%", 0.55, 600000, "Өндіру", "pytest орнатау, unit test"),
    ("R19", "Scope creep", 0.25, 400000, "Құрылым", "Stakeholder жаңа талаптар"),
    ("R20", "Деректер ақындау/breach", 0.60, 1500000, "Қауіпсіздік", "SQL injection, XSS, CSRF, құпия ақындау (Trivy)"),
]

# ==================== CALCULATE EMV ====================

print("=" * 100)
print("ЛЗ 7: EMV (EXPECTED MONETARY VALUE) ҚАЙТА ЕСЕПТЕУ")
print("=" * 100)
print()

# Create DataFrame
df = pd.DataFrame(risks, columns=["Risk ID", "Risk Name", "Probability", "Financial Impact (₸)", "Category", "Notes"])

# Calculate EMV
df["EMV (₸)"] = df["Probability"] * df["Financial Impact (₸)"]

# Sort by EMV descending
df_sorted = df.sort_values("EMV (₸)", ascending=False)

# Display all risks
print("20 РИСК АНЫҚТАМАСЫ (EMV бойынша кему ретімен)")
print("-" * 100)
print()

for idx, row in df_sorted.iterrows():
    print(f"{row['Risk ID']:4s} | {row['Risk Name']:40s} | P={row['Probability']:.0%} × ₸{row['Financial Impact (₸)']:>10,.0f} = ₸{row['EMV (₸)']:>12,.0f}")
    print(f"      | {row['Notes']}")
    print()

# Calculate totals
contingency = df["EMV (₸)"].sum()
management_reserve = contingency * 0.10
total_reserve = contingency + management_reserve

print("=" * 100)
print("ҚОРЫТЫНДЫСЫ")
print("=" * 100)
print()
print(f"Contingency резерв (20 risk EMV):  ₸{contingency:>15,.0f}")
print(f"Management резерв (10%):            ₸{management_reserve:>15,.0f}")
print(f"{'─' * 50}")
print(f"БАРЛЫҒЫ РИСК РЕЗЕРВ:                ₸{total_reserve:>15,.0f}")
print()

# Validation against expected values
print("ДӘЛДЕУ (VALIDATION)")
print("=" * 100)
print()

expected_contingency = 4927500
expected_management = 492750
expected_total = 5420250

print(f"Expected Contingency: ₸{expected_contingency:>15,.0f} | Actual: ₸{contingency:>15,.0f} | Match: {abs(contingency - expected_contingency) < 1}")
print(f"Expected Management:  ₸{expected_management:>15,.0f} | Actual: ₸{management_reserve:>15,.0f} | Match: {abs(management_reserve - expected_management) < 1}")
print(f"Expected Total:       ₸{expected_total:>15,.0f} | Actual: ₸{total_reserve:>15,.0f} | Match: {abs(total_reserve - expected_total) < 1}")
print()

if abs(contingency - expected_contingency) < 1 and abs(total_reserve - expected_total) < 1:
    print("✅ ДӘЛДЕУ ӨТТІ — ЕМВ есептеулері дұрыс")
else:
    print("⚠️ ДӘЛДЕУ СӘТСІЗ — Қайта есептеу қажет")
    print(f"   Contingency差異: {contingency - expected_contingency:>15,.0f}")
    print(f"   Total差異: {total_reserve - expected_total:>15,.0f}")

print()

# Top 5 risks by EMV
print("=" * 100)
print("ЕН МАҢЫЗДЫ 5 ТӘУЕКЕЛ (EMV БОЙЫНША)")
print("=" * 100)
print()

top5 = df_sorted.head(5)
for rank, (idx, row) in enumerate(top5.iterrows(), 1):
    print(f"{rank}. {row['Risk ID']:4s} | {row['Risk Name']:40s} | ₸{row['EMV (₸)']:>12,.0f} EMV ({row['Probability']:.0%} × ₸{row['Financial Impact (₸)']:>10,.0f})")

print()

# Save to CSV
output_csv = "risk-reserve-recalculated.csv"
df_sorted_output = df_sorted[["Risk ID", "Risk Name", "Probability", "Financial Impact (₸)", "EMV (₸)", "Category"]].copy()
df_sorted_output["Probability (%)"] = df_sorted_output["Probability"] * 100
df_sorted_output = df_sorted_output.drop("Probability", axis=1)
df_sorted_output.to_csv(output_csv, index=False)
print(f"✅ Нәтижелер сақталды: {output_csv}")
print()

# Summary statistics
print("=" * 100)
print("СТАТИСТИКА")
print("=" * 100)
print()
print(f"Жоғары EMV (> 600K ₸):      {len(df[df['EMV (₸)'] > 600000])} риск")
print(f"Орта EMV (300K–600K ₸):     {len(df[(df['EMV (₸)'] >= 300000) & (df['EMV (₸)'] <= 600000)])} риск")
print(f"Төмен EMV (< 300K ₸):       {len(df[df['EMV (₸)'] < 300000])} риск")
print()
print(f"Орта EMV/риск:              ₸{contingency/len(df):>12,.0f}")
print(f"Min EMV:                    ₸{df['EMV (₸)'].min():>12,.0f}")
print(f"Max EMV:                    ₸{df['EMV (₸)'].max():>12,.0f}")
print()

print("=" * 100)
print(f"Есептеу күні: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 100)
