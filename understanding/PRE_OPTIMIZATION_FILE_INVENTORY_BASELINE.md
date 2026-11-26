# Pre-Optimization Comprehensive File Inventory & LOC Baseline

**Document Title**: System File Size & Lines of Code (LOC) Pre-Implementation Audit Baseline  
**Target Optimization**: The 5 Pillars of Raw Log Maximum Compression & Deduplication  
**Timestamp**: November 17, 2026 — 08:52:24 IST  
**Author**: Senior SDET & Test Architecture Lead (10+ Years Experience in Playwright, Python & Chromium)  
**Audit Status**: Verified Pre-Optimization State Ready for Implementation Comparison  

---

## 1. Executive Summary & Purpose of This Audit Baseline
This document records the **exact, byte-level file sizes and line counts (LOC)** across all platform components immediately prior to implementing the **5-Pillar Raw Log Optimization Engine** in [`codegen_with_screenshots.js`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/codegen_with_screenshots.js).

Upon completing the implementation and re-running our test suites, we will perform a direct comparative audit against the measurements documented herein to verify:
1. **Raw Log Footprint Reduction**: Target drop of `app_json_*.json` from **458 KB & 14,572 lines down to < 60 KB (single-line compact JSON)**.
2. **Zero Downstream Regressions**: Confirm downstream artifacts (`functional/`, `global/`, `locators/`, `workflows/`, `src/`) maintain 100% data fidelity and identical structure.
3. **100% Test Execution Reliability**: Confirm cucumber runner passes all steps across both Single-Page Applications (SauceDemo) and Multi-Page Applications (ParaBank).

---

## 2. Recorder & Playwright Engine Infrastructure
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`codegen_with_screenshots.js`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/codegen_with_screenshots.js) | **104,408 B** | **101.96 KB** | **2,411** | `codegen_with_screenshots.js` |
| [`package.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/package.json) | **1,445 B** | **1.41 KB** | **42** | `package.json` |
| **SUBTOTAL (2 files)** | **105,853 B** | **103.37 KB** | **2,453** | &mdash; |

---

## 3. Raw Logs Subsystem (Primary Target of Optimization)
> [!IMPORTANT]
> This is the primary target for the 5 Pillars (Terminal Keystroke Coalescing, Leaf Display Fields, Dead Mutation Pruning, Elimination of `learn_enriched.keyframes` duplication, and Compact Serialization).

### 3.1 SauceDemo Raw Event Logs (`saucedemo_app/raw_logs/`)
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`app_json_HardcoreCheckoutFlow.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/raw_logs/app_json_HardcoreCheckoutFlow.json) | **2,834,773 B** | **2768.33 KB** | **78,342** | `saucedemo_app/raw_logs/app_json_HardcoreCheckoutFlow.json` |
| [`app_json_HardcoreCheckoutFlow_v2.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/raw_logs/app_json_HardcoreCheckoutFlow_v2.json) | **458,425 B** | **447.68 KB** | **14,572** | `saucedemo_app/raw_logs/app_json_HardcoreCheckoutFlow_v2.json` |
| [`app_json_PurchaseItem.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/raw_logs/app_json_PurchaseItem.json) | **2,329,991 B** | **2275.38 KB** | **64,212** | `saucedemo_app/raw_logs/app_json_PurchaseItem.json` |
| [`screens_ocr_HardcoreCheckoutFlow.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/raw_logs/screens_ocr_HardcoreCheckoutFlow.json) | **46,944 B** | **45.84 KB** | **1,387** | `saucedemo_app/raw_logs/screens_ocr_HardcoreCheckoutFlow.json` |
| **SUBTOTAL (4 files)** | **5,670,133 B** | **5537.24 KB** | **158,513** | &mdash; |

### 3.2 SauceDemo Screenshot Visual Asset Directories
| Screenshot Directory | Frame Count | Total Size (Bytes) | Total Size (MB) |
| :--- | :---: | :---: | :---: |
| [`saucedemo_app/raw_logs/app_json_HardcoreCheckoutFlow_screens`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/raw_logs/app_json_HardcoreCheckoutFlow_screens) | **115 PNGs** | **15,460,633 B** | **14.74 MB** |
| [`saucedemo_app/raw_logs/app_json_HardcoreCheckoutFlow_v2_screens`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/raw_logs/app_json_HardcoreCheckoutFlow_v2_screens) | **66 PNGs** | **7,928,631 B** | **7.56 MB** |
| [`saucedemo_app/raw_logs/app_json_PurchaseItem_screens`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/raw_logs/app_json_PurchaseItem_screens) | **49 PNGs** | **6,016,958 B** | **5.74 MB** |
| **SUBTOTAL** | **230 PNGs** | **29,406,222 B** | **28.04 MB** |

### 3.3 ParaBank Raw Event Logs (`parabank_app/raw_logs/`)
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`app_json_ParaBankTransferFlow.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/raw_logs/app_json_ParaBankTransferFlow.json) | **216,377 B** | **211.31 KB** | **7,007** | `parabank_app/raw_logs/app_json_ParaBankTransferFlow.json` |
| **SUBTOTAL (1 files)** | **216,377 B** | **211.31 KB** | **7,007** | &mdash; |

