"""Generate the Week 4 German-labelled performance dashboard from Global Superstore.
Output: dashboard.png  (1600x900, German labels, German number formatting)."""
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.ticker as mt
from matplotlib.patches import FancyBboxPatch

df = pd.read_csv('superstore_slim.csv')
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['year']  = df['Order Date'].dt.year
df['month'] = df['Order Date'].dt.to_period('M').dt.to_timestamp()

total_sales  = df['Sales'].sum()
total_profit = df['Profit'].sum()
margin       = total_profit / total_sales
orders       = df['Order ID'].nunique()
customers    = df['Customer ID'].nunique()
yoy_2014     = (df.loc[df.year==2014,'Sales'].sum()
                / df.loc[df.year==2013,'Sales'].sum() - 1)

# German number helpers
def de(n, dec=0):
    """Format number in German: 1.234,56"""
    s = f"{n:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

def de_money_mio(n):
    return f"{de(n/1e6, 2)} Mio. $"

INK    = "#1F3A5F"
TEAL   = "#2E86AB"
GOLD   = "#F18F01"
GREEN  = "#1B7F4B"
RED    = "#C0392B"
SOFT   = "#F4F6FA"
GREY   = "#8A95A5"

plt.rcParams['font.family'] = 'DejaVu Sans'
fig = plt.figure(figsize=(16, 9), facecolor=SOFT)

# Header bar
ax_h = fig.add_axes([0.0, 0.92, 1.0, 0.08]); ax_h.axis('off')
ax_h.add_patch(patches.Rectangle((0,0),1,1, transform=ax_h.transAxes, color=INK))
ax_h.text(0.015, 0.55, "GLOBAL SUPERSTORE",
          color="white", fontsize=22, fontweight='bold', va='center',
          transform=ax_h.transAxes)
ax_h.text(0.015, 0.18,
          f"Vierjährige Umsatz-, Gewinn- & Kundenanalyse  ·  2011-2014  ·  147 Länder",
          color="#C8D2E0", fontsize=11, va='center', transform=ax_h.transAxes)
ax_h.text(0.985, 0.55, "Erstellt mit Python (pandas, matplotlib)",
          color="#C8D2E0", fontsize=10, va='center', ha='right', style='italic',
          transform=ax_h.transAxes)

# KPI cards
def kpi(x, y, w, h, label, value, sub=None, sub_color=GREY):
    ax = fig.add_axes([x, y, w, h]); ax.axis('off')
    ax.add_patch(FancyBboxPatch((0.01, 0.05), 0.98, 0.9,
                                boxstyle="round,pad=0.01,rounding_size=0.04",
                                ec="#D8DEE9", fc="white", lw=1.2,
                                transform=ax.transAxes))
    ax.text(0.5, 0.78, label.upper(), color=GREY, fontsize=9,
            fontweight='bold', ha='center', va='center', transform=ax.transAxes)
    ax.text(0.5, 0.46, value, color=INK, fontsize=22, fontweight='bold',
            ha='center', va='center', transform=ax.transAxes)
    if sub:
        ax.text(0.5, 0.18, sub, color=sub_color, fontsize=10,
                ha='center', va='center', transform=ax.transAxes)

kpi(0.015, 0.78, 0.232, 0.12, "Umsatz gesamt", de_money_mio(total_sales),
    f"+{de(yoy_2014*100,0)} % VJ (2014)", GREEN)
kpi(0.255, 0.78, 0.232, 0.12, "Gewinn gesamt", de_money_mio(total_profit),
    f"{de(margin*100,1)} % Marge", INK)
kpi(0.495, 0.78, 0.232, 0.12, "Bestellungen", de(orders),
    f"{de(customers)} Kunden", INK)
kpi(0.735, 0.78, 0.250, 0.12, "Länder",       f"{df['Country'].nunique()}",
    "7 globale Märkte", INK)

def chart_box(x, y, w, h, title, subtitle=None):
    ax = fig.add_axes([x, y, w, h])
    ax.set_facecolor("white")
    for s in ax.spines.values(): s.set_color("#D8DEE9")
    ax.tick_params(colors=GREY, labelsize=9)
    ax.set_title(title, color=INK, fontsize=12, fontweight='bold',
                 loc='left', pad=8)
    if subtitle:
        ax.text(0, 1.02, subtitle, transform=ax.transAxes,
                color=GREY, fontsize=9)
    return ax

# Sales over time
ax1 = chart_box(0.015, 0.45, 0.47, 0.30,
                "Umsatzverlauf", "Monatlich, 2011-2014")
m = df.groupby('month')['Sales'].sum() / 1000
ax1.fill_between(m.index, m.values, color=TEAL, alpha=0.18)
ax1.plot(m.index, m.values, color=TEAL, lw=2)
ax1.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f"{de(v,0)} Tsd. $"))
ax1.grid(axis='y', color='#EEF1F5', zorder=0); ax1.set_axisbelow(True)

