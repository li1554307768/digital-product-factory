# Digital Product Factory

[![CI](https://github.com/li1554307768/digital-product-factory/actions/workflows/ci.yml/badge.svg)](https://github.com/li1554307768/digital-product-factory/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)

Digital Product Factory is an open-source command-line tool that turns a structured product brief into a consistent, review-ready starter pack for a digital product.

It is designed for independent creators, small teams, and automation builders who want a repeatable foundation for product planning, store copy, and launch preparation without being locked into a marketplace or paid service.

> **Project status:** Early alpha (`v0.1.0`). The current release is intentionally small, deterministic, and dependency-free. Generated content is a starting point and must be reviewed before publication.

## The Problem

Creating a digital product usually means repeating the same setup work: organizing the customer problem, defining the offer, drafting listing copy, checking deliverables, and preparing a launch. These steps are easy to skip and difficult to standardize across multiple products.

Digital Product Factory converts one JSON brief into a predictable set of editable Markdown and JSON files. This creates a transparent workflow that can be reviewed, versioned, automated, and improved over time.

## Core Features

- **Structured briefs:** Capture the audience, problem, promise, format, features, and search keywords in one JSON file.
- **Deterministic output:** The same brief produces the same file structure, making reviews and automation reliable.
- **Useful starter pack:** Generate a product brief, store listing draft, launch checklist, and machine-readable manifest.
- **Validation:** Stop early with clear messages when required information is missing or malformed.
- **Zero runtime dependencies:** Run the current version with Python 3.10 or newer.
- **Human review by design:** Generated copy explicitly remains a draft; the tool does not auto-publish products or make unsupported claims.

## Project Structure

```text
digital-product-factory/
├── src/digital_product_factory/   # Python package and CLI
├── tests/                         # Automated unit and CLI tests
├── examples/                      # Example product briefs
├── docs/                          # Architecture and project documentation
├── .github/                       # CI, issue templates, and maintainer state
├── pyproject.toml                 # Package metadata and CLI entry point
├── CONTRIBUTING.md                # Contribution guide
├── SECURITY.md                    # Security reporting policy
└── LICENSE                        # MIT License
```

## Quick Start

### 1. Clone and install

```bash
git clone https://github.com/li1554307768/digital-product-factory.git
cd digital-product-factory
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1`.

### 2. Build the example product pack

```bash
dpf build examples/focus-planner.json --output demo-output
```

The command creates:

```text
demo-output/
├── product-brief.md
├── store-listing.md
├── launch-checklist.md
└── manifest.json
```

You can also run the package without installing the command:

```bash
PYTHONPATH=src python -m digital_product_factory build examples/focus-planner.json --output demo-output
```

### 3. Create your own brief

```json
{
  "name": "Focus Planner",
  "audience": "independent creators",
  "problem": "turning scattered ideas into a weekly plan",
  "format": "printable PDF planner",
  "promise": "plan a focused week in ten minutes",
  "features": [
    "weekly priorities",
    "daily focus blocks"
  ],
  "keywords": [
    "focus planner",
    "weekly planner"
  ]
}
```

## Development

Run all tests with the Python standard library:

```bash
python -m unittest discover -s tests -v
```

The project uses a small `src/` layout, tests observable behavior, and avoids unnecessary dependencies. See [CONTRIBUTING.md](CONTRIBUTING.md) before proposing a change.

## Roadmap

- **v0.2:** Custom output templates, JSON Schema, and optional YAML input.
- **v0.3:** Opt-in AI provider interface for drafting and quality checks, with local review gates and no secrets stored in the repository.
- **v0.4:** Batch generation, reusable brand profiles, and richer product validation.
- **Future:** Marketplace adapters, plugin templates, localization, and community-maintained product workflows.

Roadmap items are intentions, not promises. Development priorities will follow user feedback and maintainability.

## Open Source

Digital Product Factory is released under the [MIT License](LICENSE). Contributions, bug reports, documentation improvements, and product-workflow examples are welcome.

This repository is maintained in public. Project decisions prioritize readable code, low operating cost, safe automation, reproducible output, and a welcoming contributor experience.

## Responsible Use

You are responsible for reviewing generated content, validating marketplace rules, checking intellectual-property rights, and confirming licensing, pricing, and customer claims before publishing a product.
