import streamlit as st
# ==========================================
# RegretZero | 人生选择预演系统
# Modern Minimal × Retro Desktop
# 新增：租房方案比较 + 消费决策模拟器 + 多模块决策报告导出
# ==========================================
st.set_page_config(
    page_title="RegretZero | 人生选择预演",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)
WORK_DAYS = 250
defaults = {
    "a_salary": 12000,
    "a_expense": 5000,
    "a_commute": 2.0,
    "b_salary": 8000,
    "b_expense": 3500,
    "b_commute": 0.5,
    "selected_baseline": "方案 A",
    "page_nav": "首页",
    "lab_salary": 12000,
    "lab_expense": 5000,
    "lab_commute": 2.0,
    "a_stability": 3,
    "b_stability": 4,
    "a_growth": 4,
    "b_growth": 3,
    "time_value": 30,
    "salary_growth": 3.0,
    "expense_growth": 2.0,
    "weight_income": 40,
    "weight_time": 30,
    "weight_stability": 15,
    "weight_growth": 15,
    # =========租房新增默认值========
    "ra_rent":2800,
    "ra_life":1800,
    "ra_commute":0.6,
    "rb_rent":1600,
    "rb_life":1800,
    "rb_commute":1.8,
    # =========消费新增默认值========
    "buy_cost":4999,
    "buy_happy":4,
    "save_rate":3.0,
    "save_year":5,
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value
# ---------- 页面样式 ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;600;700;800&display=swap');
:root {
    --ink: #29283F;
    --muted: #858397;
    --purple: #7965C8;
    --lavender: #F0EDFA;
    --pink: #F8E9EF;
    --blue: #EAF1F8;
    --paper: #FAF9FC;
    --line: #E8E4EF;
}
.stApp {
    background: var(--paper);
    color: var(--ink);
    font-family: 'Noto Sans SC', sans-serif;
}
header[data-testid="stHeader"] {
    background: rgba(250,249,252,0.94);
}
.block-container {
    max-width: 1180px;
    padding-top: 4rem;
    padding-bottom: 4rem;
}
[data-testid="stSidebar"] {
    background: #F0EDF7;
    border-right: 1px solid #E4DFED;
}
[data-testid="stSidebar"] * {
    color: #302D46;
}
.brand {
    font-size: 24px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #29283F;
}
.brand-sub {
    font-size: 10px;
    letter-spacing: 2.5px;
    color: #89849A;
    margin-top: 4px;
}
.eyebrow {
    color: #7965C8;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2.5px;
    margin-bottom: 12px;
}
.window {
    background: #FFFFFF;
    border: 1px solid #DCD7E6;
    border-radius: 10px;
    overflow: hidden;
    box-shadow: 0 7px 22px rgba(48,39,75,0.045);
}
.window-bar {
    height: 27px;
    padding: 0 10px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: linear-gradient(90deg, #F3DDE7, #E9E4F5 65%, #E5EDF6);
    border-bottom: 1px solid #DDD6E8;
    color: #4A455C;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.5px;
}
.window-controls {
    display: flex;
    gap: 5px;
    align-items: center;
}
.window-dot {
    width: 8px;
    height: 8px;
    border: 1px solid #8D8299;
    border-radius: 2px;
    background: #FFFDFE;
}
.window-body {
    padding: 24px;
}
.hero {
    background: linear-gradient(125deg, #F1EDFA 0%, #F8F0F4 58%, #EDF3F9 100%);
    border: 1px solid #E6DFEE;
    border-radius: 18px;
    padding: 42px 40px;
    margin: 10px 0 28px 0;
    position: relative;
    overflow: hidden;
}
.hero h1 {
    color: #29283F;
    font-size: clamp(34px, 5vw, 49px);
    font-weight: 800;
    line-height: 1.38;
    letter-spacing: -1.8px;
    margin: 0;
}
.hero h1 span {
    color: #7965C8;
}
.hero p {
    color: #747185;
    font-size: 14px;
    line-height: 2;
    max-width: 630px;
    margin-top: 17px;
}
.hero-orb {
    position: absolute;
    right: 9%;
    top: 20%;
    width: 140px;
    height: 140px;
    border-radius: 50%;
    background: radial-gradient(circle at 35% 30%, #FFFFFF, #E3D9F4 48%, #C9BCE8 75%, #F4E8F1);
    box-shadow: 0 15px 40px rgba(111,92,177,0.13);
    opacity: 0.8;
}
.section-title {
    color: #29283F;
    font-size: 22px;
    font-weight: 750;
    margin: 32px 0 5px;
}
.section-desc {
    color: #858397;
    font-size: 12px;
    margin-bottom: 18px;
}
.scene-card {
    background: #FFFFFF;
    border: 1px solid #E8E4EF;
    border-radius: 13px;
    padding: 20px;
    min-height: 190px;
    box-shadow: 0 5px 18px rgba(45,38,78,0.035);
}
.scene-icon {
    width: 42px;
    height: 42px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 11px;
    background: #F0EDFA;
    font-size: 21px;
    margin-bottom: 15px;
}
.scene-title {
    color: #29283F;
    font-size: 17px;
    font-weight: 750;
    margin-bottom: 8px;
}
.scene-desc {
    color: #858397;
    font-size: 12px;
    line-height: 1.8;
}
.feature-card {
    background: white;
    border: 1px solid #E8E4EF;
    border-radius: 12px;
    padding: 20px;
    min-height: 145px;
}
.feature-number {
    color: #7965C8;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-bottom: 12px;
}
.feature-title {
    color: #29283F;
    font-weight: 750;
    font-size: 15px;
    margin-bottom: 8px;
}
.feature-desc {
    color: #858397;
    font-size: 12px;
    line-height: 1.8;
}
.lab-banner {
    background: linear-gradient(115deg, #302D4A, #51476F);
    border: 1px solid #51476F;
    border-radius: 14px;
    padding: 26px;
    color: white;
    margin: 18px 0;
}
.lab-banner h3 {
    color: white;
    font-size: 21px;
    margin-bottom: 8px;
}
.lab-banner p {
    color: #DDD8EB;
    font-size: 12px;
    line-height: 1.9;
}
.metric-card {
    background: white;
    border: 1px solid #E8E4EF;
    border-radius: 12px;
    padding: 17px;
    min-height: 105px;
}
.metric-label {
    color: #858397;
    font-size: 11px;
}
.metric-value {
    color: #29283F;
    font-size: 24px;
    font-weight: 800;
    margin-top: 8px;
}
.metric-help {
    color: #9995A7;
    font-size: 10px;
    margin-top: 5px;
}
.panel {
    background: white;
    border: 1px solid #E8E4EF;
    border-radius: 12px;
    padding: 20px;
    margin: 10px 0;
}
.panel-title {
    color: #29283F;
    font-size: 16px;
    font-weight: 750;
    margin-bottom: 5px;
}
.panel-desc {
    color: #858397;
    font-size: 11px;
    margin-bottom: 12px;
}
.pill {
    display: inline-block;
    padding: 5px 10px;
    border-radius: 5px;
    background: #F0EDFA;
    color: #7965C8;
    font-size: 10px;
    font-weight: 750;
    margin-right: 5px;
}
.footer {
    border-top: 1px solid #E8E4EF;
    margin-top: 42px;
    padding-top: 18px;
    text-align: center;
    color: #9995A8;
    font-size: 10px;
    line-height: 2;
}
.stButton > button {
    background: #7965C8;
    color: white;
    border: 1px solid #7965C8;
    border-radius: 8px;
    min-height: 40px;
    font-weight: 650;
    transition: all .2s ease;
}
.stButton > button:hover {
    background: #6652B4;
    border-color: #6652B4;
    color: white;
}
.stDownloadButton > button {
    background: #7965C8;
    color: white;
    border-radius: 8px;
    border: 1px solid #7965C8;
}
div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E8E4EF;
    border-radius: 12px;
    padding: 13px;
}
div[data-testid="stMetricLabel"] {
    color: #858397;
}
div[data-testid="stMetricValue"] {
    color: #29283F;
}
div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    border-radius: 8px;
}
div[data-testid="stRadio"] label {
    color: #39364F;
}
hr {
    border-color: #E8E4EF;
}
.small-note {
    color: #9290A0;
    font-size: 10px;
    line-height: 1.8;
}
@media (max-width: 700px) {
    .hero {
        padding: 28px 22px;
    }
    .hero-orb {
        width: 85px;
        height: 85px;
        right: 5%;
        top: 8%;
        opacity: 0.45;
    }
    .window-body {
        padding: 17px;
    }
}
</style>
""", unsafe_allow_html=True)
# ---------- 计算函数 ----------
def calculate(salary, expense, commute):
    monthly_saving = salary - expense
    annual_saving = monthly_saving * 12
    annual_commute = commute * WORK_DAYS
    return {
        "monthly_saving": monthly_saving,
        "annual_saving": annual_saving,
        "annual_commute": annual_commute
    }

def calc_rent(rent, life_cost, commute_h):
    """租房计算：年度总金钱支出，年度通勤小时"""
    month_total = rent + life_cost
    year_money = month_total * 12
    year_commute = commute_h * WORK_DAYS
    return {
        "month_total":month_total,
        "year_money":year_money,
        "year_commute":year_commute
    }

# ---------- 金额格式 ----------
def money(value):
    return f"¥{value:,.0f}"
# ---------- 数据展示卡片 ----------
def metric_card(label, value, help_text=""):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-help">{help_text}</div>
    </div>
    """, unsafe_allow_html=True)
# ---------- 复古窗口组件 ----------
def window_start(title):
    st.markdown(f"""
    <div class="window">
        <div class="window-bar">
            <span>▣ &nbsp; {title}</span>
            <span class="window-controls">
                <span class="window-dot"></span>
                <span class="window-dot"></span>
                <span class="window-dot"></span>
            </span>
        </div>
        <div class="window-body">
    """, unsafe_allow_html=True)
def window_end():
    st.markdown("""
        </div>
    </div>
    """, unsafe_allow_html=True)
# ---------- 页面跳转回调 ----------
def navigate_to(target_page):
    st.session_state["page_nav"] = target_page
def set_demo_scenario(name):
    """通过按钮回调加载课堂演示数据，避免控件创建后修改自身状态。"""
    scenarios = {
        "高薪远距离": (16000, 7500, 2.0, 11000, 4500, 0.5),
        "生活平衡": (12500, 4800, 0.5, 10500, 3900, 0.3),
        "灵活远程": (14500, 5200, 0.2, 15500, 7600, 1.5),
    }
    values = scenarios[name]
    keys = ["a_salary", "a_expense", "a_commute", "b_salary", "b_expense", "b_commute"]
    for key, value in zip(keys, values):
        st.session_state[key] = value
    st.session_state["page_nav"] = "就业方案比较"
def load_class_demo():
    set_demo_scenario("高薪远距离")
def forecast_savings(salary, expense, salary_growth, expense_growth, years=5):
    """按固定增长率进行情景推演，不代表真实收入或物价预测。"""
    rows = []
    for year in range(1, years + 1):
        factor = year - 1
        annual_income = salary * 12 * ((1 + salary_growth / 100) ** factor)
        annual_expense = expense * 12 * ((1 + expense_growth / 100) ** factor)
        rows.append({
            "年份": f"第{year}年",
            "年度收入": round(annual_income),
            "年度支出": round(annual_expense),
            "年度可结余": round(annual_income - annual_expense),
        })
    return rows
# ---------- 页面底部 ----------
def footer():
    st.markdown("""
    <div class="footer">
        <b style="color:#7965C8;">✦ RegretZero</b><br>
        重要选择，不必等到后悔才知道代价。<br>
        本系统根据用户输入与假设条件进行模拟，
        不保证真实未来结果。
    </div>
    """, unsafe_allow_html=True)
# ---------- 左侧导航栏 ----------
with st.sidebar:
    st.markdown("""
    <div style="padding:12px 4px 23px;">
        <div class="brand">✦ RegretZero</div>
        <div class="brand-sub">LIFE DECISION LAB</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("**▣ 桌面导航**")
    page = st.radio(
        "选择页面",
        ["首页", "就业方案比较", "平行人生实验室", "租房方案比较", "消费决策模拟器", "人生偏好测试", "决策报告"],
        key="page_nav",
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("""
    <div style="font-size:11px;color:#817D92;line-height:2.1;">
        <b>REGRETZERO / 2.3</b><br>
        PERSONAL DECISION TOOL<br>
        <span style="color:#A09AAE;">● 原型系统运行中</span>
    </div>
    """, unsafe_allow_html=True)
# ==========================================
# 首页
# ==========================================
if page == "首页":
    st.markdown("""
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:16px;">
        <span style="font-size:24px;color:#7965C8;">✦</span>
        <span style="font-size:19px;font-weight:800;color:#29283F;">RegretZero</span>
        <span class="pill">人生选择预演系统</span>
    </div>
    """, unsafe_allow_html=True)
    window_start("WELCOME.EXE  /  YOUR LIFE DECISION LAB")
    st.markdown("""
    <div class="hero">
        <div class="hero-orb"></div>
        <div class="eyebrow">YOUR LIFE · YOUR CHOICE</div>
        <h1>重要选择，<br><span>提前看见另一种可能。</span></h1>
        <p>
            如果当初选择了另一条路，生活会有什么不同？<br>
            从收入、时间、成本和风险出发，在做决定之前，
            先为自己进行一次人生预演。
        </p >
        <span class="pill">多方案比较</span>
        <span class="pill">平行人生模拟</span>
        <span class="pill">辅助决策分析</span>
    </div>
    """, unsafe_allow_html=True)
    window_end()
    st.markdown("""
    <div class="section-title">▣ 从一个真实选择开始</div>
    <div class="section-desc">
        生活中的重要决定，都值得多看一种可能。
    </div>
    """, unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        st.markdown("""
        <div class="scene-card">
            <div class="scene-icon">💼</div>
            <div class="scene-title">毕业就业</div>
            <div class="scene-desc">
                高薪但通勤远，还是薪资适中但生活轻松？
                比较收入、支出与时间成本。
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.button(
            "打开就业模拟 →",
            key="home_job",
            use_container_width=True,
            on_click=navigate_to,
            args=("就业方案比较",)
        )
    with c2:
        st.markdown("""
        <div class="scene-card">
            <div class="scene-icon">⌂</div>
            <div class="scene-title">租房选择</div>
            <div class="scene-desc">
                市中心还是郊区？独居还是合租？
                比较房租、交通和居住条件。
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.button(
            "打开租房模拟 →",
            key="home_rent",
            use_container_width=True,
            on_click=navigate_to,
            args=("租房方案比较",)
        )
    with c3:
        st.markdown("""
        <div class="scene-card">
            <div class="scene-icon">◇</div>
            <div class="scene-title">消费决策</div>
            <div class="scene-desc">
                现在购买还是继续储蓄？
                分析购买成本与机会成本。
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.button(
            "打开消费模拟 →",
            key="home_buy",
            use_container_width=True,
            on_click=navigate_to,
            args=("消费决策模拟器",)
        )
    st.markdown("### ✦ 课堂演示快捷入口")
    st.caption("一键载入示例数据，现场展示不同选择如何改变结果。")
    st.button(
        "一键加载课堂演示数据 →",
        key="home_class_demo",
        use_container_width=True,
        on_click=load_class_demo
    )
    st.markdown("""
    <div class="section-title">▣ 让看不见的成本变得可视化</div>
    <div class="section-desc">RegretZero 的三项核心能力</div>
    """, unsafe_allow_html=True)
    f1, f2, f3 = st.columns(3)
    with f1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-number">01 / COMPARE</div>
            <div class="feature-title">多方案量化比较</div>
            <div class="feature-desc">
                把收入、支出、时间投入放在同一维度，
                让选择更直观。
            </div>
        </div>
        """, unsafe_allow_html=True)
    with f2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-number">02 / SIMULATE</div>
            <div class="feature-title">平行人生实验室</div>
            <div class="feature-desc">
                改变一个条件，重新模拟另一种路线，
                探索不同结果。
            </div>
        </div>
        """, unsafe_allow_html=True)
    with f3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-number">03 / REFLECT</div>
            <div class="feature-title">辅助决策报告</div>
            <div class="feature-desc">
                汇总优势、隐性成本和风险，
                帮助用户看清选择。
            </div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("""
    <div class="lab-banner">
        <h3>✦ Parallel Life Lab</h3>
        <p>
            如果改变一个决定，另一条人生路线会发生什么？<br>
            调整条件，重新计算。不是预测命运，而是帮助你看见选择的不同代价。
        </p >
    </div>
    """, unsafe_allow_html=True)
    footer()

# ==========================================
# 租房方案比较
# ==========================================
elif page == "租房方案比较":
    st.markdown('<div class="eyebrow">RENT DECISION / 04</div>',unsafe_allow_html=True)
    st.title("🏠 租房方案比较")
    st.caption("对比两套租房方案，计算房租、生活开销与通勤机会成本。")
    left, right = st.columns(2, gap="large")
    with left:
        window_start("OPTION_RA.EXE / RENT PATH A")
        st.markdown('<div class="panel-title">方案A · 市区租房</div>',unsafe_allow_html=True)
        ra_rent = st.number_input("A月租金（元）",min_value=0,max_value=30000,step=100,key="ra_rent")
        ra_life = st.number_input("A每月生活杂费（水电吃喝）",min_value=0,max_value=20000,step=100,key="ra_life")
        ra_commute = st.number_input("A每日往返通勤（小时）",min_value=0.0,max_value=12.0,step=0.2,key="ra_commute")
        window_end()
    with right:
        window_start("OPTION_RB.EXE / RENT PATH B")
        st.markdown('<div class="panel-title">方案B · 郊区租房</div>',unsafe_allow_html=True)
        rb_rent = st.number_input("B月租金（元）",min_value=0,max_value=30000,step=100,key="rb_rent")
        rb_life = st.number_input("B每月生活杂费（水电吃喝）",min_value=0,max_value=20000,step=100,key="rb_life")
        rb_commute = st.number_input("B每日往返通勤（小时）",min_value=0.0,max_value=12.0,step=0.2,key="rb_commute")
        window_end()

    R_A = calc_rent(ra_rent, ra_life, ra_commute)
    R_B = calc_rent(rb_rent, rb_life, rb_commute)

    st.markdown("---")
    time_value_rent = st.slider("个人每小时时间估值(元)",10,150,35,key="rent_hv")
    R_A["time_cost"] = R_A["year_commute"] * time_value_rent
    R_B["time_cost"] = R_B["year_commute"] * time_value_rent
    R_A["total_all_cost"] = R_A["year_money"] + R_A["time_cost"]
    R_B["total_all_cost"] = R_B["year_money"] + R_B["time_cost"]

    st.markdown("### ▣ 年度综合成本测算（金钱+通勤机会成本）")
    m1,m2,m3 = st.columns(3)
    with m1:
        metric_card("A年度金钱总支出",money(R_A["year_money"]),"租金+生活开销")
    with m2:
        metric_card("B年度金钱总支出",money(R_B["year_money"]),"租金+生活开销")
    with m3:
        diff_money = R_A["year_money"] - R_B["year_money"]
        metric_card("年度金钱差额",money(abs(diff_money)),"A更高" if diff_money>0 else "B更高")

    h1,h2,h3 = st.columns(3)
    with h1:
        metric_card("A通勤机会成本",money(R_A["time_cost"]),f"{R_A['year_commute']:.0f}h × {time_value_rent}元/h")
    with h2:
        metric_card("B通勤机会成本",money(R_B["time_cost"]),f"{R_B['year_commute']:.0f}h × {time_value_rent}元/h")
    with h3:
        diff_total = R_A["total_all_cost"] - R_B["total_all_cost"]
        metric_card("计入时间后总代价差额",money(abs(diff_total)),"A代价更大" if diff_total>0 else "B代价更大")

    st.markdown("### 方案数据表")
    st.table({
        "指标":["月总支出","年度金钱支出","年度通勤小时"],
        "方案A":[money(R_A["month_total"]),money(R_A["year_money"]),f"{R_A['year_commute']:.1f} h"],
        "方案B":[money(R_B["month_total"]),money(R_B["year_money"]),f"{R_B['year_commute']:.1f} h"]
    })

    st.bar_chart({
        "方案A":{"年度金钱支出":R_A["year_money"],"通勤机会成本":R_A["time_cost"]},
        "方案B":{"年度金钱支出":R_B["year_money"],"通勤机会成本":R_B["time_cost"]}
    })

    st.info("⚠️数值越大，代表整体付出综合代价越高；本结果仅模拟推演，非现实预测。")
    footer()

# ==========================================
# 消费决策模拟器
# ==========================================
elif page == "消费决策模拟器":
    st.markdown('<div class="eyebrow">CONSUME DECISION / 05</div>',unsafe_allow_html=True)
    st.title("🛒 消费决策｜机会成本模拟器")
    st.caption("对比【直接购买】vs【存钱储蓄】，看见这笔资金的长期机会成本。")
    window_start("BUY_SIM.EXE / CONSUMPTION LAB")
    c1,c2 = st.columns(2)
    with c1:
        cost_buy = st.number_input("商品价格（元）",min_value=0,max_value=200000,step=100,key="buy_cost")
        happy_now = st.slider("当下满足感（1~5分）",1,5,key="buy_happy")
    with c2:
        year_rate = st.slider("储蓄年化收益率(%)",0.0,8.0,3.0,step=0.1,key="save_rate")
        hold_year = st.slider("资金存放年数",1,10,5,key="save_year")
    principal = cost_buy
    rate = year_rate / 100
    future_money = principal * ((1+rate)** hold_year)
    window_end()

    st.markdown("---")
    st.markdown("### ▣ 两种选择结果对照")
    col_x,col_y = st.columns(2)
    with col_x:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">✅选择购买这件商品</div>
            <div class="feature-desc">
                即刻获得满足感：{}/5<br>
                一次性付出本金：{}<br>
                放弃这笔资金未来复利增值的可能性
            </div>
        </div>
        """.format(happy_now,money(cost_buy)),unsafe_allow_html=True)
    with col_y:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">📌选择储蓄，暂不购买</div>
            <div class="feature-desc">
                本金 {}，存放 {} 年<br>
                年化收益率 {}%<br>
                到期本利合计：<b>{}</b>
            </div>
        </div>
        """.format(money(principal),hold_year,year_rate,money(future_money)),unsafe_allow_html=True)

    st.markdown("### 💡机会成本解读")
    st.info(f"如果你选择现在花掉 {money(cost_buy)}，就等价于放弃 {hold_year} 年后本利合计 {money(future_money)} 的潜在财富。")
    footer()

# ==========================================
# 就业方案比较
# ==========================================
elif page == "就业方案比较":
    st.markdown(
        '<div class="eyebrow">CAREER DECISION / 01</div>',
        unsafe_allow_html=True
    )
    st.title("毕业就业 · 方案比较")
    st.caption("输入两份工作的基本条件，比较收入、结余和通勤时间。")
    st.markdown("### 快速体验：加载一组示例情景")
    p1, p2, p3 = st.columns(3)
    with p1:
        st.button("高薪远距离", key="preset_high", use_container_width=True, on_click=set_demo_scenario, args=("高薪远距离",))
    with p2:
        st.button("生活平衡", key="preset_balance", use_container_width=True, on_click=set_demo_scenario, args=("生活平衡",))
    with p3:
        st.button("灵活远程", key="preset_remote", use_container_width=True, on_click=set_demo_scenario, args=("灵活远程",))
    st.caption("示例数据仅用于课堂演示，可继续手动修改。")
    left, right = st.columns(2, gap="large")
    # ---------- 方案 A ----------
    with left:
        window_start("OPTION_A.EXE  /  CAREER PATH A")
        st.markdown(
            '<div class="panel-title">方案 A</div>',
            unsafe_allow_html=True
        )
        st.markdown(
            '<div class="panel-desc">高薪机会 · 示例方案</div>',
            unsafe_allow_html=True
        )
        a_salary = st.number_input(
            "A：月薪（元）",
            min_value=0,
            max_value=100000,
            step=500,
            key="a_salary"
        )
        a_expense = st.number_input(
            "A：每月生活支出（元）",
            min_value=0,
            max_value=100000,
            step=500,
            key="a_expense"
        )
        a_commute = st.number_input(
            "A：每天通勤时间（小时）",
            min_value=0.0,
            max_value=12.0,
            step=0.5,
            key="a_commute"
        )
        st.slider("A：工作稳定性自评", 1, 5, key="a_stability", help="1分较低，5分较高")
        st.slider("A：成长空间自评", 1, 5, key="a_growth", help="1分较低，5分较高")
        window_end()
    # ---------- 方案 B ----------
    with right:
        window_start("OPTION_B.EXE  /  CAREER PATH B")
        st.markdown(
            '<div class="panel-title">方案 B</div>',
            unsafe_allow_html=True
        )
        st.markdown(
            '<div class="panel-desc">生活平衡 · 示例方案</div>',
            unsafe_allow_html=True
        )
        b_salary = st.number_input(
            "B：月薪（元）",
            min_value=0,
            max_value=100000,
            step=500,
            key="b_salary"
        )
        b_expense = st.number_input(
            "B：每月生活支出（元）",
            min_value=0,
            max_value=100000,
            step=500,
            key="b_expense"
        )
        b_commute = st.number_input(
            "B：每天通勤时间（小时）",
            min_value=0.0,
            max_value=12.0,
            step=0.5,
            key="b_commute"
        )
        st.slider("B：工作稳定性自评", 1, 5, key="b_stability", help="1分较低，5分较高")
        st.slider("B：成长空间自评", 1, 5, key="b_growth", help="1分较低，5分较高")
        window_end()
    # ---------- 计算结果 ----------
    A = calculate(a_salary, a_expense, a_commute)
    B = calculate(b_salary, b_expense, b_commute)
    st.markdown("---")
    st.markdown("### ▣ 把时间也换算成可理解的成本")
    time_value = st.slider(
        "你认为每小时自由时间价值多少元？",
        min_value=0, max_value=200, step=5, key="time_value",
        help="这是用户主观设定的估值，用于展示通勤时间的机会成本，不是市场工资。"
    )
    A["commute_cost"] = A["annual_commute"] * time_value
    B["commute_cost"] = B["annual_commute"] * time_value
    A["adjusted_value"] = A["annual_saving"] - A["commute_cost"]
    B["adjusted_value"] = B["annual_saving"] - B["commute_cost"]
    g1, g2 = st.columns(2)
    with g1:
        salary_growth = st.slider("假设：年薪资增长率（%）", 0.0, 15.0, key="salary_growth", step=0.5)
    with g2:
        expense_growth = st.slider("假设：年度支出增长率（%）", 0.0, 15.0, key="expense_growth", step=0.5)
    forecast_a = forecast_savings(a_salary, a_expense, salary_growth, expense_growth)
    forecast_b = forecast_savings(b_salary, b_expense, salary_growth, expense_growth)
    five_year_a = sum(x["年度可结余"] for x in forecast_a)
    five_year_b = sum(x["年度可结余"] for x in forecast_b)
    st.markdown("---")
    st.markdown("### ▣ 两种选择的量化结果")
    m1, m2, m3 = st.columns(3)
    with m1:
        metric_card(
            "A 年度可结余",
            money(A["annual_saving"]),
            "（月薪 - 月支出）× 12"
        )
    with m2:
        metric_card(
            "B 年度可结余",
            money(B["annual_saving"]),
            "（月薪 - 月支出）× 12"
        )
    with m3:
        diff = A["annual_saving"] - B["annual_saving"]
        metric_card(
            "年度结余差额",
            money(abs(diff)),
            "A 比 B 多" if diff >= 0 else "B 比 A 多"
        )
    st.markdown("### 时间成本调整后：年度净价值")
    h1, h2, h3 = st.columns(3)
    with h1:
        metric_card("A 通勤机会成本", money(A["commute_cost"]), f"{A['annual_commute']:.0f}小时 × {time_value}元/小时")
    with h2:
        metric_card("B 通勤机会成本", money(B["commute_cost"]), f"{B['annual_commute']:.0f}小时 × {time_value}元/小时")
    with h3:
        adjusted_diff = A["adjusted_value"] - B["adjusted_value"]
        metric_card("调整后净价值差额", money(abs(adjusted_diff)), "A更高" if adjusted_diff >= 0 else "B更高")
    # ---------- 图表 ----------
    st.markdown("### 收入与时间对照")
    st.bar_chart({
        "方案 A": {
            "年度可结余": A["annual_saving"],
            "年度通勤小时": A["annual_commute"]
        },
        "方案 B": {
            "年度可结余": B["annual_saving"],
            "年度通勤小时": B["annual_commute"]
        }
    })
    # ---------- 数据表 ----------
    st.markdown("### 方案数据表")
    st.table({
        "比较指标": [
            "月薪",
            "月生活支出",
            "月可结余",
            "年度可结余",
            "年度通勤时间"
        ],
        "方案 A": [
            money(a_salary),
            money(a_expense),
            money(A["monthly_saving"]),
            money(A["annual_saving"]),
            f'{A["annual_commute"]:.1f} 小时'
        ],
        "方案 B": [
            money(b_salary),
            money(b_expense),
            money(B["monthly_saving"]),
            money(B["annual_saving"]),
            f'{B["annual_commute"]:.1f} 小时'
        ]
    })
    # ---------- 五年情景推演 ----------
    st.markdown("---")
    st.markdown("### ✦ 五年人生路线推演")
    st.caption("根据你设定的年薪资增长率与年度支出增长率推演；不代表真实预测。")
    st.line_chart({
        "方案 A：年度可结余": [x["年度可结余"] for x in forecast_a],
        "方案 B：年度可结余": [x["年度可结余"] for x in forecast_b],
    })
    fca, fcb = st.columns(2)
    with fca:
        metric_card("A 五年累计可结余", money(five_year_a), "按设定增长率情景推演")
    with fcb:
        metric_card("B 五年累计可结余", money(five_year_b), "按设定增长率情景推演")
    st.dataframe(
        [{"年份": forecast_a[i]["年份"], "A年度结余": forecast_a[i]["年度可结余"], "B年度结余": forecast_b[i]["年度可结余"]} for i in range(5)],
        use_container_width=True, hide_index=True
    )
    # ---------- 初步分析 ----------
    st.markdown("### 初步分析")
    if diff > 0:
        st.info(
            f"从年度可结余看，方案 A 比方案 B 多 {money(diff)}。"
        )
    elif diff < 0:
        st.info(
            f"从年度可结余看，方案 B 比方案 A 多 {money(-diff)}。"
        )
    else:
        st.info("两个方案的年度可结余相同。")
    commute_diff = A["annual_commute"] - B["annual_commute"]
    if commute_diff > 0:
        st.write(
            f"方案 A 每年比方案 B 多通勤 {commute_diff:.1f} 小时。"
        )
    elif commute_diff < 0:
        st.write(
            f"方案 B 每年比方案 A 多通勤 {-commute_diff:.1f} 小时。"
        )
    else:
        st.write("两种方案的年度通勤时间相同。")
    st.caption(
        f"计算假设：每年工作 {WORK_DAYS} 天；"
        "通勤时间按每天往返总时长输入。"
    )
    # ---------- 前往平行人生实验室 ----------
    st.markdown("""
    <div class="lab-banner">
        <h3>✦ 下一站：Parallel Life Lab</h3>
        <p>
            试着改变薪资、支出或通勤时间，
            看看另一种选择会发生什么变化。
        </p >
    </div>
    """, unsafe_allow_html=True)
    st.button(
        "前往平行人生实验室 →",
        on_click=navigate_to,
        args=("平行人生实验室",)
    )
    footer()
# ==========================================
# 平行人生实验室
# ==========================================
elif page == "平行人生实验室":
    st.markdown(
        '<div class="eyebrow">PARALLEL LIFE LAB / 02</div>',
        unsafe_allow_html=True
    )
    st.title("平行人生实验室")
    st.caption("改变一个条件，重新探索另一条可能的人生路线。")
    st.markdown("""
    <div class="lab-banner">
        <h3>▣ What if...? 如果当初做了另一个选择？</h3>
        <p>
            选择一份工作作为基准，再调整条件，观察改变后的结果。
            这不是对未来的预测，而是基于假设的情景模拟。
        </p >
    </div>
    """, unsafe_allow_html=True)
    baseline = st.radio(
        "选择你的基准路线",
        ["方案 A", "方案 B"],
        horizontal=True,
        key="selected_baseline"
    )
    if baseline == "方案 A":
        base_salary = st.session_state["a_salary"]
        base_expense = st.session_state["a_expense"]
        base_commute = st.session_state["a_commute"]
    else:
        base_salary = st.session_state["b_salary"]
        base_expense = st.session_state["b_expense"]
        base_commute = st.session_state["b_commute"]
    base_result = calculate(
        base_salary,
        base_expense,
        base_commute
    )
    st.markdown("### 当前路线")
    x1, x2, x3 = st.columns(3)
    with x1:
        metric_card("月薪", money(base_salary))
    with x2:
        metric_card(
            "年度可结余",
            money(base_result["annual_saving"])
        )
    with x3:
        metric_card(
            "年度通勤时间",
            f'{base_result["annual_commute"]:.0f} 小时'
        )
    st.markdown("---")
    st.markdown("### ▣ 改变条件，开启另一种可能")
    st.write("调整下面的参数，模拟一条新的路线。")
    if st.button("将模拟参数同步为当前基准路线"):
        st.session_state["lab_salary"] = int(base_salary)
        st.session_state["lab_expense"] = int(base_expense)
        st.session_state["lab_commute"] = float(base_commute)
        st.rerun()
    lab_salary = st.number_input(
        "模拟路线：月薪（元）",
        min_value=0,
        max_value=100000,
        step=500,
        key="lab_salary"
    )
    lab_expense = st.number_input(
        "模拟路线：每月生活支出（元）",
        min_value=0,
        max_value=100000,
        step=500,
        key="lab_expense"
    )
    lab_commute = st.number_input(
        "模拟路线：每天通勤时间（小时）",
        min_value=0.0,
        max_value=12.0,
        step=0.5,
        key="lab_commute"
    )
    new_result = calculate(
        lab_salary,
        lab_expense,
        lab_commute
    )
    st.markdown("---")
    st.markdown("### 两条人生路线 · 并行对照")
    st.caption("同一个人，两种选择。看看改变条件后，生活会发生什么变化。")
    col_a, col_b = st.columns(2, gap="large")
    with col_a:
        st.markdown("""
        <div style="background:#F3EFFB;border:1px solid #DDD4F2;
        border-radius:12px;padding:18px;margin-bottom:12px;">
            <div style="font-size:11px;color:#8272A8;letter-spacing:2px;">
                LIFE PATH A / ORIGINAL
            </div>
            <div style="font-size:21px;font-weight:700;color:#51417F;margin-top:10px;">
                原本的人生
            </div>
            <div style="font-size:12px;color:#777;margin-top:6px;">
                你最初做出的选择
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.metric(
            "年度可结余",
            f"¥{base_result['annual_saving']:,.0f}"
        )
        st.metric(
            "年度通勤时间",
            f"{base_result['annual_commute']:.1f} 小时"
        )
    with col_b:
        st.markdown("""
        <div style="background:#FCEFF5;border:1px solid #F0D5E2;
        border-radius:12px;padding:18px;margin-bottom:12px;">
            <div style="font-size:11px;color:#B47791;letter-spacing:2px;">
                LIFE PATH B / SIMULATION
            </div>
            <div style="font-size:21px;font-weight:700;color:#9A5877;margin-top:10px;">
                另一种人生
            </div>
            <div style="font-size:12px;color:#777;margin-top:6px;">
                修改条件后模拟出的选择
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.metric(
            "年度可结余",
            f"¥{new_result['annual_saving']:,.0f}"
        )
        st.metric(
            "年度通勤时间",
            f"{new_result['annual_commute']:.1f} 小时"
        )
    saving_change = (
        new_result["annual_saving"]
        - base_result["annual_saving"]
    )
    time_change = (
        new_result["annual_commute"]
        - base_result["annual_commute"]
    )
    st.markdown("---")
    st.markdown("### ✦ 选择带来的变化")
    q1, q2 = st.columns(2)
    with q1:
        metric_card(
            "年度结余变化",
            ("+" if saving_change > 0 else "") + money(saving_change),
            "模拟路线 - 原始路线"
        )
    with q2:
        metric_card(
            "年度通勤变化",
            f"{time_change:+.1f} 小时",
            "正数代表通勤时间增加"
        )
    if saving_change > 0 and time_change < 0:
        st.success("另一种选择：年度结余增加，同时通勤时间减少。")
    elif saving_change < 0 and time_change < 0:
        st.info("另一种选择：虽然年度结余减少，但你获得了更多自由时间。")
    elif saving_change > 0 and time_change > 0:
        st.info("另一种选择：年度结余增加，但需要投入更多通勤时间。")
    elif saving_change < 0 and time_change > 0:
        st.warning("另一种选择：年度结余减少，通勤时间也增加，值得重新评估。")
    else:
        st.info("两种选择各有取舍，可以结合自己的偏好判断。")
    st.caption(
        "以上结果仅基于当前输入参数和每年工作 250 天的假设。"
    )
    footer()

# ==========================================
# 人生偏好测试
# ==========================================
elif page == "人生偏好测试":
    st.markdown('<div class="eyebrow">DECISION DNA / 03</div>', unsafe_allow_html=True)
    st.title("人生偏好测试")
    st.caption("没有绝对正确的工作，只有更符合你当前优先级的选择。")
    st.markdown("""
    <div class="lab-banner">
        <h3>✦ What matters most to you?</h3>
        <p>调整四项因素的重要程度，系统会根据你的偏好重新计算方案得分。权重代表个人偏好，不代表客观价值。</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("### 设定你的决策权重")
    w1, w2 = st.columns(2)
    with w1:
        weight_income = st.slider("收入与结余", 0, 100, key="weight_income")
        weight_time = st.slider("自由时间", 0, 100, key="weight_time")
    with w2:
        weight_stability = st.slider("工作稳定性", 0, 100, key="weight_stability")
        weight_growth = st.slider("成长空间", 0, 100, key="weight_growth")
    weights = [weight_income, weight_time, weight_stability, weight_growth]
    total_weight = sum(weights)
    if total_weight == 0:
        st.warning("所有权重为零，暂按四项等权计算；可调整任一权重。")
        normalized = [0.25, 0.25, 0.25, 0.25]
    else:
        normalized = [x / total_weight for x in weights]
    A = calculate(st.session_state["a_salary"], st.session_state["a_expense"], st.session_state["a_commute"])
    B = calculate(st.session_state["b_salary"], st.session_state["b_expense"], st.session_state["b_commute"])
    def pair_score(a, b, higher_is_better=True):
        if a == b:
            return 50, 50
        low, high = min(a, b), max(a, b)
        sa = 50 + 50 * (a - b) / (high - low)
        sb = 100 - sa
        if not higher_is_better:
            sa, sb = 100 - sa, 100 - sb
        return sa, sb
    income_a, income_b = pair_score(A["annual_saving"], B["annual_saving"], True)
    time_a, time_b = pair_score(A["annual_commute"], B["annual_commute"], False)
    stability_a = st.session_state["a_stability"] * 20
    stability_b = st.session_state["b_stability"] * 20
    growth_a = st.session_state["a_growth"] * 20
    growth_b = st.session_state["b_growth"] * 20
    score_a = income_a * normalized[0] + time_a * normalized[1] + stability_a * normalized[2] + growth_a * normalized[3]
    score_b = income_b * normalized[0] + time_b * normalized[1] + stability_b * normalized[2] + growth_b * normalized[3]
    st.markdown("---")
    st.markdown("### 你的个性化匹配结果")
    sa, sb = st.columns(2)
    with sa:
        st.metric("方案 A · 匹配得分", f"{score_a:.1f} / 100")
    with sb:
        st.metric("方案 B · 匹配得分", f"{score_b:.1f} / 100")
    st.bar_chart({"方案 A": [score_a], "方案 B": [score_b]})
    if score_a > score_b:
        st.success("按照当前设置的偏好，方案 A 与你的优先级更匹配。")
    elif score_b > score_a:
        st.success("按照当前设置的偏好，方案 B 与你的优先级更匹配。")
    else:
        st.info("按照当前设置的偏好，两个方案得分相同。")
    st.caption("评分由收入结余、通勤时间、稳定性自评和成长空间自评加权计算。请把结果作为讨论起点，而不是自动替你做决定。")
    footer()

# ==========================================
# 决策报告【升级：支持就业/租房/消费三模块】
# ==========================================
elif page == "决策报告":
    st.markdown(
        '<div class="eyebrow">DECISION REPORT / 03</div>',
        unsafe_allow_html=True
    )
    st.title("你的选择分析报告")
    st.caption("选择业务模块，生成并下载对应的TXT决策摘要。")

    report_mode = st.radio("选择报告类型",["毕业就业分析","租房方案分析","消费机会成本分析"],horizontal=True)

    if report_mode == "毕业就业分析":
        A = calculate(
            st.session_state["a_salary"],
            st.session_state["a_expense"],
            st.session_state["a_commute"]
        )
        B = calculate(
            st.session_state["b_salary"],
            st.session_state["b_expense"],
            st.session_state["b_commute"]
        )
        window_start("REGRETZERO.REPORT  /  CAREER DECISION")
        st.markdown("""
        <span class="pill">REGRETZERO · REPORT</span>
        <h2 style="color:#29283F;">毕业就业选择分析</h2>
        <p style="color:#858397;font-size:12px;">
            基于当前填写的方案 A 与方案 B 生成
        </p >
        """, unsafe_allow_html=True)
        window_end()
        r1, r2 = st.columns(2)
        with r1:
            metric_card(
                "方案 A 年度可结余",
                money(A["annual_saving"])
            )
            metric_card(
                "方案 A 年度通勤",
                f'{A["annual_commute"]:.1f} 小时'
            )
        with r2:
            metric_card(
                "方案 B 年度可结余",
                money(B["annual_saving"])
            )
            metric_card(
                "方案 B 年度通勤",
                f'{B["annual_commute"]:.1f} 小时'
            )
        saving_diff = (
            A["annual_saving"] - B["annual_saving"]
        )
        time_diff = (
            A["annual_commute"] - B["annual_commute"]
        )
        time_value = st.session_state["time_value"]
        commute_cost_a = A["annual_commute"] * time_value
        commute_cost_b = B["annual_commute"] * time_value
        adjusted_a = A["annual_saving"] - commute_cost_a
        adjusted_b = B["annual_saving"] - commute_cost_b
        report_forecast_a = forecast_savings(st.session_state["a_salary"], st.session_state["a_expense"], st.session_state["salary_growth"], st.session_state["expense_growth"])
        report_forecast_b = forecast_savings(st.session_state["b_salary"], st.session_state["b_expense"], st.session_state["salary_growth"], st.session_state["expense_growth"])
        report_5y_a = sum(x["年度可结余"] for x in report_forecast_a)
        report_5y_b = sum(x["年度可结余"] for x in report_forecast_b)
        st.markdown("### 时间成本调整后")
        adj1, adj2 = st.columns(2)
        with adj1:
            metric_card("方案 A 年度净价值", money(adjusted_a), f"扣除通勤机会成本 {money(commute_cost_a)}")
        with adj2:
            metric_card("方案 B 年度净价值", money(adjusted_b), f"扣除通勤机会成本 {money(commute_cost_b)}")
        st.markdown("### 五年情景推演")
        y1, y2 = st.columns(2)
        with y1:
            metric_card("A 五年累计可结余", money(report_5y_a))
        with y2:
            metric_card("B 五年累计可结余", money(report_5y_b))
        st.markdown("### ▣ 关键发现")
        if saving_diff > 0:
            st.write(
                f"• 方案 A 的年度可结余比方案 B 高 "
                f"{money(saving_diff)}。"
            )
        elif saving_diff < 0:
            st.write(
                f"• 方案 B 的年度可结余比方案 A 高 "
                f"{money(-saving_diff)}。"
            )
        else:
            st.write("• 两个方案的年度可结余相同。")
        if time_diff > 0:
            st.write(
                f"• 方案 A 每年比方案 B 多通勤 "
                f"{time_diff:.1f} 小时。"
            )
        elif time_diff < 0:
            st.write(
                f"• 方案 B 每年比方案 A 多通勤 "
                f"{-time_diff:.1f} 小时。"
            )
        else:
            st.write("• 两个方案的年度通勤时间相同。")
        st.markdown("### 决策时值得考虑的因素")
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">01 / 经济因素</div>
            <div class="feature-desc">
                除月薪外，还应考虑奖金、社保、公积金、
                租房成本和未来收入增长。
            </div>
        </div>
        <br>
        <div class="feature-card">
            <div class="feature-title">02 / 时间因素</div>
            <div class="feature-desc">
                通勤时间会影响休息、学习、社交和个人生活，
                需要结合个人偏好判断。
            </div>
        </div>
        <br>
        <div class="feature-card">
            <div class="feature-title">03 / 发展因素</div>
            <div class="feature-desc">
                还需要进一步了解岗位成长空间、行业前景、
                工作稳定性和个人兴趣。
            </div>
        </div>
        """, unsafe_allow_html=True)
        report_text = f'''
RegretZero 2.3 人生选择分析报告
=====毕业就业方案比较=====
方案 A：
月薪：{money(st.session_state["a_salary"])}
月生活支出：{money(st.session_state["a_expense"])}
年度可结余：{money(A["annual_saving"])}
年度通勤时间：{A["annual_commute"]:.1f} 小时
方案 B：
月薪：{money(st.session_state["b_salary"])}
月生活支出：{money(st.session_state["b_expense"])}
年度可结余：{money(B["annual_saving"])}
年度通勤时间：{B["annual_commute"]:.1f} 小时
年度结余差额（A-B）：{money(saving_diff)}
年度通勤时间差额（A-B）：{time_diff:.1f} 小时
通勤时间价值：{money(time_value)} / 小时
A通勤机会成本：{money(commute_cost_a)}
B通勤机会成本：{money(commute_cost_b)}
A时间成本调整后年度净价值：{money(adjusted_a)}
B时间成本调整后年度净价值：{money(adjusted_b)}
A五年累计可结余（情景推演）：{money(report_5y_a)}
B五年累计可结余（情景推演）：{money(report_5y_b)}
假设年薪资增长率：{st.session_state["salary_growth"]}%
假设年度支出增长率：{st.session_state["expense_growth"]}%
说明：本报告根据用户输入和每年工作250天的假设计算，
不构成对未来结果的保证或确定性职业建议。
'''
        st.download_button(
            "▣ 下载就业决策报告",
            data=report_text,
            file_name="RegretZero_就业决策报告.txt",
            mime="text/plain",
            use_container_width=True
        )

    elif report_mode == "租房方案分析":
        R_A = calc_rent(st.session_state["ra_rent"], st.session_state["ra_life"], st.session_state["ra_commute"])
        R_B = calc_rent(st.session_state["rb_rent"], st.session_state["rb_life"], st.session_state["rb_commute"])
        time_value_rent = st.session_state["rent_hv"]
        R_A["time_cost"] = R_A["year_commute"] * time_value_rent
        R_B["time_cost"] = R_B["year_commute"] * time_value_rent
        R_A["total_all_cost"] = R_A["year_money"] + R_A["time_cost"]
        R_B["total_all_cost"] = R_B["year_money"] + R_B["time_cost"]

        window_start("REGRETZERO.REPORT / RENT DECISION")
        st.markdown("""
        <span class="pill">REGRETZERO · REPORT</span>
        <h2 style="color:#29283F;">租房方案选择分析</h2>
        <p style="color:#858397;font-size:12px;">
            基于当前填写的两套租房方案生成
        </p >
        """, unsafe_allow_html=True)
        window_end()

        m1,m2,m3 = st.columns(3)
        with m1:
            metric_card("A年度金钱总支出",money(R_A["year_money"]),"租金+生活开销")
        with m2:
            metric_card("B年度金钱总支出",money(R_B["year_money"]),"租金+生活开销")
        with m3:
            metric_card("A年度通勤小时",f"{R_A['year_commute']:.0f} h","往返通勤")

        h1,h2 = st.columns(2)
        with h1:
            metric_card("A计入时间总代价",money(R_A["total_all_cost"]),"金钱+通勤机会成本")
        with h2:
            metric_card("B计入时间总代价",money(R_B["total_all_cost"]),"金钱+通勤机会成本")

        diff_money = R_A["year_money"] - R_B["year_money"]
        diff_total = R_A["total_all_cost"] - R_B["total_all_cost"]

        st.markdown("### ▣ 关键发现")
        if diff_money>0:
            st.write(f"• 方案A年度金钱支出比方案B高 {money(diff_money)}")
        elif diff_money<0:
            st.write(f"• 方案B年度金钱支出比方案A高 {money(-diff_money)}")
        else:
            st.write("• 两套方案年度金钱总支出相等")

        if diff_total>0:
            st.write(f"• 计入通勤机会成本，方案A综合代价更高，差额 {money(diff_total)}")
        elif diff_total<0:
            st.write(f"• 计入通勤机会成本，方案B综合