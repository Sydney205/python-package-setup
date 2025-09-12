import os
from .cli import args

# -------------------------
# Constants
# -------------------------
GITIGNORE_CONTENT = """# --------------------
# Python Packaging
# --------------------
dist/
build/
*.egg-info/

# --------------------
# Python Bytecode
# --------------------
__pycache__/
*.py[cod]

# --------------------
# Virtual Environments
# --------------------
venv/
.env/
.venv/
env/

# --------------------
# Testing & Coverage
# --------------------
.coverage
htmlcov/
.tox/
.nox/
.pytest_cache/

# --------------------
# IDE & Editor Settings
# --------------------
.vscode/
.idea/
*.lxsession

# --------------------
# OS-specific Files
# --------------------
.DS_Store
Thumbs.db

# --------------------
# Environment & Secrets
# --------------------
*.env
*.env.local

# --------------------
# Optional for Jupyter & PEP 582
# --------------------
.ipynb_checkpoints/
__pypackages__/
"""

LICENSE_TEMPLATE = """MIT License

Copyright (c) 2025 {author_name}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


# -------------------------
# create_python_package Function
# -------------------------
def create_python_package():
    print("Pypkg - A simple Python package scaffolding tool")

    # -------------------------
    # Project Name
    # -------------------------
    if args.project_name:
        name = args.project_name
    else:
        name = input("Package name: ")

    os.makedirs(f"{name}/{name.lower()}", exist_ok=True)

    # -------------------------
    # Metadata
    # -------------------------
    version = input("Version (default 0.1.0): ") or "0.1.0"
    desc = input("Describe your package: ")
    author_name = input("Author's name: ")
    author_email = input("Author's email: ")

    # -------------------------
    # Create pyproject.toml
    # -------------------------
    with open(f"{name}/pyproject.toml", "w") as f:
        f.write(f"""
[build-system]
requires = ["setuptools", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "{name}"
version = "{version}"
description = "{desc}"
authors = [
    {{ name="{author_name}", email="{author_email}" }}
]
readme = "README.md"
license = {{ file = "LICENSE" }}
dependencies = []
        """)

    # -------------------------
    # Create .gitignore
    # -------------------------
    with open(f"{name}/.gitignore", "w") as f:
        f.write(GITIGNORE_CONTENT)

    # -------------------------
    # Create __init__.py
    # -------------------------
    with open(f"{name}/{name}/__init__.py", "w") as f:
        f.write(f'__version__ = "{version}"\n')

    # -------------------------
    # Create README.md
    # -------------------------
    with open(f"{name}/README.md", "w") as f:
        f.write(f"# {name}\n\n{desc}\n")

    # -------------------------
    # Create LICENSE
    # -------------------------
    with open(f"{name}/LICENSE", "w") as f:
        f.write(LICENSE_TEMPLATE.format(author_name=author_name))

    # -------------------------
    # Git Initialization
    # -------------------------
    while True:
        git_init = input("Do you want to initialize a Git repository? (Y/n): ") or "Y"

        if git_init.lower() == "y":
            os.chdir(name)
            os.system("git init")
            break
        elif git_init.lower() == "n":
            break
        else:
            print("Enter Y for yes and N for no")

    # -------------------------
    # Virtual Environment
    # -------------------------
    while True:
        virtual_env = input("Do you want to create a virtual environment? (Y/n): ") or "Y"

        if virtual_env.lower() == "y":
            os.chdir(name)
            os.system("python -m venv venv")
            break
        elif virtual_env.lower() == "n":
            break
        else:
            print("Enter Y for yes and N for no")


# -------------------------
# Entry Point
# -------------------------
if __name__ == "__main__":
    create_python_package()

