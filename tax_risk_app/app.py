import streamlit as st
import pandas as pd
import time
from utils.ui_components import set_page_config, apply_custom_css, render_header, render_wizard, render_prediction_result
from utils.data_processing import load_data, clean_data, prepare_features, detect_problem_type
from utils.ml_models import train_model, get_feature_importance, plot_feature_importance, plot_target_distribution

# Initialize configuration
set_page_config()
apply_custom_css()

# Session State Initialization
if 'current_page' not in st.session_state:
    st.session_state.current_page = "Data Upload"
if 'raw_data' not in st.session_state:
    st.session_state.raw_data = None
if 'clean_data' not in st.session_state:
    st.session_state.clean_data = None
if 'model' not in st.session_state:
    st.session_state.model = None
if 'metrics' not in st.session_state:
    st.session_state.metrics = None
if 'problem_type' not in st.session_state:
    st.session_state.problem_type = None
if 'feature_cols' not in st.session_state:
    st.session_state.feature_cols = None
if 'target_col' not in st.session_state:
    st.session_state.target_col = None
if 'encoders' not in st.session_state:
    st.session_state.encoders = None

def go_to_page(page_name):
    st.session_state.current_page = page_name

def start_over():
    for key in ['raw_data', 'clean_data', 'model', 'metrics', 'problem_type', 'feature_cols', 'target_col', 'encoders']:
        st.session_state[key] = None
    st.session_state.current_page = "Data Upload"

render_header()
render_wizard(st.session_state.current_page)

# Sidebar Navigation
st.sidebar.title("Navigation")
st.sidebar.markdown("---")

if st.sidebar.button("1. Data Upload", use_container_width=True, type="primary" if st.session_state.current_page == "Data Upload" else "secondary"):
    go_to_page("Data Upload")
    st.rerun()

if st.sidebar.button("2. Model Training", use_container_width=True, type="primary" if st.session_state.current_page == "Model Training" else "secondary"):
    go_to_page("Model Training")
    st.rerun()
    
if st.sidebar.button("3. Prediction", use_container_width=True, type="primary" if st.session_state.current_page == "Prediction" else "secondary"):
    go_to_page("Prediction")
    st.rerun()

st.sidebar.markdown("---")
if st.sidebar.button("🔄 Start Over", use_container_width=True):
    start_over()
    st.rerun()

# ==========================================
# PAGE 1: DATA UPLOAD
# ==========================================
if st.session_state.current_page == "Data Upload":
    st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
    st.subheader("Step 1: Upload Dataset & Analysis")
    
    uploaded_file = st.file_uploader("Upload your dataset (CSV format)", type=['csv'])
    
    if uploaded_file is not None:
        with st.spinner("Loading dataset..."):
            time.sleep(1)
            df = load_data(uploaded_file)
            
            if df is not None:
                st.session_state.raw_data = df
                st.session_state.model = None # Reset model if new data
                st.success("Dataset loaded successfully!")
                
    if st.session_state.raw_data is not None:
        df = st.session_state.raw_data
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Rows", df.shape[0])
        col2.metric("Columns", df.shape[1])
        col3.metric("Missing Values", df.isnull().sum().sum())
        col4.metric("Duplicates", df.duplicated().sum())
        
        with st.expander("View Dataset Details & Descriptive Statistics"):
            st.write("**Dataset Preview:**")
            st.dataframe(df.head())
            st.write("**Descriptive Statistics:**")
            st.dataframe(df.describe(include='all').fillna(""))
        
        st.markdown("---")
        st.subheader("Feature Selection")
        st.write("Dynamically select your input features and target variable below.")
        
        all_cols = df.columns.tolist()
        
        # Select Target
        target_col = st.selectbox("Select Target (Output) Column", all_cols, index=len(all_cols)-1)
        st.session_state.target_col = target_col
        
        # Select Features (Excluding target and ID columns by default)
        default_features = [c for c in all_cols if c != target_col and "id" not in str(c).lower()]
        
        feature_cols = st.multiselect(
            "Select Input Features (Default excludes IDs and Target)",
            options=[c for c in all_cols if c != target_col],
            default=default_features
        )
        st.session_state.feature_cols = feature_cols
        
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns([8, 2])
        with col2:
            if st.button("Next: Model Training ➡️", use_container_width=True):
                if not feature_cols:
                    st.error("Please select at least one input feature.")
                else:
                    go_to_page("Model Training")
                    st.rerun()
                
    st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# PAGE 2: MODEL TRAINING
