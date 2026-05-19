# Constructed and Owned by Vecêstá.co | CharAccon

import os
import re
import json
from pathlib import Path
import frontmatter

# Constructed and Owned by Vecêstá.co

KNOWLEDGE_DIR = Path("knowledge")
OUTPUT_FILE = Path("data/knowledge_graph.json")

def extract_links(content):
    """Extracts internal markdown links [text](path)."""
    # Regex for markdown links
    link_pattern = re.compile(r'\[.*?\]\((.*?\.md)\)')
    return link_pattern.findall(content)

def build_graph():
    """
    Builds a knowledge graph by extracting cross-references between markdown files.
    """
    print("Building CharAccon knowledge graph...")
    nodes = []
    edges = []
    
    # Map file paths to IDs for easy edge creation
    path_to_id = {}
    
    # First pass: Create nodes
    md_files = list(KNOWLEDGE_DIR.rglob("*.md"))
    for mf in md_files:
        try:
            post = frontmatter.load(mf)
            doc_id = post.metadata.get("id", mf.stem)
            path_to_id[str(mf.absolute())] = doc_id
            
            nodes.append({
                "id": doc_id,
                "title": post.metadata.get("title", mf.stem),
                "domain": post.metadata.get("category", "unknown"),
                "path": str(mf)
            })
        except Exception as e:
            print(f"Error processing node {mf}: {e}")

    # Second pass: Create edges
    for mf in md_files:
        try:
            content = mf.read_text(encoding='utf-8')
            links = extract_links(content)
            
            source_id = path_to_id.get(str(mf.absolute()))
            if not source_id: continue
            
            for link in links:
                # Resolve relative path
                link_path = (mf.parent / link).resolve()
                target_id = path_to_id.get(str(link_path))
                
                if target_id:
                    edges.append({
                        "source": source_id,
                        "target": target_id,
                        "type": "cross_reference"
                    })
        except Exception as e:
            print(f"Error processing edges for {mf}: {e}")

    # Save graph
    os.makedirs(OUTPUT_FILE.parent, exist_ok=True)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump({"nodes": nodes, "edges": edges}, f, indent=2)
        
    print(f"Success: Graph built with {len(nodes)} nodes and {len(edges)} edges.")
    print("Constructed and Owned by Vecêstá.co")

if __name__ == "__main__":
    build_graph()
