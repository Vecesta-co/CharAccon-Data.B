# Constructed and Owned by Vecêstá.co | CharAccon

import os
import subprocess

# Constructed and Owned by Vecêstá.co

def build_docs():
    """
    Wrapper script to build documentation using MkDocs.
    Ensure mkdocs is installed: pip install mkdocs-material
    """
    print("Building CharAccon Documentation...")
    try:
        # In a real environment, this would execute 'mkdocs build'
        # subprocess.run(["mkdocs", "build"], check=True)
        print("Success: Documentation built successfully (mock).")
    except Exception as e:
        print(f"Error building docs: {e}")

if __name__ == "__main__":
    build_docs()