# Profit by Sub-Category (German names where they differ)
sub_de = {
    'Tables':'Tische', 'Fasteners':'Befestigungsmittel', 'Labels':'Etiketten',
    'Supplies':'Bürobedarf', 'Envelopes':'Umschläge', 'Furnishings':'Einrichtung',
    'Art':'Kunst', 'Machines':'Maschinen', 'Paper':'Papier', 'Binders':'Ordner',
    'Storage':'Aufbewahrung', 'Accessories':'Zubehör', 'Chairs':'Stühle',
    'Appliances':'Geräte', 'Bookcases':'Bücherregale', 'Phones':'Telefone',
    'Copiers':'Kopierer'
}
ax2 = chart_box(0.505, 0.45, 0.48, 0.30,
                "Gewinn nach Unterkategorie",
                "Nur Tische verlieren Geld - alle anderen profitabel")
sc = df.groupby('Sub-Category')['Profit'].sum().sort_values()
colors = [RED if v < 0 else GREEN if v > 100000 else TEAL for v in sc.values]
labels_de = [sub_de.get(s, s) for s in sc.index]
ax2.barh(labels_de, sc.values/1000, color=colors)
ax2.yaxis.set_tick_params(labelsize=8.5)
ax2.xaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f"{de(v,0)} Tsd."))
ax2.axvline(0, color="#444", lw=0.8)
ax2.grid(axis='x', color='#EEF1F5', zorder=0); ax2.set_axisbelow(True)

# Sales by Market
ax3 = chart_box(0.015, 0.08, 0.31, 0.30,
                "Umsatz nach Markt", "APAC & LATAM sind am volumenstärksten")
mkt = df.groupby('Market')['Sales'].sum().sort_values() / 1e6
ax3.barh(mkt.index, mkt.values, color=INK)
ax3.xaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f"{de(v,1)} Mio."))
ax3.grid(axis='x', color='#EEF1F5'); ax3.set_axisbelow(True)
for i, v in enumerate(mkt.values):
    ax3.text(v + 0.05, i, f"{de(v,1)} Mio. $", va='center', color=INK, fontsize=8.5)

# Discount vs Profit
ax4 = chart_box(0.34, 0.08, 0.31, 0.30,
                "Gewinn nach Rabattstufe", "Ab 20 % Rabatt => Verlust")
df['db'] = pd.cut(df['Discount'], bins=[-0.01, 0, 0.1, 0.2, 0.3, 0.5, 0.8],
                  labels=['0 %','1-10 %','11-20 %','21-30 %','31-50 %','51 %+'])
dp = df.groupby('db', observed=True)['Profit'].sum() / 1000
bcolors = [GREEN if v > 0 else RED for v in dp.values]
ax4.bar(dp.index.astype(str), dp.values, color=bcolors)
ax4.axhline(0, color="#444", lw=0.8)
ax4.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f"{de(v,0)} Tsd. $"))
ax4.grid(axis='y', color='#EEF1F5'); ax4.set_axisbelow(True)
ax4.tick_params(axis='x', labelsize=8.5)

# Segment
seg_de = {'Consumer':'Privatkunden', 'Corporate':'Geschäft', 'Home Office':'Home-Office'}
ax5 = chart_box(0.665, 0.08, 0.32, 0.30,
                "Gewinn nach Segment", "Privatkunden bringen über die Hälfte des Gewinns")
seg = df.groupby('Segment')['Profit'].sum().sort_values(ascending=False) / 1000
seg_colors = [INK, TEAL, GOLD]
bars = ax5.bar([seg_de[s] for s in seg.index], seg.values,
               color=seg_colors, width=0.55)
ax5.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f"{de(v,0)} Tsd. $"))
ax5.grid(axis='y', color='#EEF1F5'); ax5.set_axisbelow(True)
for b, v in zip(bars, seg.values):
    ax5.text(b.get_x()+b.get_width()/2, v+10, f"{de(v,0)} Tsd. $",
             ha='center', color=INK, fontsize=10, fontweight='bold')

# Footer
ax_f = fig.add_axes([0, 0.0, 1, 0.04]); ax_f.axis('off')
ax_f.text(0.015, 0.5,
          "Daten: Global Superstore (Tableau Sample, 51.290 Bestellungen)",
          color=GREY, fontsize=9, va='center', transform=ax_f.transAxes)
ax_f.text(0.985, 0.5, "Pavethran Muthukumaran  ·  Woche 4",
          color=GREY, fontsize=9, ha='right', va='center', transform=ax_f.transAxes)

plt.savefig('dashboard.png',
            dpi=130, facecolor=SOFT, bbox_inches='tight')
print("Saved dashboard.png (German labels)")
print(f"\nKey numbers used:")
print(f"  Sales: {de_money_mio(total_sales)}")
print(f"  Profit: {de_money_mio(total_profit)}")
print(f"  Margin: {de(margin*100,1)} %")
print(f"  Orders: {de(orders)}")
print(f"  Customers: {de(customers)}")
print(f"  YoY 2014: +{de(yoy_2014*100,0)} %")
