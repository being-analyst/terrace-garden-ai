# pip install streamlit pandas
import streamlit as st
import pandas as pd
import numpy as np
import random
import os
import time

# ==========================================
# 1. DATA GENERATION ENGINE (500+ Rows)
# ==========================================
def generate_garden_data():
    """Generates a synthetic dataset for Terrace Gardening AI."""
    
    # Seed data lists to randomize
    plant_types = [
        'Tomato', 'Spinach', 'Basil', 'Rose', 'Hibiscus', 'Chilli', 
        'Eggplant', 'Lettuce', 'Mint', 'Coriander', 'Lemon', 'Aloe Vera',
        'Cucumber', 'Radish', 'Marigold', 'Curry Leaf', 'Jasmine', 'Beans',
        'Capsicum', 'Strawberry'
    ]
    categories = ['Vegetable', 'Herb', 'Flower', 'Fruit']
    soil_types = ['Red Soil', 'Potting Mix', 'Cocopeat Mix', 'Sandy Loam']
    seasons = ['Summer', 'Winter', 'Monsoon', 'All Year']
    pests = ['Aphids', 'Mealybugs', 'Whiteflies', 'Spider Mites', 'Caterpillars', 'None']
    difficulty = ['Easy', 'Medium', 'Hard']

    data = []

    for i in range(500):
        plant = random.choice(plant_types)
        
        # Logic to keep data somewhat realistic based on plant name
        if plant in ['Tomato', 'Chilli', 'Eggplant', 'Beans', 'Capsicum', 'Cucumber', 'Radish']:
            cat = 'Vegetable'
            sun = random.randint(4, 8)
        elif plant in ['Basil', 'Mint', 'Coriander', 'Curry Leaf', 'Aloe Vera']:
            cat = 'Herb'
            sun = random.randint(2, 5)
        elif plant in ['Rose', 'Hibiscus', 'Marigold', 'Jasmine']:
            cat = 'Flower'
            sun = random.randint(5, 7)
        else:
            cat = 'Fruit'
            sun = random.randint(6, 9)

        row = {
            'Plant_ID': f"PID-{1000+i}",
            'Plant_Name': plant,
            'Category': cat,
            'Soil_Type': random.choice(soil_types),
            'Min_Sunlight_Hours': sun,
            'Watering_Frequency_Days': random.randint(1, 4),
            'Growth_Cycle_Days': random.randint(30, 120),
            'Ideal_Temp_Min_C': random.randint(15, 20),
            'Ideal_Temp_Max_C': random.randint(30, 40),
            'Common_Pest_Issue': random.choice(pests),
            'Difficulty_Level': random.choice(difficulty),
            'Est_Yield_Kg': round(random.uniform(0.5, 5.0), 2),
            'Season_Best_For': random.choice(seasons),
            'AI_Confidence_Score': round(random.uniform(85.0, 99.9), 1)
        }
        data.append(row)

    df = pd.DataFrame(data)
    df.to_csv('terrace_garden_data.csv', index=False)
    return df

# Load or Create Data
if not os.path.exists('terrace_garden_data.csv'):
    df = generate_garden_data()
else:
    df = pd.read_csv('terrace_garden_data.csv')

