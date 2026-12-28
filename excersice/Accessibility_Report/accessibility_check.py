"""WCAG contrast ratios and colour-blindness simulation; rebuilds the fixed charts 6-8.
Run from the repository folder that contains Cleaned_Data/:  python accessibility_check.py
"""
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns

def lin(h):
    c = np.array([int(h[i:i+2], 16) for i in (1, 3, 5)]) / 255
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def lum(h): return float(lin(h) @ [0.2126, 0.7152, 0.0722])
def ratio(a, b):
    x, y = sorted([lum(a), lum(b)], reverse=True); return (x + .05) / (y + .05)

# Machado et al. (2009), severity 1.0, applied to linear RGB
CVD = {"protan": [[.152286,1.052583,-.204868],[.114503,.786281,.099216],[-.003882,-.048116,1.051998]],
       "deutan": [[.367322,.860646,-.227968],[.280085,.672501,.047413],[-.011820,.042940,.968881]],
       "tritan": [[1.255528,-.076749,-.178779],[-.078411,.930809,.147602],[.004733,.691367,.303900]]}
def sim(h, k):
    c = np.clip(np.array(CVD[k]) @ lin(h), 0, 1)
    s = np.where(c <= .0031308, 12.92*c, 1.055*c**(1/2.4) - .055)
    return "#%02X%02X%02X" % tuple(int(round(v*255)) for v in s)

GREY, BLUE, ORANGE, PURPLE = "#595959", "#0072B2", "#D55E00", "#AA4499"
W = "#FFFFFF"

def charts(out):
    out.mkdir(parents=True, exist_ok=True)
    g = pd.read_csv("Cleaned_Data/youth_unemployment_gender_countries.csv")
    # chart 6
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(data=g, x="sex", y="unemployment_rate", color=BLUE, saturation=1,
                err_kws={"color": "#000000"}, capsize=.1, seed=1, ax=ax)
    m = g.groupby("sex").unemployment_rate.mean()
    for i, t in enumerate(ax.get_xticklabels()):
        ax.text(i, 1, f"{m[t.get_text()]:.2f}%", ha="center", color=W, fontsize=13)
    ax.set(title="Average Youth Unemployment by Gender (2016–2025)", xlabel="Gender",
           ylabel="Average unemployment rate (%)")
    fig.text(.01, .005, "Error bars: 95% bootstrap confidence interval", fontsize=9, color=GREY)
    fig.tight_layout(rect=(0, .03, 1, 1)); fig.savefig(out/"chart6.png", dpi=250); plt.close(fig)
    # charts 7 and 8
    def lines(t, key, styles, title, name):
        fig, ax = plt.subplots(figsize=(12, 6))
        for level, (label, col, mk, ls) in styles.items():
            s = t[t[key] == level].sort_values("year")
            ax.plot(s.year, s.unemployment_rate, color=col, marker=mk, ls=ls, lw=2.5, ms=7, label=label)
            y = s.unemployment_rate.iloc[-1]
            ax.text(2025.2, y, f"{label} {y:.1f}%", color=col, va="center", fontsize=11)
        ax.set(title=title, xlabel="Year", ylabel="Youth unemployment rate (%)",
               xticks=range(2016, 2026), xlim=(2015.7, 2028))
        ax.grid(alpha=.3); ax.legend(handlelength=4)
        fig.tight_layout(); fig.savefig(out/name, dpi=250); plt.close(fig)
    t = g.groupby(["year", "sex"]).unemployment_rate.mean().reset_index()
    lines(t, "sex", {"Females": ("Females", BLUE, "o", "-"), "Males": ("Males", ORANGE, "s", "--")},
          "Youth Unemployment by Gender Across European Countries (2016–2025)", "chart7.png")
    e = pd.read_csv("Cleaned_Data/youth_unemployment_education_analysis.csv")
    t = e.groupby(["year", "education_level"]).unemployment_rate.mean().reset_index()
    def pick(s): return next(l for l in t.education_level.unique() if l.startswith(s))
    lines(t, "education_level", {
        pick("Less than"): ("ISCED 0–2", ORANGE, "o", "-"),
        pick("Upper"): ("ISCED 3–4", BLUE, "s", "--"),
        pick("Tertiary"): ("ISCED 5–8", PURPLE, "^", "-."),
        pick("All"): ("All levels", GREY, "D", ":")},
        "Youth Unemployment by Education Level Across Europe (2016–2025)", "chart8.png")

if __name__ == "__main__":
    pairs = [("#118DFF",W),("#12239E",W),("#118DFF","#12239E"),("#3274A1",W),("#424242","#3274A1"),
             ("#1F77B4",W),("#FF7F0E",W),("#2CA02C",W),("#D62728",W),
             (BLUE,W),(ORANGE,W),(PURPLE,W),(GREY,W),("#000000",BLUE),(W,BLUE),("#000000",W),("#605E5C",W)]
    for a, b in pairs: print(a, b, f"{ratio(a,b):.2f}")
    for n, cols in {"italy":["#118DFF","#12239E"], "gender_old":["#1F77B4","#FF7F0E"],
                    "edu_old":["#1F77B4","#FF7F0E","#2CA02C","#D62728"],
                    "new":[BLUE,ORANGE,PURPLE,GREY]}.items():
        for k in CVD:
            s=[sim(c,k) for c in cols]; print(n,k,s,"pairs",[round(ratio(s[i],s[j]),2) for i in range(len(s)) for j in range(i+1,len(s))])
    charts(Path("charts/after") if not Path("Accessibility_Report").exists() else Path("Accessibility_Report/charts/after"))
