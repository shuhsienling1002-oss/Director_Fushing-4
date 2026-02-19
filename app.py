import streamlit as st
import random
from datetime import datetime, date

# ==========================================
# 1. 系統設定 (Code-CRF: Architecture)
# ==========================================
st.set_page_config(
    page_title="2026 全台遊樂園攻略 (Joy-CRF版)",
    page_icon="🎢",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ==========================================
# 2. UI/UX 美學與修復 (UI/UX-CRF: Visual Layer)
# ==========================================
# 繼承並優化了您原有的 iPhone 深色模式修復，並調整為「遊樂園多巴胺風格」
st.markdown("""
    <style>
    /* 全域背景：活潑的淡黃色 */
    .stApp {
        background-color: #FFFBE6; 
        font-family: "Microsoft JhengHei", "PingFang TC", sans-serif;
        color: #2C3E50 !important;
    }
    
    /* 核心修復：強制輸入框與選單在深色模式下維持「白底黑字」 */
    div[data-baseweb="select"] > div, 
    div[data-baseweb="input"] > div, 
    div[data-baseweb="base-input"] {
        background-color: #ffffff !important;
        border: 2px solid #FF9F43 !important; /* 橘色邊框 */
        color: #333333 !important;
    }
    div[data-baseweb="select"] span, input {
        color: #333333 !important;
    }
    ul[data-baseweb="menu"] { background-color: #ffffff !important; }
    li[data-baseweb="option"] { color: #333333 !important; }
    svg { fill: #333333 !important; }

    /* 標題區：漸層紫 */
    .header-box {
        background: linear-gradient(135deg, #6C5CE7 0%, #a29bfe 100%);
        padding: 30px 20px;
        border-radius: 0 0 30px 30px;
        color: white !important;
        text-align: center;
        margin-bottom: 25px;
        box-shadow: 0 4px 15px rgba(108, 92, 231, 0.4);
        margin-top: -60px;
    }
    .header-box h1, .header-box div { color: white !important; }
    .header-title { font-size: 28px; font-weight: 900; letter-spacing: 1px; }
    
    /* 按鈕：果凍質感 */
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #FF9F43, #EE5A24);
        color: white !important;
        border-radius: 50px;
        border: none;
        padding: 15px 0;
        font-weight: bold;
        font-size: 18px;
        box-shadow: 0 4px 0 #bf360c; /* 立體按鈕底 */
        transition: 0.1s;
    }
    .stButton>button:active {
        box-shadow: 0 0 0 #bf360c;
        transform: translateY(4px);
    }

    /* 樂園卡片 */
    .park-card {
        background: white;
        border-radius: 20px;
        padding: 20px;
        margin-bottom: 20px;
        border: 2px solid #eee;
        box-shadow: 0 8px 20px rgba(0,0,0,0.05);
        position: relative;
        overflow: hidden;
    }
    .park-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; width: 10px; height: 100%;
        background: #00cec9;
    }
    .tag {
        display: inline-block;
        font-size: 12px;
        padding: 4px 10px;
        border-radius: 15px;
        margin-right: 5px;
        font-weight: bold;
    }
    .tag-thrill { background: #ffeaa7; color: #d35400 !important; }
    .tag-family { background: #fab1a0; color: #c0392b !important; }
    .tag-water { background: #74b9ff; color: #0984e3 !important; }
    
    /* 評分徽章 */
    .score-badge {
        position: absolute;
        right: 20px;
        top: 20px;
        background: #6C5CE7;
        color: white !important;
        width: 40px;
        height: 40px;
        border-radius: 50%;
        text-align: center;
        line-height: 40px;
        font-weight: bold;
        box-shadow: 0 2px 10px rgba(108, 92, 231, 0.4);
    }

    /* 輸入區塊 */
    .input-card {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 15px;
        padding: 20px;
        border: 1px solid #dfe6e9;
        margin-bottom: 25px;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 3. 核心資料庫 (Custom-CRF: Data Assets)
# ==========================================
# Ops-CRF: 靜態數據庫取代 API，確保零成本與高響應速度
parks_db = [
    {
        "name": "六福村 (Leofoo Village)",
        "region": "北台灣",
        "city": "新竹縣",
        "type": ["刺激", "動物", "水樂園"],
        "price": 1199,
        "score": 4.8,
        "must_play": "笑傲飛鷹、大怒神、蒸氣火車",
        "traffic": "🚗 開車便利 | 🚌 台聯客運直達",
        "desc": "台灣版迪士尼，結合動物園與遊樂設施的霸主。",
        "url": "https://www.leofoo.com.tw/village/"
    },
    {
        "name": "麗寶樂園 (Lihpao Land)",
        "region": "中台灣",
        "city": "台中市",
        "type": ["刺激", "購物", "水樂園"],
        "price": 899,
        "score": 4.7,
        "must_play": "斷軌雲霄飛車、摩天輪、Outlet",
        "traffic": "🚗 國道一號直達 | 🚌 統聯朝馬轉運",
        "desc": "水陸雙樂園，旁邊還有Outlet可以逛，適合兩天一夜。",
        "url": "https://www.lihpaoresort.com/"
    },
    {
        "name": "劍湖山世界 (Janfusun)",
        "region": "中台灣",
        "city": "雲林縣",
        "type": ["刺激", "親子"],
        "price": 899,
        "score": 4.5,
        "must_play": "G5 飛天潛艇、擎天飛梭",
        "traffic": "🚗 國道三號古坑交流道",
        "desc": "雲林地標，G5依然是許多人的尖叫回憶。",
        "url": "https://www.janfusun.com.tw/"
    },
    {
        "name": "義大世界 (E-DA World)",
        "region": "南台灣",
        "city": "高雄市",
        "type": ["希臘風", "購物", "室內"],
        "price": 899,
        "score": 4.6,
        "must_play": "天旋地轉、希臘大道",
        "traffic": "🚗 仁武交流道 | 🚌 左營高鐵接駁",
        "desc": "全台唯一希臘情境主題樂園，這有很多室內設施不怕雨。",
        "url": "http://www.edathemepark.com.tw/"
    },
    {
        "name": "遠雄海洋公園 (Farglory Ocean)",
        "region": "東台灣",
        "city": "花蓮縣",
        "type": ["動物", "看海", "纜車"],
        "price": 990,
        "score": 4.9,
        "must_play": "海豚秀、水晶纜車",
        "traffic": "🚗 台11線海線 | 🚌 花蓮車站接駁",
        "desc": "背山面海的絕美樂園，療癒系首選。",
        "url": "https://www.farglory-oceanpark.com.tw/"
    },
    {
        "name": "臺北市兒童新樂園",
        "region": "北台灣",
        "city": "台北市",
        "type": ["親子", "平價"],
        "price": 30,
        "score": 4.4,
        "must_play": "水果摩天輪、尋寶船",
        "traffic": "🚇 捷運劍潭/士林站轉公車",
        "desc": "CP值最高！採門票與設施分開計費，隨時能去。",
        "url": "https://www.tcap.taipei/"
    },
    {
        "name": "九族文化村",
        "region": "中台灣",
        "city": "南投縣",
        "type": ["賞櫻", "纜車", "原民"],
        "price": 900,
        "score": 4.8,
        "must_play": "日月潭纜車、馬雅探險",
        "traffic": "🚗 國道六號愛蘭交流道",
        "desc": "春天賞櫻首選，搭纜車看日月潭景色無敵。",
        "url": "https://www.nine.com.tw/"
    },
     {
        "name": "小人國主題樂園",
        "region": "北台灣",
        "city": "桃園市",
        "type": ["親子", "微縮"],
        "price": 550,
        "score": 4.3,
        "must_play": "迷你世界、轟浪",
        "traffic": "🚗 國道三號龍潭交流道",
        "desc": "適合低齡兒童與喜歡拍照的人，這裡的時間比較慢。",
        "url": "https://www.woc.com.tw/"
    }
]

# ==========================================
# 4. 邏輯核心 (Ops-AI-CRF: Algorithm)
# ==========================================
def recommend_parks(user_region, companion, budget_pref):
    """
    不使用複雜 AI，使用「規則引擎 (Rule Engine)」進行快速篩選。
    符合 Ops-CRF 的「算法替代」原則。
    """
    filtered = parks_db
    
    # 1. 地區篩選 (若選全台則不篩)
    if user_region != "全台走透透":
        filtered = [p for p in filtered if p['region'] == user_region]
        
    # 2. 夥伴加權 (Companion Logic)
    # 這是簡單的權重調整，模擬 AI 推薦
    scored_parks = []
    for p in filtered:
        base_score = p['score']
        
        # 針對夥伴進行加分
        if companion == "親子出遊":
            if "親子" in p['type'] or "動物" in p['type']: base_score += 0.5
            if "刺激" in p['type']: base_score -= 0.2
        elif companion == "熱血死黨":
            if "刺激" in p['type']: base_score += 0.8
            if "平價" in p['type']: base_score += 0.2
        elif companion == "情侶約會":
            if "摩天輪" in p['must_play'] or "希臘" in p['desc'] or "賞櫻" in p['type']: base_score += 0.6
        
        # 預算過濾
        if budget_pref == "高CP值 (500以下)" and p['price'] > 500:
            base_score -= 2.0 # 嚴重扣分
            
        scored_parks.append((base_score, p))
        
    # 排序
    scored_parks.sort(key=lambda x: x[0], reverse=True)
    return [x[1] for x in scored_parks]

# ==========================================
# 5. 頁面呈現 (UI/UX-CRF: Presentation)
# ==========================================
st.markdown("""
    <div class="header-box">
        <div class="header-title">🎢 2026 全台遊樂園攻略</div>
        <div style="opacity:0.8;">週末去哪玩？30秒幫你決定！</div>
    </div>
""", unsafe_allow_html=True)

# --- 輸入區 (Input Zone) ---
st.markdown('<div class="input-card">', unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    region = st.selectbox("📍 你想去哪玩？", ["全台走透透", "北台灣", "中台灣", "南台灣", "東台灣"])
    budget = st.selectbox("💰 預算考量", ["只要好玩不看錢", "高CP值 (500以下)"])
with col2:
    companion = st.selectbox("👥 誰跟你去？", ["情侶約會", "熱血死黨", "親子出遊", "獨自冒險"])
    
if st.button("🚀 幫我推薦適合的樂園"):
    st.session_state['search'] = True
st.markdown('</div>', unsafe_allow_html=True)

# --- 結果區 (Result Zone) ---
if st.session_state.get('search'):
    results = recommend_parks(region, companion, budget)
    
    if not results:
        st.warning("😅 哎呀，這個條件下找不到樂園，試試看別的地區？")
    else:
        # 顯示天氣小提醒 (Ops-CRF: 靜態天氣邏輯)
        month = datetime.now().month
        weather_tip = ""
        if month in [6, 7, 8, 9]:
            weather_tip = "☀️ 夏日炎炎，建議優先選擇有「水樂園」或「室內設施」的地方喔！"
        elif month in [1, 2]:
             weather_tip = "🌸 春暖花開，九族文化村可能有櫻花祭喔！"
        
        if weather_tip:
            st.info(weather_tip)

        for p in results:
            # 標籤 HTML 生成
            tags_html = ""
            for t in p['type']:
                color_class = "tag-thrill" if t == "刺激" else ("tag-family" if t in ["親子", "動物"] else "tag-water")
                tags_html += f'<span class="tag {color_class}">{t}</span>'

            # 卡片 HTML
            st.markdown(f"""
            <div class="park-card">
                <div class="score-badge">{p['score']}</div>
                <h3 style="color:#2d3436; margin-bottom:5px;">{p['name']}</h3>
                <div style="font-size:14px; color:#636e72; margin-bottom:10px;">
                    📍 {p['city']} | 💸 門票約 ${p['price']}
                </div>
                <div style="margin-bottom:10px;">{tags_html}</div>
                <p style="color:#2C3E50; font-weight:bold;">必玩：{p['must_play']}</p>
                <p style="color:#555; font-size:14px;">{p['desc']}</p>
                <hr style="border-top: 1px dashed #ccc;">
                <div style="display:flex; justify-content:space-between; align-items:center; font-size:13px; color:#888;">
                    <span>{p['traffic']}</span>
                    <a href="{p['url']}" target="_blank" style="color:#0984e3; text-decoration:none; font-weight:bold;">官方網站 →</a>
                </div>
            </div>
            """, unsafe_allow_html=True)

# --- 頁尾 (Footer) ---
st.markdown("""
    <div style="text-align:center; color:#aaa; font-size:12px; margin-top:30px;">
        Joy-CRF v1.0 System | Designed by Ops-AI Architect<br>
        資料來源：各樂園公開資訊 (無 API 串接成本)
    </div>
""", unsafe_allow_html=True)