### 3.4 ParaBank Screenshot Visual Asset Directories
| Screenshot Directory | Frame Count | Total Size (Bytes) | Total Size (MB) |
| :--- | :---: | :---: | :---: |
| [`parabank_app/raw_logs/app_json_ParaBankTransferFlow_screens`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/raw_logs/app_json_ParaBankTransferFlow_screens) | **31 PNGs** | **8,994,583 B** | **8.58 MB** |
| **SUBTOTAL** | **31 PNGs** | **8,994,583 B** | **8.58 MB** |

---

## 4. SauceDemo App Downstream Subsystems (`saucedemo_app/`)

### 4.1 Functional Knowledge Base (`saucedemo_app/functional/`)
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`app_flow_HardcoreCheckoutFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/functional/app_flows/app_flow_HardcoreCheckoutFlow.md) | **676 B** | **0.66 KB** | **33** | `saucedemo_app/functional/app_flows/app_flow_HardcoreCheckoutFlow.md` |
| [`app_flow_PurchaseItem.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/functional/app_flows/app_flow_PurchaseItem.md) | **1,681 B** | **1.64 KB** | **64** | `saucedemo_app/functional/app_flows/app_flow_PurchaseItem.md` |
| [`app_flow_enriched_HardcoreCheckoutFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/functional/app_flows/app_flow_enriched_HardcoreCheckoutFlow.md) | **2,433 B** | **2.38 KB** | **103** | `saucedemo_app/functional/app_flows/app_flow_enriched_HardcoreCheckoutFlow.md` |
| [`app_flow_enriched_PurchaseItem.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/functional/app_flows/app_flow_enriched_PurchaseItem.md) | **2,694 B** | **2.63 KB** | **102** | `saucedemo_app/functional/app_flows/app_flow_enriched_PurchaseItem.md` |
| [`business_rules_HardcoreCheckoutFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/functional/business_rules/business_rules_HardcoreCheckoutFlow.md) | **18,326 B** | **17.90 KB** | **347** | `saucedemo_app/functional/business_rules/business_rules_HardcoreCheckoutFlow.md` |
| [`business_rules_PurchaseItem.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/functional/business_rules/business_rules_PurchaseItem.md) | **19,341 B** | **18.89 KB** | **483** | `saucedemo_app/functional/business_rules/business_rules_PurchaseItem.md` |
| [`roles_HardcoreCheckoutFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/functional/roles/roles_HardcoreCheckoutFlow.md) | **8,897 B** | **8.69 KB** | **190** | `saucedemo_app/functional/roles/roles_HardcoreCheckoutFlow.md` |
| [`roles_PurchaseItem.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/functional/roles/roles_PurchaseItem.md) | **6,178 B** | **6.03 KB** | **115** | `saucedemo_app/functional/roles/roles_PurchaseItem.md` |
| [`scenario_HardcoreCheckoutFlow.txt`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/functional/scenarios/scenario_HardcoreCheckoutFlow.txt) | **749 B** | **0.73 KB** | **10** | `saucedemo_app/functional/scenarios/scenario_HardcoreCheckoutFlow.txt` |
| [`scenario_PurchaseItem.txt`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/functional/scenarios/scenario_PurchaseItem.txt) | **293 B** | **0.29 KB** | **1** | `saucedemo_app/functional/scenarios/scenario_PurchaseItem.txt` |
| [`scenario_doc_HardcoreCheckoutFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/functional/scenarios/scenario_doc_HardcoreCheckoutFlow.md) | **5,620 B** | **5.49 KB** | **145** | `saucedemo_app/functional/scenarios/scenario_doc_HardcoreCheckoutFlow.md` |
| [`scenario_doc_PurchaseItem.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/functional/scenarios/scenario_doc_PurchaseItem.md) | **4,775 B** | **4.66 KB** | **95** | `saucedemo_app/functional/scenarios/scenario_doc_PurchaseItem.md` |
| **SUBTOTAL (12 files)** | **71,663 B** | **69.98 KB** | **1,688** | &mdash; |

### 4.2 Global Registries & Catalogs (`saucedemo_app/global/`)
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`navigation_locator.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/global/navigation_locator.json) | **5,488 B** | **5.36 KB** | **199** | `saucedemo_app/global/navigation_locator.json` |
| [`reusable_components.bak.20261116_051236.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/global/reusable_components.bak.20261116_051236.json) | **1,522 B** | **1.49 KB** | **50** | `saucedemo_app/global/reusable_components.bak.20261116_051236.json` |
| [`reusable_components.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/global/reusable_components.json) | **11,253 B** | **10.99 KB** | **308** | `saucedemo_app/global/reusable_components.json` |
| **SUBTOTAL (3 files)** | **18,263 B** | **17.83 KB** | **557** | &mdash; |

### 4.3 Locators & Configuration (`saucedemo_app/locators/`, `config/`)
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`slim_locator_HardcoreCheckoutFlow.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/locators/slim_locator_HardcoreCheckoutFlow.json) | **28,510 B** | **27.84 KB** | **957** | `saucedemo_app/locators/slim_locator_HardcoreCheckoutFlow.json` |
| [`slim_locator_PurchaseItem.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/locators/slim_locator_PurchaseItem.json) | **27,172 B** | **26.54 KB** | **918** | `saucedemo_app/locators/slim_locator_PurchaseItem.json` |
| [`test_data_extracted_HardcoreCheckoutFlow.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/locators/test_data_extracted_HardcoreCheckoutFlow.json) | **140 B** | **0.14 KB** | **7** | `saucedemo_app/locators/test_data_extracted_HardcoreCheckoutFlow.json` |
| [`test_data_extracted_PurchaseItem.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/locators/test_data_extracted_PurchaseItem.json) | **137 B** | **0.13 KB** | **7** | `saucedemo_app/locators/test_data_extracted_PurchaseItem.json` |
| [`alias_mapping.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/config/alias_mapping.json) | **684 B** | **0.67 KB** | **22** | `saucedemo_app/config/alias_mapping.json` |
| **SUBTOTAL (5 files)** | **56,643 B** | **55.32 KB** | **1,911** | &mdash; |

