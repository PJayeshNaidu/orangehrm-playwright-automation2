import os
import sys

def main():
    project_root = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
    
    # Use "test_app" as the default directory
    app_dir = "test_app_copy"
    
    # ---------------------------------------------------------
    # 1. Generate Component Bindings
    # ---------------------------------------------------------
    components_dir = os.path.join(project_root, app_dir, "reusable_components", "components")
    comp_index_file = os.path.join(project_root, app_dir, "reusable_components", "index.ts")
    comp_fixtures_file = os.path.join(project_root, app_dir, "reusable_components", "fixtures.ts")

    component_names = []
    if os.path.exists(components_dir):
        for f in os.listdir(components_dir):
            if f.endswith(".ts") and not f.endswith(".test.ts"):
                component_names.append(f[:-3])
    component_names.sort()

    print(f"Generating {comp_index_file} with {len(component_names)} components...")
    with open(comp_index_file, "w", encoding="utf-8") as f:
        if not component_names:
            f.write("// No components found in the components directory.\n")
            f.write("export {};\n")
        else:
            for comp in component_names:
                f.write(f"export {{ {comp} }} from './components/{comp}';\n")

    print(f"Generating {comp_fixtures_file}...")
    with open(comp_fixtures_file, "w", encoding="utf-8") as f:
        f.write("import { test as base } from 'playwright-bdd';\n")
        if component_names:
            f.write("import {\n")
            for i, comp in enumerate(component_names):
                comma = "," if i < len(component_names) - 1 else ""
                f.write(f"    {comp}{comma}\n")
            f.write("} from './index';\n\n")
            
            f.write("type Components = {\n")
            for comp in component_names:
                f.write(f"    {comp.lower()}: {comp};\n")
            f.write("}\n\n")
            
            f.write("export const test = base.extend<\n    Components\n>({\n")
            for i, comp in enumerate(component_names):
                comma = "," if i < len(component_names) - 1 else ""
                f.write(f"    {comp.lower()}: async ({{ page }}, use) => {{\n")
                f.write(f"        await use(new {comp}(page));\n")
                f.write(f"    }}{comma}\n")
            f.write("})\n")
        else:
            # Fallback if no components exist
            f.write("type Components = Record<string, any>;\n")
            f.write("export const test = base.extend<Components>({});\n")

    # ---------------------------------------------------------
    # 2. Generate POM Page Bindings
    # ---------------------------------------------------------
    pages_dir = os.path.join(project_root, app_dir, "pages")
    steps_fixtures_file = os.path.join(project_root, app_dir, "steps", "fixtures.ts")

    page_names = []
    if os.path.exists(pages_dir):
        for f in os.listdir(pages_dir):
            if f.endswith(".ts") and f not in ["BasePage.ts", "Pages.ts"]:
                page_names.append(f[:-3])
    page_names.sort()

    print(f"Generating {steps_fixtures_file} with {len(page_names)} pages...")
    with open(steps_fixtures_file, "w", encoding="utf-8") as f:
        f.write("import { test as base } from '../reusable_components/fixtures';\n")
        f.write("import { BasePage } from '../pages/BasePage';\n")
        for page in page_names:
            f.write(f"import {{ {page} }} from '../pages/{page}';\n")
        
        f.write("\n")
        
        # Generate ComponentsMap
        f.write("type ComponentsMap = {\n")
        for comp in component_names:
            f.write(f"  {comp.lower()}: any;\n")
        f.write("};\n\n")
        
        f.write("type PagesRegistry = Record<string, BasePage>;\n\n")
        
        f.write("type PomFixtures = {\n")
        for page in page_names:
            camel_page = page[0].lower() + page[1:]
            f.write(f"  {camel_page}: {page};\n")
        f.write("  pages: PagesRegistry;\n")
        f.write("  components: ComponentsMap;\n")
        f.write("};\n\n")
        
        f.write("export const test = base.extend<PomFixtures>({\n")
        
        # 1. Individual Page Fixtures
        for page in page_names:
            camel_page = page[0].lower() + page[1:]
            f.write(f"  {camel_page}: async ({{ page }}, use) => {{\n")
            f.write(f"    await use(new {page}(page));\n")
            f.write("  },\n")
        
        # 2. Aggregated 'pages' Fixture
        if page_names:
            deps = ", ".join([page[0].lower() + page[1:] for page in page_names])
            f.write(f"  pages: async ({{ {deps} }}, use) => {{\n")
            f.write("    await use({\n")
            for page in page_names:
                camel_page = page[0].lower() + page[1:]
                f.write(f"      {page}: {camel_page},\n")
                alias = page.replace("Page", "").lower()
                if alias:
                    f.write(f"      {alias}: {camel_page},\n")
            f.write("    });\n")
            f.write("  },\n")
        else:
            f.write("  pages: async ({}, use) => { await use({}); },\n")
            
        # 3. Aggregated 'components' Fixture
        if component_names:
            comp_deps = ", ".join([comp.lower() for comp in component_names])
            f.write(f"  components: async ({{ {comp_deps} }}, use) => {{\n")
            f.write("    await use({\n")
            for comp in component_names:
                f.write(f"      {comp.lower()},\n")
            f.write("    });\n")
            f.write("  },\n")
        else:
             f.write("  components: async ({}, use) => { await use({}); },\n")
             
        f.write("});\n")

    print("[OK] Unified bindings successfully generated.")

if __name__ == "__main__":
    main()
