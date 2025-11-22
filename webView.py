import streamlit as st
import requests


# Set page config for modern UI
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Add custom CSS for modern UI
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        color: #2c3e50;
        margin-bottom: 30px;
    }
    .info-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        margin-bottom: 30px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .input-label {
        font-weight: 600;
        color: #2c3e50;
        margin-bottom: 8px;
    }
    .prediction-result {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        padding: 25px;
        border-radius: 10px;
        color: white;
        text-align: center;
        font-size: 24px;
        font-weight: bold;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .error-box {
        background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    </style>
""", unsafe_allow_html=True)

# API endpoint
API_URL = "http://localhost:8000/predic-price"

# Header
st.markdown("""
    <div class="main-header">
        <h1>🏠 House Price Predictor</h1>
        <p>Get instant predictions for your property</p>
    </div>
""", unsafe_allow_html=True)

# Info box
st.markdown("""
    <div class="info-box">
        <strong>📊 Enter your property details below</strong><br>
        Fill in all fields to get an accurate price prediction powered by AI
    </div>
""", unsafe_allow_html=True)

# Create input form
col1, col2 = st.columns(2)

with col1:
    st.markdown('<p class="input-label">Full Bathrooms</p>', unsafe_allow_html=True)
    bathrooms_full = st.number_input(
        "Full Bathrooms",
        min_value=0,
        max_value=10,
        value=1,
        step=1,
        label_visibility="collapsed"
    )
    
    st.markdown('<p class="input-label">Bedrooms Total</p>', unsafe_allow_html=True)
    bedrooms_total = st.number_input(
        "Bedrooms Total",
        min_value=0,
        max_value=10,
        value=3,
        step=1,
        label_visibility="collapsed"
    )

with col2:
    st.markdown('<p class="input-label">Half Bathrooms</p>', unsafe_allow_html=True)
    bathrooms_half = st.number_input(
        "Half Bathrooms",
        min_value=0,
        max_value=10,
        value=0,
        step=1,
        label_visibility="collapsed"
    )
    
    st.markdown('<p class="input-label">Living Area (sq ft)</p>', unsafe_allow_html=True)
    living_area = st.number_input(
        "Living Area",
        min_value=0.0,
        max_value=10000.0,
        value=2000.0,
        step=100.0,
        label_visibility="collapsed"
    )

# Predict button
st.markdown("<br>", unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    predict_button = st.button("🔮 Predict Price", use_container_width=True)

# Handle prediction
if predict_button:
    try:
        # Prepare request payload
        payload = {
            "BathroomsFull": int(bathrooms_full),
            "BathroomsHalf": int(bathrooms_half),
            "BedroomsTotal": int(bedrooms_total),
            "LivingArea": float(living_area)
        }
        
        # Show loading state
        with st.spinner("🔄 Analyzing your property..."):
            # Make API request
            response = requests.post(API_URL, json=payload, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            predicted_price = result.get("predicted_price", 0)
            
            # Display result
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown(f"""
                <div class="prediction-result">
                    💰 Predicted Price<br>
                    ${predicted_price:,.2f}
                </div>
            """, unsafe_allow_html=True)
            
            # Display property summary
            st.markdown("<br>", unsafe_allow_html=True)
            st.info("""
                **Property Summary:**
                - Full Bathrooms: """ + str(int(bathrooms_full)) + """
                - Half Bathrooms: """ + str(int(bathrooms_half)) + """
                - Bedrooms: """ + str(int(bedrooms_total)) + """
                - Living Area: """ + f"{living_area:,.0f}" + """ sq ft
            """)
        else:
            st.markdown(f"""
                <div class="error-box">
                    ❌ API Error: {response.status_code}<br>
                    {response.text}
                </div>
            """, unsafe_allow_html=True)
    
    except requests.exceptions.ConnectionError:
        st.markdown("""
            <div class="error-box">
                ❌ Connection Error<br>
                Could not connect to the API server. Make sure the FastAPI server is running on http://localhost:8000
            </div>
        """, unsafe_allow_html=True)
    
    except requests.exceptions.Timeout:
        st.markdown("""
            <div class="error-box">
                ⏱️ Request Timeout<br>
                The server took too long to respond. Please try again.
            </div>
        """, unsafe_allow_html=True)
    
    except Exception as e:
        st.markdown(f"""
            <div class="error-box">
                ❌ Error: {str(e)}
            </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
    <p style="text-align: center; color: #7f8c8d; margin-top: 20px;">
        Powered by Machine Learning | House Price Prediction v1.0.0
    </p>
""", unsafe_allow_html=True)