### 4.4 Test Specifications & Intermediate AST Workflows (`saucedemo_app/tstc/`, `workflows/`)
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`tstc_enriched_HardcoreCheckoutFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/tstc/tstc_enriched_HardcoreCheckoutFlow.md) | **11,998 B** | **11.72 KB** | **120** | `saucedemo_app/tstc/tstc_enriched_HardcoreCheckoutFlow.md` |
| [`tstc_enriched_PurchaseItem.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/tstc/tstc_enriched_PurchaseItem.md) | **24,176 B** | **23.61 KB** | **205** | `saucedemo_app/tstc/tstc_enriched_PurchaseItem.md` |
| [`tstc_initial_HardcoreCheckoutFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/tstc/tstc_initial_HardcoreCheckoutFlow.md) | **6,420 B** | **6.27 KB** | **90** | `saucedemo_app/tstc/tstc_initial_HardcoreCheckoutFlow.md` |
| [`tstc_initial_PurchaseItem.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/tstc/tstc_initial_PurchaseItem.md) | **10,761 B** | **10.51 KB** | **140** | `saucedemo_app/tstc/tstc_initial_PurchaseItem.md` |
| [`HardcoreCheckoutFlow.workflow.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/workflows/HardcoreCheckoutFlow.workflow.json) | **8,870 B** | **8.66 KB** | **232** | `saucedemo_app/workflows/HardcoreCheckoutFlow.workflow.json` |
| [`PurchaseItem.workflow.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/workflows/PurchaseItem.workflow.json) | **18,240 B** | **17.81 KB** | **431** | `saucedemo_app/workflows/PurchaseItem.workflow.json` |
| **SUBTOTAL (6 files)** | **80,465 B** | **78.58 KB** | **1,218** | &mdash; |

