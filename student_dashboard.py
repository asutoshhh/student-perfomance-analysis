"""
Student Performance Dashboard  (Streamlit + Plotly)  -  v2 modern dark UI
--------------------------------------------------------------------------
Run:
    pip install streamlit pandas plotly numpy
    streamlit run student_dashboard.py
"""

import os
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ----------------------------------------------------------------------------
# THEME FILE (auto-created next to where you run the app, only if missing)
# ----------------------------------------------------------------------------
THEME_TOML = """[theme]
base = "dark"
primaryColor = "#8b5cf6"
backgroundColor = "#0b1020"
secondaryBackgroundColor = "#141a30"
textColor = "#e5e7eb"
"""
try:
    _cfg = os.path.join(os.getcwd(), ".streamlit", "config.toml")
    if not os.path.exists(_cfg):
        os.makedirs(os.path.dirname(_cfg), exist_ok=True)
        with open(_cfg, "w", encoding="utf-8") as _f:
            _f.write(THEME_TOML)
except Exception:
    pass

# Streamlit version compatibility (use_container_width -> width="stretch")
_v = tuple(int(x) for x in st.__version__.split(".")[:2] if x.isdigit())
STRETCH = {"width": "stretch"} if _v >= (1, 50) else {"use_container_width": True}

st.set_page_config(page_title="Student Performance Dashboard", page_icon="🎓",
                   layout="wide", initial_sidebar_state="collapsed")