# ==========================================
elif st.session_state.current_page == "Model Training":
    st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
    st.subheader("Step 2: Automatic Preprocessing & Training")
    
    if st.session_state.raw_data is None or not st.session_state.feature_cols:
        st.warning("⚠️ No dataset uploaded or features selected. Please go back and complete Step 1.")
        if st.button("⬅️ Go to Data Upload"):
            go_to_page("Data Upload")
            st.rerun()
    else:
        # Automatic Preprocessing & Training
        if st.session_state.model is None:
            with st.spinner("Analyzing task, preprocessing data, and training model..."):
                time.sleep(1)
                try:
                    df_cleaned = clean_data(st.session_state.raw_data)
                    st.session_state.clean_data = df_cleaned
                    
                    problem_type = detect_problem_type(df_cleaned, st.session_state.target_col)
                    st.session_state.problem_type = problem_type
                    
                    X, y, encoders = prepare_features(df_cleaned, st.session_state.feature_cols, st.session_state.target_col)
                    st.session_state.encoders = encoders
                    
                    if y is None or X.empty:
                        st.error("Error processing features. Please ensure valid columns are selected.")
                    else:
                        model, metrics = train_model(X, y, problem_type)
                        st.session_state.model = model
                        st.session_state.metrics = metrics
                except Exception as e:
                    st.error(f"An unexpected error occurred during training: {str(e)}. Please check your dataset format or feature selections.")
        
        # Show results if model is trained
        if st.session_state.model is not None:
            prob_type = st.session_state.problem_type
            metrics = st.session_state.metrics
            
            st.success(f"✅ {prob_type} Model trained successfully!")
            
            # Display metrics dynamically
            metric_cols = st.columns(len(metrics))
            for i, (metric_name, metric_value) in enumerate(metrics.items()):
                # Format appropriately
                if "Accuracy" in metric_name:
                    val_str = f"{metric_value * 100:.2f}%"
                else:
                    val_str = f"{metric_value:.4f}"
                metric_cols[i].metric(metric_name, val_str)
            
            st.markdown("---")
            col1, col2 = st.columns(2)
            
            with col1:
                # Plot target distribution
                _, y_proc, _ = prepare_features(st.session_state.clean_data, st.session_state.feature_cols, st.session_state.target_col)
                target_encoder = st.session_state.encoders.get(st.session_state.target_col, None)
                st.plotly_chart(plot_target_distribution(y_proc, target_encoder, prob_type), use_container_width=True)
                
            with col2:
                importance_df = get_feature_importance(st.session_state.model, st.session_state.feature_cols)
                st.plotly_chart(plot_feature_importance(importance_df), use_container_width=True)
                
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([2, 6, 2])
        with col1:
            if st.button("⬅️ Previous", use_container_width=True):
                go_to_page("Data Upload")
                st.rerun()
        with col3:
            if st.session_state.model is not None:
                if st.button("Next: Prediction ➡️", use_container_width=True):
                    go_to_page("Prediction")
                    st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# PAGE 3: PREDICTION
# ==========================================
elif st.session_state.current_page == "Prediction":
    st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
    st.subheader("Step 3: Make Predictions")
    
    if st.session_state.model is None:
        st.warning("⚠️ No trained model found. Please train the model before making predictions.")
        if st.button("⬅️ Go to Model Training"):
            go_to_page("Model Training")
            st.rerun()
    else:
        st.write("Enter details below to predict the target outcome.")
        
        feature_cols = st.session_state.feature_cols
        df_clean = st.session_state.clean_data
        
        with st.form("prediction_form"):
            # Dynamically generate input fields in two columns
            cols = st.columns(2)
            input_data = {}
            
            for i, col in enumerate(feature_cols):
                if col not in df_clean.columns:
                    st.error(f"Feature mismatch: Column '{col}' is missing from the underlying dataset.")
                    st.stop()
                    
                col_type = df_clean[col].dtype
                ui_col = cols[i % 2]
                
                with ui_col:
                    from pandas.api.types import is_numeric_dtype
                    if not is_numeric_dtype(df_clean[col]):
                        unique_vals = df_clean[col].dropna().unique().tolist()
                        input_data[col] = st.selectbox(col, unique_vals)
                    else:
                        mean_val = float(df_clean[col].mean())
                        min_val = float(df_clean[col].min())
                        max_val = float(df_clean[col].max())
                        # Fallback for numerical stability
                        if min_val == max_val:
                            max_val += 1.0
                        input_data[col] = st.number_input(col, value=mean_val)
                
            submit_button = st.form_submit_button(label="Predict 📊")
            
        if submit_button:
            with st.spinner("Analyzing data..."):
                time.sleep(0.5)
                try:
                    nd = pd.DataFrame([input_data])
                    encoders = st.session_state.encoders
                    
                    # Apply encoders robustly
                    for col in feature_cols:
                        if col in encoders:
                            # Safely transform to handle unseen labels if user somehow submits one
                            # (Though dropdowns prevent this, robustness is key)
                            le = encoders[col]
                            val = str(nd[col].iloc[0])
                            if val in le.classes_:
                                nd[col] = le.transform([val])
                            else:
                                # Fallback to first class or 0 if unseen
                                nd[col] = 0
                                
                    # Reorder columns to match training EXACTLY
                    nd = nd[feature_cols]
                    
                    # Predict
                    model = st.session_state.model
                    prediction_encoded = model.predict(nd)[0]
                    
                    prob = None
                    if hasattr(model, 'predict_proba'):
                        prob = max(model.predict_proba(nd)[0])
                    
                    # Decode target if applicable
                    target_col = st.session_state.target_col
                    if target_col in encoders:
                        prediction_label = encoders[target_col].inverse_transform([int(prediction_encoded)])[0]
                    else:
                        # Regression or unencoded target
                        prediction_label = prediction_encoded
                        if isinstance(prediction_label, float):
                            prediction_label = round(prediction_label, 4)
                    
                    render_prediction_result(prediction_label, prob)
                except Exception as e:
                    st.error(f"An error occurred during prediction: {str(e)}")

        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([2, 6, 2])
        with col1:
            if st.button("⬅️ Previous", use_container_width=True):
                go_to_page("Model Training")
                st.rerun()
        with col3:
            if st.button("🔄 Start Over", use_container_width=True):
                start_over()
                st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)
