#!/usr/bin/env python3
"""
generate_runtime_support.py
--------------------------------

Generates all static, app-agnostic runtime support files required by:
  - Cucumber
  - Playwright
  - Pages registry
  - Generic atomic steps

This script is deterministic and does NOT use LLM.

It creates the following files:

  <project>/steps/support/world.ts
  <project>/steps/support/hooks.ts
  <project>/steps/generic.steps.ts
  <project>/pom/pages/index.ts  (dynamically generated from existing page files)
  <project>/utils/actions.ts
  <project>/cucumber.js

Templates are under templates/runtime/*.jinja

"""

import argparse
import re
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

# Templates that are static (don't need dynamic context)
RUNTIME_TEMPLATES = [
    ("world.ts.jinja",         "steps/support/world.ts"),
    ("hooks.ts.jinja",         "steps/support/hooks.ts"),
    ("generic.steps.ts.jinja", "steps/generic.steps.ts"),
    ("actions.ts.jinja",       "utils/actions.ts"),
    ("cucumber.js.jinja",      "cucumber.js"),
]

# Template that needs dynamic page discovery
PAGES_INDEX_TEMPLATE = "pages.index.ts.jinja"
PAGES_INDEX_OUTPUT = "pom/pages/index.ts"

def ensure_dir(p: Path):
    p.parent.mkdir(parents=True, exist_ok=True)


def discover_page_classes(project: Path, debug: bool = False) -> list[str]:
    """
    Discover all Page classes in the pom/pages directory.
    Returns a list of page class names (e.g., ['LoginPage', 'DashboardPage']).
    Excludes base classes like BasePage.
    """
    pages_dir = project / "pom" / "pages"
    page_classes = []
    
    # Files to exclude from the registry (base classes, index, etc.)
    excluded_files = {"index.ts", "BasePage.ts", "Pages.ts"}
    
    if not pages_dir.exists():
        if debug:
            print(f"[DEBUG] Pages directory does not exist: {pages_dir}")
        return page_classes
    
    # Find all .ts files in pages directory (excluding specific files)
    for ts_file in pages_dir.glob("*.ts"):
        if ts_file.name in excluded_files:
            if debug:
                print(f"[DEBUG] Skipping excluded file: {ts_file.name}")
            continue
        
        # Extract class name from filename (e.g., LoginPage.ts -> LoginPage)
        class_name = ts_file.stem
        
        # Validate it looks like a page class (PascalCase ending with Page)
        if re.match(r'^[A-Z][a-zA-Z0-9]*Page$', class_name):
            page_classes.append(class_name)
            if debug:
                print(f"[DEBUG] Discovered page class: {class_name}")
        elif debug:
            print(f"[DEBUG] Skipping non-page file: {ts_file.name}")
    
    return sorted(page_classes)


def main():
    ap = argparse.ArgumentParser(description="Generate runtime support files.")
    ap.add_argument("--project", required=True)
    ap.add_argument("--templates-dir", default="templates/runtime")
    ap.add_argument("--debug", action="store_true")
    args = ap.parse_args()

    project = Path(args.project).resolve()
    tmpl_dir = Path(args.templates_dir).resolve()

    if args.debug:
        print(f"[DEBUG] Project root       : {project}")
        print(f"[DEBUG] Templates directory: {tmpl_dir}")

    env = Environment(loader=FileSystemLoader(str(tmpl_dir)), autoescape=False)

    # Generate static runtime templates
    for template_name, rel_output in RUNTIME_TEMPLATES:
        template = env.get_template(template_name)
        output_path = project / rel_output

        ensure_dir(output_path)
        content = template.render(project_name=project.name)

        output_path.write_text(content, encoding="utf-8")
        if args.debug:
            print(f"[DEBUG] Generated: {output_path}")

    # Generate pages/index.ts dynamically based on discovered page classes
    page_classes = discover_page_classes(project, debug=args.debug)
    
    if page_classes:
        template = env.get_template(PAGES_INDEX_TEMPLATE)
        output_path = project / PAGES_INDEX_OUTPUT
        
        ensure_dir(output_path)
        content = template.render(
            project_name=project.name,
            page_classes=page_classes
        )
        
        output_path.write_text(content, encoding="utf-8")
        if args.debug:
            print(f"[DEBUG] Generated pages index with {len(page_classes)} pages: {output_path}")
    else:
        if args.debug:
            print(f"[DEBUG] No page classes found, skipping pages/index.ts generation")

    print(f"✅ Runtime support files generated in project: {project}")

if __name__ == "__main__":
    main()
