import pandas as pd, numpy as np, math
from scipy import stats
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("ab_test_data.csv")
g = df.groupby("group").agg(users=("user_id","count"), conversions=("converted","sum"),
                            revenue=("revenue_inr","sum"))
g["conv_rate"] = g.conversions / g.users
g["rev_per_user"] = g.revenue / g.users
c, v = g.loc["control"], g.loc["variant"]

# two-proportion z-test
p_pool = (c.conversions + v.conversions) / (c.users + v.users)
se = math.sqrt(p_pool*(1-p_pool)*(1/c.users + 1/v.users))
z = (v.conv_rate - c.conv_rate) / se
p_value = 2 * (1 - stats.norm.cdf(abs(z)))

# 95% confidence interval for the difference
se_diff = math.sqrt(c.conv_rate*(1-c.conv_rate)/c.users + v.conv_rate*(1-v.conv_rate)/v.users)
diff = v.conv_rate - c.conv_rate
lo, hi = diff - 1.96*se_diff, diff + 1.96*se_diff
lift = diff / c.conv_rate

out = f"""A/B TEST RESULTS
{g[['users','conversions','conv_rate','revenue','rev_per_user']].round(4).to_string()}

Difference in conversion rate: {diff*100:.2f} percentage points
Relative lift:                 {lift*100:.1f}%
95% CI for difference:         [{lo*100:.2f}, {hi*100:.2f}] percentage points
z-statistic:                   {z:.3f}
p-value (two-sided):           {p_value:.4f}
Significant at 5%?             {'YES' if p_value < 0.05 else 'NO'}
Revenue per user: control Rs {c.rev_per_user:.2f}, variant Rs {v.rev_per_user:.2f}
"""
open("results.txt","w").write(out); print(out)

fig, ax = plt.subplots(figsize=(7,5))
rates = [c.conv_rate*100, v.conv_rate*100]
errs  = [1.96*math.sqrt(c.conv_rate*(1-c.conv_rate)/c.users)*100, 1.96*math.sqrt(v.conv_rate*(1-v.conv_rate)/v.users)*100]
bars = ax.bar(["Control","Variant"], rates, yerr=errs, capsize=8, color=["#9ca3af","#059669"])
for b,r in zip(bars,rates): ax.text(b.get_x()+b.get_width()/2, 0.3, f"{r:.2f}%", ha="center", color="white", fontweight="bold", fontsize=14)
ax.set_ylabel("Conversion rate (%)"); ax.set_title("Conversion rate by group (with 95% CI)")
ax.spines[["top","right"]].set_visible(False); plt.tight_layout(); plt.savefig("conversion-chart.png", dpi=120)

# sample size needed per group to detect the observed difference (80% power, 5% significance)
p_bar = (c.conv_rate + v.conv_rate) / 2
n_needed = 2 * (1.96 + 0.84)**2 * p_bar*(1-p_bar) / diff**2
extra = f"Users needed per group to confirm a {diff*100:.2f} pp difference (80% power): about {n_needed:,.0f}\n"
open("results.txt","a").write(extra); print(extra)
