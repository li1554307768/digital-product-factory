# Architecture

Digital Product Factory uses a small, dependency-free Python architecture.

1. The CLI accepts a JSON brief and output directory.
2. `load_brief` parses and normalizes the input, then reports actionable validation errors.
3. Pure rendering helpers convert validated data into editable Markdown.
4. `build_product` writes the files and a machine-readable manifest.

The core intentionally avoids network access, marketplace publishing, and secret handling. Future AI or marketplace integrations should be optional adapters placed outside the deterministic core and must preserve a human-review gate.
