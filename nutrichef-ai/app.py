import streamlit as st
from src.retriever import retrieve
from src.planner import generate_meal_plan

st.set_page_config(
    page_title="Culinary Assistant",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    /* Global styles */
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Main container styling */
    .main {
        padding: 2rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        background-attachment: fixed;
    }
    
    .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
    }
    
    /* Header styling */
    h1 {
        color: #1a1a2e;
        font-weight: 700;
        text-align: center;
        margin-bottom: 2rem;
        font-size: 3rem !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    h2 {
        color: #2d3748;
        font-weight: 600;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
        font-size: 1.8rem !important;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    h3 {
        color: #2d3748;
        font-weight: 600;
        font-size: 1.3rem !important;
    }
    
    /* Glassmorphism section containers */
    .glass-section {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 24px;
        padding: 2rem;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.15);
        border: 1px solid rgba(255, 255, 255, 0.18);
        margin-bottom: 2rem;
    }
    
    /* Recipe card with glassmorphism */
    .recipe-card {
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.9) 0%, rgba(240, 244, 248, 0.9) 100%);
        backdrop-filter: blur(10px);
        padding: 1.8rem;
        border-radius: 20px;
        margin: 1.2rem 0;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
        border: 1px solid rgba(76, 175, 80, 0.2);
        border-left: 6px solid #4CAF50;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }
    
    .recipe-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(135deg, rgba(76, 175, 80, 0.05) 0%, transparent 100%);
        opacity: 0;
        transition: opacity 0.4s;
    }
    
    .recipe-card:hover {
        transform: translateY(-8px) scale(1.01);
        box-shadow: 0 16px 48px rgba(76, 175, 80, 0.25);
        border-left-width: 8px;
    }
    
    .recipe-card:hover::before {
        opacity: 1;
    }
    
    .recipe-card h3 {
        color: #1B5E20 !important;
        font-weight: 700;
        margin: 0 0 1rem 0;
        font-size: 1.6rem !important;
        letter-spacing: -0.5px;
    }
    
    /* Meal plan card */
    .meal-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 20px;
        margin: 1.5rem 0;
        box-shadow: 0 12px 32px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
    }
    
    .meal-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 16px 40px rgba(102, 126, 234, 0.5);
    }
    
    /* Enhanced button styling */
    .stButton>button {
        background: linear-gradient(135deg, #4CAF50 0%, #45a049 50%, #388E3C 100%);
        color: white;
        border: none;
        border-radius: 30px;
        padding: 1rem 2.5rem;
        font-weight: 600;
        font-size: 1.1rem;
        width: 100%;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 6px 20px rgba(76, 175, 80, 0.4);
        position: relative;
        overflow: hidden;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .stButton>button::before {
        content: '';
        position: absolute;
        top: 50%;
        left: 50%;
        width: 0;
        height: 0;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.3);
        transform: translate(-50%, -50%);
        transition: width 0.6s, height 0.6s;
    }
    
    .stButton>button:hover::before {
        width: 300px;
        height: 300px;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #45a049 0%, #388E3C 50%, #2E7D32 100%);
        box-shadow: 0 10px 30px rgba(76, 175, 80, 0.6);
        transform: translateY(-3px);
    }
    
    .stButton>button:active {
        transform: translateY(-1px);
        box-shadow: 0 5px 15px rgba(76, 175, 80, 0.4);
    }
    
    /* Enhanced input field styling */
    .stTextInput>div>div>input,
    .stNumberInput>div>div>input {
        border-radius: 15px;
        border: 2px solid #e2e8f0;
        padding: 1rem 1.2rem;
        font-size: 1rem;
        background: rgba(255, 255, 255, 0.95);
        transition: all 0.3s ease;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        color: #2d3748 !important;
        font-weight: 500;
    }
    
    .stTextInput>div>div>input::placeholder {
        color: #a0aec0 !important;
        opacity: 1;
    }
    
    .stTextInput>div>div>input:focus,
    .stNumberInput>div>div>input:focus {
        border-color: #4CAF50;
        box-shadow: 0 0 0 3px rgba(76, 175, 80, 0.15), 0 4px 12px rgba(0, 0, 0, 0.1);
        background: white;
        transform: translateY(-2px);
        color: #1a202c !important;
    }
    
    /* Label styling */
    .stTextInput>label,
    .stNumberInput>label {
        color: #2d3748 !important;
        font-weight: 600;
        font-size: 0.95rem;
        margin-bottom: 0.5rem;
    }
    
    /* Enhanced metric cards */
    div[data-testid="stMetricValue"] {
        font-size: 1.8rem !important;
        font-weight: 700 !important;
        color: #2d3748 !important;
    }
    
    div[data-testid="stMetricLabel"] {
        font-size: 0.95rem !important;
        font-weight: 500 !important;
        color: #718096 !important;
    }
    
    div[data-testid="metric-container"] {
        background: linear-gradient(135deg, #ffffff 0%, #f7fafc 100%);
        padding: 1.2rem;
        border-radius: 15px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
        border: 1px solid #e2e8f0;
        transition: all 0.3s ease;
    }
    
    div[data-testid="metric-container"]:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.12);
    }
    
    /* Divider */
    hr {
        margin: 2rem 0;
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #e2e8f0, transparent);
    }
    
    /* Enhanced alert boxes */
    .stSuccess {
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        border-left: 5px solid #28a745;
        border-radius: 12px;
        padding: 1.2rem;
        box-shadow: 0 4px 12px rgba(40, 167, 69, 0.2);
    }
    
    .stWarning {
        background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
        border-left: 5px solid #ffc107;
        border-radius: 12px;
        padding: 1.2rem;
        box-shadow: 0 4px 12px rgba(255, 193, 7, 0.2);
    }
    
    .stInfo {
        background: linear-gradient(135deg, #d1ecf1 0%, #bee5eb 100%);
        border-left: 5px solid #17a2b8;
        border-radius: 12px;
        padding: 1.2rem;
        box-shadow: 0 4px 12px rgba(23, 162, 184, 0.2);
    }
    
    .stError {
        background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
        border-left: 5px solid #dc3545;
        border-radius: 12px;
        padding: 1.2rem;
        box-shadow: 0 4px 12px rgba(220, 53, 69, 0.2);
    }
    
    /* Stunning hero section */
    .hero {
        text-align: center;
        padding: 3.5rem 2rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 30px;
        color: white;
        margin-bottom: 2.5rem;
        box-shadow: 0 20px 60px rgba(102, 126, 234, 0.5);
        position: relative;
        overflow: hidden;
    }
    
    .hero::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
        animation: rotate 20s linear infinite;
    }
    
    @keyframes rotate {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    .hero h1 {
        color: white !important;
        margin-bottom: 0.8rem;
        position: relative;
        z-index: 1;
        font-size: 3.5rem !important;
        text-shadow: 2px 4px 8px rgba(0, 0, 0, 0.2);
    }
    
    .hero p {
        font-size: 1.3rem;
        opacity: 0.95;
        position: relative;
        z-index: 1;
        font-weight: 400;
        text-shadow: 1px 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #f7fafc 0%, #edf2f7 100%);
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .streamlit-expanderHeader:hover {
        background: linear-gradient(135deg, #edf2f7 0%, #e2e8f0 100%);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
    }
    
    /* Scrollbar styling */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Smooth fade-in animation */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .element-container {
        animation: fadeIn 0.6s ease-out;
    }
    </style>
""", unsafe_allow_html=True)

# Hero section
st.markdown("""
    <div class="hero">
        <h1>🍳 Culinary Assistant</h1>
        <p>Your AI-powered meal planning companion for healthy, delicious eating</p>
    </div>
""", unsafe_allow_html=True)

# Create two columns for better layout
col1, col2 = st.columns([1, 1], gap="large")

# ---------------- SEARCH SECTION ----------------
with col1:
    st.markdown("## 🔎 Search Recipes")
    st.markdown("Find the perfect recipe based on your preferences and nutritional goals")
    
    query = st.text_input("🔍 Search for a recipe", placeholder="e.g., chicken salad, pasta, smoothie")
    
    with st.expander("⚙️ Advanced Filters (Optional)", expanded=False):
        filter_col1, filter_col2 = st.columns(2)
        with filter_col1:
            max_calories = st.number_input("🔥 Max Calories", min_value=0, value=0, help="Leave at 0 for no limit")
        with filter_col2:
            min_protein = st.number_input("💪 Min Protein (g)", min_value=0, value=0, help="Leave at 0 for no limit")
    
    search_button = st.button("🔍 Search Recipes", use_container_width=True)
    
    if search_button and query:
        with st.spinner("🔎 Searching for delicious recipes..."):
            results = retrieve(query)
            
            if max_calories > 0:
                results = [r for r in results if r["calories"] and r["calories"] <= max_calories]
            
            if min_protein > 0:
                results = [r for r in results if r["protein"] and r["protein"] >= min_protein]
            
            if results:
                st.success(f"✅ Found {len(results)} recipe(s)!")
                
                for r in results:
                    st.markdown(f"""
                        <div class="recipe-card">
                            <h3>🍽️ {r["name"]}</h3>
                        </div>
                    """, unsafe_allow_html=True)
                    
                    # Nutrition badges
                    nutrition_cols = st.columns(4)
                    with nutrition_cols[0]:
                        st.metric("🔥 Calories", f"{r['calories']}")
                    with nutrition_cols[1]:
                        st.metric("💪 Protein", f"{r['protein']}g")
                    with nutrition_cols[2]:
                        st.metric("🌾 Carbs", f"{r['carbs']}g")
                    with nutrition_cols[3]:
                        st.metric("🥑 Fat", f"{r['fat']}g")
                    
                    # Additional details
                    prep_time = r['prep_time'] if r['prep_time'] else 'Not available'
                    st.markdown(f"**⏱️ Prep Time:** {prep_time}")
                    
                    with st.expander("📝 View Ingredients & Instructions"):
                        st.markdown("**🛒 Ingredients:**")
                        for ingredient in r['ingredients']:
                            st.markdown(f"• {ingredient}")
                        
                        st.markdown("**👨‍🍳 Instructions:**")
                        st.write(r['instructions'])
                    
                    st.markdown("---")
            else:
                st.warning("😕 No recipes found. Try adjusting your search or filters.")
    elif search_button and not query:
        st.warning("⚠️ Please enter a search query")

# ---------------- MEAL PLANNER SECTION ----------------
with col2:
    st.markdown("## 🥗 Generate Meal Plan")
    st.markdown("Get an optimized daily meal plan tailored to your nutritional goals")
    
    daily_calories = st.number_input(
        "🎯 Daily Calorie Target", 
        min_value=1000, 
        max_value=5000,
        value=2000,
        step=100,
        help="Your target daily calorie intake"
    )
    
    daily_protein = st.number_input(
        "💪 Minimum Daily Protein (g)", 
        min_value=30, 
        max_value=300,
        value=100,
        step=10,
        help="Your minimum daily protein goal"
    )
    
    plan_button = st.button("🎯 Generate Meal Plan", use_container_width=True)
    
    if plan_button:
        with st.spinner("🧑‍🍳 Creating your personalized meal plan..."):
            plan = generate_meal_plan(daily_calories, daily_protein)
            
            if plan:
                st.success("✅ Your meal plan is ready!")
                
                # Summary metrics
                st.markdown("### 📊 Daily Summary")
                summary_cols = st.columns(3)
                with summary_cols[0]:
                    st.metric("🎯 Target", f"{daily_calories} cal")
                with summary_cols[1]:
                    st.metric("🔥 Actual", f"{plan['Total Calories']} cal")
                with summary_cols[2]:
                    difference = abs(daily_calories - plan['Total Calories'])
                    st.metric("📉 Difference", f"{difference} cal")
                
                st.metric("💪 Total Protein", f"{plan['Total Protein']}g", 
                         delta=f"{plan['Total Protein'] - daily_protein}g vs target")
                
                st.markdown("---")
                
                # Meal cards
                meal_emojis = {
                    "Breakfast": "🌅",
                    "Lunch": "☀️",
                    "Dinner": "🌙"
                }
                
                for meal_type in ["Breakfast", "Lunch", "Dinner"]:
                    meal = plan[meal_type]
                    emoji = meal_emojis.get(meal_type, "🍽️")
                    
                    with st.container():
                        st.markdown(f"### {emoji} {meal_type}")
                        st.markdown(f"**{meal['name']}**")
                        
                        meal_cols = st.columns(2)
                        with meal_cols[0]:
                            st.metric("Calories", f"{meal['calories']}")
                        with meal_cols[1]:
                            st.metric("Protein", f"{meal['protein']}g")
                        
                        st.markdown("---")
                
                # Achievement badge
                if plan['Total Protein'] >= daily_protein:
                    st.balloons()
                    st.success("🏆 Protein goal achieved!")
            else:
                st.error("❌ Could not generate a meal plan that meets your protein target. Try adjusting your goals.")

st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666; padding: 1rem;'>
        <p>💡 <strong>Tip:</strong> Use the search feature to find specific recipes, or generate a complete meal plan for the day!</p>
    </div>
""", unsafe_allow_html=True)