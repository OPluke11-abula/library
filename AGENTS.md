# AGENTS.md — Grand Library AI 協作與知識庫維護規範

> **適用對象**：所有參與維護、擴充、修復或檢索 **Grand Library — CS & AI Knowledge Atlas** 的 AI 代理人與開發者。  
> **核心宗旨**：讓任何 AI 即使在沒有先前對話歷史的全新 Session 中，亦能精確理解專案架構、唯一真理來源與驗證門檻，並遵循標準流程安全維護知識庫，絕不破壞既有知識庫的正確性與 Git 歷史。

---

## 1. 專案目的與核心願景 (Project Purpose)

- **核心定位**：Grand Library 是 AI-first「資訊工程與人工智慧雙語知識圖書館」（CS & AI Knowledge Atlas），堅持 **Research-grade content, verifiable invariants, agent-ready structure**。
- **目標讀者**：自主 AI 代理人（Autonomous Agents）、資訊工程與人工智慧領域之研究員與學習者（透過 Markdown / Obsidian / RAG 與 CAG 工具存取）。
- **唯一真理來源與架構裁決（2026-12-26）**：
  - **知識庫（Repository Markdown Notes：`00_*` 至 `09_*` 與 `en/*`）是唯一真理來源（Single Source of Truth, SSOT）**。
  - 依 Owner 2026-12-26 裁決，本儲存庫轉為 AI-first 知識庫架構：原靜態網站呈現層（`site/`）、AI 生成 SVG 圖片資產（`assets/`）與 GitHub Pages 自動部署管線（`.github/workflows/deploy-pages.yml`、`scripts/pages_artifact_guard.py`、`tests/test_pages_artifact_guard.py`）已於獨立基礎設施批次移除。

---

## 2. 目錄架構與責任分工 (Repository Structure)

本儲存庫遵循嚴格的關注點分離原則，各目錄之責任分工如下：

```
library/
├── AGENTS.md                          # [本文件] AI 協作與知識庫維護規範 (SSOT for Agents)
├── README.md                          # 繁體中文總覽與專案入口
├── README.en.md                       # 英文入口導向（指向 en/README.md）
├── library_stage.md                   # 唯一動態交接與維護工作帳
├── 00 圖書館總覽 (Library Index).md     # 知識庫總索引入口文件
├── 00_總覽與拓樸導覽/                   # 分館 00：總覽、第一性原理與拓樸圖
├── 01_數學與理論基石/                   # 分館 01：線性代數、機率統計、凸最佳化
├── 02_計算機系統與硬體架構/             # 分館 02：GPU 體系結構、Warp 對齊、記憶體階層
├── 03_機器學習與統計學習原理/           # 分館 03：資料偏差、領域漂移、懲罰幾何
├── 04_深度學習架構與神經機制/           # 分館 04：CNN 歸納偏置、Transformer、擴散模型
├── 05_計算機視覺與高維感測/             # 分館 05：前處理質心對齊、對極幾何、物件偵測、3DGS、情節記憶
├── 06_自然語言處理與大語言模型/         # 分館 06：現代 LLM 架構、縮放定律、RAG/CAG
├── 07_強化學習與智慧代理人/             # 分館 07：LLM Agent 認知架構、雙進程神經代理
├── 08_AI系統工程與高效部署/             # 分館 08：模型校準、量化數學、低精度推論
├── 09_科研方法論與頂尖專題藍圖/         # 分館 09：MNIST 實證復盤、專題藍圖、文獻體系、撞題審查
├── en/                                # 英文對應版（目錄與檔名結構完全鏡像對稱）
│   ├── 00_overview/ ... 09_research_methodology/
│   └── README.md
├── reports/                           # 自動生成之完整性、RAG 索引與基準報告（含語料溯源雜湊）
├── scripts/
│   ├── validate_library.py            # [核心守門員] 11 項知識完整性與 DAG 拓樸驗證器
│   ├── library_rag.py                 # 混合檢索（BM25+RRF+MaxSim）、CAG 編譯器與 MCP Stdio 伺服器
│   └── benchmark_lib501_moments.py    # LIB-501 質心微基準重現腳本
├── tests/
│   ├── test_provenance_regression.py  # 語料 Canonical LF SHA-256 與 Provenance v2.0 回歸測試
│   ├── test_rag_abstention_regression.py # RAG 檢索證據門檻與拒答回歸測試
│   ├── test_cag_contract.py           # CAG 編譯器輸入契約測試
│   └── holdout_rag_benchmark.json     # 零洩漏 Holdout RAG 基準題庫
└── .github/workflows/
    └── validate.yml                   # CI 知識庫完整性與回歸測試自動驗證
```

---

## 3. 網站設計系統規範（已移除 — 2026-12-26）