### 4.5 Execution Suite & Source Code (`saucedemo_app/src/`)
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`hardcore_plan.feature`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/features/hardcore_plan.feature) | **1,422 B** | **1.39 KB** | **29** | `saucedemo_app/src/features/hardcore_plan.feature` |
| [`purchase_plan.feature`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/features/purchase_plan.feature) | **1,277 B** | **1.25 KB** | **28** | `saucedemo_app/src/features/purchase_plan.feature` |
| [`tstc_enriched_HardcoreCheckoutFlow.feature`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/features/tstc_enriched_HardcoreCheckoutFlow.feature) | **1,781 B** | **1.74 KB** | **38** | `saucedemo_app/src/features/tstc_enriched_HardcoreCheckoutFlow.feature` |
| [`tstc_enriched_PurchaseItem.feature`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/features/tstc_enriched_PurchaseItem.feature) | **3,387 B** | **3.31 KB** | **73** | `saucedemo_app/src/features/tstc_enriched_PurchaseItem.feature` |
| [`BasePage.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/BasePage.ts) | **23,735 B** | **23.18 KB** | **588** | `saucedemo_app/src/pom/pages/BasePage.ts` |
| [`CartHtmlPage.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/CartHtmlPage.ts) | **4,561 B** | **4.45 KB** | **84** | `saucedemo_app/src/pom/pages/CartHtmlPage.ts` |
| [`CheckoutCompleteHtmlPage.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/CheckoutCompleteHtmlPage.ts) | **4,118 B** | **4.02 KB** | **76** | `saucedemo_app/src/pom/pages/CheckoutCompleteHtmlPage.ts` |
| [`CheckoutStepOneHtmlPage.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/CheckoutStepOneHtmlPage.ts) | **8,595 B** | **8.39 KB** | **159** | `saucedemo_app/src/pom/pages/CheckoutStepOneHtmlPage.ts` |
| [`CheckoutStepTwoHtmlPage.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/CheckoutStepTwoHtmlPage.ts) | **2,254 B** | **2.20 KB** | **46** | `saucedemo_app/src/pom/pages/CheckoutStepTwoHtmlPage.ts` |
| [`HomePage.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/HomePage.ts) | **7,827 B** | **7.64 KB** | **151** | `saucedemo_app/src/pom/pages/HomePage.ts` |
| [`InventoryHtmlPage.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/InventoryHtmlPage.ts) | **4,455 B** | **4.35 KB** | **80** | `saucedemo_app/src/pom/pages/InventoryHtmlPage.ts` |
| [`Pages.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/Pages.ts) | **1,258 B** | **1.23 KB** | **34** | `saucedemo_app/src/pom/pages/Pages.ts` |
| [`CartHtmlPage_20261116_105052.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/bak/CartHtmlPage_20261116_105052.ts) | **2,400 B** | **2.34 KB** | **53** | `saucedemo_app/src/pom/pages/bak/CartHtmlPage_20261116_105052.ts` |
| [`CheckoutCompleteHtmlPage_20261116_105052.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/bak/CheckoutCompleteHtmlPage_20261116_105052.ts) | **4,324 B** | **4.22 KB** | **83** | `saucedemo_app/src/pom/pages/bak/CheckoutCompleteHtmlPage_20261116_105052.ts` |
| [`CheckoutStepOneHtmlPage_20261116_105052.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/bak/CheckoutStepOneHtmlPage_20261116_105052.ts) | **8,799 B** | **8.59 KB** | **166** | `saucedemo_app/src/pom/pages/bak/CheckoutStepOneHtmlPage_20261116_105052.ts` |
| [`CheckoutStepTwoHtmlPage_20261116_105052.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/bak/CheckoutStepTwoHtmlPage_20261116_105052.ts) | **2,458 B** | **2.40 KB** | **53** | `saucedemo_app/src/pom/pages/bak/CheckoutStepTwoHtmlPage_20261116_105052.ts` |
| [`HomePage_20261116_105052.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/bak/HomePage_20261116_105052.ts) | **7,827 B** | **7.64 KB** | **151** | `saucedemo_app/src/pom/pages/bak/HomePage_20261116_105052.ts` |
| [`InventoryHtmlPage_20261116_105052.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/bak/InventoryHtmlPage_20261116_105052.ts) | **4,647 B** | **4.54 KB** | **87** | `saucedemo_app/src/pom/pages/bak/InventoryHtmlPage_20261116_105052.ts` |
| [`Pages_20261113_155512.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/bak/Pages_20261113_155512.ts) | **3,493 B** | **3.41 KB** | **125** | `saucedemo_app/src/pom/pages/bak/Pages_20261113_155512.ts` |
| [`Pages_20261116_105052.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/pages/bak/Pages_20261116_105052.ts) | **3,493 B** | **3.41 KB** | **125** | `saucedemo_app/src/pom/pages/bak/Pages_20261116_105052.ts` |
| [`HardcoreCheckoutFlowWorkflow.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/workflows/HardcoreCheckoutFlowWorkflow.ts) | **4,777 B** | **4.67 KB** | **107** | `saucedemo_app/src/pom/workflows/HardcoreCheckoutFlowWorkflow.ts` |
| [`PurchaseItemWorkflow.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/pom/workflows/PurchaseItemWorkflow.ts) | **8,670 B** | **8.47 KB** | **186** | `saucedemo_app/src/pom/workflows/PurchaseItemWorkflow.ts` |
| [`HardcoreCheckoutFlow.spec.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/specs/HardcoreCheckoutFlow.spec.ts) | **1,300 B** | **1.27 KB** | **30** | `saucedemo_app/src/specs/HardcoreCheckoutFlow.spec.ts` |
| [`PurchaseItem.spec.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/specs/PurchaseItem.spec.ts) | **2,251 B** | **2.20 KB** | **51** | `saucedemo_app/src/specs/PurchaseItem.spec.ts` |
| [`generic.steps.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/steps/generic.steps.ts) | **20,802 B** | **20.31 KB** | **628** | `saucedemo_app/src/steps/generic.steps.ts` |
| [`hooks.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/steps/support/hooks.ts) | **7,047 B** | **6.88 KB** | **213** | `saucedemo_app/src/steps/support/hooks.ts` |
| [`world.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/steps/support/world.ts) | **2,117 B** | **2.07 KB** | **77** | `saucedemo_app/src/steps/support/world.ts` |
| [`HardcoreCheckoutFlow_Scenario1.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/testdata/HardcoreCheckoutFlow_Scenario1.json) | **142 B** | **0.14 KB** | **7** | `saucedemo_app/src/testdata/HardcoreCheckoutFlow_Scenario1.json` |
| [`HardcoreCheckoutFlow_Scenario2.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/testdata/HardcoreCheckoutFlow_Scenario2.json) | **67 B** | **0.07 KB** | **4** | `saucedemo_app/src/testdata/HardcoreCheckoutFlow_Scenario2.json` |
| [`PurchaseItem_Scenario1.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/testdata/PurchaseItem_Scenario1.json) | **139 B** | **0.14 KB** | **7** | `saucedemo_app/src/testdata/PurchaseItem_Scenario1.json` |
| [`PurchaseItem_Scenario2.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/testdata/PurchaseItem_Scenario2.json) | **81 B** | **0.08 KB** | **5** | `saucedemo_app/src/testdata/PurchaseItem_Scenario2.json` |
| [`PurchaseItem_Scenario3.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/testdata/PurchaseItem_Scenario3.json) | **75 B** | **0.07 KB** | **5** | `saucedemo_app/src/testdata/PurchaseItem_Scenario3.json` |
| [`PurchaseItem_Scenario4.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/testdata/PurchaseItem_Scenario4.json) | **2 B** | **0.00 KB** | **1** | `saucedemo_app/src/testdata/PurchaseItem_Scenario4.json` |
| [`PurchaseItem_Scenario5.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/src/testdata/PurchaseItem_Scenario5.json) | **54 B** | **0.05 KB** | **4** | `saucedemo_app/src/testdata/PurchaseItem_Scenario5.json` |
| **SUBTOTAL (34 files)** | **149,635 B** | **146.13 KB** | **3,554** | &mdash; |

