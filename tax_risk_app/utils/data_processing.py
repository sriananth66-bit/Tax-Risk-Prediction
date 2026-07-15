import pandas as pd
import streamlit as st
from sklearn.preprocessing import LabelEncoder
from pandas.api.types import is_numeric_dtype

@st.cache_data
def load_data(file):
    """Loads CSV data."""
    try:
        df = pd.read_csv(file)
        return df
    except Exception as e:
        st.error(f"Error loading file: {e}")
        return None

def clean_data(df):
    """Handles missing values automatically: mean for numeric, mode for categorical."""
    df_cleaned = df.copy()
    
    for col in df_cleaned.columns:
        if df_cleaned[col].isnull().sum() > 0:
            if is_numeric_dtype(df_cleaned[col]):
                df_cleaned[col].fillna(df_cleaned[col].mean(), inplace=True)
            else:
                mode_val = df_cleaned[col].mode()
                if not mode_val.empty:
                    df_cleaned[col].fillna(mode_val[0], inplace=True)
                else:
                    df_cleaned[col].fillna("Unknown", inplace=True)
            
    return df_cleaned

def detect_problem_type(df, target_col):
    """Detects if the target represents a Classification or Regression problem."""
    if not is_numeric_dtype(df[target_col]):
        return "Classification"
    
    unique_vals = df[target_col].nunique()
    if unique_vals < 20:
        return "Classification"
        
    return "Regression"

def prepare_features(df, feature_cols, target_col):
    """
    Applies generic label encoding to categorical features and target,
    returning the feature matrix X, target vector y, and the fitted encoders.
    """
    df_prep = df.copy()
    encoders = {}
    
    # Isolate relevant columns
    all_cols = feature_cols + [target_col]
    df_req = df_prep[all_cols].copy()
    
    # Encode categorical features
    for col in feature_cols:
        if not is_numeric_dtype(df_req[col]):
            le = LabelEncoder()
            # Convert to string safely to handle mixed types
            df_req[col] = le.fit_transform(df_req[col].astype(str))
            encoders[col] = le
            
    # Encode target if it is categorical (even if it's numeric but treated as classification, we might encode it to be safe 0,1,2... or we can leave it if numeric)
    # To be safe, if it's not numeric, encode it.
    if not is_numeric_dtype(df_req[target_col]):
        le_target = LabelEncoder()
        df_req[target_col] = le_target.fit_transform(df_req[target_col].astype(str))
        encoders[target_col] = le_target
        
    X = df_req[feature_cols]
    y = df_req[target_col]
    
    return X, y, encoders
