## HOW TO RUN

Check the .env file and update variables such as path, azure keys, etc
The requirements.txt was generated using pip freeze
Install the requirements.txt before running:
```
pip install -r requirements.txt
```

Generate embeddings:
```
python generate_embeddings_hnsw.py --collection_name functional_doc_embeddings
```

Run Streamlit(mention path to streamlit_ui.py if running from outside the folder):
```
python -m streamlit run streamlit_ui.py
```

Run artifact generator
```
python artifact_generator.py [-h] --feature FEATURE
                             --artifacts {application_flow_artifact,business_rules_artifact,roles_artifact,all} [{application_flow_artifact,business_rules_artifact,roles_artifact,all} ...]
                             [--lancedb-path LANCEDB_PATH] [--collection-name COLLECTION_NAME] [--output-dir OUTPUT_DIR]
                             [--flow-prompt FLOW_PROMPT] [--flow-template-txt FLOW_TEMPLATE_TXT] [--flow-template-md FLOW_TEMPLATE_MD]
                             [--nav-locators NAV_LOCATORS] [--similarity-threshold SIMILARITY_THRESHOLD] [--rules-prompt RULES_PROMPT]
                             [--rules-template RULES_TEMPLATE] [--roles-prompt ROLES_PROMPT] [--roles-template ROLES_TEMPLATE] [--verbose]
                             [--force-refresh]
```
