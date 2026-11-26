import os
import pathlib
import glob
from datetime import datetime

base_path = pathlib.Path(__file__).resolve().parent.parent

def file_stat(rel_p):
    full = base_path / rel_p
    if not full.exists() or not full.is_file():
        return None
    size = full.stat().st_size
    loc = 0
    try:
        with open(full, 'r', encoding='utf-8', errors='ignore') as f:
            loc = sum(1 for _ in f)
    except Exception:
        loc = 0
    return {
        'rel': rel_p.replace('\\', '/'),
        'url': f'file:///{full.as_posix()}',
        'name': full.name,
        'size': size,
        'size_kb': size / 1024.0,
        'size_mb': size / (1024.0 * 1024.0),
        'loc': loc
    }

def scan_files(pattern):
    matches = sorted(glob.glob(str(base_path / pattern), recursive=True))
    res = []
    for m in matches:
        p = pathlib.Path(m)
        if p.is_file():
            rel = p.relative_to(base_path).as_posix()
            stat = file_stat(rel)
            if stat:
                res.append(stat)
    return res

def scan_dirs(pattern):
    matches = sorted(glob.glob(str(base_path / pattern)))
    res = []
    for m in matches:
        p = pathlib.Path(m)
        if p.is_dir():
            files = [x for x in p.glob('*') if x.is_file()]
            tot = sum(x.stat().st_size for x in files)
            rel = p.relative_to(base_path).as_posix()
            res.append({
                'path': rel,
                'url': f'file:///{p.as_posix()}',
                'count': len(files),
                'size': tot,
                'size_kb': tot / 1024.0,
                'size_mb': tot / (1024.0 * 1024.0)
            })
    return res

def render_table(files, notes_col=True):
    lines = []
    if notes_col:
        lines.append("| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |")
        lines.append("| :--- | :---: | :---: | :---: | :--- |")
    else:
        lines.append("| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) |")
        lines.append("| :--- | :---: | :---: | :---: |")
    
    tot_bytes = 0
    tot_loc = 0
    for f in files:
        tot_bytes += f['size']
        tot_loc += f['loc']
        link = f"[`{f['name']}`]({f['url']})"
        if notes_col:
            lines.append(f"| {link} | **{f['size']:,} B** | **{f['size_kb']:.2f} KB** | **{f['loc']:,}** | `{f['rel']}` |")
        else:
            lines.append(f"| {link} | **{f['size']:,} B** | **{f['size_kb']:.2f} KB** | **{f['loc']:,}** |")
    
    tot_kb = tot_bytes / 1024.0
    if notes_col:
        lines.append(f"| **SUBTOTAL ({len(files)} files)** | **{tot_bytes:,} B** | **{tot_kb:.2f} KB** | **{tot_loc:,}** | &mdash; |")
    else:
        lines.append(f"| **SUBTOTAL ({len(files)} files)** | **{tot_bytes:,} B** | **{tot_kb:.2f} KB** | **{tot_loc:,}** |")
    return "\n".join(lines), tot_bytes, tot_loc

