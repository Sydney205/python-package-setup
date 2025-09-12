# Pypkg

**Pypkg** is a Python package scaffolding tool designed to streamline the process of creating new Python packages.  
It automates project setup by generating a standardized directory structure, metadata files, and optional version control configuration.  

---

## 1. Features

- **Project structure generation**: Creates a nested package directory with `__init__.py`.  
- **Configuration file**: Generates a `pyproject.toml` compliant with [PEP 621](https://peps.python.org/pep-0621/).  
- **Ignore rules**: Provides a `.gitignore` optimized for Python projects.  
- **Documentation starter**: Adds a `README.md`.  
- **Testing setup support**: Includes common testing and coverage ignores.  
- **Environment setup**: Creates a Python virtual environment.  
- **Version control integration**: Optional initialization of a Git repository.  

---

## 2. Installation

Clone and install the package in editable mode:

```bash
git clone https://github.com/Sydney205/pypkg.git
cd pypkg
pip install -e .
```

After installation, the `pypkg` command will be available in your environment.  

---

## 3. Usage

Run the tool with a package name argument:  

```bash
pypkg myproject
```

If no name is provided, you will be prompted for one.  
Additional prompts include:  

- **Version** (default: `0.1.0`)  
- **Description**  
- **Author name**  
- **Author email**  
- **Git initialization (Y/n)**  

---

## 4. Example

```bash
pypkg mypackage
```

Generated structure:  

```
mypackage/
├── mypackage/
│   └── __init__.py
├── pyproject.toml
├── README.md
├── .gitignore
└── venv/
```

Example `pyproject.toml`:  

```toml
[build-system]
requires = ["setuptools", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "mypackage"
version = "0.1.0"
description = "My first Python package"
authors = [
    { name="Probably Johm", email="pjohn@eg_gmail.com" }
]
readme = "README.md"
license = { file = "LICENSE" }
dependencies = []
```

---

## 5. Development

To contribute or modify the tool:  

```bash
git clone https://github.com/Sydney205/pypkg.git
cd pypkg
pip install -e .
```

---

## 6. License

This project is distributed under the **MIT License**.  
See the [LICENSE](LICENSE) file for details.  
