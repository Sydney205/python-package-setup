import os
from .cli import args

gitignore_content = """# --------------------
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

def create_python_package():
    print("Pypkg - A simple python package scaffolding tool")
    name: str
    
    if args.project_name:   
        name = args.project_name
    else:
        name = input("Package name: ")
        
    os.makedirs(f'{name}/{name.lower()}')

    version = input("version (default 0.1.0): ") or "0.1.0"
    desc = input("Describe your package: ")
    author_name = input("Authors' name: ")
    author_email = input("Authors' email: ")


    with open(f'{name}/pyproject.toml', 'w') as f:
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

    with open(f'{name}/.gitignore', 'w') as f:
        f.write(gitignore_content)

    with open(f'{name}/{name}/__init__.py', 'w') as f:
        f.write(f"__version__ = \"{version}\" ")

    with open(f'{name}/README.md', 'w') as f:
        f.write(f"# {name} \n{desc}")


    while True:
        git_init = input("Do you want to initialize a git repository? (Y/n): ") or "Y"

        if git_init.lower() == 'y':
            os.chdir(f'{name}')
            os.system("git init")
            break
        elif git_init.lower() == 'n':
            break
        else:
            print("Enter Y for yes and N for no")

    os.system("python -m venv venv")

if __name__ == "__main__":
    create_python_package()