---

## 5. ParaBank App Downstream Subsystems (`parabank_app/`)

### 5.1 Functional Knowledge Base (`parabank_app/functional/`)
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`app_flow_ParaBankTransferFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/functional/app_flows/app_flow_ParaBankTransferFlow.md) | **1,273 B** | **1.24 KB** | **66** | `parabank_app/functional/app_flows/app_flow_ParaBankTransferFlow.md` |
| [`app_flow_enriched_ParaBankTransferFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/functional/app_flows/app_flow_enriched_ParaBankTransferFlow.md) | **1,629 B** | **1.59 KB** | **77** | `parabank_app/functional/app_flows/app_flow_enriched_ParaBankTransferFlow.md` |
| [`business_rules_ParaBankTransferFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/functional/business_rules/business_rules_ParaBankTransferFlow.md) | **20,697 B** | **20.21 KB** | **570** | `parabank_app/functional/business_rules/business_rules_ParaBankTransferFlow.md` |
| [`roles_ParaBankTransferFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/functional/roles/roles_ParaBankTransferFlow.md) | **7,132 B** | **6.96 KB** | **117** | `parabank_app/functional/roles/roles_ParaBankTransferFlow.md` |
| [`scenario_ParaBankTransferFlow.txt`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/functional/scenarios/scenario_ParaBankTransferFlow.txt) | **935 B** | **0.91 KB** | **14** | `parabank_app/functional/scenarios/scenario_ParaBankTransferFlow.txt` |
| [`scenario_doc_ParaBankTransferFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/functional/scenarios/scenario_doc_ParaBankTransferFlow.md) | **3,914 B** | **3.82 KB** | **85** | `parabank_app/functional/scenarios/scenario_doc_ParaBankTransferFlow.md` |
| **SUBTOTAL (6 files)** | **35,580 B** | **34.75 KB** | **929** | &mdash; |

### 5.2 Global Registries & Catalogs (`parabank_app/global/`)
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`navigation_locator.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/global/navigation_locator.json) | **2,257 B** | **2.20 KB** | **77** | `parabank_app/global/navigation_locator.json` |
| [`reusable_components.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/global/reusable_components.json) | **1,521 B** | **1.49 KB** | **50** | `parabank_app/global/reusable_components.json` |
| **SUBTOTAL (2 files)** | **3,778 B** | **3.69 KB** | **127** | &mdash; |

### 5.3 Locators & Configuration (`parabank_app/locators/`, `config/`)
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`slim_locator_ParaBankTransferFlow.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/locators/slim_locator_ParaBankTransferFlow.json) | **10,624 B** | **10.38 KB** | **340** | `parabank_app/locators/slim_locator_ParaBankTransferFlow.json` |
| [`test_data_extracted_ParaBankTransferFlow.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/locators/test_data_extracted_ParaBankTransferFlow.json) | **66 B** | **0.06 KB** | **5** | `parabank_app/locators/test_data_extracted_ParaBankTransferFlow.json` |
| [`alias_mapping.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/config/alias_mapping.json) | **380 B** | **0.37 KB** | **12** | `parabank_app/config/alias_mapping.json` |
| **SUBTOTAL (3 files)** | **11,070 B** | **10.81 KB** | **357** | &mdash; |

### 5.4 Test Specifications & Intermediate AST Workflows (`parabank_app/tstc/`, `workflows/`)
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`tstc_enriched_ParaBankTransferFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/tstc/tstc_enriched_ParaBankTransferFlow.md) | **14,916 B** | **14.57 KB** | **115** | `parabank_app/tstc/tstc_enriched_ParaBankTransferFlow.md` |
| [`tstc_initial_ParaBankTransferFlow.md`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/tstc/tstc_initial_ParaBankTransferFlow.md) | **9,419 B** | **9.20 KB** | **102** | `parabank_app/tstc/tstc_initial_ParaBankTransferFlow.md` |
| [`ParaBankTransferFlow.workflow.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/workflows/ParaBankTransferFlow.workflow.json) | **9,861 B** | **9.63 KB** | **207** | `parabank_app/workflows/ParaBankTransferFlow.workflow.json` |
| **SUBTOTAL (3 files)** | **34,196 B** | **33.39 KB** | **424** | &mdash; |

