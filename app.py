#!/usr/bin/env python3
"""
黄帝内经跨学科解读平台
德昌药方 × 脑科学 × 植物学 × 心理学 × 道德经

基于徐德昌教授1993-1994年FoxBase方剂数据库
30年后的科学注解
"""

import streamlit as st
import json
import os
import re
from pathlib import Path

# ============================================================
# 数据加载
# ============================================================

DATA_DIR = Path(__file__).parent

@st.cache_data
def load_data():
    """加载结构化方剂数据"""
    data_path = DATA_DIR / "structured_data.json"
    if not data_path.exists():
        # 尝试备用路径
        data_path = Path("/home/z/my-project/download/huangdi_neijing/structured_data.json")
    
    with open(data_path, 'r', encoding='utf-8') as f:
        return json.load(f)

@st.cache_data
def load_ymg():
    """加载YMG全文"""
    path = DATA_DIR / "ymg_full.txt"
    if not path.exists():
        path = Path("/home/z/my-project/download/德昌药方_YMG全文.txt")
    if path.exists():
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    return ""

@st.cache_data
def load_ymgs():
    """加载YMGS缩编"""
    path = DATA_DIR / "ymgs_full.txt"
    if not path.exists():
        path = Path("/home/z/my-project/download/德昌药方_YMGS全文.txt")
    if path.exists():
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    return ""

data = load_data()
ymg_text = load_ymg()
ymgs_text = load_ymgs()

formulas = data.get('formulas', {})
ml_names = data.get('ml_names', {})
diseases = data.get('diseases', [])
gyzn = data.get('gyzn', [])

# ============================================================
# 页面配置
# ============================================================

