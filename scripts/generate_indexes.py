# Constructed and Owned by Vecêstá.co | CharAccon

import os
import shutil
from pathlib import Path
import frontmatter
from whoosh.index import create_in
from whoosh.fields import Schema, TEXT, ID, KEYWORD
from whoosh.analysis import StandardAnalyzer

# Constructed and Owned by Vecêstá.co

INDEX_DIR = Path("data/index")
KNOWLEDGE_DIR = Path("knowledge")

def generate_indexes():
    """
    Builds a Whoosh full-text search index from the knowledge directory.
    """
    print("Generating CharAccon search indexes...")
    
    if INDEX_DIR.exists():
        shutil.rmtree(INDEX_DIR)
    os.makedirs(INDEX_DIR)

    # Define schema
    schema = Schema(
        id=ID(stored=True, unique=True),
        path=ID(stored=True),
        title=TEXT(stored=True, analyzer=StandardAnalyzer(stoplist=None)),
        domain=KEYWORD(stored=True, commas=True),
        tags=KEYWORD(stored=True, commas=True),
        valid_from=TEXT(stored=True),
        valid_until=TEXT(stored=True),
        content=TEXT(analyzer=StandardAnalyzer(stoplist=None))
    )

    ix = create_in(INDEX_DIR, schema)
    writer = ix.writer()

    count = 0
    for md_file in KNOWLEDGE_DIR.rglob("*.md"):
        try:
            post = frontmatter.load(md_file)
            
            # Extract metadata
            doc_id = post.metadata.get("id", md_file.stem)
            title = post.metadata.get("title", md_file.stem)
            
            # Domain mapping
            category = post.metadata.get("category")
            domain = category if category else "other"
            
            # Capture jurisdiction for tags
            jurisdiction = post.metadata.get("jurisdiction", "")
            tags_list = post.metadata.get("tags", [])
            if jurisdiction:
                tags_list.append(jurisdiction)
            tags = ",".join(tags_list)
            
            writer.add_document(
                id=doc_id,
                path=str(md_file),
                title=title,
                domain=domain,
                tags=tags,
                valid_from=str(post.metadata.get("valid_from", "")),
                valid_until=str(post.metadata.get("valid_until", "")),
                content=post.content
            )
            count += 1
        except Exception as e:
            print(f"Error indexing {md_file}: {e}")

    writer.commit()
    print(f"Success: Whoosh index generated with {count} documents.")
    print("Constructed and Owned by Vecêstá.co")

if __name__ == "__main__":
    generate_indexes()