### 5.5 Execution Suite & Source Code (`parabank_app/src/`)
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`parabank_transfer.feature`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/features/parabank_transfer.feature) | **924 B** | **0.90 KB** | **22** | `parabank_app/src/features/parabank_transfer.feature` |
| [`tstc_enriched_ParaBankTransferFlow.feature`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/features/tstc_enriched_ParaBankTransferFlow.feature) | **1,836 B** | **1.79 KB** | **47** | `parabank_app/src/features/tstc_enriched_ParaBankTransferFlow.feature` |
| [`BasePage.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/pom/pages/BasePage.ts) | **24,097 B** | **23.53 KB** | **594** | `parabank_app/src/pom/pages/BasePage.ts` |
| [`Pages.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/pom/pages/Pages.ts) | **408 B** | **0.40 KB** | **19** | `parabank_app/src/pom/pages/Pages.ts` |
| [`ParabankPage.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/pom/pages/ParabankPage.ts) | **11,491 B** | **11.22 KB** | **228** | `parabank_app/src/pom/pages/ParabankPage.ts` |
| [`Pages_20261116_145121.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/pom/pages/bak/Pages_20261116_145121.ts) | **3,493 B** | **3.41 KB** | **125** | `parabank_app/src/pom/pages/bak/Pages_20261116_145121.ts` |
| [`ParaBankTransferFlowWorkflow.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/pom/workflows/ParaBankTransferFlowWorkflow.ts) | **4,357 B** | **4.25 KB** | **98** | `parabank_app/src/pom/workflows/ParaBankTransferFlowWorkflow.ts` |
| [`ParaBankTransferFlow.spec.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/specs/ParaBankTransferFlow.spec.ts) | **2,398 B** | **2.34 KB** | **51** | `parabank_app/src/specs/ParaBankTransferFlow.spec.ts` |
| [`generic.steps.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/steps/generic.steps.ts) | **20,802 B** | **20.31 KB** | **628** | `parabank_app/src/steps/generic.steps.ts` |
| [`hooks.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/steps/support/hooks.ts) | **7,047 B** | **6.88 KB** | **213** | `parabank_app/src/steps/support/hooks.ts` |
| [`world.ts`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/steps/support/world.ts) | **2,117 B** | **2.07 KB** | **77** | `parabank_app/src/steps/support/world.ts` |
| [`ParaBankTransferFlow_Scenario1.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/testdata/ParaBankTransferFlow_Scenario1.json) | **68 B** | **0.07 KB** | **5** | `parabank_app/src/testdata/ParaBankTransferFlow_Scenario1.json` |
| [`ParaBankTransferFlow_Scenario2.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/testdata/ParaBankTransferFlow_Scenario2.json) | **49 B** | **0.05 KB** | **4** | `parabank_app/src/testdata/ParaBankTransferFlow_Scenario2.json` |
| [`ParaBankTransferFlow_Scenario3.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/testdata/ParaBankTransferFlow_Scenario3.json) | **28 B** | **0.03 KB** | **3** | `parabank_app/src/testdata/ParaBankTransferFlow_Scenario3.json` |
| [`ParaBankTransferFlow_Scenario4.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/testdata/ParaBankTransferFlow_Scenario4.json) | **2 B** | **0.00 KB** | **1** | `parabank_app/src/testdata/ParaBankTransferFlow_Scenario4.json` |
| [`ParaBankTransferFlow_Scenario5.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/src/testdata/ParaBankTransferFlow_Scenario5.json) | **2 B** | **0.00 KB** | **1** | `parabank_app/src/testdata/ParaBankTransferFlow_Scenario5.json` |
| **SUBTOTAL (16 files)** | **79,119 B** | **77.26 KB** | **2,116** | &mdash; |

---

## 6. Core Platform Engine Pipelines (`src/*.py`)
The Python generator engine comprises 64 modules responsible for raw log parsing, inspect analysis, model generation, assertion generation, and Playwright execution.
| File Path | Size (Bytes) | Size (KB) | Line Count (LOC) | Notes / Subsystem |
| :--- | :---: | :---: | :---: | :--- |
| [`_llm_client_impl.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/_llm_client_impl.py) | **35,460 B** | **34.63 KB** | **899** | `src/_llm_client_impl.py` |
| [`codegen_to_json.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/codegen_to_json.py) | **91,926 B** | **89.77 KB** | **2,053** | `src/codegen_to_json.py` |
| [`cucumber_config_from_registry.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/cucumber_config_from_registry.py) | **8,555 B** | **8.35 KB** | **180** | `src/cucumber_config_from_registry.py` |
| [`e2e_orchestrator.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/e2e_orchestrator.py) | **57,762 B** | **56.41 KB** | **1,392** | `src/e2e_orchestrator.py` |
| [`e2e_workflow_orchestrator.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/e2e_workflow_orchestrator.py) | **25,970 B** | **25.36 KB** | **632** | `src/e2e_workflow_orchestrator.py` |
| [`embedding_client.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/embedding_client.py) | **7,238 B** | **7.07 KB** | **172** | `src/embedding_client.py` |
| [`enrich_app_flow.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/enrich_app_flow.py) | **16,610 B** | **16.22 KB** | **493** | `src/enrich_app_flow.py` |
| [`enrich_navigation_locator.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/enrich_navigation_locator.py) | **32,312 B** | **31.55 KB** | **946** | `src/enrich_navigation_locator.py` |
| [`event_parser.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/event_parser.py) | **885 B** | **0.86 KB** | **49** | `src/event_parser.py` |
| [`execution_plan_generator.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/execution_plan_generator.py) | **7,780 B** | **7.60 KB** | **275** | `src/execution_plan_generator.py` |
| [`feature_examples_backfill.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/feature_examples_backfill.py) | **9,436 B** | **9.21 KB** | **259** | `src/feature_examples_backfill.py` |
| [`filter_context.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/filter_context.py) | **38,427 B** | **37.53 KB** | **885** | `src/filter_context.py` |
| [`generate_alias_mapping.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_alias_mapping.py) | **12,961 B** | **12.66 KB** | **340** | `src/generate_alias_mapping.py` |
| [`generate_allpairs.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_allpairs.py) | **5,925 B** | **5.79 KB** | **160** | `src/generate_allpairs.py` |
| [`generate_app_flow.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_app_flow.py) | **13,162 B** | **12.85 KB** | **314** | `src/generate_app_flow.py` |
| [`generate_bindings.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_bindings.py) | **6,034 B** | **5.89 KB** | **140** | `src/generate_bindings.py` |
| [`generate_business_rules.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_business_rules.py) | **9,724 B** | **9.50 KB** | **259** | `src/generate_business_rules.py` |
| [`generate_component_registry.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_component_registry.py) | **38,547 B** | **37.64 KB** | **967** | `src/generate_component_registry.py` |
| [`generate_navigation_locator.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_navigation_locator.py) | **32,190 B** | **31.44 KB** | **944** | `src/generate_navigation_locator.py` |
| [`generate_roles.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_roles.py) | **9,798 B** | **9.57 KB** | **265** | `src/generate_roles.py` |
| [`generate_runtime_support.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_runtime_support.py) | **4,727 B** | **4.62 KB** | **138** | `src/generate_runtime_support.py` |
| [`generate_scenario_doc.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_scenario_doc.py) | **14,889 B** | **14.54 KB** | **342** | `src/generate_scenario_doc.py` |
| [`generate_screens_json.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_screens_json.py) | **12,254 B** | **11.97 KB** | **362** | `src/generate_screens_json.py` |
| [`generate_screens_ocr.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_screens_ocr.py) | **7,622 B** | **7.44 KB** | **222** | `src/generate_screens_ocr.py` |
| [`generate_ts_tc_enriched.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_ts_tc_enriched.py) | **48,216 B** | **47.09 KB** | **1,201** | `src/generate_ts_tc_enriched.py` |
| [`generate_ts_tc_initial.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_ts_tc_initial.py) | **22,658 B** | **22.13 KB** | **588** | `src/generate_ts_tc_initial.py` |
| [`generate_ui_components.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_ui_components.py) | **15,037 B** | **14.68 KB** | **338** | `src/generate_ui_components.py` |
| [`generate_utils-old.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_utils-old.py) | **20,562 B** | **20.08 KB** | **451** | `src/generate_utils-old.py` |
| [`generate_utils.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/generate_utils.py) | **20,760 B** | **20.27 KB** | **452** | `src/generate_utils.py` |
| [`gherkin_chain_builder.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/gherkin_chain_builder.py) | **5,620 B** | **5.49 KB** | **179** | `src/gherkin_chain_builder.py` |
| [`gherkin_from_tstc.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/gherkin_from_tstc.py) | **41,278 B** | **40.31 KB** | **1,049** | `src/gherkin_from_tstc.py` |
| [`gherkin_from_workflow.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/gherkin_from_workflow.py) | **17,928 B** | **17.51 KB** | **444** | `src/gherkin_from_workflow.py` |
| [`graph_builder.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/graph_builder.py) | **599 B** | **0.58 KB** | **31** | `src/graph_builder.py` |
| [`journey_extractor.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/journey_extractor.py) | **670 B** | **0.65 KB** | **30** | `src/journey_extractor.py` |
| [`llm_client.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/llm_client.py) | **3,240 B** | **3.16 KB** | **82** | `src/llm_client.py` |
| [`llm_telemetry.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/llm_telemetry.py) | **9,304 B** | **9.09 KB** | **246** | `src/llm_telemetry.py` |
| [`local_inspect.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/local_inspect.py) | **13,539 B** | **13.22 KB** | **309** | `src/local_inspect.py` |
| [`locator_utils.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/locator_utils.py) | **9,223 B** | **9.01 KB** | **223** | `src/locator_utils.py` |
| [`mcp_connector.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/mcp_connector.py) | **6,860 B** | **6.70 KB** | **181** | `src/mcp_connector.py` |
| [`mcp_to_json.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/mcp_to_json.py) | **31,024 B** | **30.30 KB** | **735** | `src/mcp_to_json.py` |
| [`merge_business_rules.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/merge_business_rules.py) | **2,737 B** | **2.67 KB** | **86** | `src/merge_business_rules.py` |
| [`merge_locators.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/merge_locators.py) | **4,586 B** | **4.48 KB** | **113** | `src/merge_locators.py` |
| [`merge_roles.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/merge_roles.py) | **4,383 B** | **4.28 KB** | **134** | `src/merge_roles.py` |
| [`orchestrator.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/orchestrator.py) | **21,009 B** | **20.52 KB** | **415** | `src/orchestrator.py` |
| [`platform_setup.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/platform_setup.py) | **4,101 B** | **4.00 KB** | **140** | `src/platform_setup.py` |
| [`pom_from_workflow.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/pom_from_workflow.py) | **22,203 B** | **21.68 KB** | **542** | `src/pom_from_workflow.py` |
| [`pom_generator.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/pom_generator.py) | **25,404 B** | **24.81 KB** | **609** | `src/pom_generator.py` |
| [`pre_check.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/pre_check.py) | **5,604 B** | **5.47 KB** | **161** | `src/pre_check.py` |
| [`preflight_validator.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/preflight_validator.py) | **12,522 B** | **12.23 KB** | **283** | `src/preflight_validator.py` |
| [`project_config.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/project_config.py) | **1,652 B** | **1.61 KB** | **54** | `src/project_config.py` |
| [`pw_spec_from_gherkin.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/pw_spec_from_gherkin.py) | **27,077 B** | **26.44 KB** | **626** | `src/pw_spec_from_gherkin.py` |
| [`raw_log_to_steps_flow.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/raw_log_to_steps_flow.py) | **25,454 B** | **24.86 KB** | **694** | `src/raw_log_to_steps_flow.py` |
| [`rawlog_data_extractor.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/rawlog_data_extractor.py) | **19,045 B** | **18.60 KB** | **530** | `src/rawlog_data_extractor.py` |
| [`rawlog_reader.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/rawlog_reader.py) | **5,217 B** | **5.09 KB** | **106** | `src/rawlog_reader.py` |
| [`retrieval.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/retrieval.py) | **13,363 B** | **13.05 KB** | **375** | `src/retrieval.py` |
| [`reuse_index.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/reuse_index.py) | **9,400 B** | **9.18 KB** | **221** | `src/reuse_index.py` |
| [`reuse_rewriter.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/reuse_rewriter.py) | **23,696 B** | **23.14 KB** | **500** | `src/reuse_rewriter.py` |
| [`runtime_config.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/runtime_config.py) | **12,753 B** | **12.45 KB** | **374** | `src/runtime_config.py` |
| [`scenario_matcher.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/scenario_matcher.py) | **2,255 B** | **2.20 KB** | **89** | `src/scenario_matcher.py` |
| [`specs_from_pom.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/specs_from_pom.py) | **10,146 B** | **9.91 KB** | **281** | `src/specs_from_pom.py` |
| [`steps_from_gherkin.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/steps_from_gherkin.py) | **22,860 B** | **22.32 KB** | **620** | `src/steps_from_gherkin.py` |
| [`test_data_utils.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/test_data_utils.py) | **8,168 B** | **7.98 KB** | **210** | `src/test_data_utils.py` |
| [`testdata_binder.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/testdata_binder.py) | **8,801 B** | **8.59 KB** | **267** | `src/testdata_binder.py` |
| [`workflow_from_tstc.py`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/src/workflow_from_tstc.py) | **35,693 B** | **34.86 KB** | **917** | `src/workflow_from_tstc.py` |
| **SUBTOTAL (64 files)** | **1,094,841 B** | **1069.18 KB** | **27,574** | &mdash; |

---

## 7. System Aggregate Summary Matrix
| Subsystem Category | Total Files | Total Size (Bytes) | Total Size (KB/MB) | Total LOC |
| :--- | :---: | :---: | :---: | :---: |
| **Recorder Infrastructure** (`codegen_with_screenshots.js`) | 2 | 105,853 B | 103.37 KB | 2,453 |
| **SauceDemo Raw Logs (JSON)** | 4 | 5,670,133 B | 5537.24 KB (5.41 MB) | 158,513 |
| **SauceDemo Screenshots (PNGs)** | 230 | 29,406,222 B | 28.04 MB | N/A |
| **SauceDemo Downstream Code & Specs** | 60 | 376,669 B | 367.84 KB | 8,928 |
| **ParaBank Raw Logs (JSON)** | 1 | 216,377 B | 211.31 KB | 7,007 |
| **ParaBank Screenshots (PNGs)** | 31 | 8,994,583 B | 8.58 MB | N/A |
| **ParaBank Downstream Code & Specs** | 30 | 163,743 B | 159.91 KB | 3,953 |
| **Core Python Engine (`src/*.py`)** | 64 | 1,094,841 B | 1069.18 KB (1.04 MB) | 27,574 |
| **GRAND TOTAL (Code + Text + Visuals)** | **422 items** | **46,028,421 B** | **43.90 MB** | **204,475 LOC** |

---

## 8. Expected Post-Optimization Benchmark Targets (Audit Goals)

When the 5 pillars are implemented in `codegen_with_screenshots.js`, the subsequent audit run will compare against these specific target thresholds:

| Target Scenario / File | Current Pre-Opt Size | Current LOC | Target Post-Opt Size | Target LOC | Target Size Reduction |
| :--- | :---: | :---: | :---: | :---: | :---: |
| [`app_json_HardcoreCheckoutFlow_v2.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/saucedemo_app/raw_logs/app_json_HardcoreCheckoutFlow_v2.json) | **458,425 B (447.68 KB)** | **14,572** | **< 60,000 B (< 58.5 KB)** | **1 (compact)** | **🔥 ~87% – 90%** |
| [`app_json_ParaBankTransferFlow.json`](file:///C:/temp/Packaged-mss-qe-scripts-generator-workflow/parabank_app/raw_logs/app_json_ParaBankTransferFlow.json) | **216,377 B (211.31 KB)** | **7,007** | **< 40,000 B (< 39.0 KB)** | **1 (compact)** | **🔥 ~82% – 85%** |
| Cumulative SauceDemo Baseline (`app_json_HardcoreCheckoutFlow.json`) | **2,834,773 B (2.70 MB)** | **78,342** | **< 60,000 B (< 58.5 KB)** | **1 (compact)** | **🔥 98.2% Cumulative Reduction** |

---

*Baseline recorded and certified by Senior SDET & Test Architecture Lead.*