> **已移除（Retired）**：依 Owner 2026-12-26 裁決，原 Astro 靜態網站呈現層（`site/`、`site/DESIGN.md`）與 `assets/` AI 生成 SVG 圖表資產已自本儲存庫移除。原網站視覺設計系統、色彩變數、UI 無 Emoji 規則與行動版面規範不再適用；知識本體以標準 Markdown、LaTeX 數學式、Mermaid 圖表、Obsidian WikiLinks 與結構化 Frontmatter 維護。

---

## 4. 命名規範 (Naming & Canonical Keys)

### 4.1 核心文章 ID
- 目前全館 33 卷核心典籍（中英雙語共 66 份檔案）皆擁有唯一的格式代號：`LIB-###`（`LIB-000` 至 `LIB-907`，含 `LIB-509`）。
- 任何與文章相關之邏輯、YAML Frontmatter、RAG/CAG 索引、DAG 依賴與規則合約（`RULE-###-##`），均以此 ID 作為 Canonical Key。

### 4.2 網站 URL 路由與網頁搜尋規範（已移除 — 2026-12-26）
> **已移除（Retired）**：原 GitHub Pages 靜態路由（`/library/zh/...`、`/library/en/...`）與前端目錄搜尋已隨 `site/` 移除。檢索改由 `scripts/library_rag.py`（CLI / MCP Stdio 混合檢索與 CAG 子圖編譯）及本地 Obsidian Vault 雙向鏈結提供。

---

## 5. 知識內容完整性規範 (Content Integrity Standards)

1. **唯一內容來源**：根目錄下的 10 個分館資料夾與 `en/` 鏡像資料夾中的 Markdown 檔案（`LIB-*.md`），是知識庫不可動搖的唯一真理來源。
2. **知識維護規範（詳見 §9）**：
   - 所有經 Owner 授權之知識新增與修訂必須維持中英雙語對稱、穩定 `LIB-###` 與 `RULE-###-##` 識別碼、雙向對稱 DAG 依賴、10 大標準證據分類標籤、合法 Python AST 與可查核參考文獻。
   - 原網站呈現層唯讀規則與 Astro／KaTeX／Mermaid 網頁建置渲染規則（含 `site/DESIGN.md`、`site/src/data/mermaid-cache/`）已隨 2026-12-26 網站移除而廢止。
3. **Markdown / LaTeX / 編碼品質守則**：
   - 所有現行 Markdown 檔案嚴禁包含非法 C0 控制字元（含 Tab 字元）或已被驗證器封禁之舊版狀態字串。
   - 所有內部雙括號 WikiLinks 與相對 Markdown 連結皆須指向真實存在之目標檔案，並由 `scripts/validate_library.py` 強制檢查。
   - 所有 `LIB-*.md` 內之 Python 程式碼區塊須通過 `ast.parse()` 語法驗證並維持中英雙語實作對稱。

---

## 6. DAG 拓樸依賴與學習路徑規範 (DAG Topology & Learning Paths)

1. **數學級嚴謹的直接 DAG 拓樸邊 (Strict Direct DAG Edge Invariant)**：
   - 任何相鄰依賴 `A ──► B` 必須具備雙向宣告直接依賴：
     - 條件一：節點 B 的 Frontmatter `prerequisites` 與內文導覽明確宣告 A。
     - 條件二：節點 A 的 Frontmatter `successors` 與內文導覽明確宣告 B。
     - 條件三：節點 A 與 B 的 `LIB-###` ID 與雙語 Markdown 來源檔均真實存在，且全圖維持嚴格有向無環（無循環、無不對稱邊）。
   - 學習路徑導航與全館拓樸圖以 `LIB-000`（中英雙語）為準。
2. **網站學習路徑頁面元件規範（已移除 — 2026-12-26）**：
   - 原 `site/` 學習路徑網頁方向卡與折疊全景 SVG 元件規範已隨網站移除而廢止。

---

## 7. 新增網站頁面標準作業流程（已移除 — 2026-12-26）

> **已移除（Retired）**：依 Owner 2026-12-26 裁決，原 Astro 靜態網站原始碼（`site/`）與 GitHub Pages 部署管線（`.github/workflows/deploy-pages.yml`）已移除，不再維護網站頁面擴充流程與示意範本。知識庫內容擴充與維護流程請遵循 `library_stage.md` §7.8 與本文件 §8、§9。

---

## 8. 驗證與測試規則 (Validation Rules)

在完成任何知識庫、文件或基礎設施修改後，必須依實際變更範圍執行以下關卡驗證：

1. **原始知識庫 11 項完整性驗證器**：
   ```bash
   python scripts/validate_library.py
   ```
   - 預期結果：回報 `ALL 11 INTEGRITY INVARIANTS PASSED!`（現行 33 卷／66 雙語檔／137 條不變量、0 錯誤、0 斷鏈、DAG 無環無不對稱）。
   - 注意：`validate_library.py` 執行時會寫入本地 `reports/library_integrity.json`；若本次為純文件或基礎設施 PR（未變更任何 `LIB-*.md` 語料），提交前須避免產生與其餘兩份報告不一致的衍生報告差異。
