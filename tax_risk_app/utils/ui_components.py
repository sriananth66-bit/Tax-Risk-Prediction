import streamlit as st

def set_page_config():
    """Configures the main Streamlit page settings."""
    st.set_page_config(
        page_title="AI Analytics Platform",
        page_icon="⚡",
        layout="wide",
        initial_sidebar_state="expanded"
    )

def apply_custom_css():
    """Injects custom CSS that adapts to Streamlit's Light/Dark themes natively."""
    css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}

/* Hide Top Padding */
.block-container {
    padding-top: 2rem !important;
    padding-bottom: 2rem !important;
}

/* Premium Cards - adapts to theme via transparent/var colors */
.premium-card {
    background-color: var(--background-color);
    border-radius: 16px;
    padding: 32px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    margin-bottom: 24px;
    border: 1px solid var(--secondary-background-color);
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.premium-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; height: 4px;
    background: linear-gradient(90deg, #22C55E, #10B981);
}

.premium-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.12);
}

/* Typography explicitly using theme text color */
.premium-card h1, .premium-card h2, .premium-card h3, .premium-card h4, .premium-card p, .premium-card span, .premium-card label {
    color: var(--text-color) !important;
}

/* Wizard Steps Container */
.wizard-container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 2rem;
    padding: 1.5rem;
    background-color: var(--secondary-background-color);
    border-radius: 16px;
    border: 1px solid var(--secondary-background-color);
}
.wizard-step {
    display: flex;
    flex-direction: column;
    align-items: center;
    flex: 1;
    position: relative;
    z-index: 1;
}
.wizard-step::after {
    content: '';
    position: absolute;
    top: 20px;
    left: 50%;
    width: 100%;
    height: 2px;
    background-color: var(--text-color);
    opacity: 0.1;
    z-index: -1;
}
.wizard-step:last-child::after {
    display: none;
}
.wizard-icon {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    background-color: var(--background-color);
    border: 2px solid var(--text-color);
    display: flex;
    align-items: center;
    justify-content: center;
    color: var(--text-color);
    font-weight: bold;
    margin-bottom: 8px;
    transition: all 0.3s;
    opacity: 0.5;
}
.wizard-text {
    color: var(--text-color);
    font-size: 0.85rem;
    font-weight: 500;
    text-align: center;
    opacity: 0.6;
}

/* Active Wizard Step */
.wizard-step.active .wizard-icon {
    background-color: #22C55E;
    border-color: #22C55E;
    color: white;
    opacity: 1;
    box-shadow: 0 0 10px rgba(34, 197, 94, 0.4);
}
.wizard-step.active .wizard-text {
    opacity: 1;
    font-weight: 700;
}
/* Completed Wizard Step */
.wizard-step.completed .wizard-icon {
    background-color: var(--background-color);
    border-color: #22C55E;
    color: #22C55E;
    opacity: 1;
}
.wizard-step.completed::after {
    background-color: #22C55E;
    opacity: 1;
}
.wizard-step.completed .wizard-text {
    opacity: 0.9;
}

