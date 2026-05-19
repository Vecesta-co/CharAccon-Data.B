# Constructed and Owned by Vecêstá.co | CharAccon

"""
RAG (Retrieval-Augmented Generation) Utilities for CharAccon.
Implements structural chunking to ensure context integrity for LLMs.

Constructed and Owned by Vecêstá.co
"""

import os
import re
from pathlib import Path
import frontmatter

def split_markdown_by_headers(content: str):
    """
    Splits markdown content into chunks based on H2 and H3 headers.
    Each chunk includes its preceding headers for context.
    """
    # Regex to find H2 or H3 headers
    header_pattern = re.compile(r'^(## |### )(.*)$', re.MULTILINE)
    
    chunks = []
    last_pos = 0
    current_headers = []
    
    for match in header_pattern.finditer(content):
        # Extract the text between last header and this one
        if last_pos < match.start():
            chunk_text = content[last_pos:match.start()].strip()
            if chunk_text:
                chunks.append({
                    "headers": list(current_headers),
                    "text": chunk_text
                })
        
        header_level = match.group(1).strip()
        header_text = match.group(2).strip()
        
        # Update current headers path
        if header_level == "##":
            current_headers = [header_text]
        else: # ###
            if len(current_headers) > 1:
                current_headers = [current_headers[0], header_text]
            else:
                current_headers.append(header_text)
                
        last_pos = match.start()

    # Add the last chunk
    remaining_text = content[last_pos:].strip()
    if remaining_text:
        chunks.append({
            "headers": list(current_headers),
            "text": remaining_text
        })
        
    return chunks

def get_markdown_chunks(base_path: str = "./knowledge"):
    """
    Yields structurally split chunks from all markdown files.
    Each chunk inherits global document metadata.
    """
    path = Path(base_path)
    for md_file in path.rglob("*.md"):
        try:
            post = frontmatter.load(md_file)
            chunks = split_markdown_by_headers(post.content)
            
            for i, chunk in enumerate(chunks):
                yield {
                    "id": f"{post.metadata.get('id', md_file.stem)}_{i}",
                    "source": str(md_file),
                    "metadata": post.metadata,
                    "headers": chunk["headers"],
                    "content": f"{' > '.join(chunk['headers'])}\n\n{chunk['text']}"
                }
        except Exception as e:
            print(f"Error chunking {md_file}: {e}")

def get_yaml_data(base_path: str = "./knowledge"):
    """
    Yields parsed data from all YAML files.
    """
    import yaml
    path = Path(base_path)
    for yaml_file in path.rglob("*.yaml"):
        with open(yaml_file, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
            yield {
                "source": str(yaml_file),
                "data": data
            }
