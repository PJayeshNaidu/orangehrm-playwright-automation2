import os

import streamlit as st
import re
from src.chatbot_and_artifact.Roles_simplified import RolesExtractor
from src.chatbot_and_artifact.RulesExtractor import RulesExtractor as BusinessRulesExtractor
from src.chatbot_and_artifact.modular_query import CodeFunctionalityAnalyzer
from src.chatbot_and_artifact.FlowWithRulesAndRoles import ApplicationFlowGenerator
from streamlit.components.v1 import html
from dotenv import load_dotenv
load_dotenv()

# Initialize session state for storing generated artifacts
if 'generated_artifacts' not in st.session_state:
    st.session_state.generated_artifacts = {}
if 'last_feature' not in st.session_state:
    st.session_state.last_feature = None
if 'last_threshold' not in st.session_state:
    st.session_state.last_threshold = None

# Initialize analyzers with caching
@st.cache_resource
def get_analyzer():
    return CodeFunctionalityAnalyzer(
        max_prompt_tokens=20000,
        max_retry_attempts=3,
        retry_delay=60,
        api_call_delay=20,
    )

@st.cache_resource
def get_rules_extractor():
    business_rules_prompt_path = os.getenv('PATH_TO_BUSINESS_RULES_PROMPT', 'business_rules_prompt.txt')
    business_rules_template_path = os.getenv('PATH_TO_BUSINESS_RULES_TEMPLATE', 'business_rules_template.txt')
    business_rules_report_template_path = os.getenv('PATH_TO_BUSINESS_RULES_REPORT_TEMPLATE', 'business_rules_report_template.md')
    return BusinessRulesExtractor(
        business_rules_prompt_path = business_rules_prompt_path,
        business_rules_template_path = business_rules_template_path,
        business_rules_report_template_path = business_rules_report_template_path
    )

@st.cache_resource
def get_roles_extractor():
    roles_prompt_path = os.getenv('PATH_TO_ROLES_PROMPT', 'roles_prompt.txt')
    roles_template_path = os.getenv('PATH_TO_ROLES_TEMPLATE', 'roles_template.txt')
    roles_stats_template_path = os.getenv('PATH_TO_ROLES_STATS_TEMPLATE', 'roles_statistics_template.txt')
    return RolesExtractor(
        roles_prompt_path = roles_prompt_path,
        roles_template_path = roles_template_path,
        roles_stats_template_path = roles_stats_template_path,
    )

@st.cache_resource
def get_flow_generator():
    prompt_path = os.getenv('PATH_TO_PROMPT', 'prompt.txt')
    template_txt_path = os.getenv('PATH_TO_TEMPLATE_TXT', 'template.txt')
    template_md_path = os.getenv('PATH_TO_TEMPLATE_MD', 'template.md')
    return ApplicationFlowGenerator(
        prompt_path=prompt_path,
        template_txt_path=template_txt_path,
        template_md_path=template_md_path
    )

def render_analysis_with_mermaid(analysis_text):
    """
    Render analysis containing normal text and Mermaid diagrams.
    """
    # Regex to find mermaid code blocks
    mermaid_pattern = r"```mermaid(.*?)```"
    segments = re.split(mermaid_pattern, analysis_text, flags=re.DOTALL)

    for i, segment in enumerate(segments):
        if i % 2 == 0:
            # Normal text
            if segment.strip():
                st.markdown(segment)
        else:
            diagram = segment.strip()

            # Estimate height based on diagram content
            lines = diagram.split('\n')
            node_count = sum(1 for line in lines if '-->' in line or '---' in line or line.strip().startswith(('[', '(', '{')))

            # Check diagram direction
            is_horizontal = 'LR' in diagram or 'RL' in diagram
            is_vertical = 'TD' in diagram or 'TB' in diagram or 'BT' in diagram

            # Calculate dynamic height
            if is_horizontal:
                base_height = 300
                height_per_node = 20
            else:  # vertical or default
                base_height = 400
                height_per_node = 80

            estimated_height = base_height + (node_count * height_per_node)
            estimated_height = max(300, min(estimated_height, 2000))  # Clamp between 300-2000

            container_id = f"mermaid-{abs(hash(diagram)) % 10000}"
            html(f"""
            <div id="{container_id}" style="width: 100%; overflow: visible;">
                <div class="mermaid">
                {diagram}
                </div>
            </div>
            <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>
            <script>
                mermaid.initialize({{
                    startOnLoad: true,
                    theme: 'default',
                    flowchart: {{
                        useMaxWidth: true,
                        htmlLabels: true,
                        curve: 'basis'
                    }}
                }});
            </script>
            """, height=estimated_height)

# Main UI
st.set_page_config(page_title="Code Analysis Assistant", layout="wide")
st.title("Code Analysis Assistant")

# Mode selection using segmented control
mode = st.segmented_control(
    "Select Mode:",
    ["Chatbot", "Artifact Generator"],
    selection_mode="single",
    default="Chatbot"
)