/* Prediction Result Theme Awareness */
.pred-card-success { background-color: rgba(34, 197, 94, 0.1); border: 1px solid rgba(34, 197, 94, 0.3); color: #16A34A; }
.pred-card-warning { background-color: rgba(245, 158, 11, 0.1); border: 1px solid rgba(245, 158, 11, 0.3); color: #D97706; }
.pred-card-danger { background-color: rgba(239, 68, 68, 0.1); border: 1px solid rgba(239, 68, 68, 0.3); color: #DC2626; }

/* Status Badges */
.status-badge {
    padding: 6px 12px;
    border-radius: 20px;
    font-weight: 600;
    font-size: 0.85rem;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background-color: var(--background-color);
    border: 1px solid var(--secondary-background-color);
}
</style>
"""
    st.markdown(css, unsafe_allow_html=True)

def render_header():
    """Renders the premium dashboard header."""
    html = """
<div style="padding-bottom: 20px; padding-top: 10px; display: flex; align-items: center; gap: 15px;">
    <div style="background: linear-gradient(135deg, #22C55E, #10B981); width: 50px; height: 50px; border-radius: 12px; display: flex; align-items: center; justify-content: center; box-shadow: 0 4px 15px rgba(34,197,94,0.3);">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"></path><polyline points="3.27 6.96 12 12.01 20.73 6.96"></polyline><line x1="12" y1="22.08" x2="12" y2="12"></line></svg>
    </div>
    <div>
        <h1 style="margin: 0; font-size: 2.5rem; font-weight: 700; letter-spacing: -0.03em;">Intelligence Hub</h1>
        <p style="margin: 0; font-size: 1.1rem; font-weight: 400; opacity: 0.7;">Advanced Predictive Analytics Platform</p>
    </div>
</div>
"""
    st.markdown(html, unsafe_allow_html=True)

def render_wizard(current_step):
    """Renders a progress wizard indicating the workflow state. 
    Ensure no leading spaces in the HTML string to prevent markdown treating it as code blocks."""
    
    # 5 steps as requested: Upload → Dataset Analysis → Feature Selection → Model Training → Prediction
    # We map our 3 app pages to these 5 steps logically.
    # Data Upload page handles: Upload (0), Analysis (1), Feature Selection (2)
    # Model Training page handles: Model Training (3)
    # Prediction page handles: Prediction (4)
    
    if current_step == "Model Training":
        active_idx = 3
    elif current_step == "Prediction":
        active_idx = 4
    else:
        # Default to the middle of the first page process for visual purposes
        active_idx = 1
        
    steps = [
        "Upload",
        "Dataset Analysis",
        "Feature Selection",
        "Model Training",
        "Prediction"
    ]
    
    html = "<div class='wizard-container'>"
    for i, step in enumerate(steps):
        status = ""
        if i < active_idx: status = "completed"
        elif i == active_idx: status = "active"
        
        icon = "✓" if status == "completed" else str(i+1)
        
        html += f"<div class='wizard-step {status}'><div class='wizard-icon'>{icon}</div><div class='wizard-text'>{step}</div></div>"
    html += "</div>"
    
    st.markdown(html, unsafe_allow_html=True)

def render_prediction_result(label, probability=None):
    """Renders a highly styled premium prediction result card."""
    is_str = isinstance(label, str)
    val_str = str(label).lower()
    
    # Determine CSS Class dynamically
    if is_str and ("high" in val_str or "danger" in val_str):
        card_class = "pred-card-danger"
        icon = "⚠️"
    elif is_str and ("medium" in val_str or "warning" in val_str):
        card_class = "pred-card-warning"
        icon = "⚡"
    else:
        card_class = "pred-card-success"
        icon = "✅"

    # Important: No leading indentation for HTML string lines to avoid code block parsing in Markdown
    html = f"""<div class="{card_class}" style="border-radius: 16px; padding: 32px; text-align: center; box-shadow: 0 4px 20px rgba(0,0,0,0.05); position: relative; overflow: hidden; margin-top: 20px;">
<div style="position: absolute; top: -20px; right: -20px; font-size: 150px; opacity: 0.1; pointer-events: none;">{icon}</div>
<span class="status-badge" style="margin-bottom: 15px;">Model Prediction</span>
<h2 style="font-size: 3.5rem; font-weight: 800; margin: 0; letter-spacing: -0.03em; line-height: 1.2;">{label}</h2>
"""
    
    if probability is not None:
        pct = probability * 100
        html += f"""<div style="margin-top: 20px; display: flex; align-items: center; justify-content: center; gap: 10px;">
<span style="font-weight: 500; font-size: 0.9rem;">Confidence</span>
<div style="width: 200px; height: 8px; background-color: var(--secondary-background-color); border-radius: 4px; overflow: hidden; border: 1px solid var(--text-color);">
<div style="width: {pct}%; height: 100%; background-color: currentColor; border-radius: 4px;"></div>
</div>
<span style="font-weight: 700; font-size: 0.9rem;">{pct:.1f}%</span>
</div>
"""
        
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)