st.set_page_config(
    page_title="黄帝内经跨学科解读 | 德昌药方",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 自定义CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #2D5016;
        text-align: center;
        padding: 1rem 0;
        border-bottom: 3px solid #8B6914;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #8B6914;
        text-align: center;
        margin-bottom: 2rem;
        font-style: italic;
    }
    .formula-card {
        background: #F5F5DC;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 4px solid #8B6914;
        margin: 1rem 0;
    }
    .cross-discipline-tag {
        display: inline-block;
        padding: 0.2rem 0.6rem;
        margin: 0.2rem;
        border-radius: 1rem;
        font-size: 0.85rem;
        font-weight: bold;
    }
    .tag-brain { background: #E3F2FD; color: #1565C0; }
    .tag-plant { background: #E8F5E9; color: #2E7D32; }
    .tag-psych { background: #FCE4EC; color: #C62828; }
    .tag-dao { background: #FFF8E1; color: #F57F17; }
    .era-badge {
        display: inline-block;
        padding: 0.3rem 0.8rem;
        background: #2D5016;
        color: white;
        border-radius: 0.3rem;
        font-size: 0.8rem;
        margin: 0.2rem;
    }
    .stat-box {
        background: #F5F5DC;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
    }
    .stat-number {
        font-size: 2rem;
        font-weight: bold;
        color: #2D5016;
    }
    .stat-label {
        font-size: 0.9rem;
        color: #666;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# 侧边栏
# ============================================================

st.sidebar.markdown("## 🌿 黄帝内经跨学科解读")
st.sidebar.markdown("---")
st.sidebar.markdown("**德昌药方数据库**")
st.sidebar.markdown("徐德昌 × 赵崇学")
st.sidebar.markdown("1993-1994年 FoxBase")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "功能导航",
    ["🏠 首页", "📖 方剂浏览", "🏥 常见病选方", "🔍 智能搜索", "💊 购药指南", "📚 药方全文", "🧬 跨学科解读", "ℹ️ 关于"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("**跨学科视角**")
st.sidebar.markdown("🧠 脑科学")
st.sidebar.markdown("🌱 植物学/本草")
st.sidebar.markdown("💜 心理学")
st.sidebar.markdown("☯️ 道德经")

# ============================================================
# 首页
# ============================================================

if page == "🏠 首页":
    st.markdown('<div class="main-header">黄帝内经跨学科解读</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">三十年前的方剂库，三十年后的科学注</div>', unsafe_allow_html=True)
    
    st.markdown("### 🌿 项目简介")
    st.markdown("""
    本平台基于**徐德昌教授**与赵崇学教授于1993-1994年用FoxBase开发的中医方剂数据库，
    结合**脑科学、植物学（本草纲目）、心理学、道德经**四大学科进行跨学科解读。
    
    **核心壁垒**：三重身份组合——植物学博士 × 心理咨询师 × AI教授，
    市场无人做过这个组合。
    """)
    
    # 数据统计
    st.markdown("### 📊 数据概览")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f'<div class="stat-box"><div class="stat-number">{len(formulas)}</div><div class="stat-label">方剂数</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="stat-box"><div class="stat-number">{len(diseases)}</div><div class="stat-label">常见病选方</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div class="stat-box"><div class="stat-number">{len(gyzn)}</div><div class="stat-label">中成药</div></div>', unsafe_allow_html=True)
    with col4:
        st.markdown(f'<div class="stat-box"><div class="stat-number">{len(ymg_text)}</div><div class="stat-label">药方全文(字)</div></div>', unsafe_allow_html=True)
    
    st.markdown("### 🧬 跨学科解读框架")
    st.markdown("""
    | 学科 | 视角 | 示例 |
    |------|------|------|
    | 🧠 脑科学 | 神经递质/脑区激活/HPA轴 | 柴胡皂苷→皮质醇调节→抗抑郁 |
    | 🌱 植物学 | 本草纲目/有效成分/药理 | 麻黄碱→肾上腺素受体→平喘 |
    | 💜 心理学 | 情绪-脏腑对应/心身医学 | 怒伤肝→皮质醇↑→柴胡疏肝 |
    | ☯️ 道德经 | 古今对照/哲学注解 | "上善若水"→适应性应对 |
    """)
    
    st.markdown("### 📜 叙事框架")
    st.markdown("""
    > **"三十年前的方剂库，三十年后的科学注"**
    
    1993年，徐德昌教授用FoxBase录入了203个中医方剂。
    那时候没有AI，没有大数据，只有一行一行敲进去的信念。
    
    三十年后，我们用脑科学重新解释古方的机理，
    用植物学追溯每味药的活性成分，
    用心理学连接情绪与脏腑，
    用道德经注解古人的智慧。
    
    这不是复古，是翻译——把两千年前的语言，翻译成今天能听懂的话。
    """)

# ============================================================
# 方剂浏览
# ============================================================

elif page == "📖 方剂浏览":
    st.markdown("# 📖 方剂浏览")
    
    # 构建方剂列表
    formula_list = []
    for bh, info in formulas.items():
        name = info.get('name', '') or ml_names.get(bh, '')
        if name:
            formula_list.append({'bh': bh, 'name': name, 'content': info.get('content', [])})
    
    # 搜索框
    search = st.text_input("🔍 搜索方剂名", "")
    
    if search:
        filtered = [f for f in formula_list if search in f['name']]
    else:
        filtered = formula_list
    
    st.markdown(f"**共 {len(filtered)} 个方剂**")
    
    # 选择方剂
    formula_names = [f"{f['name']} ({f['bh']})" for f in filtered]
    selected = st.selectbox("选择方剂", [""] + formula_names)
    
    if selected:
        # 找到对应方剂
        idx = formula_names.index(selected) - 1
        if idx >= 0:
            f = filtered[idx]
            st.markdown(f'<div class="formula-card">', unsafe_allow_html=True)
            st.markdown(f"### {f['name']}")
            st.markdown(f"**编号**: {f['bh']}")
            st.markdown("---")
            for line in f['content']:
                if line.strip():
                    st.markdown(line)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # 跨学科标签（占位，后续填充）
            st.markdown("### 🧬 跨学科解读")
            st.markdown("""
            <span class="cross-discipline-tag tag-brain">🧠 脑科学</span>
            <span class="cross-discipline-tag tag-plant">🌱 植物学</span>
            <span class="cross-discipline-tag tag-psych">💜 心理学</span>
            <span class="cross-discipline-tag tag-dao">☯️ 道德经</span>
            """, unsafe_allow_html=True)
            st.info("跨学科解读内容正在建设中，敬请期待。")

# ============================================================
# 常见病选方
# ============================================================

elif page == "🏥 常见病选方":
    st.markdown("# 🏥 常见病选方")
    
    # 提取唯一病症名
    disease_names = sorted(set(d['disease'] for d in diseases if d['disease'] and d['disease'] != '病症名'))
    
    selected_disease = st.selectbox("选择病症", [""] + disease_names)
    
    if selected_disease:
        filtered = [d for d in diseases if d['disease'] == selected_disease]
        st.markdown(f"### {selected_disease} — 选方")
        
        for d in filtered:
            st.markdown(f"""
            <div class="formula-card">
                <strong>证型:</strong> {d.get('zhengxing', '')} <br>
                <strong>常用方:</strong> {d.get('fangji', '')} <br>
                <strong>类型:</strong> {d.get('type', '')}
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# 智能搜索
# ============================================================

elif page == "🔍 智能搜索":
    st.markdown("# 🔍 智能搜索")
    
    search_type = st.radio("搜索类型", ["按方剂名", "按药材", "按功效", "全文搜索"])
    query = st.text_input("输入关键词", "")
    
    if query:
        if search_type == "按方剂名":
            results = [(bh, info) for bh, info in formulas.items() if query in info.get('name', '') or query in ml_names.get(bh, '')]
        elif search_type == "按药材":
            results = [(bh, info) for bh, info in formulas.items() if any(query in line for line in info.get('content', []))]
        elif search_type == "按功效":
            results = [(bh, info) for bh, info in formulas.items() if any('功效' in line and query in line for line in info.get('content', []))]
        else:
            results = [(bh, info) for bh, info in formulas.items() if any(query in line for line in info.get('content', []))]
        
        st.markdown(f"**找到 {len(results)} 条结果**")
        
        for bh, info in results[:20]:
            name = info.get('name', '') or ml_names.get(bh, '')
            with st.expander(f"{name} ({bh})"):
                for line in info.get('content', []):
                    if line.strip():
                        st.markdown(line)

# ============================================================
# 购药指南
# ============================================================

elif page == "💊 购药指南":
    st.markdown("# 💊 购药指南")
    
    st.markdown("> 价格对比：1993年 vs 2026年参考价。医院制剂（合剂）按当前医院中药房平均价格估算，市售成药按主流电商平台价格。")
    
    # 价格对比表
    col1, col2, col3, col4 = st.columns([4, 1.5, 1.5, 1.5])
    with col1:
        st.markdown("**品名**")
    with col2:
        st.markdown("**1993年**")
    with col3:
        st.markdown("**2026年**")
    with col4:
        st.markdown("**涨幅**")
    
    st.markdown("---")
    
    for item in gyzn:
        if item.get('name'):
            name = item['name']
            p93 = item.get('price_1993') or item.get('price')
            p26 = item.get('price_2026')
            
            with st.expander(f"{name}"):
                st.markdown(f"**品名**: {name}")
                if p93:
                    st.markdown(f"**1993年价格**: ¥{p93}")
                if p26:
                    st.markdown(f"**2026年参考价**: ¥{p26}")
                if p93 and p26:
                    ratio = (p26 - p93) / p93 * 100
                    st.markdown(f"**33年涨幅**: {ratio:+.0f}%")
                st.markdown(f"**规格**: {item.get('spec', '')}")
                st.markdown(f"**用途**: {item.get('usage', '')}")
                st.markdown(f"**类型**: {item.get('type', '')}")

# ============================================================
# 药方全文
# ============================================================

elif page == "📚 药方全文":
    st.markdown("# 📚 药方全文（YMG）")
    
    view_mode = st.radio("查看模式", ["完整版 (YMG)", "缩编版 (YMGS)"])
    
    text = ymg_text if view_mode.startswith("完整") else ymgs_text
    
    st.markdown(f"**总字数: {len(text)}**")
    
    # 章节导航
    chapters = re.findall(r'第[一二三四五六七八九十]+章.*', text)
    if chapters:
        selected_chapter = st.selectbox("跳转到章节", [""] + chapters)
        if selected_chapter:
            idx = text.find(selected_chapter)
            if idx >= 0:
                # 显示该章节后5000字
                st.text_area("内容", text[idx:idx+5000], height=600)
    
    # 全文搜索
    search = st.text_input("全文搜索", "")
    if search:
        positions = [m.start() for m in re.finditer(re.escape(search), text)]
        st.markdown(f"**找到 {len(positions)} 处匹配**")
        for pos in positions[:10]:
            context = text[max(0,pos-100):pos+200]
            st.markdown(f"...{context}...")
            st.markdown("---")

# ============================================================
# 跨学科解读
# ============================================================

elif page == "🧬 跨学科解读":
    st.markdown("# 🧬 跨学科解读")
    
    st.markdown("""
    ### 解读框架
    
    每个方剂/病症从四个学科视角进行解读：
    
    | 学科 | 核心问题 | 方法 |
    |------|----------|------|
    | 🧠 脑科学 | 这个方剂如何影响神经递质/脑区/神经回路？ | 现代药理+脑影像研究 |
    | 🌱 植物学 | 每味药材的有效成分是什么？本草纲目如何记载？ | 本草考证+植物化学 |
    | 💜 心理学 | 情绪如何影响脏腑？方剂如何调节情绪？ | 心身医学+情绪-脏腑对应 |
    | ☯️ 道德经 | 古人的智慧如何用道德经注解？ | 古今对照+哲学翻译 |
    """)
    
    st.markdown("### 📋 解读方案（10期）")
    
    episodes = [
        {"num": 1, "title": "怒伤肝→柴胡皂苷→皮质醇", "formula": "柴胡疏肝散", "organ": "肝", "emotion": "怒", "brain": "杏仁核激活→HPA轴→皮质醇升高", "plant": "柴胡皂苷→抗抑郁", "psych": "愤怒压抑→肝气郁结", "dao": "'怒'字结构→奴+心→心被奴役"},
        {"num": 2, "title": "喜伤心→人参皂苷→多巴胺", "formula": "生脉散", "organ": "心", "emotion": "喜", "brain": "奖赏回路→多巴胺/血清素", "plant": "人参皂苷→神经保护", "psych": "过度兴奋→心气涣散", "dao": "'知止不殆'→适度喜悦"},
        {"num": 3, "title": "思伤脾→白术多糖→肠脑轴", "formula": "四君子汤", "organ": "脾", "emotion": "思", "brain": "肠脑轴→迷走神经→前额叶", "plant": "白术多糖→免疫调节", "psych": "过度思虑→消化功能下降", "dao": "'思'字结构→田+心→心在田里转"},
        {"num": 4, "title": "悲忧伤肺→麦冬皂苷→迷走神经", "formula": "百合固金汤", "organ": "肺", "emotion": "悲", "brain": "迷走神经→情绪调节", "plant": "麦冬皂苷→抗炎", "psych": "悲伤→免疫力下降", "dao": "'悲'字结构→非+心→心被否定"},
        {"num": 5, "title": "恐伤肾→熟地黄→HPA轴", "formula": "六味地黄丸", "organ": "肾", "emotion": "恐", "brain": "HPA轴→皮质醇→海马", "plant": "熟地黄→抗氧化", "psych": "恐惧→肾气不固", "dao": "'恐'字结构→巩+心→心被加固"},
        {"num": 6, "title": "风为百病之长→防风→神经免疫", "formula": "防风通圣散", "organ": "肝", "emotion": "风", "brain": "神经免疫交互", "plant": "防风色原酮→抗炎", "psych": "压力→免疫力下降", "dao": "'飘风不终朝'→急性应激"},
        {"num": 7, "title": "寒为阴邪→干姜→棕色脂肪", "formula": "理中汤", "organ": "脾", "emotion": "寒", "brain": "棕色脂肪激活→产热", "plant": "姜辣素→代谢促进", "psych": "冷漠→循环下降", "dao": "'寒胜热'→阴阳转化"},
        {"num": 8, "title": "湿为阴邪→茯苓→水通道蛋白", "formula": "五苓散", "organ": "脾", "emotion": "湿", "brain": "水通道蛋白→脑水肿", "plant": "茯苓多糖→利尿", "psych": "沉重→动力不足", "dao": "'上善若水'→水代谢"},
        {"num": 9, "title": "燥邪伤肺→沙参→黏液分泌", "formula": "沙参麦冬汤", "organ": "肺", "emotion": "燥", "brain": "黏液分泌→呼吸道保护", "plant": "沙参皂苷→润肺", "psych": "干燥→焦虑", "dao": "'燥胜寒'→温润"},
        {"num": 10, "title": "火为阳邪→黄连→NF-κB通路", "formula": "黄连解毒汤", "organ": "心", "emotion": "火", "brain": "NF-κB→炎症因子", "plant": "小檗碱→抗炎", "psych": "烦躁→失眠", "dao": "'热胜寒'→清热泻火"},
    ]
    
    for ep in episodes:
        with st.expander(f"第{ep['num']}期: {ep['title']}"):
            st.markdown(f"**方剂**: {ep['formula']} | **脏腑**: {ep['organ']} | **情绪**: {ep['emotion']}")
            st.markdown("---")
            st.markdown(f"🧠 **脑科学**: {ep['brain']}")
            st.markdown(f"🌱 **植物学**: {ep['plant']}")
            st.markdown(f"💜 **心理学**: {ep['psych']}")
            st.markdown(f"☯️ **道德经**: {ep['dao']}")

# ============================================================
# 关于
# ============================================================

elif page == "ℹ️ 关于":
    st.markdown("# ℹ️ 关于本平台")
    
    st.markdown("""
    ### 📜 项目背景
    
    **1993-1994年**，徐德昌教授与赵崇学教授用FoxBase开发了中医方剂数据库，
    录入了203个方剂全文、41个常见病症选方、60种中成药购药指南，共计18.5万字。
    
    **2026年**，我们用脑科学、植物学、心理学、道德经重新解读这个数据库。
    
    ### 👥 团队
    
    | 角色 | 身份 | 贡献 |
    |------|------|------|
    | 徐德昌 | 植物学博士 × 心理咨询师 × AI教授 | 方剂数据库（1993）+ 跨学科解读（2026）|
    | 赵崇学 | 合作者 | FoxBase程序开发（1993）|
    
    ### 🔧 技术栈
    
    - **数据层**: FoxBase DBF → Python dbfread → JSON
    - **应用层**: Streamlit
    - **跨学科**: 脑科学 + 植物学 + 心理学 + 道德经
    
    ### 📄 数据来源
    
    - `德昌药方/` — 1993-1994年FoxBase原始文件
    - `YMG` — 药方全文（185,218字）
    - `YMGS` — 药方全文缩编（59,230字）
    - `ZYPROC.PRG` — FoxBase源码（15,147字）
    
    ### 📧 联系
    
    GitHub: [dechang64/huangdi-neijing](https://github.com/dechang64/huangdi-neijing)
    
    在线平台: [huangdi-neijing.streamlit.app](https://huangdi-neijing.streamlit.app/)
    """)
