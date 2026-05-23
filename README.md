# Devcontainer Framework

## About the Project

### Project Purpose

This repository provides a collection of standardized VS Code devcontainers alongside an automated script to deploy and initialize workspaces quickly. 

The goal of this project is to eliminate environment discrepancies across different operating systems and team members. Instead of configuring host machines manually, this architecture bundles development tools, extensions, and styling rules directly inside isolated Docker layers.

### Background & Origin
The predecessor of this framework was originally created at a robotics company that lacked a unified development infrastructure. The current version is a complete greenfield reimplementation reusing the concept. This is a complete greenfield reimplementation. Beyond simplifying internal engineering setups, the devcontainers proved highly valuable for customer-facing teams. Instead of maintaining multiple physical laptops with different operating system versions to support different deployments, field engineers could run multiple isolated devcontainers on a single laptop, each matching a specific client configuration

### Key Features

When a devcontainer boots up, it automatically executes several initialization tasks to prepare the environment:

* **Git Repository Initialization**: Checks if a local Git repository exists. If missing, it runs `git init` automatically.
* **Git Identity & Configurations**: Syncs your host machine's `.gitconfig` parameters (name, email, and credentials) into the container so your commits are correctly attributed.
* **Pre-commit Hook Installation**: Installs and mounts the `pre-commit` hook pipeline, ensuring style and code checks run automatically on every commit.
* **Toolchain Provisioning**: Installs all required runtime interpreters, formatters, and development dependencies directly inside the container layer, keeping your host machine clean.
* **Persistent Cache and Shell Mounts**: Mounts specific paths to preserve your `.bash_history`, secure `.ssh` keys, and package utility caches across container rebuilds.

## Getting Started

### Prerequisites
* **Docker** installed and running
* **Python 3** installed locally
* **VS Code** with the **Dev Containers** extension

### Deployment
Run the automation script from the root of the repository to select and build your workspace:

```bash
python3 deploy.py
```

### Next Steps
1. **Select** your desired container (Python or Jupyter) when prompted.
2. **Open** the project folder in VS Code when the script finishes.
3. **Click** "Reopen in Container" if prompted by VS Code.

## Devcontainers

The following devcontainers are available:

#### Python
This is a standard Python development environment with batteries included.

* **Primary Use Case**: Writing plain old source code in the `src/` directory.
* **Extensions**: Includes the standard Python extension (`ms-python.python`), debugging tools (`ms-python.debugpy`), and inline error formatting (`usernamehw.errorlens`).
* **Git Sanitization**: Includes `ruff` and `ruff-format` in its pre-commit hooks to automatically sort imports, fix syntax violations, and format Python source files before changes are committed to Git.

#### Jupyter Notebook
This variation adds the tools and extensions required for data analysis and prototyping in notebooks.

* **Primary Use Case**: Data exploration, visualization, and rapid prototyping in `.ipynb` notebook files.
* **Extensions**: Includes the **VS Code Jupyter Extension Suite** (`ms-toolsai.jupyter`) along with the core Python extensions.
* **Import Pathing**: Configured with an editable package install (`pip install -e .`) so files inside the `src/` directory can be imported directly into notebooks via standard `import` statements.
* **Git Sanitization**: Includes `nb-clean` in its pre-commit hooks to remove execution counts, empty cells, and large output data before changes are committed to Git.

