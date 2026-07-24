# Contributing to GenAI-Learning

Thank you for your interest in contributing to GenAI-Learning! We welcome contributions from developers of all skill levels. This guide provides instructions for contributing to this repository.

## Table of Contents
- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
  - [Reporting Bugs](#reporting-bugs)
  - [Suggesting Enhancements](#suggesting-enhancements)
  - [Pull Requests](#pull-requests)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Development Environment Setup](#development-environment-setup)
- [Coding Standards](#coding-standards)
- [Commit Message Guidelines](#commit-message-guidelines)

---

## Code of Conduct

Please help us keep this project open and welcoming. Be respectful, constructive, and collaborative in all communications.

---

## How Can I Contribute?

### Reporting Bugs

Before creating a bug report, please check existing issues to see if the problem has already been reported.

When creating a bug report, please include:
- A clear and descriptive title.
- Steps to reproduce the issue.
- Expected vs. actual behavior.
- Environment details (Python version, OS, installed dependencies).

### Suggesting Enhancements

Feature requests are welcome! When submitting a feature request, please provide:
- A clear description of the proposed feature.
- Why this feature would be useful.
- Potential implementation ideas or examples.

### Pull Requests

1. Fork the repository and create a new branch from `main`.
2. Follow the project's coding standards.
3. Write clean, tested, and documented code.
4. Open a Pull Request (PR) with a clear title and description of your changes.

---

## Getting Started

### Prerequisites

- Python 3.8 or higher
- A Groq API Key (set in `.env` file as `GROQ_API_KEY`)

### Development Environment Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/cris-pat-37/GenAI-Learning.git
   cd GenAI-Learning
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install openai python-dotenv
   ```

4. **Configure environment variables:**
   Create a `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

---

## Coding Standards

- Follow **PEP 8** guidelines for Python code style.
- Maintain clean directory structure and meaningful variable names.
- Keep functions modular and documented with type hints or docstrings where applicable.

---

## Commit Message Guidelines

- Use clear and descriptive commit messages.
- Format: `<type>: <short summary>` (e.g., `feat: add file summarizer support` or `docs: update CONTRIBUTING.md`).
