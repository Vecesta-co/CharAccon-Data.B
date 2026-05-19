# Constructed and Owned by Vecêstá.co | CharAccon

import os
from pathlib import Path
from typing import List, Dict, Any
from whoosh.index import open_dir
from whoosh.qparser import QueryParser, MultifieldParser
from whoosh.query import Term

# Constructed and Owned by Vecêstá.co

INDEX_DIR = Path("data/index")

def search_knowledge(query_str: str, domain_filter: str = None, year_filter: str = None) -> List[Dict[str, Any]]:
    """
    Performs a full-text search against the CharAccon index.
    Supports domain and temporal (year) filtering.
    
    Constructed and Owned by Vecêstá.co
    """
    if not INDEX_DIR.exists():
        # Fallback if index hasn't been generated
        return []

    ix = open_dir(INDEX_DIR)
    results_list = []

    with ix.searcher() as searcher:
        # Search in title, tags, and content
        parser = MultifieldParser(["title", "tags", "content"], schema=ix.schema)
        query = parser.parse(query_str)
        
        # Apply filters
        filter_parts = []
        if domain_filter:
            filter_parts.append(Term("domain", domain_filter))
        
        # Simple temporal filter: check if the year falls within valid_from and valid_until
        # Note: This is a basic implementation. Real-world cases might use Whoosh's Range query.
        
        results = searcher.search(query, filter=filter_parts[0] if filter_parts else None, limit=10)
        
        for hit in results:
            # Post-filter for year if provided
            if year_filter:
                v_from = hit.get("valid_from", "")
                v_until = hit.get("valid_until", "")
                if v_from and year_filter < v_from: continue
                if v_until and year_filter > v_until: continue

            results_list.append({
                "id": hit["id"],
                "title": hit["title"],
                "domain": hit["domain"],
                "path": hit["path"],
                "score": hit.score,
                "valid_from": hit.get("valid_from"),
                "valid_until": hit.get("valid_until")
            })
            
    return results_list