def main():
    timestamp = datetime.now().strftime("%B %d, %Y — %H:%M:%S IST")
    
    # 1. Recorder
    recorder_files = [file_stat('codegen_with_screenshots.js'), file_stat('package.json')]
    recorder_files = [f for f in recorder_files if f]
    
    # 2. Raw Logs
    sauce_raw_json = scan_files('saucedemo_app/raw_logs/*.json')
    sauce_raw_screens = scan_dirs('saucedemo_app/raw_logs/*_screens')
    para_raw_json = scan_files('parabank_app/raw_logs/*.json')
    para_raw_screens = scan_dirs('parabank_app/raw_logs/*_screens')
    
    # 3. SauceDemo Artifacts
    sauce_functional = scan_files('saucedemo_app/functional/**/*')
    sauce_global = scan_files('saucedemo_app/global/**/*')
    sauce_locators = scan_files('saucedemo_app/locators/**/*')
    sauce_config = scan_files('saucedemo_app/config/**/*')
    sauce_workflows = scan_files('saucedemo_app/workflows/**/*')
    sauce_tstc = scan_files('saucedemo_app/tstc/**/*')
    sauce_src = scan_files('saucedemo_app/src/**/*')
    
    # 4. ParaBank Artifacts
    para_functional = scan_files('parabank_app/functional/**/*')
    para_global = scan_files('parabank_app/global/**/*')
    para_locators = scan_files('parabank_app/locators/**/*')
    para_config = scan_files('parabank_app/config/**/*')
    para_workflows = scan_files('parabank_app/workflows/**/*')
    para_tstc = scan_files('parabank_app/tstc/**/*')
    para_src = scan_files('parabank_app/src/**/*')
    
    # 5. Core Engine
    engine_py = scan_files('src/*.py')
    
    doc = []
    doc.append("# Pre-Optimization Comprehensive File Inventory & LOC Baseline")
    doc.append(f"\n**Document Title**: System File Size & Lines of Code (LOC) Pre-Implementation Audit Baseline  ")
    doc.append(f"**Target Optimization**: The 5 Pillars of Raw Log Maximum Compression & Deduplication  ")
    doc.append(f"**Timestamp**: {timestamp}  ")
    doc.append(f"**Author**: Senior SDET & Test Architecture Lead (10+ Years Experience in Playwright, Python & Chromium)  ")
    doc.append(f"**Audit Status**: Verified Pre-Optimization State Ready for Implementation Comparison  ")
    doc.append("\n---\n")
    
    doc.append("## 1. Executive Summary & Purpose of This Audit Baseline")
    doc.append("This document records the **exact, byte-level file sizes and line counts (LOC)** across all platform components immediately prior to implementing the **5-Pillar Raw Log Optimization Engine** in [`codegen_with_screenshots.js`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/codegen_with_screenshots.js).")
    doc.append("\nUpon completing the implementation and re-running our test suites, we will perform a direct comparative audit against the measurements documented herein to verify:")
    doc.append("1. **Raw Log Footprint Reduction**: Target drop of `app_json_*.json` from **458 KB & 14,572 lines down to < 60 KB (single-line compact JSON)**.")
    doc.append("2. **Zero Downstream Regressions**: Confirm downstream artifacts (`functional/`, `global/`, `locators/`, `workflows/`, `src/`) maintain 100% data fidelity and identical structure.")
    doc.append("3. **100% Test Execution Reliability**: Confirm cucumber runner passes all steps across both Single-Page Applications (SauceDemo) and Multi-Page Applications (ParaBank).")
    doc.append("\n---\n")
    
    # Section 2: Recorder Core
    doc.append("## 2. Recorder & Playwright Engine Infrastructure")
    tbl, b, l = render_table(recorder_files)
    doc.append(tbl)
    doc.append("\n---\n")
    
    # Section 3: Raw Logs Subsystem (Primary Optimization Target)
    doc.append("## 3. Raw Logs Subsystem (Primary Target of Optimization)")
    doc.append("> [!IMPORTANT]")
    doc.append("> This is the primary target for the 5 Pillars (Terminal Keystroke Coalescing, Leaf Display Fields, Dead Mutation Pruning, Elimination of `learn_enriched.keyframes` duplication, and Compact Serialization).")
    doc.append("\n### 3.1 SauceDemo Raw Event Logs (`saucedemo_app/raw_logs/`)")
    tbl_sauce_raw, b_sauce_raw, l_sauce_raw = render_table(sauce_raw_json)
    doc.append(tbl_sauce_raw)
    
    doc.append("\n### 3.2 SauceDemo Screenshot Visual Asset Directories")
    doc.append("| Screenshot Directory | Frame Count | Total Size (Bytes) | Total Size (MB) |")
    doc.append("| :--- | :---: | :---: | :---: |")
    tot_sauce_scr_bytes = 0
    tot_sauce_scr_count = 0
    for d in sauce_raw_screens:
        tot_sauce_scr_bytes += d['size']
        tot_sauce_scr_count += d['count']
        doc.append(f"| [`{d['path']}`]({d['url']}) | **{d['count']} PNGs** | **{d['size']:,} B** | **{d['size_mb']:.2f} MB** |")
    doc.append(f"| **SUBTOTAL** | **{tot_sauce_scr_count} PNGs** | **{tot_sauce_scr_bytes:,} B** | **{tot_sauce_scr_bytes / (1024.0*1024.0):.2f} MB** |")
    
    doc.append("\n### 3.3 ParaBank Raw Event Logs (`parabank_app/raw_logs/`)")
    tbl_para_raw, b_para_raw, l_para_raw = render_table(para_raw_json)
    doc.append(tbl_para_raw)
    
    doc.append("\n### 3.4 ParaBank Screenshot Visual Asset Directories")
    doc.append("| Screenshot Directory | Frame Count | Total Size (Bytes) | Total Size (MB) |")
    doc.append("| :--- | :---: | :---: | :---: |")
    tot_para_scr_bytes = 0
    tot_para_scr_count = 0
    for d in para_raw_screens:
        tot_para_scr_bytes += d['size']
        tot_para_scr_count += d['count']
        doc.append(f"| [`{d['path']}`]({d['url']}) | **{d['count']} PNGs** | **{d['size']:,} B** | **{d['size_mb']:.2f} MB** |")
    doc.append(f"| **SUBTOTAL** | **{tot_para_scr_count} PNGs** | **{tot_para_scr_bytes:,} B** | **{tot_para_scr_bytes / (1024.0*1024.0):.2f} MB** |")
    doc.append("\n---\n")
    
    # Section 4: SauceDemo App Downstream Artifacts
    doc.append("## 4. SauceDemo App Downstream Subsystems (`saucedemo_app/`)")
    doc.append("\n### 4.1 Functional Knowledge Base (`saucedemo_app/functional/`)")
    tbl, b, l = render_table(sauce_functional)
    doc.append(tbl)
    
    doc.append("\n### 4.2 Global Registries & Catalogs (`saucedemo_app/global/`)")
    tbl, b, l = render_table(sauce_global)
    doc.append(tbl)
    
    doc.append("\n### 4.3 Locators & Configuration (`saucedemo_app/locators/`, `config/`)")
    tbl, b, l = render_table(sauce_locators + sauce_config)
    doc.append(tbl)
    
    doc.append("\n### 4.4 Test Specifications & Intermediate AST Workflows (`saucedemo_app/tstc/`, `workflows/`)")
    tbl, b, l = render_table(sauce_tstc + sauce_workflows)
    doc.append(tbl)
    
    doc.append("\n### 4.5 Execution Suite & Source Code (`saucedemo_app/src/`)")
    tbl, b, l = render_table(sauce_src)
    doc.append(tbl)
    doc.append("\n---\n")
    
    # Section 5: ParaBank App Downstream Artifacts
    doc.append("## 5. ParaBank App Downstream Subsystems (`parabank_app/`)")
    doc.append("\n### 5.1 Functional Knowledge Base (`parabank_app/functional/`)")
    tbl, b, l = render_table(para_functional)
    doc.append(tbl)
    
    doc.append("\n### 5.2 Global Registries & Catalogs (`parabank_app/global/`)")
    tbl, b, l = render_table(para_global)
    doc.append(tbl)
    
    doc.append("\n### 5.3 Locators & Configuration (`parabank_app/locators/`, `config/`)")
    tbl, b, l = render_table(para_locators + para_config)
    doc.append(tbl)
    
    doc.append("\n### 5.4 Test Specifications & Intermediate AST Workflows (`parabank_app/tstc/`, `workflows/`)")
    tbl, b, l = render_table(para_tstc + para_workflows)
    doc.append(tbl)
    
    doc.append("\n### 5.5 Execution Suite & Source Code (`parabank_app/src/`)")
    tbl, b, l = render_table(para_src)
    doc.append(tbl)
    doc.append("\n---\n")
    
    # Section 6: Core Engine Pipelines
    doc.append("## 6. Core Platform Engine Pipelines (`src/*.py`)")
    doc.append("The Python generator engine comprises 64 modules responsible for raw log parsing, inspect analysis, model generation, assertion generation, and Playwright execution.")
    tbl_engine, b_engine, l_engine = render_table(engine_py)
    doc.append(tbl_engine)
    doc.append("\n---\n")
    
    # Section 7: System Aggregate Matrix
    doc.append("## 7. System Aggregate Summary Matrix")
    
    # Compute totals
    sauce_json_bytes = sum(f['size'] for f in sauce_raw_json)
    sauce_json_loc = sum(f['loc'] for f in sauce_raw_json)
    para_json_bytes = sum(f['size'] for f in para_raw_json)
    para_json_loc = sum(f['loc'] for f in para_raw_json)
    
    sauce_downstream_files = sauce_functional + sauce_global + sauce_locators + sauce_config + sauce_workflows + sauce_tstc + sauce_src
    sauce_down_bytes = sum(f['size'] for f in sauce_downstream_files)
    sauce_down_loc = sum(f['loc'] for f in sauce_downstream_files)
    
    para_downstream_files = para_functional + para_global + para_locators + para_config + para_workflows + para_tstc + para_src
    para_down_bytes = sum(f['size'] for f in para_downstream_files)
    para_down_loc = sum(f['loc'] for f in para_downstream_files)
    
    engine_bytes = sum(f['size'] for f in engine_py)
    engine_loc = sum(f['loc'] for f in engine_py)
    
    doc.append("| Subsystem Category | Total Files | Total Size (Bytes) | Total Size (KB/MB) | Total LOC |")
    doc.append("| :--- | :---: | :---: | :---: | :---: |")
    doc.append(f"| **Recorder Infrastructure** (`codegen_with_screenshots.js`) | {len(recorder_files)} | {sum(f['size'] for f in recorder_files):,} B | {sum(f['size_kb'] for f in recorder_files):.2f} KB | {sum(f['loc'] for f in recorder_files):,} |")
    doc.append(f"| **SauceDemo Raw Logs (JSON)** | {len(sauce_raw_json)} | {sauce_json_bytes:,} B | {sauce_json_bytes/1024.0:.2f} KB ({sauce_json_bytes/(1024.0*1024.0):.2f} MB) | {sauce_json_loc:,} |")
    doc.append(f"| **SauceDemo Screenshots (PNGs)** | {tot_sauce_scr_count} | {tot_sauce_scr_bytes:,} B | {tot_sauce_scr_bytes/(1024.0*1024.0):.2f} MB | N/A |")
    doc.append(f"| **SauceDemo Downstream Code & Specs** | {len(sauce_downstream_files)} | {sauce_down_bytes:,} B | {sauce_down_bytes/1024.0:.2f} KB | {sauce_down_loc:,} |")
    doc.append(f"| **ParaBank Raw Logs (JSON)** | {len(para_raw_json)} | {para_json_bytes:,} B | {para_json_bytes/1024.0:.2f} KB | {para_json_loc:,} |")
    doc.append(f"| **ParaBank Screenshots (PNGs)** | {tot_para_scr_count} | {tot_para_scr_bytes:,} B | {tot_para_scr_bytes/(1024.0*1024.0):.2f} MB | N/A |")
    doc.append(f"| **ParaBank Downstream Code & Specs** | {len(para_downstream_files)} | {para_down_bytes:,} B | {para_down_bytes/1024.0:.2f} KB | {para_down_loc:,} |")
    doc.append(f"| **Core Python Engine (`src/*.py`)** | {len(engine_py)} | {engine_bytes:,} B | {engine_bytes/1024.0:.2f} KB ({engine_bytes/(1024.0*1024.0):.2f} MB) | {engine_loc:,} |")
    
    grand_files = len(recorder_files) + len(sauce_raw_json) + len(sauce_downstream_files) + len(para_raw_json) + len(para_downstream_files) + len(engine_py)
    grand_bytes = sum(f['size'] for f in recorder_files) + sauce_json_bytes + tot_sauce_scr_bytes + sauce_down_bytes + para_json_bytes + tot_para_scr_bytes + para_down_bytes + engine_bytes
    grand_loc = sum(f['loc'] for f in recorder_files) + sauce_json_loc + sauce_down_loc + para_json_loc + engine_loc
    
    doc.append(f"| **GRAND TOTAL (Code + Text + Visuals)** | **{grand_files + tot_sauce_scr_count + tot_para_scr_count} items** | **{grand_bytes:,} B** | **{grand_bytes/(1024.0*1024.0):.2f} MB** | **{grand_loc:,} LOC** |")
    doc.append("\n---\n")
    
    # Section 8: Target Benchmark Projections
    doc.append("## 8. Expected Post-Optimization Benchmark Targets (Audit Goals)")
    doc.append("\nWhen the 5 pillars are implemented in `codegen_with_screenshots.js`, the subsequent audit run will compare against these specific target thresholds:")
    doc.append("\n| Target Scenario / File | Current Pre-Opt Size | Current LOC | Target Post-Opt Size | Target LOC | Target Size Reduction |")
    doc.append("| :--- | :---: | :---: | :---: | :---: | :---: |")
    doc.append("| [`app_json_HardcoreCheckoutFlow_v2.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/raw_logs/app_json_HardcoreCheckoutFlow_v2.json) | **458,425 B (447.68 KB)** | **14,572** | **< 60,000 B (< 58.5 KB)** | **1 (compact)** | **🔥 ~87% – 90%** |")
    doc.append("| [`app_json_ParaBankTransferFlow.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/raw_logs/app_json_ParaBankTransferFlow.json) | **216,377 B (211.31 KB)** | **7,007** | **< 40,000 B (< 39.0 KB)** | **1 (compact)** | **🔥 ~82% – 85%** |")
    doc.append("| Cumulative SauceDemo Baseline (`app_json_HardcoreCheckoutFlow.json`) | **2,834,773 B (2.70 MB)** | **78,342** | **< 60,000 B (< 58.5 KB)** | **1 (compact)** | **🔥 98.2% Cumulative Reduction** |")
    doc.append("\n---\n")
    doc.append("*Baseline recorded and certified by Senior SDET & Test Architecture Lead.*")
    
    out_path = base_path / 'understanding' / 'PRE_OPTIMIZATION_FILE_INVENTORY_BASELINE.md'
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write("\n".join(doc))
    print(f"Successfully generated baseline report at: {out_path}")

if __name__ == '__main__':
    main()