2. **核心自動化回歸測試套件**（與 `.github/workflows/validate.yml` 一致）：
   ```bash
   python -m unittest tests/test_provenance_regression.py tests/test_rag_abstention_regression.py tests/test_cag_contract.py
   ```
   - 預期結果：全數測試 `PASS`（涵蓋 Provenance v2.0 與 Canonical LF SHA-256、RAG 檢索證據門檻與拒答回歸、CAG 編譯器輸入契約）。
3. **語料變更附加驗證**（僅當修改 `LIB-*.md` 語料或 `scripts/library_rag.py` 時）：
   - 於乾淨已提交語料狀態下依 `library_stage.md` §7.8 重建三份報告（`reports/library_integrity.json`、`reports/library_rag_index.json`、`reports/library_rag_benchmark.json`），核對 `corpus_sha256` 與 `clean_committed_corpus`，並執行雙套件 RAG 基準與受影響雙語代表查詢。
4. **已移除之網站驗證關卡（2026-12-26）**：
   - 原 `site/` 相關驗證（`npm run verify-paths`、`npm run render-mermaid`、`npm run build` 75 頁 HTML、Playwright `npm test`、視覺截圖與 `tests/test_pages_artifact_guard.py`）已隨網站與 Pages workflow 移除而廢止。

---

## 9. 安全守則與 Git 操作邊界 (Safety & Git Gate)

- **嚴禁破壞性操作**：
  - 禁止執行 `git reset --hard`、`git clean -fd`、`git checkout -f`。
  - 禁止執行未經授權的 Force Push 或覆蓋他人工作區。
- **授權與範圍（Owner Authorization）**：
  - Owner（Luke）已授權 D-project 的 Library 維護職責涵蓋全庫知識內容、架構、RAG、文件與 Agent 規範；既有授權見 [D-project Owner 決策來源](https://github.com/OPluke11-abula/D-project/blob/4986da56dc60979575593f3967583a0214278fd8/vault/decisions/owner_decisions_20261124.md) 第 21 項及 [STATE](https://github.com/OPluke11-abula/D-project/blob/4986da56dc60979575593f3967583a0214278fd8/vault/STATE.md) 的 `library_maintenance: FULL_SCOPE_AUTHORIZED`。2026-12-09 Owner 明確批准更新 Library，2026-12-26 Owner 進一步裁決採 AI-first 架構並於獨立基礎設施批次移除靜態網站與 AI 圖片資產。本規則適用於持有該有效授權的維護代理人，不將授權擴張至其他代理人、無關專案或第三方。
  - **知識維護與基礎設施維護分離**：在已授權知識維護任務中可修正、擴充及新增核心筆記（`00_*` 至 `09_*`、`en/*`）、索引、檢索與相關驗證工具；基礎設施與 CI/工作流變更應以獨立 PR 交付，不與核心科學內容混雜提交。
  - **科研品質**：具實質決策影響的知識需核對原始來源、版本、數學推導、適用條件、反證與不確定性，區分原作者報告、已驗證事實、推論與未驗證假說。Library 不取代 D-project 現行 STATE 或原始科學證據；專案私有通信、受限資料、憑證與未證實假說不得當作通用知識公開。保留穩定 LIB ID、雙語一致性、索引、雙向 DAG 依賴、來源與必要的版本追溯。
  - **驗證**：知識與基礎設施變更依實際影響執行 §8 驗證關卡（`python scripts/validate_library.py` 及適用 `unittest` 套件），檢查雙語、引用、數學、拓樸、溯源與索引一致性，不以舊測試代替新變更的必要測試。無法執行的驗證須標記 NOT_RUN/BLOCKED 並揭露影響；不得降低原有品質門檻。
- **Git Delivery Gate**：
  - 持有 Owner 明確或適用既有授權者，可在授權範圍內進行普通可逆維護的 `git add`、commit、push、PR 與合併，不需要為相同已授權交付反覆請示。先核對最新權威 revision、限定變更範圍、保留他人工作、完成適用驗證，以可審查分支／PR 交付並核對合併後遠端內容；不繞過分支保護或必要檢查。
  - 無適用授權、重大架構／方向變更超出既有維護範圍、破壞性操作、付費或外部承諾時，停止受影響部分並取得 Owner 明確批准。資料、科學實驗、算力及對外通信仍受各自授權約束。
  - 回報實際修改、驗證證據、未測範圍、限制與遠端交付結果；不得因有授權而宣稱未執行的工作已完成。
- **真實性承諾**：
  - 所有測試狀態（`PASS` / `FAIL` / `PARTIAL` / `NOT_RUN`）必須基於終端機命令的真實輸出，嚴禁任何模擬造假。
