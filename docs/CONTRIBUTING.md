# 🧭 Technical Contribution Guide

This document provides a quick, standard, and neutral guide for contributing to a Python-based project.
It covers setup, environment creation, branching, and general best practices for effective collaboration.

### 1. Getting Started

Before contributing, make sure you have the following installed:

- Python 3.8+
- Git
- pip (Python package manager)


We recommand the use of VS Code with the following extension installed:

- [**autoDocstring – Python Docstring Generator**](https://marketplace.visualstudio.com/items?itemName=njpwerner.autodocstring)  
  *(Maintained by Nils Werner — used to generate Google-style Python docstrings automatically in VS Code.)*

To install it:
1. Open VS Code
2. Go to the Extensions tab (`Ctrl+Shift+X`)
3. Search for **autoDocstring**
4. Click **Install**

### 2. Fork and Clone the Repository

Go to the project’s GitHub page.

Click Fork to create your own copy.

Clone your fork locally:

```bash
git clone https://github.com/<your-username>/<project-name>.git
cd <project-name>
```

### 3. Create a Virtual Environment

It is highly recommended to use a virtual environment to isolate your dependencies.

On macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

On Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 4. Install Dependencies

Once your virtual environment is active, install all required dependencies:

```bash
pip install -r requirements.txt
```

If the project uses poetry or pipenv, follow the corresponding setup instructions, e.g.:

```
poetry install
```

### 5. Create a Branch

Always create a new branch for your changes, following clear and consistent naming conventions.

See [Git conventions](GIT-NAMING.md) for more details. 

```bash
git checkout -b feature/add-login-endpoint
```

### 6. Make Your Changes

Write clean, readable, and documented code.

Keep changes small and focused (one purpose per branch).

Follow PEP8 style conventions or the project’s style guide.

Run existing tests before committing changes.

Example commit process:

```bash
git add .
git commit -m "feat(api): add new endpoint for data export"
```

### Pre-commit Hooks

We use pre-commit to automatically check code quality before each commit. This ensures consistent formatting, linting, and static type checking across the project.

#### How it works:

Hooks are defined in the versioned file .pre-commit-config.yaml.

When you run:

```bash
pre-commit install
```

a script is created in your local Git repository under .git/hooks/pre-commit.

> Note: 
> 
> .git is a hidden folder at the root of the repository; you usually won’t see it in your file explorer.

This hook automatically runs the configured checks (e.g., black, isort, flake8, mypy) on files staged for commit.

You can manually run all hooks on the entire repository with:

```bash
pre-commit run --all-files
```

> IMPORTANT:
>
> Do not add .git/hooks to Git; it is specific to each clone.

Every contributor should run pre-commit install after cloning the repository. 
Always commit .pre-commit-config.yaml to keep hooks consistent across the team. 
Using pre-commit helps maintain clean, consistent, and error-free code across all contributions.

### 7. Push and Open a Pull Request

Push your branch to your fork and open a Pull Request (PR) to the main repository:

```bash
git push origin feature/add-login-endpoint
```

Then, open a Pull Request on GitHub, describing:

What you changed

Why the change was needed

Any related issue numbers (e.g. “Fixes #42”)


### 8. Best Practices

| Category       | Recommendation                                                     |
| -------------- | ------------------------------------------------------------------ |
| **Commits**    | Keep them atomic and meaningful                                    |
| **Branching**  | Use short, descriptive names                                       |
| **Code style** | Follow project conventions and linting rules                       |
| **Testing**    | Add or update tests when introducing new code                      |
| **Reviews**    | Be open, polite, and constructive in discussions                   |
| **Updates**    | Regularly rebase or merge the main branch into your feature branch |


### 9. Example Workflow

Here’s a quick example of a full contribution workflow:

#### 1. Fork and clone

```bash
git clone https://github.com/<your-username>/<project>.git
cd <project>
```

#### 2. Set up virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install dependencies

```bash
pip install -r requirements.txt
```

#### 4. Create a feature branch

```bash
git checkout -b feature/add-user-auth
```

#### 5. Make and commit changes

```bash
git add .
git commit -m "feat(auth): implement user authentication system"
```

#### 6. Push to your fork

```bash
git push origin feature/add-user-auth
```

#### 7. Open a Pull Request on GitHub

## ✅ Summary

- Use a virtual environment for isolated dependencies.

- Create a new branch for every feature or fix.

- Write clean, well-documented code.

- Use meaningful commit messages.

- Submit a clear Pull Request with context.

- Be consistent and collaborative.