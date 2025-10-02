"""
Databricks CV Accelerator - Streamlit Configuration App
Phase 1 MVP: Configuration form builder for object detection tasks
"""

import streamlit as st
import yaml
import sys
from pathlib import Path

# Add parent src directory to path for imports
sys.path.append(str(Path(__file__).parent.parent / "src"))

from config_builder import build_detection_config
from yaml_generator import generate_yaml, validate_config_dict

# Page configuration
st.set_page_config(
    page_title="Databricks CV Accelerator",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Telegram Dark Theme
st.markdown("""
    <style>
    /* Telegram Dark Theme with red accent color */

    /* Global dark background */
    .stApp {
        background-color: #0e1621;
    }

    /* Main content area */
    .main .block-container {
        background-color: #0e1621;
        color: #ffffff;
    }

    /* Main header */
    .main-header {
        font-size: 2rem;
        font-weight: 600;
        color: #d5443e;
        margin-bottom: 0.5rem;
        letter-spacing: -0.5px;
    }

    /* Subheader */
    .sub-header {
        font-size: 1rem;
        color: #8b95a1;
        margin-bottom: 2rem;
        font-weight: 400;
    }

    /* Section headers - Telegram dark style */
    .section-header {
        font-size: 1.25rem;
        font-weight: 600;
        color: #ffffff;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
        padding: 0.75rem 1rem;
        background-color: #1c2733;
        border-radius: 12px;
        border-left: 3px solid #d5443e;
    }

    /* Buttons - Telegram dark rounded style */
    .stButton>button {
        width: 100%;
        background-color: #d5443e;
        color: white;
        font-weight: 500;
        padding: 0.625rem 1rem;
        border-radius: 10px;
        border: none;
        transition: all 0.2s ease;
        box-shadow: 0 2px 8px rgba(213, 68, 62, 0.3);
    }

    .stButton>button:hover {
        background-color: #c13932;
        box-shadow: 0 4px 12px rgba(213, 68, 62, 0.4);
        transform: translateY(-1px);
    }

    .stButton>button:active {
        transform: translateY(0);
        box-shadow: 0 2px 8px rgba(213, 68, 62, 0.3);
    }

    .stButton>button:disabled {
        background-color: #2b3845;
        color: #8b95a1;
        box-shadow: none;
    }

    /* Input fields - Telegram dark style */
    .stTextInput>div>div>input,
    .stNumberInput>div>div>input,
    .stSelectbox>div>div>select,
    .stTextArea>div>div>textarea {
        background-color: #1c2733;
        color: #ffffff;
        border-radius: 10px;
        border: 1px solid #2b3845;
        padding: 0.625rem 0.875rem;
        transition: all 0.2s ease;
    }

    .stTextInput>div>div>input:focus,
    .stNumberInput>div>div>input:focus,
    .stSelectbox>div>div>select:focus,
    .stTextArea>div>div>textarea:focus {
        border-color: #d5443e;
        box-shadow: 0 0 0 3px rgba(213, 68, 62, 0.15);
        background-color: #212d3a;
    }

    /* Labels - light text for dark theme */
    .stTextInput label,
    .stNumberInput label,
    .stSelectbox label,
    .stSlider label,
    .stCheckbox label,
    .stTextArea label {
        color: #8b95a1 !important;
        font-weight: 500;
    }

    /* Expanders - Telegram dark card style */
    .streamlit-expanderHeader {
        background-color: #1c2733;
        border-radius: 10px;
        font-weight: 500;
        padding: 0.75rem 1rem;
        border: 1px solid #2b3845;
        color: #ffffff;
    }

    .streamlit-expanderHeader:hover {
        background-color: #212d3a;
        border-color: #d5443e;
    }

    /* Info boxes - Telegram dark message style */
    .stAlert {
        border-radius: 12px;
        border-left: 3px solid;
        padding: 1rem 1.25rem;
        background-color: #1c2733;
        color: #ffffff;
    }

    /* Tabs - Telegram dark style */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
        background-color: transparent;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 0.625rem 1.25rem;
        font-weight: 500;
        background-color: #1c2733;
        border: 1px solid #2b3845;
        color: #8b95a1;
    }

    .stTabs [aria-selected="true"] {
        background-color: #d5443e;
        color: white;
        border-color: #d5443e;
    }

    /* Sidebar - Telegram dark style */
    [data-testid="stSidebar"] {
        background-color: #17212b;
        border-right: 1px solid #2b3845;
    }

    [data-testid="stSidebar"] * {
        color: #ffffff;
    }

    /* Sidebar markdown */
    [data-testid="stSidebar"] .element-container {
        color: #8b95a1;
    }

    /* Download button */
    .stDownloadButton>button {
        background-color: #4eae4e;
        border-radius: 10px;
        font-weight: 500;
        padding: 0.625rem 1rem;
        box-shadow: 0 2px 8px rgba(78, 174, 78, 0.3);
    }

    .stDownloadButton>button:hover {
        background-color: #45a045;
        box-shadow: 0 4px 12px rgba(78, 174, 78, 0.4);
    }

    /* Code blocks - dark with red accent */
    .stCodeBlock {
        border-radius: 12px;
        background-color: #1c2733;
    }

    /* Sliders - red accent */
    .stSlider>div>div>div>div {
        background-color: #d5443e;
    }

    /* Checkbox */
    .stCheckbox {
        color: #ffffff;
    }

    /* Select dropdowns */
    [data-baseweb="select"] > div {
        background-color: #1c2733;
        border-color: #2b3845;
    }

    /* Markdown text */
    .stMarkdown {
        color: #ffffff;
    }

    /* Headers */
    h1, h2, h3, h4, h5, h6 {
        color: #ffffff;
    }

    /* Dividers */
    hr {
        border-color: #2b3845;
    }

    /* Footer */
    footer {
        color: #8b95a1;
    }

    /* Success messages */
    .stSuccess {
        background-color: #1c3b2e;
        color: #4eae4e;
    }

    /* Error messages */
    .stError {
        background-color: #3b1c1c;
        color: #d5443e;
    }

    /* Info messages */
    .stInfo {
        background-color: #1c2733;
        color: #8b95a1;
    }

    /* Spinner */
    .stSpinner > div {
        border-top-color: #d5443e;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">Databricks CV Accelerator</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Build training configurations for computer vision models on Databricks</div>', unsafe_allow_html=True)

# Sidebar - Navigation and Info
with st.sidebar:
    # Try to display Databricks logo, fallback to text if image fails
    try:
        st.image("https://docs.databricks.com/en/_images/databricks-logo.svg", width=200)
    except:
        st.markdown("### Databricks")
    st.markdown("---")

    st.markdown("### Version 0.1.0")
    st.info("""
    **Current Features:**
    - Object Detection configs
    - DETR & YOLOS models
    - Full parameter configuration
    - YAML preview & validation

    **Coming Soon:**
    - Save/Load configurations
    - Job deployment
    - History tracking
    """)

    st.markdown("---")
    st.markdown("### Quick Help")
    with st.expander("Task Types"):
        st.markdown("""
        - **Detection**: Bounding box prediction (DETR, YOLOS)
        - **Classification**: Image labeling (Coming soon)
        - **Segmentation**: Pixel-level masks (Coming soon)
        """)

    with st.expander("Data Format"):
        st.markdown("""
        Expected: MS COCO format
        - Image folder + annotations.json
        - Unity Catalog Volumes paths
        """)

# Main content area
tab1, tab2 = st.tabs(["Configuration Builder", "YAML Preview"])

with tab1:
    st.markdown("## Build Your Training Configuration")
    st.markdown("Configure all parameters for your computer vision training job.")

    # Build configuration form
    config_dict = build_detection_config()

    # Action buttons
    st.markdown("---")
    col1, col2, col3 = st.columns([2, 2, 2])

    with col1:
        if st.button("Validate Configuration", key="validate"):
            with st.spinner("Validating configuration..."):
                is_valid, message = validate_config_dict(config_dict)
                if is_valid:
                    st.success(f"{message}")
                else:
                    st.error(f"{message}")

    with col2:
        if st.button("Generate YAML", key="generate"):
            st.session_state['generated_yaml'] = generate_yaml(config_dict)
            st.success("YAML generated! Check the Preview tab.")

    with col3:
        if st.button("Deploy Job (Coming Soon)", key="deploy", disabled=True):
            st.info("Job deployment will be available in a future release")

with tab2:
    st.markdown("## YAML Configuration Preview")

    if 'generated_yaml' in st.session_state:
        yaml_content = st.session_state['generated_yaml']

        # Display validation status
        is_valid, message = validate_config_dict(config_dict)
        if is_valid:
            st.success(f"Configuration is valid: {message}")
        else:
            st.error(f"Validation failed: {message}")

        # YAML preview with syntax highlighting
        st.code(yaml_content, language="yaml", line_numbers=True)

        # Download button
        st.download_button(
            label="Download YAML",
            data=yaml_content,
            file_name="cv_training_config.yaml",
            mime="text/yaml",
            key="download_yaml"
        )

        # Copy to clipboard info
        st.info("**Tip**: You can copy this YAML and save it to your configs/ directory")

    else:
        st.info("Build your configuration in the Configuration Builder tab, then click 'Generate YAML' to see the preview here.")

        # Show example
        with st.expander("View Example Configuration"):
            example_yaml = """# Example DETR Configuration
model:
  model_name: "facebook/detr-resnet-50"
  task_type: "detection"
  num_classes: 80
  pretrained: true
  confidence_threshold: 0.7
  iou_threshold: 0.5
  max_detections: 100
  learning_rate: 0.0001
  weight_decay: 0.0001
  scheduler: "cosine"

data:
  train_data_path: "/Volumes/catalog/schema/volume/data/train2017/"
  train_annotation_file: "/Volumes/catalog/schema/volume/data/instances_train2017.json"
  val_data_path: "/Volumes/catalog/schema/volume/data/val2017/"
  val_annotation_file: "/Volumes/catalog/schema/volume/data/instances_val2017.json"
  batch_size: 16
  num_workers: 4

training:
  max_epochs: 50
  learning_rate: 0.0001
  early_stopping_patience: 20
  checkpoint_dir: "/Volumes/catalog/schema/volume/checkpoints/detection"

mlflow:
  experiment_name: "detection_training"
  run_name: "detr-resnet50"

output:
  results_dir: "/Volumes/catalog/schema/volume/results/detection"
  save_predictions: true
"""
            st.code(example_yaml, language="yaml")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #8b95a1; padding: 2rem 0;'>
    <p>Databricks CV Accelerator | Version 0.1.0</p>
    <p style='font-size: 0.9rem;'>Built with Streamlit • Powered by Databricks</p>
</div>
""", unsafe_allow_html=True)
