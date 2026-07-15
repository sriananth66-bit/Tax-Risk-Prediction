import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score, mean_squared_error, r2_score

def train_model(X, y, problem_type):
    """Trains a Random Forest Classifier or Regressor based on problem type."""
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    if problem_type == "Classification":
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        metrics = {"Accuracy": accuracy_score(y_test, preds)}
    else:
        model = RandomForestRegressor(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        metrics = {
            "R2 Score": r2_score(y_test, preds),
            "RMSE": float(np.sqrt(mean_squared_error(y_test, preds)))
        }
        
    return model, metrics

def get_feature_importance(model, feature_names):
    """Calculates feature importance from the trained Random Forest model."""
    importance = pd.DataFrame({
        "Feature": feature_names,
        "Importance": model.feature_importances_
    }).sort_values(by="Importance", ascending=False)
    
    return importance

def plot_feature_importance(importance_df, top_n=10):
    """Plots feature importance using Plotly with an emerald green theme."""
    fig = px.bar(
        importance_df.head(top_n), 
        x='Importance', 
        y='Feature', 
        orientation='h',
        title=f"Top {top_n} Feature Importances"
    )
    # Style update for premium look
    fig.update_traces(marker_color='#22C55E')
    fig.update_layout(
        yaxis={'categoryorder':'total ascending'}, 
        plot_bgcolor='rgba(0,0,0,0)', 
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter", color="#1E293B", size=12),
        title_font=dict(size=16, color="#0F172A", family="Inter, sans-serif", weight="bold")
    )
    return fig

def plot_target_distribution(y, target_encoder=None, problem_type="Classification"):
    """Plots the distribution of the target variable appropriately."""
    if problem_type == "Classification":
        if target_encoder:
            y_labels = pd.Series(target_encoder.inverse_transform(y))
        else:
            y_labels = y.astype(str)
            
        dist = y_labels.value_counts().reset_index()
        dist.columns = ['Target Class', 'Count']
        
        fig = px.pie(
            dist, 
            values='Count', 
            names='Target Class', 
            title='Target Class Distribution',
            color='Target Class',
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
    else:
        # Regression -> Histogram
        fig = px.histogram(
            x=y,
            title='Target Value Distribution',
            labels={'x': 'Target Value', 'y': 'Frequency'},
            nbins=30,
            color_discrete_sequence=['#F59E0B']
        )
        
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)', 
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter", color="#1E293B", size=12),
        title_font=dict(size=16, color="#0F172A", family="Inter, sans-serif", weight="bold")
    )
    return fig