# ----------------------------------------------------------------------------
# CSS
# ----------------------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, .stApp {font-family:'Inter','Segoe UI',sans-serif;}
.stApp {
  background:
    radial-gradient(1100px 560px at 8% -10%, #1e1b4b 0%, transparent 60%),
    radial-gradient(900px 480px at 100% 0%, #3b0a45 0%, transparent 55%),
    #0b1020;
  color:#e5e7eb;
}
#MainMenu, footer, header[data-testid="stHeader"] {visibility:hidden; height:0;}
.block-container {padding-top:1.2rem; max-width:1500px;}
h1,h2,h3,h4,h5 {color:#f8fafc;}
[data-testid="stWidgetLabel"] p {color:#cbd5e1; font-weight:600; font-size:.82rem;}

/* ---------- hero ---------- */
.hero {position:relative; overflow:hidden; border-radius:20px; padding:26px 32px; margin-bottom:16px;
  background:linear-gradient(120deg,#4338ca 0%,#7c3aed 50%,#db2777 100%);
  box-shadow:0 14px 40px rgba(99,102,241,.35);}
.hero:after {content:""; position:absolute; right:-60px; top:-80px; width:300px; height:300px;
  background:radial-gradient(circle,rgba(255,255,255,.28),transparent 65%); border-radius:50%;}
.hero h1 {margin:0; font-size:2rem; font-weight:800; color:#fff; letter-spacing:-.02em;}
.hero p {margin:6px 0 0; color:rgba(255,255,255,.88); font-size:.98rem;}
.hero .pill {display:inline-block; margin:12px 8px 0 0; padding:4px 14px; border-radius:999px;
  background:rgba(255,255,255,.18); color:#fff; font-size:.8rem; font-weight:600;}

/* ---------- section titles ---------- */
.sec {font-size:1.2rem; font-weight:700; color:#f8fafc; margin:10px 0 10px; display:flex; align-items:center; gap:10px;}
.sec:before {content:""; width:5px; height:22px; border-radius:4px; background:linear-gradient(180deg,#818cf8,#f472b6);}

/* ---------- KPI cards ---------- */
.kpi {display:flex; gap:14px; align-items:center; border-radius:16px; padding:16px 18px; height:100%;
  background:linear-gradient(145deg,rgba(255,255,255,.09),rgba(255,255,255,.02));
  border:1px solid rgba(255,255,255,.10); border-top:3px solid var(--accent);
  box-shadow:0 8px 24px rgba(0,0,0,.28);}
.kpi-icon {min-width:46px; height:46px; border-radius:12px; display:flex; align-items:center;
  justify-content:center; font-size:1.4rem; background:rgba(255,255,255,.10);
  background:color-mix(in srgb, var(--accent) 25%, transparent);}
.kpi .label {color:#94a3b8; font-size:.7rem; letter-spacing:.08em; text-transform:uppercase; font-weight:600;}
.kpi .value {color:#f8fafc; font-size:1.65rem; font-weight:800; line-height:1.15;}
.kpi .sub {color:#94a3b8; font-size:.78rem;}

/* ---------- insights ---------- */
.insight {background:rgba(255,255,255,.05); border:1px solid rgba(255,255,255,.08);
  border-left:4px solid var(--c); border-radius:12px; padding:12px 16px; margin-bottom:10px;
  color:#e2e8f0; line-height:1.55; font-size:.93rem;}
.insight b {color:#fff;}

/* ---------- student profile ---------- */
.profile {border-radius:18px; padding:20px 26px; margin-bottom:14px;
  background:linear-gradient(135deg,rgba(99,102,241,.28),rgba(236,72,153,.18));
  border:1px solid rgba(255,255,255,.14);}
.p-name {font-size:1.6rem; font-weight:800; color:#fff; margin-bottom:6px;}
.chip {display:inline-block; background:rgba(255,255,255,.09); border:1px solid rgba(255,255,255,.14);
  border-radius:999px; padding:4px 12px; margin:3px 6px 3px 0; font-size:.82rem; color:#e2e8f0;}
.chip b {color:#fff;}
.mb-card {background:rgba(255,255,255,.04); border:1px solid rgba(255,255,255,.08);
  border-radius:16px; padding:16px 20px;}
.mb-title {font-weight:700; color:#f1f5f9; margin-bottom:4px;}
.mb-row {display:flex; align-items:center; gap:12px; margin:13px 0;}
.mb-lab {width:92px; color:#cbd5e1; font-weight:600; font-size:.9rem;}
.mb-track {position:relative; flex:1; height:12px; background:rgba(255,255,255,.09); border-radius:99px;}
.mb-fill {height:100%; border-radius:99px;}
.mb-avg {position:absolute; top:-5px; width:3px; height:22px; background:#fbbf24; border-radius:2px;}
.mb-val {width:44px; text-align:right; font-weight:800; color:#f8fafc;}
.mb-legend {color:#94a3b8; font-size:.76rem; margin-top:8px;}

/* ---------- widgets ---------- */
div[data-testid="stVerticalBlockBorderWrapper"] {background:rgba(255,255,255,.04);
  border:1px solid rgba(255,255,255,.10)!important; border-radius:16px;}
div[data-baseweb="select"] > div {background:rgba(255,255,255,.07)!important;
  border:1px solid rgba(255,255,255,.16)!important; border-radius:10px!important;}
div[data-baseweb="select"] * {color:#f1f5f9!important;}
.stButton>button, .stDownloadButton>button {border:0; border-radius:10px; font-weight:700; color:#fff;
  background:linear-gradient(90deg,#6366f1,#a855f7);}
.stButton>button:hover, .stDownloadButton>button:hover {filter:brightness(1.12); color:#fff;}

/* ---------- tabs ---------- */
.stTabs [data-baseweb="tab-list"] {gap:8px; background:rgba(255,255,255,.05); padding:6px; border-radius:14px;}
.stTabs [data-baseweb="tab"] {height:42px; border-radius:10px; padding:0 20px; color:#94a3b8; font-weight:600;}
.stTabs [aria-selected="true"] {background:linear-gradient(90deg,#6366f1,#a855f7); color:#fff!important;}
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] {display:none;}

/* ---------- chart cards ---------- */
div[data-testid="stPlotlyChart"] {background:rgba(255,255,255,.035); border:1px solid rgba(255,255,255,.08);
  border-radius:16px; padding:6px;}
</style>
""", unsafe_allow_html=True)


def html(s: str) -> str:
    """Flatten HTML so Streamlit's markdown never treats indented lines as code."""
    return " ".join(line.strip() for line in s.strip().splitlines())


# ----------------------------------------------------------------------------
# PLOTLY STYLE HELPERS
# ----------------------------------------------------------------------------
PALETTE = ["#818cf8", "#f472b6", "#34d399", "#fbbf24", "#38bdf8", "#a78bfa", "#fb7185", "#2dd4bf"]
GRID = "rgba(255,255,255,.07)"


def style(fig, height=380, title=None):
    fig.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, Segoe UI, sans-serif", color="#cbd5e1", size=12),
        title=dict(text=title or fig.layout.title.text or "", x=0.02, font=dict(size=16, color="#f1f5f9")),
        margin=dict(l=20, r=20, t=60, b=20), height=height, colorway=PALETTE,
        legend=dict(bgcolor="rgba(0,0,0,0)"),
        hoverlabel=dict(bgcolor="#1e293b", font_color="#f8fafc"))
    fig.update_xaxes(gridcolor=GRID, zerolinecolor=GRID)
    fig.update_yaxes(gridcolor=GRID, zerolinecolor=GRID)
    return fig


def show(fig, height=380, title=None):
    st.plotly_chart(style(fig, height, title), config={"displayModeBar": False}, **STRETCH)


def lollipop(d, color):
    d = d.reset_index(drop=True)
    lo, hi = d["Percent"].min() - 2, d["Percent"].max() + 3.5
    fig = go.Figure()
    fig.add_trace(go.Bar(x=d["Percent"], y=d["student_name"], orientation="h", width=0.1,
                         marker_color=color, opacity=.55, hoverinfo="skip"))
    fig.add_trace(go.Scatter(
        x=d["Percent"], y=d["student_name"], mode="markers+text",
        text=d["Percent"].map("{:.1f}%".format), textposition="middle right",
        textfont=dict(color="#e2e8f0"),
        marker=dict(size=15, color=color, line=dict(width=2, color="#0b1020")),
        customdata=d[["student_id", "Total_Marks"]],
        hovertemplate="<b>%{y}</b><br>%{customdata[0]}<br>Marks: %{customdata[1]}<br>%{x:.2f}%<extra></extra>"))
    fig.update_layout(showlegend=False, xaxis=dict(range=[lo, hi], title="Percentage"),
                      yaxis=dict(autorange="reversed", title=""))
    return fig


def kpi(col, icon, label, value, sub, accent):
    col.markdown(html(f"""
    <div class="kpi" style="--accent:{accent}">
      <div class="kpi-icon">{icon}</div>
      <div><div class="label">{label}</div><div class="value">{value}</div><div class="sub">{sub}</div></div>
    </div>"""), unsafe_allow_html=True)


def sec(text):
    st.markdown(f'<div class="sec">{text}</div>', unsafe_allow_html=True)


# ----------------------------------------------------------------------------
# DATA
# ----------------------------------------------------------------------------
CANDIDATE_PATHS = [
    r"C:\Users\Sutan Pradhan\Downloads\Student Per\student_performance_with_names.csv",
    r"C:\Users\Sutan Pradhan\Downloads\student_performance_with_names.csv",
    "student_performance_with_names.csv",
]
SUBJECTS = {"math_score": "Math", "science_score": "Science", "english_score": "English",
            "Physic_score": "Physics", "Chemistry_score": "Chemistry", "MIL_score": "MIL"}
GRADE_ORDER = ["Distinction (75+)", "First (60-75)", "Second (50-60)", "Pass (40-50)", "Fail (<40)"]
GRADE_COLOR = {"Distinction (75+)": "#fbbf24", "First (60-75)": "#34d399", "Second (50-60)": "#38bdf8",
               "Pass (40-50)": "#a78bfa", "Fail (<40)": "#f87171"}


@st.cache_data(show_spinner=False)
def load_data(source) -> pd.DataFrame:
    df = pd.read_csv(source)
    df.columns = df.columns.str.strip()
    df["gender"] = df["gender"].str.strip().str.title()
    df["family_income"] = df["family_income"].str.strip().str.title()
    df["parental_education"] = df["parental_education"].fillna("Unknown")
    df.loc[df["attendance_percentage"] > 100, "attendance_percentage"] = np.nan

    df["Total_Marks"] = df[list(SUBJECTS)].sum(axis=1)
    df["Max_Marks"] = df["Total"]
    df["Percent"] = (df["Total_Marks"] / df["Max_Marks"] * 100).round(2)
    df["Rank"] = df["Total_Marks"].rank(ascending=False, method="min").astype(int)
    df["Grade"] = pd.cut(df["Percent"], bins=[-1, 40, 50, 60, 75, 101],
                         labels=GRADE_ORDER[::-1]).astype(str)
    return df


def get_dataframe():
    for p in CANDIDATE_PATHS:
        if os.path.exists(p):
            return load_data(p), p
    st.warning("CSV file local path par nahi mili. Neeche se upload karo 👇")
    up = st.file_uploader("Upload student_performance_with_names.csv", type="csv")
    if up is None:
        st.stop()
    return load_data(up), "uploaded file"


df_all, src = get_dataframe()

# ----------------------------------------------------------------------------
# HERO
# ----------------------------------------------------------------------------
st.markdown(html(f"""
<div class="hero">
  <h1>🎓 Student Performance Dashboard</h1>
  <p>Student-wise total marks, percentage, rank and deep-dive analysis</p>
  <span class="pill">👥 {len(df_all)} Students</span>
  <span class="pill">📚 {len(SUBJECTS)} Subjects</span>
  <span class="pill">🏅 Max {int(df_all['Max_Marks'].iloc[0])} Marks</span>
</div>"""), unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# FILTER BAR (top, horizontal)
# ----------------------------------------------------------------------------
pmin = float(np.floor(df_all["Percent"].min()))
pmax = float(np.ceil(df_all["Percent"].max()))


def reset_filters():
    st.session_state.f_gender = "All"
    st.session_state.f_edu = "All"
    st.session_state.f_inc = "All"
    st.session_state.f_range = (pmin, pmax)


st.session_state.setdefault("f_range", (pmin, pmax))

with st.container(border=True):
    f1, f2, f3, f4, f5 = st.columns([1, 1.2, 1, 2.2, .8], vertical_alignment="bottom") \
        if _v >= (1, 36) else st.columns([1, 1.2, 1, 2.2, .8])
    gender = f1.selectbox("👤 Gender", ["All"] + sorted(df_all["gender"].unique()), key="f_gender")
    edu = f2.selectbox("🎓 Parental Education", ["All"] + sorted(df_all["parental_education"].unique()), key="f_edu")
    inc = f3.selectbox("💰 Family Income", ["All"] + sorted(df_all["family_income"].unique()), key="f_inc")
    prange = f4.slider("📊 Percentage range", min_value=pmin, max_value=pmax, step=0.5, key="f_range")
    f5.button("↺ Reset", on_click=reset_filters, **STRETCH)

df = df_all.copy()
if gender != "All":
    df = df[df["gender"] == gender]
if edu != "All":
    df = df[df["parental_education"] == edu]
if inc != "All":
    df = df[df["family_income"] == inc]
df = df[df["Percent"].between(*prange)]

if df.empty:
    st.error("Filters ke hisab se koi student nahi mila. Reset dabao.")
    st.stop()

st.write("")

# ----------------------------------------------------------------------------
# KPI CARDS
# ----------------------------------------------------------------------------
topper = df.loc[df["Total_Marks"].idxmax()]
pass_rate = (df["Percent"] >= 40).mean() * 100
k1, k2, k3, k4, k5 = st.columns(5)
kpi(k1, "👥", "Total Students", f"{len(df):,}", "after filters", "#818cf8")
kpi(k2, "📈", "Average %", f"{df['Percent'].mean():.1f}%", f"Median {df['Percent'].median():.1f}%", "#34d399")
kpi(k3, "🏆", "Highest %", f"{df['Percent'].max():.1f}%", topper["student_name"], "#fbbf24")
kpi(k4, "✅", "Pass Rate (≥40%)", f"{pass_rate:.1f}%", f"{(df['Percent'] < 40).sum()} failed", "#f472b6")
kpi(k5, "🗓️", "Avg Attendance", f"{df['attendance_percentage'].mean():.1f}%",
    f"Avg study {df['study_hours_per_week'].mean():.1f} hrs/wk", "#38bdf8")

st.write("")

# ----------------------------------------------------------------------------
# SEARCH
# ----------------------------------------------------------------------------
sec("🔍 Student Search")
df_sorted = df_all.sort_values("student_id")
options = (df_sorted["student_id"] + " — " + df_sorted["student_name"]).tolist()
pick = st.selectbox("Student ID ya Name type karo", options, index=None,
                    placeholder="Type STU1005 ya naam, e.g. Rohan ...", label_visibility="collapsed")

if pick:
    s = df_all[df_all["student_id"] == pick.split(" — ")[0]].iloc[0]
    na = lambda v, suf="": "N/A" if pd.isna(v) else f"{v}{suf}"
    better = (df_all["Percent"] < s["Percent"]).mean() * 100

    chips = [("🆔", s["student_id"]), ("⚧", s["gender"]), ("🎂 Age", s["age"]),
             ("🎓 Parent", s["parental_education"]), ("💰 Income", s["family_income"]),
             ("🌐 Internet", s["internet_access"]), ("🎭 Extra", s["extracurricular_activities"]),
             ("⏱️ Study", na(s["study_hours_per_week"], " hrs/wk")), ("🗓️ Attendance", na(s["attendance_percentage"], "%"))]
    chip_html = "".join(f'<span class="chip">{k} <b>{v}</b></span>' for k, v in chips)
    st.markdown(html(f'<div class="profile"><div class="p-name">{s["student_name"]}</div>{chip_html}</div>'),
                unsafe_allow_html=True)

    p1, p2, p3, p4 = st.columns(4)
    kpi(p1, "🧮", "Total Marks", f"{int(s['Total_Marks'])} / {int(s['Max_Marks'])}", "all 6 subjects", "#818cf8")
    kpi(p2, "💯", "Percentage", f"{s['Percent']:.2f}%", f"Better than {better:.0f}% students", "#34d399")
    kpi(p3, "🥇", "Rank", f"#{int(s['Rank'])}", f"out of {len(df_all)}", "#fbbf24")
    kpi(p4, "🎖️", "Grade", s["Grade"].split(" (")[0], s["Grade"], GRADE_COLOR[s["Grade"]])
    st.write("")

    left, right = st.columns([1, 1])
    with left:
        names = list(SUBJECTS.values())
        sv = [s[c] for c in SUBJECTS]
        av = [df_all[c].mean() for c in SUBJECTS]
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(r=sv + sv[:1], theta=names + names[:1], fill="toself",
                                      name=s["student_name"], line=dict(color="#a78bfa", width=3),
                                      fillcolor="rgba(167,139,250,.35)"))
        fig.add_trace(go.Scatterpolar(r=av + av[:1], theta=names + names[:1], fill="toself",
                                      name="Class Average", line=dict(color="#fbbf24", width=2, dash="dot"),
                                      fillcolor="rgba(251,191,36,.12)"))
        fig.update_layout(polar=dict(bgcolor="rgba(0,0,0,0)",
                                     radialaxis=dict(range=[0, 100], gridcolor=GRID, linecolor=GRID),
                                     angularaxis=dict(gridcolor=GRID, linecolor=GRID)),
                          legend=dict(orientation="h", y=-0.05, x=.5, xanchor="center"))
        show(fig, 390, "Subject-wise marks vs class average")
    with right:
        rows = ""
        for c, n in SUBJECTS.items():
            v, a = int(s[c]), df_all[c].mean()
            col = "linear-gradient(90deg,#10b981,#34d399)" if v >= a else "linear-gradient(90deg,#ef4444,#f87171)"
            rows += (f'<div class="mb-row"><div class="mb-lab">{n}</div><div class="mb-track">'
                     f'<div class="mb-fill" style="width:{v}%;background:{col}"></div>'
                     f'<div class="mb-avg" style="left:{a:.1f}%" title="Class avg {a:.1f}"></div></div>'
                     f'<div class="mb-val">{v}</div></div>')
        best = max(SUBJECTS, key=lambda c: s[c] - df_all[c].mean())
        weak = min(SUBJECTS, key=lambda c: s[c] - df_all[c].mean())
        st.markdown(html(f"""
        <div class="mb-card" style="min-height:390px">
          <div class="mb-title">📘 Subject marks (out of 100)</div>
          {rows}
          <div class="mb-legend">🟩 above class average &nbsp; 🟥 below class average &nbsp; 🟨 | class average</div>
          <div class="mb-legend" style="margin-top:14px;font-size:.88rem">
            ⭐ Best subject: <b style="color:#34d399">{SUBJECTS[best]}</b> &nbsp;|&nbsp;
            ⚠️ Needs work: <b style="color:#f87171">{SUBJECTS[weak]}</b></div>
        </div>"""), unsafe_allow_html=True)

st.write("")

# ----------------------------------------------------------------------------
# KEY INSIGHTS
# ----------------------------------------------------------------------------
sec("💡 Key Insights")
sub_avg = df[list(SUBJECTS)].mean().rename(index=SUBJECTS).sort_values()
corr_study = df["study_hours_per_week"].corr(df["Percent"])
corr_att = df["attendance_percentage"].corr(df["Percent"])
g_avg = df.groupby("gender")["Percent"].mean()
e_avg = df.groupby("parental_education")["Percent"].mean().sort_values()
i_avg = df.groupby("family_income")["Percent"].mean().sort_values()
net_avg = df.groupby("internet_access")["Percent"].mean()
top10_cut = df["Percent"].nlargest(10).min()

insights = [
    ("#fbbf24", f"🏆 <b>Topper:</b> {topper['student_name']} ({topper['student_id']}) — "
                f"{int(topper['Total_Marks'])}/{int(topper['Max_Marks'])} = <b>{topper['Percent']:.2f}%</b>. "
                f"Top-10 me aane ke liye minimum <b>{top10_cut:.1f}%</b> chahiye."),
    ("#34d399", f"📘 <b>Strongest subject:</b> {sub_avg.index[-1]} (avg {sub_avg.iloc[-1]:.1f}) &nbsp;|&nbsp; "
                f"<b>Weakest:</b> {sub_avg.index[0]} (avg {sub_avg.iloc[0]:.1f})."),
    ("#818cf8", f"📈 <b>Study hours vs %</b> correlation = <b>{corr_study:.2f}</b>, <b>attendance vs %</b> = <b>{corr_att:.2f}</b> — "
                + ("dono ka result par bahut weak asar hai (study hours badhane se marks automatically nahi badh rahe)."
                   if max(abs(corr_study), abs(corr_att)) < 0.3 else "inme se ek ka result par clear asar hai.")),
    ("#f472b6", "👨‍🎓 <b>Gender gap:</b> " + ", ".join(f"{k} {v:.1f}%" for k, v in g_avg.items()) + " (average percentage)."),
    ("#38bdf8", f"👪 <b>Parental education:</b> sabse high <b>{e_avg.index[-1]}</b> ({e_avg.iloc[-1]:.1f}%), "
                f"sabse low <b>{e_avg.index[0]}</b> ({e_avg.iloc[0]:.1f}%)."),
    ("#a78bfa", f"💰 <b>Family income:</b> <b>{i_avg.index[-1]}</b> income wale students ka avg sabse high ({i_avg.iloc[-1]:.1f}%)."),
    ("#2dd4bf", "🌐 <b>Internet access:</b> " + ", ".join(f"{k} → {v:.1f}%" for k, v in net_avg.items()) + "."),
    ("#fb7185", f"⚠️ <b>{(df['Percent'] < 55).sum()}</b> students 55% se neeche hain — inpar extra attention dena chahiye."),
]
ic1, ic2 = st.columns(2)
for i, (c, t) in enumerate(insights):
    (ic1 if i % 2 == 0 else ic2).markdown(f'<div class="insight" style="--c:{c}">{t}</div>', unsafe_allow_html=True)

st.write("")

# ----------------------------------------------------------------------------
# TABS
# ----------------------------------------------------------------------------
tab1, tab2, tab3 = st.tabs(["📊 Overview", "🔬 Deep Analysis", "📋 All Students"])

# ===== TAB 1 : OVERVIEW ======================================================
with tab1:
    c1, c2 = st.columns(2)
    with c1:
        show(lollipop(df.nlargest(10, "Total_Marks"), "#fbbf24"), 430, "🥇 Top 10 Students")
    with c2:
        show(lollipop(df.nsmallest(10, "Total_Marks"), "#f87171"), 430, "⚠️ Bottom 10 Students")

    c3, c4 = st.columns(2)
    with c3:
        fig = px.histogram(df, x="Percent", nbins=20)
        fig.update_traces(marker_color="#818cf8", marker_line_color="#0b1020", marker_line_width=1.5)
        fig.add_vline(x=df["Percent"].mean(), line_dash="dash", line_color="#fbbf24", line_width=2,
                      annotation_text=f"Avg {df['Percent'].mean():.1f}%", annotation_font_color="#fbbf24")
        fig.update_layout(yaxis_title="Students", xaxis_title="Percentage", bargap=.04)
        show(fig, 400, "📉 Percentage Distribution")
    with c4:
        gc = df["Grade"].value_counts().reindex(GRADE_ORDER).fillna(0).astype(int)
        gc = gc[gc > 0]
        fig = go.Figure(go.Pie(labels=gc.index, values=gc.values, hole=.62, sort=False, textinfo="percent",
                               marker=dict(colors=[GRADE_COLOR[g] for g in gc.index],
                                           line=dict(color="#0b1020", width=3)),
                               textfont_size=13))
        fig.add_annotation(text=f"<b>{len(df)}</b><br>students", showarrow=False, font=dict(size=20, color="#f8fafc"))
        fig.update_layout(legend=dict(orientation="h", y=-0.05, x=.5, xanchor="center"),
                          uniformtext_minsize=11, uniformtext_mode="hide")
        show(fig, 400, "🎯 Grade Distribution")

    c5, c6 = st.columns(2)
    with c5:
        sa = df[list(SUBJECTS)].mean().rename(index=SUBJECTS).reset_index()
        sa.columns = ["Subject", "Average"]
        fig = px.bar(sa, x="Subject", y="Average", color="Subject", text="Average",
                     color_discrete_sequence=PALETTE)
        fig.update_traces(texttemplate="%{text:.1f}", textposition="outside", marker_line_width=0)
        fig.update_layout(showlegend=False, yaxis=dict(range=[0, sa["Average"].max() + 14], title="Average marks"),
                          xaxis_title="")
        show(fig, 400, "📚 Subject-wise Average Marks")
    with c6:
        fig = px.violin(df, x="gender", y="Percent", color="gender", box=True, points=False,
                        color_discrete_map={"Male": "#38bdf8", "Female": "#f472b6"})
        fig.update_layout(showlegend=False, xaxis_title="", yaxis_title="Percentage")
        show(fig, 400, "🚻 Gender-wise Percentage")

# ===== TAB 2 : DEEP ANALYSIS =================================================
with tab2:
    def scatter_with_trend(data, xcol, title, color, xlabel):
        d = data.dropna(subset=[xcol])
        d = d[d[xcol] <= d[xcol].quantile(0.99)]
        fig = px.scatter(d, x=xcol, y="Percent", opacity=.65, hover_data=["student_name"])
        fig.update_traces(marker=dict(size=8, color=color, line=dict(width=0)))
        m, b = np.polyfit(d[xcol], d["Percent"], 1)
        xs = np.linspace(d[xcol].min(), d[xcol].max(), 50)
        fig.add_trace(go.Scatter(x=xs, y=m * xs + b, mode="lines", name="Trend",
                                 line=dict(color="#fbbf24", width=3)))
        fig.update_layout(showlegend=False, xaxis_title=xlabel, yaxis_title="Percentage")
        return fig, title

    d1, d2 = st.columns(2)
    with d1:
        f, t = scatter_with_trend(df, "study_hours_per_week", "⏱️ Study Hours vs Percentage", "#a78bfa", "Study hours / week")
        show(f, 400, t)
    with d2:
        f, t = scatter_with_trend(df, "attendance_percentage", "🗓️ Attendance vs Percentage", "#34d399", "Attendance %")
        show(f, 400, t)

    d3, d4 = st.columns(2)
    with d3:
        pe = df.groupby("parental_education")["Percent"].mean().reset_index().sort_values("Percent")
        fig = px.bar(pe, x="parental_education", y="Percent", color="parental_education", text="Percent",
                     color_discrete_sequence=PALETTE)
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig.update_layout(showlegend=False, xaxis_title="", yaxis=dict(range=[0, pe["Percent"].max() + 12]))
        show(fig, 400, "👪 Avg % by Parental Education")
    with d4:
        fi = df.groupby(["family_income", "internet_access"])["Percent"].mean().reset_index()
        fig = px.bar(fi, x="family_income", y="Percent", color="internet_access", barmode="group", text="Percent",
                     category_orders={"family_income": ["Low", "Medium", "High"]},
                     color_discrete_map={"Yes": "#34d399", "No": "#f87171"})
        fig.update_traces(texttemplate="%{text:.1f}", textposition="outside")
        fig.update_layout(xaxis_title="", yaxis=dict(range=[0, fi["Percent"].max() + 12]),
                          legend=dict(title="Internet", orientation="h", y=1.08, x=1, xanchor="right"))
        show(fig, 400, "💰 Avg % by Family Income & Internet")

    corr = df[list(SUBJECTS) + ["study_hours_per_week", "attendance_percentage", "Percent"]] \
        .rename(columns=SUBJECTS).corr().round(2)
    fig = px.imshow(corr, text_auto=True, color_continuous_scale="RdBu_r", zmin=-1, zmax=1, aspect="auto")
    fig.update_layout(coloraxis_colorbar=dict(title=""))
    show(fig, 520, "🔗 Correlation Heatmap")

# ===== TAB 3 : TABLE =========================================================
with tab3:
    table = df.sort_values("Rank")[["Rank", "student_id", "student_name", "gender", "Total_Marks",
                                    "Max_Marks", "Percent", "Grade"]].rename(columns={
        "student_id": "Student ID", "student_name": "Name", "gender": "Gender",
        "Total_Marks": "Total Marks", "Max_Marks": "Out Of", "Percent": "Percentage"})
    st.dataframe(table, hide_index=True, height=520, **STRETCH,
                 column_config={"Percentage": st.column_config.ProgressColumn(
                     "Percentage", format="%.2f%%", min_value=0, max_value=100)})
    st.download_button("⬇️ Download this table (CSV)", table.to_csv(index=False).encode("utf-8"),
                       "student_report.csv", "text/csv")

st.caption(f"Data source: {src}")