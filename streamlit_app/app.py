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

# Custom CSS for Telegram-like styling
st.markdown("""
    <style>
    /* Telegram-inspired theme with rounded corners and clean design */

    /* Main header */
    .main-header {
        font-size: 2rem;
        font-weight: 600;
        color: #1E88E5;
        margin-bottom: 0.5rem;
        letter-spacing: -0.5px;
    }

    /* Subheader */
    .sub-header {
        font-size: 1rem;
        color: #8e8e93;
        margin-bottom: 2rem;
        font-weight: 400;
    }

    /* Section headers - Telegram style with subtle background */
    .section-header {
        font-size: 1.25rem;
        font-weight: 600;
        color: #000;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
        padding: 0.75rem 1rem;
        background-color: #f7f7f7;
        border-radius: 12px;
        border-left: 3px solid #1E88E5;
    }

    /* Buttons - Telegram rounded style */
    .stButton>button {
        width: 100%;
        background-color: #1E88E5;
        color: white;
        font-weight: 500;
        padding: 0.625rem 1rem;
        border-radius: 10px;
        border: none;
        transition: all 0.2s ease;
        box-shadow: 0 2px 4px rgba(30, 136, 229, 0.2);
    }

    .stButton>button:hover {
        background-color: #1565C0;
        box-shadow: 0 4px 8px rgba(30, 136, 229, 0.3);
        transform: translateY(-1px);
    }

    .stButton>button:active {
        transform: translateY(0);
        box-shadow: 0 2px 4px rgba(30, 136, 229, 0.2);
    }

    /* Input fields - Telegram rounded style */
    .stTextInput>div>div>input,
    .stNumberInput>div>div>input,
    .stSelectbox>div>div>select {
        border-radius: 10px;
        border: 1px solid #e5e5ea;
        padding: 0.625rem 0.875rem;
        transition: border-color 0.2s ease;
    }

    .stTextInput>div>div>input:focus,
    .stNumberInput>div>div>input:focus,
    .stSelectbox>div>div>select:focus {
        border-color: #1E88E5;
        box-shadow: 0 0 0 3px rgba(30, 136, 229, 0.1);
    }

    /* Expanders - Telegram card style */
    .streamlit-expanderHeader {
        background-color: #f7f7f7;
        border-radius: 10px;
        font-weight: 500;
        padding: 0.75rem 1rem;
        border: 1px solid #e5e5ea;
    }

    .streamlit-expanderHeader:hover {
        background-color: #efefef;
        border-color: #1E88E5;
    }

    /* Info boxes - Telegram message style */
    .stAlert {
        border-radius: 12px;
        border-left: 3px solid;
        padding: 1rem 1.25rem;
    }

    /* Tabs - Telegram style */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 0.625rem 1.25rem;
        font-weight: 500;
        background-color: transparent;
        border: 1px solid transparent;
    }

    .stTabs [aria-selected="true"] {
        background-color: #1E88E5;
        color: white;
    }

    /* Sidebar - Telegram style */
    [data-testid="stSidebar"] {
        background-color: #f7f7f7;
        border-right: 1px solid #e5e5ea;
    }

    /* Download button */
    .stDownloadButton>button {
        background-color: #34c759;
        border-radius: 10px;
        font-weight: 500;
        padding: 0.625rem 1rem;
        box-shadow: 0 2px 4px rgba(52, 199, 89, 0.2);
    }

    .stDownloadButton>button:hover {
        background-color: #30b350;
        box-shadow: 0 4px 8px rgba(52, 199, 89, 0.3);
    }

    /* Code blocks - rounded corners */
    .stCodeBlock {
        border-radius: 12px;
    }

    /* Sliders - Telegram style */
    .stSlider>div>div>div>div {
        background-color: #1E88E5;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">Databricks CV Accelerator</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Build training configurations for computer vision models on Databricks</div>', unsafe_allow_html=True)

# Sidebar - Navigation and Info
with st.sidebar:
    st.image("https://www.databricks.com/wp-content/uploads/2021/06/db-nav-logo.svg", width=200)
    st.markdown("---")

    st.markdown("### Phase 1 MVP")
    st.info("""
    **Current Features:**
    - Object Detection configs
    - DETR & YOLOS models
    - Full parameter configuration
    - YAML preview & validation

    **Coming Soon (Phase 2):**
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
            st.info("Job deployment will be available in Phase 2")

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
<div style='text-align: center; color: #666; padding: 2rem 0;'>
    <p>Databricks CV Accelerator | Phase 1 MVP</p>
    <p style='font-size: 0.9rem;'>Built with Streamlit • Powered by Databricks</p>
</div>
""", unsafe_allow_html=True)
