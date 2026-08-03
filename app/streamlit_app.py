import streamlit as st
import requests
import pandas as pd
import folium
from streamlit_folium import st_folium

# 1. Page Configuration
st.set_page_config(
    page_title="House Price Predictor - India Edition",
    page_icon="🏠",
    layout="wide", # مهم جداً عشان التصميم العريض
    initial_sidebar_state="collapsed"
)

# 2. FastAPI Backend URL (تأكد إن السيرفر شغال)
API_URL = "http://127.0.0.1:8000"

# 3. Custom CSS to inject (التصميم الاحترافي بالكامل هنا)
def local_css():
    st.markdown("""
    <style>
        /* الخلفية العامة المتدرجة */
        .stApp {
            background: linear-gradient(135deg, #10141d 0%, #1a202c 100%);
            color: #ffffff;
            font-family: 'Inter', sans-serif;
        }

        /* تنسيق الهيدر */
        h1, h2, h3, h4 {
            color: #ffffff !important;
            font-weight: 700;
        }

        /* تنسيق كروت المدخلات (Sections) */
        .prediction-card {
            background: rgba(30, 39, 56, 0.6);
            padding: 2rem;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.1);
            margin-bottom: 1.5rem;
        }

        /* تنسيق الخريطة وكروت الملخص */
        .side-card {
            background: rgba(26, 32, 44, 0.8);
            padding: 1rem;
            border-radius: 12px;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
            border: 1px solid rgba(255, 255, 255, 0.05);
        }

        /* تنسيق حقول الإدخال */
        .stNumberInput, .stSelectbox {
            background-color: #2d3748 !important;
            color: #ffffff !important;
            border-radius: 8px !important;
            border: 1px solid #4a5568 !important;
        }
        
        div[data-baseweb="select"] {
            border: none !important;
        }

        /* تنسيق زر التوقع المضيء المتدرج */
        .stButton > button {
            background: linear-gradient(90deg, #38b2ac 0%, #3182ce 100%) !important;
            color: white !important;
            border: none !important;
            padding: 12px 24px !important;
            font-weight: bold !important;
            font-size: 1.1rem !important;
            border-radius: 10px !important;
            width: 100% !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 15px rgba(49, 130, 206, 0.4) !important;
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(49, 130, 206, 0.6) !important;
        }

        /* كارت السعر النهائي الكبير المضيء (كما في الصورة) */
        .price-card {
            background: rgba(20, 26, 38, 0.9);
            padding: 2.5rem;
            border-radius: 20px;
            text-align: center;
            border: 2px solid #38b2ac;
            box-shadow: 0 0 30px rgba(56, 178, 172, 0.3);
            margin-top: 2rem;
        }

        .price-label {
            font-size: 1.2rem;
            color: #a0aec0;
            margin-bottom: 0.5rem;
        }

        .price-value {
            font-size: 3.5rem;
            font-weight: 800;
            background: linear-gradient(90deg, #81e6d9 0%, #90cdf4 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 1rem;
        }
    </style>
    """, unsafe_allow_html=True)

local_css()

# 4. Helper Functions
@st.cache_data
def get_locations():
    try:
        response = requests.get(f"{API_URL}/locations")
        if response.status_code == 200:
            return sorted(response.json().get("locations", ["Other"]))
    except:
        pass
    return ["Other"]

def create_map(location):
    # خريطة افتراضية للهند (سنحتاج لإحداثيات حقيقية لكل مدينة لاحقاً)
    # حالياً نضع نقطة عشوائية في الهند
    m = folium.Map(location=[20.5937, 78.9629], zoom_start=5, tiles="cartodbpositron")
    folium.Marker(
        [20.5937, 78.9629], popup=f"Location: {location}", tooltip=location
    ).add_to(m)
    return m

# 5. Application Layout
# الـ Header العلوي
st.markdown("<h1>🏠 House Price Predictor - India Edition</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #a0aec0; font-size: 1.1rem; margin-bottom: 2rem;'>Predict property prices with advanced machine learning.</p>", unsafe_allow_html=True)

# تقسيم الصفحة لعواميد (مثل الصورة)
col_input, col_side = st.columns([2, 1.2], gap="large")

with col_input:
    # كارت المدخلات الأساسية
    st.markdown('<div class="prediction-card">', unsafe_allow_html=True)
    st.subheader("Property Specifications")
    
    col1, col2 = st.columns(2)
    with col1:
        carpet_area = st.number_input("Carpet Area (sq.ft):", min_value=100, max_value=20000, value=1200, step=50)
        floor_num = st.number_input("Floor Number (-1 for Basement):", min_value=-1, max_value=100, value=3)
    with col2:
        bathroom = st.number_input("Bathrooms:", min_value=1, max_value=10, value=2)
        balcony = st.number_input("Balconies:", min_value=0, max_value=5, value=1)
        
    st.markdown("---")
    st.subheader("Location & Condition")
    col3, col4 = st.columns(2)
    
    locations_list = get_locations()
    with col3:
        location = st.selectbox("Location:", options=locations_list, index=locations_list.index("agra") if "agra" in locations_list else 0)
        furnishing = st.selectbox("Furnishing Status:", options=["Unfurnished", "Semi-Furnished", "Furnished", "Unknown"])
    with col4:
        transaction = st.selectbox("Transaction Type:", options=["Resale", "New Property", "Unknown"])
        facing = st.selectbox("Facing Direction:", options=["East", "West", "North", "South", "Unknown"])

    # زر التوقع المضيء
    submit_button = st.button("🚀 Predict Price", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col_side:
    # كارت الخريطة
    st.markdown('<div class="side-card">', unsafe_allow_html=True)
    st.subheader("Location Map")
    st_folium(create_map(location), width=None, height=300, key="map")
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<br>', unsafe_allow_html=True)
    
    # كارت ملخص البيانات
    st.markdown('<div class="side-card">', unsafe_allow_html=True)
    st.subheader("Summary")
    summary_df = pd.DataFrame({
        "Feature": ["Area", "Floor", "Location", "Furnishing"],
        "Value": [f"{carpet_area} sqft", floor_num, location, furnishing]
    })
    st.dataframe(summary_df, use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)

# 6. التوقع وإظهار السعر
if submit_button:
    payload = {
        "carpet_area_sqft": carpet_area,
        "floor_num": floor_num,
        "bathroom": bathroom,
        "balcony": balcony,
        "location_grouped": location,
        "Furnishing": furnishing,
        "Transaction": transaction,
        "Ownership": "Freehold", # قيمة افتراضية للتبسيط
        "facing": facing
    }

    with st.spinner("Calculating estimated market value..."):
        try:
            res = requests.post(f"{API_URL}/predict", json=payload)
            if res.status_code == 200:
                result = res.json()
                
                # إظهار بطاقة السعر الكبيرة (كما في الصورة)
                st.markdown(f"""
                <div class="price-card">
                    <div class="price-label">ESTIMATED MARKET VALUE</div>
                    <div class="price-value">₹ {result['formatted_price']}</div>
                    <p style="color: #48bb78; font-weight: bold;">🎉 Confidence Level: High</p>
                </div>
                """, unsafe_allow_html=True)
                st.balloons()
            else:
                st.error(f"Error: {res.json().get('detail', 'Calculation failed')}")
        except Exception as e:
            st.error(f"Backend connection error. Error: {e}")