st.markdown("---")

if mode == "Chatbot":
    st.header("Free-form Query Mode")
    st.markdown("Ask any question about your codebase and get detailed analysis.")

    query = st.text_input("Enter your query:", key="freeform_query")

    if st.button("Analyze", key="analyze_btn"):
        if query:
            with st.spinner("Analyzing..."):
                try:
                    analyzer = get_analyzer()
                    final_analysis, time_taken = analyzer.run(query)

                    # st.success(f"Analysis completed in {time_taken:.2f} seconds")
                    # st.markdown("---")
                    render_analysis_with_mermaid(final_analysis)

                    st.download_button(
                        label="Download Analysis",
                        data=final_analysis,
                        file_name=f"analysis_{query[:20]}.md",
                        mime="text/markdown"
                    )
                except Exception as e:
                    st.error(f"Error during analysis: {str(e)}")
        else:
            st.warning("Please enter a query")

else:  # Artifact Generator
    st.header("Guided Artifact Generation")
    st.markdown("Generate structured artifacts for specific features in your application.")

    # Feature selection
    col1, col2 = st.columns([2, 1])

    with col1:
        feature_name = st.text_input("Feature Name:", placeholder="e.g., Loan Management, User Authentication")

    with col2:
        similarity_threshold = 0.3 #st.slider("Similarity Threshold:", 0.0, 1.0, 0.4, 0.05)

    # Artifact type selection
    artifact_types = st.multiselect(
        "Select Artifacts to Generate:",
        ["Application Flow", "Business Rules", "Roles and Permissions"],
        default=["Application Flow", "Business Rules","Roles and Permissions"]
    )

    # Navigation locators file path
    nav_locators_path = st.text_input(
        "Navigation Locators File Path:",
        value="C:\\Users\\JosephMakkimane\\Downloads\\locators.json",
        help="Path to the JSON file containing navigation locators"
    )

    if st.button("Generate Artifacts", key="generate_btn"):
        if not feature_name:
            st.warning("Please enter a feature name")
        elif not artifact_types:
            st.warning("Please select at least one artifact type")
        else:
            # Clear cache if feature or threshold changed
            if (st.session_state.last_feature != feature_name or
                    st.session_state.last_threshold != similarity_threshold):
                st.session_state.generated_artifacts = {}
                st.session_state.last_feature = feature_name
                st.session_state.last_threshold = similarity_threshold

            with st.spinner("Generating artifacts..."):
                try:
                    # Generate selected artifacts
                    for artifact_type in artifact_types:
                        # Check if already generated
                        if artifact_type not in st.session_state.generated_artifacts:
                            if artifact_type == "Application Flow":
                                with st.spinner("Generating application flow..."):
                                    flow_gen = get_flow_generator()
                                    flow = flow_gen.generate_for_feature(
                                        feature_name,
                                        nav_locators_path
                                    )
                                    result = flow


                                    st.session_state.generated_artifacts[artifact_type] = result['mermaid_diagram']

                            elif artifact_type == "Business Rules":
                                with st.spinner("Extracting business rules..."):
                                    rules_extractor = get_rules_extractor()
                                    rules = rules_extractor.generate_feature_rules_document(
                                        feature_name,
                                        similarity_threshold
                                    )
                                    rules = rules.removeprefix("```md").removeprefix("```markdown")
                                    idx = rules.rfind("```")
                                    rules = rules[:idx]
                                    st.session_state.generated_artifacts[artifact_type] = rules

                            elif artifact_type == "Roles and Permissions":
                                with st.spinner("Extracting roles..."):
                                    roles_extractor = get_roles_extractor()
                                    roles = roles_extractor.generate_feature_roles_document(
                                        feature_name,
                                        similarity_threshold
                                    )
                                    roles = roles.removeprefix("```md").removeprefix("```markdown")
                                    idx = roles.rfind("```")
                                    roles = roles[:idx]
                                    st.session_state.generated_artifacts[artifact_type] = roles

                    st.success("All artifacts generated successfully!")

                except Exception as e:
                    st.error(f"Error generating artifacts: {str(e)}")

    # Display generated artifacts from session state
    if st.session_state.generated_artifacts:
        st.markdown("---")
        st.markdown("## Generated Artifacts")

        for artifact_type in artifact_types:
            if artifact_type in st.session_state.generated_artifacts:
                st.markdown(f"### {artifact_type}")

                content = st.session_state.generated_artifacts[artifact_type]

                # Render with mermaid support
                if artifact_type == "Application Flow":
                    render_analysis_with_mermaid(content)
                else:
                    st.markdown(content)

                # Download button with unique key
                st.download_button(
                    label=f"Download {artifact_type}",
                    data=content,
                    file_name=f"{feature_name}_{artifact_type.replace(' ', '_').lower()}.md",
                    mime="text/markdown",
                    key=f"download_{artifact_type.replace(' ', '_')}"
                )

                st.markdown("---")