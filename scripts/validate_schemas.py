# Constructed and Owned by Vecêstá.co | CharAccon

import os
import json
import yaml
import sys
from pathlib import Path
from jsonschema import validate, ValidationError
import frontmatter

# Constructed and Owned by Vecêstá.co

SCHEMA_DIR = Path("schemas")
KNOWLEDGE_DIR = Path("knowledge")

# Mapping categories to schema filenames
SCHEMA_MAP = {
    "accounting_standard": "standard.schema.json",
    "tax_provision": "tax_provision.schema.json",
    "case_law": "case_law.schema.json",
    "formula": "formula.schema.json",
    "checklist": "checklist.schema.json",
    "glossary_term": "glossary_term.schema.json"
}

def load_schemas():
    schemas = {}
    for schema_file in SCHEMA_DIR.glob("*.schema.json"):
        with open(schema_file, 'r', encoding='utf-8') as f:
            schemas[schema_file.name] = json.load(f)
    return schemas

def validate_data(data, schema_name, schemas, file_path):
    if schema_name not in schemas:
        print(f"Warning: No schema found for {schema_name} (File: {file_path})")
        return True
    
    try:
        validate(instance=data, schema=schemas[schema_name])
        return True
    except ValidationError as e:
        print(f"Validation Error in {file_path}:")
        print(f"  Schema: {schema_name}")
        print(f"  Message: {e.message}")
        return False

def validate_yaml_files(schemas):
    """Validate YAML files against their respective schemas."""
    print("Validating YAML files...")
    success = True
    
    # Check specific YAML files in known locations
    yaml_files = list(KNOWLEDGE_DIR.rglob("*.yaml"))
    for yf in yaml_files:
        with open(yf, 'r', encoding='utf-8') as f:
            try:
                documents = list(yaml.safe_load_all(f))
                for data in documents:
                    if not data: continue
                    
                    # Logic to determine schema for YAML files
                    if "tax_rates_slabs" in yf.name or "gst_rates" in yf.name:
                        # These might need a specific schema if we had one
                        continue
                    
                    if "checklist" in yf.name:
                        if not validate_data(data, "checklist.schema.json", schemas, yf):
                            success = False
                    elif "formula" in yf.name or data.get("domain") == "capital_budgeting":
                        if not validate_data(data, "formula.schema.json", schemas, yf):
                            success = False
                        
            except yaml.YAMLError as e:
                print(f"YAML Syntax Error in {yf}: {e}")
                success = False
                
    return success

def validate_markdown_frontmatter(schemas):
    """Ensure all markdown files have valid YAML frontmatter against schemas."""
    print("Validating Markdown frontmatter...")
    success = True
    
    md_files = list(KNOWLEDGE_DIR.rglob("*.md"))
    for mf in md_files:
        try:
            post = frontmatter.load(mf)
            if not post.metadata:
                # print(f"Info: No frontmatter in {mf}")
                continue
            
            category = post.metadata.get("category")
            # If category is missing, try to infer from metadata keys
            if not category:
                if "case_name" in post.metadata: category = "case_law"
                elif "section" in post.metadata: category = "tax_provision"
                elif "formula_plain" in post.metadata: category = "formula"
            
            if category and category in SCHEMA_MAP:
                schema_name = SCHEMA_MAP[category]
                if not validate_data(post.metadata, schema_name, schemas, mf):
                    success = False
            else:
                # Only warn if it looks like it should have a schema
                if any(k in post.metadata for k in ["id", "title"]):
                    print(f"Warning: Could not determine schema for {mf} (Category: {category})")
                    
        except Exception as e:
            print(f"Error processing {mf}: {e}")
            success = False
            
    return success

if __name__ == "__main__":
    print("Starting CharAccon Robust Schema Validation...")
    schemas = load_schemas()
    print(f"Loaded {len(schemas)} schemas.")
    
    y_success = validate_yaml_files(schemas)
    m_success = validate_markdown_frontmatter(schemas)
    
    if y_success and m_success:
        print("\nSuccess: All files passed schema validation.")
        print("Constructed and Owned by Vecêstá.co")
        sys.exit(0)
    else:
        print("\nError: Schema validation failed.")
        sys.exit(1)