# ==========================================
# 2. STREAMLIT APP CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="TerraGen AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for "Glassmorphism" look mentioned in Figma structure
st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
        color: #ffffff;
    }
    .metric-card {
        background-color: #1f2937;
        border: 1px solid #374151;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
    }
    .stButton>button {
        background-image: linear-gradient(to right, #00b09b, #96c93d);
        color: white;
        border-radius: 8px;
        border: none;
    }
    </style>
    """, unsafe_allow_html=True)

# ==========================================
# 3. GLOBAL NAVIGATION (Sidebar)
# ==========================================
st.sidebar.title("🌿 TerraGen AI")
page = st.sidebar.radio("Navigate", ["Home", "AI Planner Sandbox", "Data Explorer", "About"])

st.sidebar.markdown("---")
st.sidebar.caption("User Session: Active")
st.sidebar.caption("System Status: Online 🟢")

# ==========================================
# 4. PAGE: HOME (Landing Page Structure)
# ==========================================
if page == "Home":
    # Hero Section
    col1, col2 = st.columns([2, 1])
    with col1:
        st.title("Optimize Your Terrace Garden with AI")
        st.markdown("### Generate the perfect planting schedule based on your local micro-climate.")
        st.write("TerraGen analyzes over 500+ data points to recommend the best plants for your specific sunlight and soil conditions.")
        if st.button("Start AI Analysis"):
            st.session_state['page'] = "AI Planner Sandbox" # Logic to switch tabs (conceptual)
            st.info("Navigate to 'AI Planner Sandbox' in the sidebar to try the demo.")
    
    with col2:
        # Mocking an AI visualization
        st.image("https://images.unsplash.com/photo-1530836369250-ef72a3f5cda8?q=80&w=1000&auto=format&fit=crop", caption="AI-Assisted Growth Monitoring")

    st.markdown("---")
    
    # Social Proof / Stats
    c1, c2, c3 = st.columns(3)
    c1.metric(label="Plants Analyzed", value="5,200+")
    c2.metric(label="Success Rate", value="94%", delta="2%")
    c3.metric(label="Active Gardeners", value="1,240")

    st.markdown("---")
    
    # "How it Works" Section
    st.subheader("How It Works")
    step1, step2, step3 = st.columns(3)
    with step1:
        st.info("1. Input Data")
        st.write("Enter your terrace size, sunlight hours, and available pot types.")
    with step2:
        st.warning("2. AI Processing")
        st.write("Our model matches your conditions against our botanical database.")
    with step3:
        st.success("3. Get Plan")
        st.write("Receive a tailored watering calendar and yield estimates.")

# ==========================================
# 5. PAGE: AI PLANNER SANDBOX (Interactive)
# ==========================================
elif page == "AI Planner Sandbox":
    st.title("🧬 AI Garden Planner")
    st.markdown("Use the controls below to simulate our AI recommendation engine.")
    
    # Split into Input (Left) and Output (Right)
    left_col, right_col = st.columns([1, 2])
    
    with left_col:
        st.subheader("Input Parameters")
        with st.form("ai_form"):
            user_sunlight = st.slider("Sunlight Available (Hours/Day)", 1, 12, 6)
            user_soil = st.selectbox("Soil Type Available", ['Red Soil', 'Potting Mix', 'Cocopeat Mix', 'Sandy Loam'])
            user_difficulty = st.select_slider("Maintenance Level", options=['Easy', 'Medium', 'Hard'])
            
            submitted = st.form_submit_button("Generate Recommendations")
    
    with right_col:
        st.subheader("AI Output")
        if submitted:
            with st.spinner("Analyzing soil composition and light patterns..."):
                time.sleep(1.5) # Simulate AI processing time
                
                # Filtering the dummy data based on user input
                results = df[
                    (df['Min_Sunlight_Hours'] <= user_sunlight) & 
                    (df['Soil_Type'] == user_soil) &
                    (df['Difficulty_Level'] == user_difficulty)
                ]
                
                if not results.empty:
                    top_picks = results.head(3)
                    st.success(f"Found {len(results)} matches! Here are your top AI picks:")
                    
                    for index, row in top_picks.iterrows():
                        with st.expander(f"Recommended: **{row['Plant_Name']}** ({row['Category']})", expanded=True):
                            c1, c2, c3, c4 = st.columns(4)
                            c1.metric("Yield Est.", f"{row['Est_Yield_Kg']} kg")
                            c2.metric("Water Every", f"{row['Watering_Frequency_Days']} days")
                            c3.metric("Growth Cycle", f"{row['Growth_Cycle_Days']} days")
                            c4.metric("AI Confidence", f"{row['AI_Confidence_Score']}%")
                            st.caption(f"Best Season: {row['Season_Best_For']} | Watch out for: {row['Common_Pest_Issue']}")
                else:
                    st.error("No exact matches found for these strict conditions. Try increasing sunlight or changing soil type.")
        else:
            st.info("👈 Set your parameters and click 'Generate' to see the AI in action.")

# ==========================================
# 6. PAGE: DATA EXPLORER (The 500 Row File)
# ==========================================
elif page == "Data Explorer":
    st.title("📂 Backend Data Structure")
    st.markdown("This is the raw dataset used to train our AI models.")
    
    # Download Button logic
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Dataset (CSV)",
        data=csv,
        file_name='terrace_garden_data.csv',
        mime='text/csv',
    )
    
    # Table View
    st.dataframe(df, height=600, use_container_width=True)
    
    # Analytics View
    st.subheader("Dataset Statistics")
    st.bar_chart(df['Category'].value_counts())

# ==========================================
# 7. PAGE: ABOUT / DOCS
# ==========================================
elif page == "About":
    st.title("About TerraGen AI")
    st.write("Version 1.0.0")
    st.markdown("""
    ### Technical Stack
    * **Frontend:** Streamlit (Python)
    * **Data Processing:** Pandas
    * **Design Architecture:** Based on Modern SaaS Figma Structures
    
    ### Privacy Policy
    We do not store your garden data. All processing happens locally in your session.
    """)