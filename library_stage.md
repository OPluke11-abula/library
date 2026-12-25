# 圖書館專案任務與進度交接報告 (Library Stage & Handoff Document)

> **文檔名稱**: `library_stage.md`  
> **更新時間**: 2026-12-26  
> **當前交接基準 HEAD**: 動態查詢遠端 `main`；語料來源提交與雜湊另見 `reports/library_integrity.json`（不等同 repository HEAD）  
> **專案狀態**: 33 卷雙語完備（共 66 個核心雙語檔案），137 條決策合約不變量（100% 合約等級對稱與 Chunk 級權威映射），拓樸 DAG、雙套件 RAG 基準測試（16 題 Golden + 32 題零洩漏 Holdout）與 11 項自動化檢驗全數通過；依 Owner 2026-12-26 裁決於獨立基礎設施批次移除靜態網站（`site/`）、AI 圖片（`assets/`）與 GitHub Pages 自動部署管線，採 AI-first 知識庫架構（詳見 §7.27）。

---

## 🏛️ 一、專案拓樸與雙儲存庫環境 (Dual-Vault Topology)

本知識庫採用雙倉鏡像拓樸；同步須以當前實測 HEAD 及乾淨工作樹證明，不能僅由拓樸推定：

1. **本機主要開發倉**：
   - 路徑：`d:\GitHub\library`
   - Git 主工作區，連線至遠端：`https://github.com/OPluke11-abula/library.git`，主幹分支 `main`。
2. **OneDrive Obsidian 主庫**：
   - 路徑：`C:\Users\luke2\OneDrive\文件\Obsidian Vault\圖書館`
   - 使用者日常閱讀、筆記雙向鏈接與視覺化圖譜之主庫。
3. **強制零漂移協定 (Zero-Drift Synchronization Rule)**：
   - PR 合併後，於具本機存取權限的環境分別核對兩庫的 remote、branch、工作樹與 HEAD。確認兩庫均在 `main`、工作樹乾淨且沒有本地獨有提交後，以 `git fetch origin`、`git merge --ff-only origin/main` 同步；任一步失敗即停止該庫同步並保留本地變更。
   - 同步後比較兩庫及遠端 `main` 的 HEAD；三者相同且工作樹乾淨才可標記 PASS。禁止為達成同步而 force-push、`reset --hard`、`clean` 或覆蓋他人工作。無本機存取時標記 BLOCKED/UNVERIFIED，保留義務。

---

## 🧭 二、當前知識庫基準狀態與結構會計 (Baseline Accounting)

### 2.1 客觀已驗證狀態 (System Verified Ground Truth)
以下為本知識庫經自動化驗證腳本 (`validate_library.py` 11 項嚴格檢查) 與 CI 嚴格把關之客觀技術指標：
- **版本溯源與基準區隔（不硬編碼流動 HEAD）**：
  - **Historical Snapshot Commit**：`07b3ca273791ccc90d9de20f8251b7a875f047aa`（僅為早期 28 卷階段歷史基準快照，非現行 33 卷版本）。
  - **Current Repository HEAD**：執行驗證或建置當下之工作樹頂端（動態由 `git rev-parse HEAD` 取得，不於本交接文件硬編碼以免後續提交失效；執行 Benchmark 時另記錄於 `reports/library_rag_benchmark.json` 之 `benchmark_execution_commit_sha`）。
  - **Corpus Source Commit**：最後一次修改 `LIB-*.md` 知識本體的 Commit SHA（由 `git log -n 1 --pretty=format:%H -- :(glob)**/LIB-*.md` 取得；CI 設定 `fetch-depth: 0` 保留完整歷史，若處於 Shallow Boundary 或無法存取 Git 歷史則誠實標記 `UNKNOWN` 而絕不以未驗證 `HEAD` 冒充，固定記錄於三份報告之 `corpus_source_commit_sha`，同時以 `corpus_working_tree_dirty` 與 `+dirty` 後綴阻絕未提交狀態冒充已提交版）。
  - **Deterministic Corpus SHA-256 (Canonical LF Rule)**：以跨平台一致的 Canonical LF 規則計算全庫 66 份 `LIB-*.md` 語料雜湊——依 `(LIB-###, zh/en)` 排序讀取各檔原始位元組、僅於雜湊輸入緩衝區將 CRLF (`\r\n`) 正規化為 LF (`\n`)（不改寫磁碟原始檔案），再連同 POSIX 相對路徑與 `\n` 分隔符計算 SHA-256 並寫入 `reports/library_integrity.json`、`reports/library_rag_index.json` 與 `reports/library_rag_benchmark.json` 之 `corpus_sha256` 欄位供即時雜湊比對（確保 Windows CRLF 與 Linux LF 檢出得到相同雜湊，不於此檔硬編碼特定 SHA-256 值）。
- **雙庫同步狀態**：2026-12-09 遠端 PR #41 已合併；本機開發倉與 OneDrive Obsidian 主庫的當前 HEAD 及乾淨狀態未能查證，零漂移同步 `BLOCKED / UNVERIFIED`（見 §7 LG-02）。歷史成功紀錄不構成現時證據。
- **卷冊總數與結構對稱**：33 卷（繁體中文 33 卷，英文對齊 33 卷，共 66 份主體文件），已通過自動化檢查所覆蓋之 Call Number、狀態有效性、內文拓樸導航、證據標籤、規則等級與程式語法等門檻；不代表所有科學敘述、外部來源及雙語實質內容已逐項驗證。2026-12-10 全館盤點另發現 module/category、更新日期及引用可追溯性缺口（§7.5）。
- **決策合約不變量**：精確維持 137 條 `RULE-xxx-xx` 不變量，ID、合約等級（Contract Level）通過中英雙語一致性檢查（0 重複、0 缺失、0 等級漂移）；量化閾值之科學適用性及逐條語義一致性仍需人工查核。
- **DAG 拓樸結構**：嚴格有向無環圖，Kahn 演算法拓樸排序與內文 `前置依賴`/`後續節點` 100% 驗證通過，零循環、零孤島、零失效鏈接。
- **自動化驗證保證**：執行 `python scripts/validate_library.py`（涵蓋 11 項檢查，含強制內文導航、證據分類學覆蓋、文獻引證完整性與 AST 語法）每次實際執行並確認 Exit Code 為 `0` 才能宣稱通過。
- **基礎設施與呈現層狀態（2026-12-26）**：已依 Owner 裁決於獨立基礎設施批次移除靜態網站（`site/`，42 檔）、AI 圖片資產（`assets/`，5 張 SVG）、`.github/workflows/deploy-pages.yml`、`scripts/pages_artifact_guard.py` 與 `tests/test_pages_artifact_guard.py`；現行 CI（`.github/workflows/validate.yml`）保留 Provenance v2.0、RAG 拒答回歸、CAG 輸入契約與 11 項完整性驗證。

### 2.2 交接文件聲明與元指引 (Handover Document Declarations)
本文件（`library_stage.md`）作為首席圖書館管理員之跨階段交接藍圖，負責記錄專案演進脈絡、里程碑會計、規範合約與後續維護指引。交接聲明本身隨版本演進持續維護，不影響核心知識庫卷冊之不可變合約。

### 📚 現行 33 卷清單與對齊結構
| 索書號 | 中文卷名 | 英文卷名 (Agent EN) | 核心範疇 |
| :--- | :--- | :--- | :--- |
| **LIB-000** | 圖書館總覽與拓樸導覽系統 | Grand Library Index & Navigator | 全庫 DAG 拓樸、決策樹、三大學習路徑 |
| **LIB-001** | 深度學習第一性原理先修精要 | Deep Learning First Principles | 六大基石：幾何、活化、Loss、反向傳播、優化器、歸納偏置 |
| **LIB-101** | 線性代數與高維幾何變換本質 | Linear Algebra & High-Dimensional Geometry | 矩陣分解、奇異值分解 (SVD)、特徵空間投影 |
| **LIB-102** | 機率統計、資訊理論與變分推論基石 | Probability, Information Theory & Variational Inference | 夏農熵、前向/反向 KL 散度、ELBO 與重參數化、Online Softmax |
| **LIB-104** | 凸最佳化理論與一階二階梯度幾何 | Convex Optimization & Gradient Descent | Lipschitz 平滑度、Hessian 條件數、動量動態 |
| **LIB-203** | 計算機體系結構與硬體對齊 | Computer Architecture & Hardware-Aware Deep Learning | 記憶體階層、CUDA Warp 分歧、Tensor Core GEMM、Roofline |
| **LIB-301** | 資料分佈偏差與空間權重懲罰幾何 | Dataset Bias, Domain Shift & Spatial Penalties | 協變量漂移、OOD 泛化界、文化筆畫偏差、空間權重 |
| **LIB-401** | CNN 理論必然性與歸納偏置 | DNN Spatial Limits & CNN Inductive Bias | 全連接維度災難、局部感受野、平移等變性 |
| **LIB-405** | 注意力機制與 Transformer 革命 | Attention Mechanism & Transformer Revolution | 縮放點積注意力、RoPE 旋轉位置編碼、FlashAttention |
| **LIB-406** | 擴散 SDE、流匹配與 DiT 革命 | Generative Frontiers - SDE Diffusion to Flow Matching | 分數匹配、最佳傳輸流匹配 (OT Flow Matching)、DiT 縮放 |
| **LIB-407** | 指令影像編輯與內容保持 | Fine-Grained Instruction Image Editing | 潛空間反轉、跨注意力調控、自注意力特徵鎖定 |
| **LIB-408** | 情境感知物件生成與光照融合 | Context-Aware Object Generation & Compositing | 深度估計、球諧函數 (SH) 光照、接觸陰影合成 |
| **LIB-501** | CV 前處理規範與質心定位演算法 | CV Preprocessing & Center of Mass Alignment | 邊界框安全截斷、墨跡動差質心、Bunch TTA 增強 |
| **LIB-502** | 相機射影幾何、對極幾何與運動結構恢復 | Camera Projective Geometry, Epipolar Geometry & SfM | 針孔投影、$\mathrm{SO}(3)/\mathrm{SE}(3)$ 李代數、EWA 透視雅可比 $\mathbf{J}$、Hartley 八點法、舒爾補 BA |
| **LIB-503** | 現代物件偵測架構、定位不確定性與遮擋校準 | Modern Object Detection, Localization & Occlusion Reliability | RT-DETR、D-FINE FDR、DEIM、NWD 微目標、LaECE、Two-Step Conformal (Mondrian) |
| **LIB-504** | 3D 高斯潑濺 (3DGS) 理論與光柵化 | 3D Gaussian Splatting Theory & Rasterization | 連續輻射場離散化、3D 高斯投影、GPU Tile 光柵化 |
| **LIB-505** | 開放詞彙 3DGS 與語意場景圖 | Open-Vocabulary 3DGS & Semantic Retrieval | 2D 語意蒸餾、跨視角共識、場景圖查詢 |
| **LIB-506** | LLM 驅動之 3DGS 導航與問答 | LLM-Grounded 3D Scene QA & Navigation | ConceptGraphs、空間 ReAct 推論迴圈、具身導覽 |
| **LIB-507** | 少視角 3DGS 幾何可靠性、單目深度先驗與局部仿射校正邊界 | Sparse-View 3DGS Geometry, Depth Priors & Reliability | AffineGS 逆視差局部仿射、In Depth We Trust、DepthGS、P1/P2/P3 姿態協議、非可辨識界 |
| **LIB-508** | 高斯最佳化理論、MCMC 稠密化、表面不變量與快速收斂 | Gaussian Optimization, Densification, Surface Fidelity & Fast Iteration | AbsGS、3DGS-MCMC、Taming-3DGS、DashGaussian、First-Hit 表面界與鏡面解耦 |
| **LIB-509** | 第一人稱情節記憶與視覺查詢定位 | Egocentric Episodic Memory & Visual Query Localization | OVQ2D 任務定義、ESOM 串流物件記憶、Ego4D Episodic Memory、Oracle 瓶頸歸因與位置語意契約 |
| **LIB-602** | 現代大語言模型架構解剖與縮放定律 | Modern LLM Architecture & Scaling Laws | Chinchilla 定律、Decoder-Only、RMSNorm、SwiGLU、GQA、稀疏 MoE |
| **LIB-603** | 密集檢索、檢索增強生成 (RAG) 與緩存增強生成 (CAG) 系統架構 | Dense Retrieval, RAG & Cache-Augmented Generation Architecture | InfoNCE 互資訊下界、Bi-Encoder vs Cross-Encoder、BM25+RRF、ColBERT MaxSim、GraphRAG 拓樸展開、RAG vs CAG |
| **LIB-703** | 大模型代理人認知架構與推論協議 | LLM Agent Cognitive Architecture & Protocols | ReAct 思考迴圈、結構化工具模式、動態規劃 |
| **LIB-704** | 雙進程神經代理人 (Jev & CUA-S1) | Dual-Process Neural Agent S1-Jev & Reflex CUA-S1 | S1 非自迴歸型態決策引擎、位元組級反射模型、信心門控 |
| **LIB-801** | 模型校準、不確定性估計與過度自信 | Model Calibration & Uncertainty Estimation | ECE、溫度縮放 (Temperature Scaling)、共形預測、可靠度圖 |
| **LIB-802** | 模型量化理論與低精度推論架構 | Quantization Mathematics & Low-Precision Inference | 仿射量化、AWQ 激活感知、INT4/FP8 Tensor Core GEMM |
| **LIB-901** | 經典專案實證復盤：生產級 MNIST | Classic Project Post-Mortem - Production MNIST | 探索式腳本至工程級流水線重構、架構消融 |
| **LIB-903** | 專題基石藍圖與學術推甄演進 | Capstone Blueprint & Academic Research Evolution | 國科會大專生計畫書結構、研究演進樹、頂大推甄戰略 |
| **LIB-904** | 學術科研文獻體系與前沿研究對齊 | Academic Research Corpus & Literature Synthesis | 文獻檢索方法論、指標對齊、真實性核查矩陣 |
| **LIB-905** | 前沿視覺與具身多模態五大專題藍圖 | Frontier Vision & Multimodal Capstone Blueprints | 五大專題系統架構、消融實驗矩陣、國科會經費規劃 |
| **LIB-906** | 對話質疑下的選擇性認知修訂基準 | LLM Conversational Epistemic Revision | 諂媚性 (Sycophancy) 對抗、信念修訂、認知覆寫決策樹 |
| **LIB-907** | 科研缺口發掘、方法層級撞題審查與低算力先導選題方法論 | Research Gap Discovery, Novelty Collision & Topic Selection | Pass 1–4 15 欄審查、三維撞題、P0–G3 閘門、算力非淘汰原則 |

---

## 📈 三、近期重大進度里程碑 (Recent Milestones)

### 1. 全庫科研誠信閉環 (Scientific Integrity Closure Pass)
- 修正硬體微架構數值、界定共形預測邊際覆蓋率。
- 校準文獻會議標註（郭 et al. 2017 發表於 ICML 2017 PMLR）。
- 嚴格界定標準證據標籤，維持全庫科研嚴謹性。

### 2. 深度學習第一性原理與 GPU 系統優化 (PR #1: `bea6398`)
- **GPU SFU 運算優化**：`torch.rsqrt(x)` 取代 `1 / torch.sqrt(x)`，消減多餘 Memory I/O。
- **Pointwise 編譯器融合**：`@torch.compile` 將乘法與截斷融合成單一 Kernel。
- **Loss 梯度特性**：解析為何採用 `-log(P)`（交叉熵）而非 `1 - P`，揭示錯誤懲罰梯度的動態特性。
- **Pre-Norm 架構優勢**：殘差流 (Residual Stream) 梯度直達性與數值穩定性。
- **In-place 原地操作**：`add_`、`mul_` 省去中間張量分配的記憶體優化機制。

### 3. 對話質疑下選擇性認知修訂基準入庫 (PR #2: `8070471`)
- 正式撰寫並納入 **LIB-906** 中英文完整卷冊。
- 對稱掛載前置節點 `[LIB-602, LIB-801, LIB-904]` 與後續關聯。
- 全庫總導覽 `LIB-000`、總覽索引與 `README` 雙語完整對齊。
- 順利通過驗證並完成雙庫零漂移同步（HEAD SHA：`8070471`）。

### 4. 首席管理員交接藍圖文檔建立 (PR #3: `4d38c7d`)
- 正式建立全庫交接治理總綱 `library_stage.md`。
- 完整盤點 25 卷冊架構、84 條決策合約不變量與雙庫零漂移協定。
- 確立交接基準 HEAD 為 `4d38c7dc511e2f1e2e8a1fcedc13da42bbbfd243`。

### 5. 科研精確度校準、Taxonomy 規範化、CI 升級與文獻差距矩陣 (PR #4: `58ba0c7`)
- **P0 科研精確度校準 (Scientific Accuracy Calibration)**：
  - `LIB-001`：界定 Softplus Logit 嚴格凸性範疇；釐清單層 GLM 參數凸性與多層神經網路非凸 Loss Landscape 之界線；說明線性可分資料之發散條件；澄清輸出層代數梯度相消性（$\frac{\partial \mathcal{L}}{\partial z} = P - y$）與 MSE 飽和高原之本質差異。
  - `LIB-203`：移除未經引證之「效能下降 40%」經驗宣稱，改以微架構 Predication Masking 及 Shared Memory Padding 幾何機制深度論證；將記憶體頻寬減半嚴格標註為 Memory-Bound 邊界條件下的理論上限；標準化標籤（`[DERIVATION]`, `[FACT]`, `[HEURISTIC]`）。
  - `LIB-501`：補足 NumPy 與 Python Loop 微基準測試之具體環境條件（x86-64, 單線程, Python 3.11, $28 \times 28$ 陣列）；標準化標籤（`[DESIGN_DECISION]`, `[SAFETY_BOUND]`）。
- **P1 文檔一致性維護 (Documentation Consistency)**：
  - `en/09_research_methodology/LIB-906`：修復損毀之 LaTeX 時間上下文變數（`$\tau_t$`）。
  - 全面收斂非標準標籤，確保 Evidence Taxonomy 嚴格符合 10 種標準標籤定義。
- **P2 基礎設施維護 (Infrastructure Maintenance)**：
  - 升級 `.github/workflows/validate.yml` 至 `actions/checkout@v7` 與 `actions/setup-python@v7`，徹底消除 GitHub Actions Runner Node 20 棄用告警（CI 通過且 0 告警）。

### 6. 原始文獻核實、可重現微基準測試與防碰撞審計狀態校準 (PR #6)
- **P0: LIB-906 原始文獻深度核實與狀態校準 (Primary Literature Verification)**：
  - 逐一校驗核對 Section 12.1 全部 10 篇關鍵文獻之真實出版會議、arXiv ID 與 OpenReview 索引（包括 Cheng et al. ELEPHANT arXiv:2505.02878 / ICLR 2026, Dhuliawala et al. CoVe Findings of ACL 2024 `2024.findings-acl.212`, Hong et al. SYCON-Bench Findings of EMNLP 2025 arXiv:2410.05353, Laban et al. FlipFlop Salesforce 2023 arXiv:2311.08596, AGM-Bench ICLR 2026 OpenReview `h1m1YmpHVx`, SoBA Benchmark 2026, 以及 Selective Epistemic Resistance 假說），全面替換原先引證不符之出版條目。
  - 恪守科研誠信守則：「未完成受控消融實驗前，不得宣告 Novelty Audit 已結束」，將審計狀態校準為「原始文獻核實進行中 `[SAFETY_BOUND]`」，堅決禁止於消融實驗前過早宣告新穎性或完結審計。
- **P0: LIB-501 微基準測試與實證數據標註 (Reproducible Benchmark & Empirical Evidence)**：
  - 新增可重現基準腳本 `scripts/benchmark_lib501_moments.py`，測量 x86-64 單線程環境下 $28 \times 28$ 影像之墨跡動差質心計算耗時。
  - 以實測數據（Python 走訪 NumPy: ~0.13ms–0.46ms；原生 List: ~0.06ms–0.09ms；NumPy SIMD: ~0.007ms–0.02ms，加速比 ~10x–25x，標記為 `[EMPIRICAL_RESULT]`）全面取代未受控之理想化宣稱（1.5ms, 0.02ms, 75x）。

### 7. 正弦位置編碼幾何推導與無正規化 Transformer DyT 入庫 (PR #7: `c0970ae`)
- **P0: LIB-405 正弦位置編碼 (Sinusoidal PE) 與損失曲面平滑化閉環**：
  - 補足 Vaswani et al. (NeurIPS 2017) 經典加性正弦位置編碼的第一性原理推導，以多進位制頻率衰減詮釋角速度設計（$\omega_i = 10000^{-2i/d}$）。
  - 嚴密以和差化積三角恆等式證明子空間內積之相對平移不變性（$\langle PE_t^{(i)}, PE_{t+k}^{(i)} \rangle = \cos(\omega_i k)$），並剖析加性注入交叉項污染如何催生乘性正交 RoPE 之演進。
  - 納入 Li et al. (NeurIPS 2018) 殘差連線對高維損失曲面之凸化定理（Loss Landscape Convexification），防禦梯度破碎。
- **P0: LIB-602 Meta FAIR DyT (Dynamic Tanh, CVPR 2025) 微架構與 Roofline 分析**：
  - 納入 Zhu, He, LeCun, Liu et al. (*Transformers without Normalization*, CVPR 2025) 突破性成果。
  - 剖析 LayerNorm (2 次 reduction)、RMSNorm (1 次 reduction 仰賴 Warp Shuffle `__shfl_down_sync`) 到 DyT (0 次 reduction，純逐點 SFU 運算）的微架構躍進。
  - 論證 DyT 實現與 GEMM epilogue 之 100% 融合及顯存頻寬（HBM）瓶頸解放，提供 PyTorch 參考實作與標準文獻引用。
- **P1: 文檔一致性與標準標籤收斂**：
  - 清理殘留之非規範標籤，嚴格恪守全庫 10 大標準證據分類學。

### 8. 輸入輸出權重綁定 (Weight Tying) 架構與參數量化 (PR #8: `94d0d32`)
- **P0: LIB-602 權重綁定幾何直觀與記憶體壓縮**：
  - 基於 Press & Wolf (2017) 經典文獻，正式補足 Weight Tying（Token Embedding = LM Head，即 $W_{\text{out}} = W_{\text{emb}}^T$）架構設定。
  - 提出幾何層面之點積相似度空間（Dot-Product Similarity）詮釋，跳脫「分類器權重」思維。
  - 量化參數壓縮比（如 GPT-2 Small 省下 $\sim 20\%$ 總參數量），並針對大語言模型（如 LLaMA 3 70B）論述 Untie 取捨（Expressivity Trade-off）。

---

### 9. 滾動時域模型預測控制 (MPC) 與 GPU 批次路徑積分 (MPPI) 入庫 (PR #10: `7502380`)
- **P0: LIB-506 機器人控制理論 vs. 教學簡化模型 6 大維度對比**：
  - 嚴格界定 State（全位姿、速度、關節狀態）、Dynamics（明確取樣週期 $\Delta t$）、Trajectory（Markov 遞迴前向推進）、Cost（狀態跟隨、控制能量、終端 Lyapunov 代價）、Constraints（致動器飽和與摩擦錐接觸條件）、Optimization（數值/採樣連續最佳化）之本質差異。
- **P0: 生產級向量化控制器實作**：
  - 納入 `BatchedMPPIController`，支援 CUDA 批次前向 Rollout、3DGS 幾何障礙物勢能場阻尼懲罰與時域滑動熱啟動（Warm-start Shifting）。
- **P1: 雙語對稱與規範引證**：
  - 中英雙語完全對齊，補足 Williams et al. (T-RO 2017) 與 Rawlings et al. (2017) 經典控制權威引證。

### 10. 全庫深度審查與 P0 數學代碼修復、P1 中英雙語合約與內文 DAG 全面對齊 (PR #12: `fbb2404`)
- **P0: 核心演算法與科學精確度修復**：
  - `LIB-406`（ZH & EN）：修正 `AdaLNZeroBlock` 與 `OptimalTransportFlowMatchingTrainer` 忽略時間變數 $t$ 之重大缺陷，補齊正弦時間嵌入（Sinusoidal Timestep Embedding）與條件組合 $c_{\text{joint}} = c + \text{MLP}(t)$，使流匹配真正學習時變速度場 $v_\theta(x_t, t)$。
  - `LIB-506`（ZH & EN）：將 `BatchedMPPIController` 由純 CPU NumPy 全面升級為原生 PyTorch GPU 張量實現（`torch.Tensor` 支援 `cuda`/`cpu`），補齊李亞普諾夫終端代價 $\Phi(x_H)$、MPPI 重要性採樣交叉項 $\lambda u_{t-1, \tau}^\top \Sigma_\epsilon^{-1} \epsilon_{k, \tau}$ 與顯式加速度硬約束 `a_max`。
  - `LIB-407`（ZH & EN）：消除 `RULE-407-03`（原寫 20 步）與正文 Section 3.2（50 步）之 DDIM 反演步數矛盾，統一為 $N_{\text{inv}} \ge 50$ 步。
- **P1: 中英雙語實作對稱、合約等級對齊與拓樸導航同步**：
  - 為 `LIB-407 EN`、`LIB-408 EN`、`LIB-505 EN`、`LIB-703 EN` 補齊缺失的 Python 核心架構實作區塊，並將 `LIB-000 EN` 總覽由 24 卷更新為 25 卷（納入 `LIB-906`）。
  - 修復 `LIB-104 EN`、`LIB-401 EN`、`LIB-802 EN` 因控制字元轉義造成的 LaTeX 語法損毀（`\nabla`、`\rfloor`、`\neq`）。
  - 全面校準 84 條 `RULE-xxx-xx` 的中英合約等級（Contract Level）與量化決策閾值，同步 16 卷內文 `前置依賴`/`後續節點` 與 YAML Frontmatter DAG，並將複合斜線標籤全數收斂至 10 大標準證據標籤。

### 11. P2 自動化驗證器升級至 11 項嚴格檢查 (PR #13: `fa71307`)
- **P2: `scripts/validate_library.py` 擴充 Checks 8–11**：
  - **Check 8**：驗證全部 `RULE-xxx-xx` 均定義合法之合約等級，且中英雙語等級 100% 一致。
  - **Check 9**：驗證內文導覽區塊（`前置依賴`/`後續節點`/`Prerequisites`/`Successors`）與 YAML Frontmatter DAG 100% 對齊。
  - **Check 10**：強制執行 10 大標準證據分類學（Canonical Evidence Taxonomy），攔截自創或斜線複合標籤。
  - **Check 11**：使用 Python `ast.parse()` 對全庫所有 Python 程式碼區塊進行語法解析驗證，並強制檢驗中英雙語程式碼區塊對稱性。

### 12. Phase 3 英文高密度標準化與 Phase 4 過渡基礎專卷擴建 (PR #15: `164d648`, PR #16: `c88d828`)
- **P0: 新增兩大核心過渡基礎專卷（`LIB-102` 與 `LIB-502`）與 `LIB-906` 不變量形式化**：
  - **`LIB-102`（機率統計、資訊理論與變分推論基石，`RULE-102-01..03`）**：完整推導夏農熵、交叉熵分解、Gibbs 非負不等式嚴格證明、前向（Mode-Covering）與反向（Mode-Seeking）KL 散度幾何偏置、變分證據下界（ELBO）與重參數化技巧（Reparameterization Trick）、Fisher 資訊矩陣與自然梯度，以及 GPU SFU `F.log_softmax` 融合算子與 Online Softmax 單趟暫存器歸約。
  - **`LIB-502`（相機射影幾何、對極幾何與運動結構恢復，`RULE-502-01..03`）**：完整推導針孔透視投影、$\mathrm{SO}(3)/\mathrm{SE}(3)$ 李群與李代數指數映射、連結 3DGS（`LIB-504`）之 EWA 局部仿射透視雅可比矩陣 $\mathbf{J}$、對極幾何本質/基礎矩陣與 Hartley 各向同性正規化八點法（含 Eckart-Young 秩-2 流形投影），以及非線性光束法平差（Bundle Adjustment）之 $3 \times 3$ 分塊對角舒爾補（Schur Complement）消元。
  - **`LIB-906`（ZH & EN）**：正式定義 `RULE-906-01..03` 三條認知修訂不變量與第 18 節權威參考文獻，全庫擴展至 **27 卷雙語典籍（54 份主體文件）** 與 **93 條正式決策不變量**。
- **P1: 全庫拓樸圖譜優化與 `Agent EN` 高密度標準化**：
  - 解除不自然的 `LIB-401 (CNN) -> LIB-405 (Transformer)` 硬性耦合；建立 `LIB-101 -> LIB-102 -> LIB-301/406/602/801` 與 `LIB-501 -> LIB-502 -> LIB-408/504` 由淺入深之過渡鏈路，54 份檔案之 YAML 與內文導覽 100% 雙向同步。
  - 為全部 27 份 `Agent EN` 英文卷補齊內文拓樸導覽、標準證據分類標籤、`Systems & Hardware Alignment` 硬體微架構對齊章節與 `Canonical & Peer-Reviewed References` 權威文獻引證。

### 13. P2 驗證器完整性強制門檻升級 (PR #17: `5cd9488`)
- **P2: `scripts/validate_library.py` 強化完整性覆蓋檢查**：
  - 強制要求 `LIB-001` 至 `LIB-906` 所有中英文卷必須顯式宣告內文 `前置依賴`/`後續節點` 與 `Prerequisites`/`Successors`（禁止缺失跳過）。
  - 強制要求每一份中英文卷正文至少包含 1 個以上標準證據標籤（攔截 0 標籤卷冊）。
  - 將 `LIB-903` 納入 Python 區塊雙語對稱強制檢驗，並強制要求全部 56 份中英文卷具備參考文獻（References / Literature）章節。

### 14. 密集檢索與 RAG/CAG 系統架構專卷 (`LIB-603`) 入庫、MoE/LPU 硬體經濟學與 LLM Wiki 認知編譯對齊
- **P0: 新增 `LIB-603`（密集檢索、RAG 與 CAG 系統架構，`RULE-603-01..03`）**：
  - 推導對比學習 InfoNCE 損失與互資訊變分下界 $I(Q; K^+) \ge \log(N) - \mathcal{L}_{\mathrm{InfoNCE}}$、非對稱雙編碼器 MIPS 與交叉編碼器重排序複雜度、結構化 Metadata 解耦，以及 RAG 與長上下文預計算 KV-Cache（CAG）之顯存預算與路由邊界。
- **P0: 擴充 `LIB-602`、`LIB-802`、`LIB-703` 與 `LIB-906`**：
  - `LIB-602`：補足稀疏混合專家模型（Sparse MoE）活躍參數 $N_{\mathrm{active}}$ 與總容量 $N_{\mathrm{total}}$ 解耦公式，以及獨立 GPU HBM、Unified Memory SoC 與確定性片上 SRAM LPU（Groq）之推論頻寬分析。
  - `LIB-802`：補足端側部署 W4A16 顯存容量閉式解 $\mathrm{VRAM}_{\mathrm{total}} = N_{\mathrm{params}}(b_w/8 + (b_{\mathrm{scale}}+b_{\mathrm{zp}})/(8g)) + \mathrm{Mem}_{\mathrm{KV}} + \mathrm{Mem}_{\mathrm{act/ctx}}$。
  - `LIB-703`：納入 Karpathy「LLM Wiki」結構化知識編譯範式（`raw/` $\to$ `wiki/` + `index.md` + 自動化 Linter）與 `provider:model` 統一路由協議。
  - `LIB-906`：補充 H-CoT 思維鏈劫持攻擊（Kuo et al., 2025, arXiv:2502.12893）與 `Claim Ledger` 外部檢索證據之結構化 Metadata 溯源規範。

### 15. 莊啟宏教授視覺與深度學習課程對齊：經典 CNN 骨幹演進、二次病態曲面軌跡、非零中心梯度與早停回滾合約（100 條不變量里程碑）
- **P0: 方案 A — 擴充 `LIB-401`（CNN 骨幹演進與時序序列張量秩守恆，`RULE-401-04`）**：
  - 推導 Sobel 一階差分先驗、VGG 雙/三層 $3 \times 3$ 卷積因式分解（參數量削減 $44.9\%$）、GoogLeNet/Inception $1 \times 1$ 逐點卷積瓶頸（$9.68\times$ MACs 壓縮證明）與 `GlobalAvgPool2D` 取代全連結分類頭（消除 $74.5\%$ 冗餘參數），以及 `Conv1D` vs. 多層堆疊 `RNN` 非終端層 `return_sequences=True` 三階張量秩 $[B, T, D_h]$ 守恆定理。
- **P0: 方案 B — 擴充 `LIB-104`（病態二次曲面軌跡基準與 AdaGrad 早衰證明，`RULE-104-04`）**：
  - 以 $f(x,y) = 0.5x^2 + 2.5y^2$（$\kappa = 5, L = 5$）定量推導 SGD 跨壁震盪、Momentum 正負抵消、AdaGrad 二階單調累加 $G_t = \sum g_\tau^2$ 引發有效學習率 $\eta/\sqrt{G_t} \to 0$ 早衰停滯，以及 RMSprop/Adam 指數移動平均（EMA）遺忘視窗與偏差修正機制。
- **P0: 方案 C — 擴充 `LIB-001`（Sigmoid 非零中心化鋸齒動態、單調性凸性迷思勘誤與 `from_logits=True` 數值穩定性，`RULE-001-05`）**：
  - 嚴密證明非零中心化激活輸出 $a_i > 0$ 如何迫使下游權重梯度 $\frac{\partial \mathcal{L}}{\partial w_i} = \delta \cdot a_i$ 全同號並受限於全正/全負象限（Zig-Zagging Dynamics）；勘誤「單調激活函數保證網路損失為凸函數」之入門迷思；補充 `from_logits=True` 融合 Log-Sum-Exp 防下溢公式與 ROC 曲線門檻掃描 / Wilcoxon-Mann-Whitney AUC 統計等價性。
- **P0: 方案 D — 擴充 `LIB-301` 與 `LIB-501`（$L_1/L_2$ 權重衰減、`EarlyStopping` 狀態回滾與單張影像防除零標準化，`RULE-301-04`）**：
  - 在 `LIB-301` 推導網路深度容量對雙月流形決策邊界曲率之影響、$L_2$ 比例收縮 $(1-\eta\alpha)W$ vs. $L_1$ 次梯度 $\text{sign}(W)$ 稀疏化，並建立 `EarlyStopping(restore_best_weights=True)` 狀態回滾不變量；在 `LIB-501` 增補 `per_image_standardization` 分母防除零安全下界 $\sigma_{\text{adj}} = \max(\sigma_I, 1/\sqrt{N})$ 與兩階段過採樣隨機裁切（`Resize 247` $\to$ `RandomCrop 227`）。全庫正式達成 **28 卷雙語典籍、100 條決策合約不變量**里程碑。

### 16. 混合檢索倒數排名融合 (Hybrid BM25+RRF)、ColBERT 多向量延遲交互與 DAG 拓樸感知圖檢索升級（101 條不變量）
- **P0: 擴充 `LIB-603`（Okapi BM25、RRF 倒數排名融合、ColBERT MaxSim 與 DAG 拓樸子圖展開，`RULE-603-04`）**：
  - 推導稀疏詞彙檢索（Okapi BM25 飽和詞頻與長度正規化）與密集向量之無參數倒數排名融合（Reciprocal Rank Fusion, RRF, $k_0 = 60$，Cormack et al., SIGIR 2009），解決精確索書號與規則代號漏召回問題。
  - 推導 ColBERT 多向量延遲交互（Late Interaction MaxSim 算子 $S(q,d) = \sum_{i} \max_{j} \langle \mathbf{e}_{q,i}, \mathbf{e}_{d,j} \rangle$，Khattab & Zaharia, SIGIR 2020）、父子階層切塊與 1-Hop DAG 先修不變量展開，以及 RAGAS 三元評估體系（Es et al., EACL 2024），並新增 `[RULE-603-04]`（`PERFORMANCE_CRITICAL`）。
- **P0: 擴充 `LIB-703` 與 `LIB-906`（Agentic GraphRAG 路由與檢索證據分類學門控）**：
  - 於 `LIB-703` 建立三階段 Agentic GraphRAG 檢索協議（Child-Chunk RRF $\to$ Parent Section & 1-Hop DAG 先修展開 $\to$ CAG 拓樸子圖預載入）；於 `LIB-906` 將全庫 10 種標準證據標籤綁定至 `Claim Ledger` 證據仲裁器之抗諂媚認知優先序權重。

### 17. CPython 及早求值 (`[]` List) vs. 惰性求值 (`()` Generator) 記憶體實證核實與防耗盡合約（102 條不變量）
- **P0: 擴充 `LIB-203`（CPython `PyListObject`/`PyLongObject` 裝箱開銷 vs. `PyGenObject` 狀態機實證，`RULE-203-05`）**：
  - 於 Python 3.13.15 (64-bit) 實測核實 $N = 10^6$ 筆 `[x + 1 for x in range(1_000_000)]`（指標陣列 `8.06 MB` + 百萬個 28-byte `PyLongObject` 裝箱物件，`tracemalloc` 峰值 `40,440,544 Bytes` $\approx 38.57\text{ MB}$）對比 `(x + 1 for x in range(1_000_000))`（`PyGenObject` 固定 `200 Bytes`，`sum(g)` 串流峰值僅 `1,232 Bytes`，記憶體壓降 $32,825\times$）。
  - 釐清三大工程邊界（單次迭代器 `StopIteration` 耗盡陷阱、直譯器逐元素分派 vs. 未裝箱 SIMD/GPU 向量化算子、隨機索引與蓄水池洗牌限制），並新增 `[RULE-203-05]`（`RESOURCE_CONSTRAINT`）。

### 18. Agentic Design Patterns、兩階段工具接地、MCP/A2A 雙層協定與張量廣播/序列化工程閉環（103 條不變量）
- **P0: 擴充 `LIB-703` 與 `LIB-602`（整合 `08教AI做事的方法.pdf` 核心工程與理論，`RULE-703-05`）**：
  - 於 `LIB-703` 建立 `AI Agent = AI Model + Harness` 五階工程演進（Prompt $\to$ Context $\to$ Harness $\to$ Loop $\to$ Graph Engineering）、Andrew Ng 四大 Agentic Design Patterns（Reflection 異構雙模型審稿、Tool Use 兩階段確定性函數呼叫與 JSON Schema 接地、Planning、Multiagent PM 協作）、Anthropic **MCP**（垂直 Agent-to-Tool）vs. Google **A2A**（水平 Agent-to-Agent）正交協定拓樸，以及 Karpathy Vibe Coding 與生產級工程護欄邊界，並新增 `RULE-703-05`（`BOUNDARY_GUARD`）。
  - 於 `LIB-602` 補入 Pre-train $\to$ SFT $\to$ Post-train RL 三階段訓練目標函數、DeepSeek-R1 `<think>...</think>` 推論時計算（Test-Time Compute）動態分配與垂直領域思維蒸餾，以及預訓練「知識壓縮障礙」對比 RL 長程稀疏獎勵信用分配瓶頸。
- **P0: 擴充 `LIB-203` 與 `LIB-901`（整合莊啟宏教授 CV 教材 Ch3–Ch5 張量廣播、階數代數與模型序列化三層光譜）**：
  - 於 `LIB-203` 推導零拷貝廣播視圖（`stride = 0` 記憶體位址映射）、保階（`concat`/`split`）vs. 升降階（`stack`/`unstack`）張量代數，以及 `int16`/`uint8` 二補數溢位截斷防護；於 `LIB-901` 補入模型持久化三層光譜（`save_weights`/`state_dict` vs. `.h5` `compile=False` vs. 跨語言 `SavedModel`/ONNX）。

### 19. Engineering & RAG Quality Audit 全面加固（演算法正名、公平消融實驗、24 題零洩漏 Holdout 測試集、決定性溯源與 MCP 協定容錯）
- **P0.1 演算法描述對齊與切塊/合約映射修復 (`scripts/library_rag.py`)**：
  - 明確區分非神經網路之輕量近似演算法（256 維 MD5 特徵雜湊 Signed Random Projection、字元 2/3-gram MaxSim 重排序）與預訓練神經網路模型，移除死變數 `prefix_salt`，放寬 MaxSim 截斷上限至 512 tokens。
  - 新增 `split_markdown_preserving_fences` 保護程式碼區塊不被 `##`/`###` 註解截斷，並以 `ast.parse` 實質提取 Python 區塊之類別與函式符號（`ast_symbols`）。
  - 採兩階段權威合約等級回填，修復 24 處跨規則引用 Chunk 的 `contract_levels` 誤標（全庫 911 Chunks 達成 0 誤差）。
- **P0.2 消融實驗公平性修復與 24 題獨立 Holdout 基準 (`tests/holdout_rag_benchmark.json`)**：
  - 移除 `run_golden_benchmark()` 中僅針對 `hybrid_rrf` 注入整館 Rules 的不公平邏輯，將 `exact_rule_recall_at_5`（Chunk 級）與 `volume_invariant_recall_at_5`（館藏級）在所有檢索模式下一視同仁計算，並新增去重 `mrr_at_5`、`ndcg_at_5`、`chunk_rule_mrr_at_5` 與 `p95_latency_ms`。
  - 建立 `tests/holdout_rag_benchmark.json`（24 題，0% Rule/Volume ID 洩漏，涵蓋自然語言、同義改寫、跨館多跳、錯誤前提糾正、庫外拒答 `low_confidence_abstain` 與中英跨語言檢索 6 大維度）。
- **P0.3 & P2 版本溯源與 MCP Stdio Server 協定加固 (`scripts/validate_library.py`, `scripts/library_rag.py`)**：
  - 於 `reports/library_integrity.json`、`reports/library_rag_index.json` 與 `reports/library_rag_benchmark.json` 統一記錄 `git_commit_sha` 與決定性 `corpus_sha256`，並將動態 `build_latency_ms` 自索引檔移除以避免弄髒工作區。
  - 加固 `run_mcp_stdio_server()`，完整支援 JSON-RPC 2.0 錯誤碼（`-32700`, `-32600`, `-32601`, `-32602`）、參數邊界驗證、`isError: true` 例外捕捉與新增 `library_lookup_rule` 工具。

### 20. 主機端 I/O 緩衝階層（User-Space `io.BufferedWriter` vs. OS Kernel Syscall、`isatty()` 行緩衝/區塊緩衝切換與 `flush=True` 合約，`104` 條不變量）
- **P0: 擴充 `LIB-203`（CPython 三層標準輸出堆疊、`isatty()` 非互動管線區塊緩衝與 `RULE-203-06`）**：
  - 嚴格釐清 `print(..., flush=True)` / `sys.stdout.flush()` 排空的是 **Python 使用者空間緩衝區**（`io.TextIOWrapper` $\to$ `io.BufferedWriter`，透過 `write()` 系統呼叫送入 OS Kernel TTY/Pipe 緩衝區），而非繞過作業系統核心緩衝（持久化至實體磁碟需 `os.fsync(fd)`）。
  - 剖析互動式終端機（`isatty() == True`，預設行緩衝 Line-Buffered，省略 `\n` 之進度條需 `flush=True`）與非互動背景訓練/子進程管線（`isatty() == False`，自動切換為 $4\text{--}8\text{ KB}$ 區塊緩衝 Block-Buffered，連 `\n` 亦被滯留而引發訓練日誌空白或 JSON-RPC/MCP Stdio 雙向管線死鎖）之底層機制，新增實證函式 `verify_stdio_buffering_and_flush()` 與 `[RULE-203-06]`（`SAFETY_CRITICAL`）。

### 21. 三大 Agentic Design Patterns（Planning、Reflection、Tool Use）全面實裝至 `scripts/library_rag.py`
- **P2: Planning（跨館多跳子查詢拆解 `decompose_multihop_subqueries` 與雙向 1-Hop DAG 子圖展開）**：
  - 針對複合/跨館問題自動拆解子查詢並依 Token 長度比例加權融合至 RRF（`k0=60`），同時展開 1-Hop `dag_prerequisite_invariants` 與 `dag_successor_invariants`，並實作「多槽位主卷合約保底機制（Multi-Slot Volume Actionable Contract Slot Guarantee）」。
- **P2: Reflection（低信心自省二階段重寫檢索 Self-Reflective Corrective RAG）**：
  - 當第一輪檢索信心度偏低（`confidence_score < 0.35` 或 `low_confidence_abstain == True`）時，自動觸發雙語橋接詞彙擴展重寫（`reflect_rewrite=True`），僅在第二輪信心度顯著提升且解除拒答門檻時採納結果。
- **P2: Tool Use（MCP Stdio Server 擴充第 4 項確定性工具 `library_verify_integrity` 與雙向 UTF-8 管線加固）**：
  - 於 `run_mcp_stdio_server()` 新增 `library_verify_integrity` 工具（即時驗證 28 卷、108 條不變量、DAG 無環性與 `corpus_sha256` 溯源），並補齊 `sys.stdin.reconfigure(encoding="utf-8")`。
  - 雙套件基準測試結果：16 題 Golden Suite 達成 `Recall@1 = 100%`、`Recall@5 = 100%`、`Exact Rule Recall@5 = 100%`；24 題零洩漏 Holdout Suite 達成 `Recall@1 = 95.0%`、`Recall@5 = 100.0%`、`MRR@5 = 0.9750`、`NDCG@5 = 0.9815`、`Exact Rule Recall@5 = 95.0%`、`Multi-Hop Subgraph Recall@5 = 100.0%`、`Abstain Accuracy = 100.0%`。

### 22. 蔡炎龍教授 TAICA L09–L10（Harness 六元組與 Loop/Graph 控制流）、四大 Colab 專題實證與 `time.perf_counter()` 單調計時器入庫（108 條不變量）
- **P0: 擴充 `LIB-203`（`time.time()` NTP 漂移陷阱 vs. `time.perf_counter()` 硬體單調計數器與 GPU 非同步測速協議，`RULE-203-07`）**：
  - 推導 POSIX `CLOCK_REALTIME` 可調整牆上時鐘與硬體 Invariant TSC / `CLOCK_MONOTONIC` / `QueryPerformanceCounter` 之單調性差異（PEP 418），建立預熱（Warm-up）+ `torch.cuda.synchronize()` 屏障同步 + 多輪中位數測速協議，新增 `verify_monotonic_timer_and_benchmark()` 與 `[RULE-203-07]`（`SAFETY_CRITICAL`）。
- **P0: 擴充 `LIB-703`（Harness 六大工作裝備、Loop 五要素、Graph 節點最小權限隔離、無狀態 API 視窗截斷與雙重審查狀態機，`RULE-703-06` & `RULE-703-07`）**：
  - 納入蔡炎龍教授 TAICA L09–L10 之完整 Harness 六元組、好老闆交辦三要素、Work Agent vs. Code Agent 對照、`AGENTS.md` 12,000 字元上限拆解原則與 LLM Wiki 先 8–10 題結構化訪談協議。
  - 建立 `Prompt -> Loop -> Graph` 控制流圖論演進（含 Loop 獨立對話審查與硬上限剎車、Graph 節點最小權限讀寫隔離與定向退回邊）、Colab 2 *TraceBack Detective* 無狀態 API $\mathcal{O}(T^2) \to \mathcal{O}(T)$ 滑動視窗截斷，以及 Colab 4 *English Mistake Coach* 四階段雙重審查（Double-Review Reflection）Fail-Closed 狀態機，新增 `[RULE-703-06]`（`SAFETY_CRITICAL`）與 `[RULE-703-07]`（`BOUNDARY_GUARD`）。
- **P0: 擴充 `LIB-401`、`LIB-603` 與 `LIB-901`（CIFAR-10 八模型消融、Gaussian Guide 3DGS RAG 實證與 Gradio `474.5s` 佇列延遲拆解，`RULE-401-05`）**：
  - 於 `LIB-401` 收錄 Colab 1 八組 CIFAR-10 CNN 30-Epoch 實證數據（Q1 6 層 `74.96%` 峰值 vs. 9 層 `74.14%` 過擬合反彈；Q2 $1\times 1$ 瓶頸削減 `37.43%` MACs 但在 $16\times 16$ 特徵圖上 GPU 中位數延遲 `1.080 ms` vs. `1.083 ms` 持平之 Roofline 解剖；Q3 Mini-Inception 削減 `82.24%` 模組參數與 `BatchNorm + Dropout` 方差偏移失諧），新增 `[RULE-401-05]`（`OPTIMIZATION_HEURISTIC`）。
  - 於 `LIB-603` 補入 Colab 3 `RAG01 -> rag-data.zip -> RAG02` 離線知識包封裝契約、16 題 3DGS 檢索消融（`BM25 MRR@3=1.0000` vs. `Hybrid RRF 0.9375` vs. `Dense 0.9271`）與「已引用 (`Cited`) vs. 僅檢索 (`Retrieved Only`)」雙態標記；於 `LIB-901` 補入 Gradio `474.5s` 佇列阻塞事件之分段延遲拆解與 Reviewer Mode 凍結證據快照模式。全庫正式推進至 **108 條決策合約不變量**。

### 23. `D-project` 專題科研突破整合：論文級實證方法論、少視角 3DGS 可靠性與 Active 3D-RAG（114 條不變量）
- **P0: 擴充 `LIB-903` 與 `LIB-904`（寫出高品質頂會／SCI 論文之科研方法論與誠信基礎設施，`RULE-903-05`, `RULE-903-06`, `RULE-904-05`）**：
  - 於 `LIB-903` 匯入 `System Carrier / Paper Kernel` 解耦與 `T / P / N / C` 非序列相依治理架構、國科會正式四表件（`C801–C804` + 第 16 點第 4 款 $\ge 6\text{h}$ AREE 倫理完訓）、**21 欄研究協定與 `Claim-to-Evidence` 六元組追溯矩陣**（嚴格隔離 `AUTHOR_REPORTED`、`REPRODUCED_BY_TEAM` 與 `NOT_RUN / UNVERIFIED`）、**獨立實驗分析單位與防偽重複（Scene-level Paired Cluster Bootstrap）**、雙典範資料集切分防漏（Per-Scene NVS vs. Cross-Scene Disjoint）、防 HARKing 與負面結果保留、資料授權邊界（`Publicly Accessible != Redistributable`）、臺灣《人體研究法》四路徑 IRB/REC 分流，以及 `CRediT (ANSI/NISO Z39.104-2022)` 與學會獨立之生成式 AI 揭露政策（ACM 2026 vs. NeurIPS 2026 vs. IEEE/CVF）。
  - 於 `LIB-904` 匯入三維方法層級撞題審查矩陣（`Task / Mechanism / Evaluation` Collision Audit vs. Nearest Prior Work $\to$ `CLEAR_GAP` / `PARTIAL_OVERLAP` / `DIRECT_COLLISION`）、五大科學防線（含 **Representation Substitution Test 表徵替換檢驗** 與 `Zero-Shot Association != Physical Affordance`）以及 **Failure-First Hard Gates (`P0 -> G1 -> G2 -> G3 -> N`)**。
- **P0: 擴充 `LIB-504`、`LIB-505`、`LIB-506` 與 `LIB-905`（3DGS 少視角幾何可靠性、L1–L8 查詢階梯與 Active 3D-RAG 核心，`RULE-504-04`, `RULE-505-04`, `RULE-506-04`）**：
  - 於 `LIB-504` 匯入 `D-project` T-01 少視角固定 RGB 3DGS 之單目深度先驗仿射歧義與防誤信邊界、參數不唯一 $\neq$ 幾何錯誤之解耦、三分級姿態協定（`P1 Precomputed` / `P2 Train-Only SfM` / `P3 Pose-Perturbed`）與 2026 先行文獻（AffineGS, In Depth We Trust, DepthGS）。
  - 於 `LIB-505` 與 `LIB-506` 匯入 2024–2026 前沿文獻盤點（OpenGaussian, 3DAffordSplat, GenSplat, ReLaGS, SplatTalk, POp-GS, CoV, GLMap）、`L1–L8` 八級查詢階梯、純 Python 可執行 **3D 高斯協方差法向量與淨空支撐體積門控 (`extract_smallest_eigenvector_3x3` / $\Phi_{\mathrm{geom}} \cdot \Psi_{\mathrm{free}}$) + `L8` 校準拒答**，以及 **兩階段高斯 $\alpha$-穿透率主動視角求解器 (`optimize_active_viewpoint_two_stage`)** 與 `RAGAS-3D` 評測規範；並同步更新 `LIB-905` 真實算力校準與演進邊界。全庫正式推進至 **114 條決策合約不變量**。

### 24. P1 科研擴館升級：補齊現代物件偵測、少視角深度先驗、3DGS 表面／最佳化理論與低算力選題方法論（32 卷 / 64 檔 / 130 條不變量）
- **新增四卷雙語核心典籍（8 個鏡像 `.md` 檔案，+16 條合約規則 `RULE-503/507/508/907-01..04`）**：
  - `LIB-503`：涵蓋 NMS-free DETR 譜系（`RT-DETR`、`D-FINE FDR/GO-LSD`、`DEIM/DEIMv2`、`RF-DETR`）、官方 `Peterande/D-FINE` 推論預設丟棄 `pred_corners` 之 Hook 限制、2D Box 遮擋偵測與 Amodal 分割邊界隔離、`NWD/RFLA/DQ-DETR` 微目標理論，以及 `LaECE / Timans / Ries (COPA 2026 OD-CP)` 共形區間（明確區分 `Marginal` vs. `Occlusion-Conditional / Mondrian` 覆蓋率與 FN 漏檢邊界）。
  - `LIB-507`：系統彙整 `AffineGS` 官方實作驗證（梯度範數比非負場 + `guidedFilter(d_mono, radius=600)` + `P1` 預設全域 COLMAP）、`In Depth We Trust`（DIM + GAL）、`DepthGS`（深度差自適應法向正則）、`GDoFS / CoR-GS / DropGaussian / Sparse2DGS / StereoGS`，並建立 `P1/P2/P3` 姿態協議與參數不可辨識性 vs. 真實幾何誤差分離檢驗（不因預期算力先驗淘汰再現性查證）。
  - `LIB-508`：收錄 `AbsGS / Pixel-GS / Revising Densification`、`3DGS-MCMC`、`Taming-3DGS`、`DashGaussian`、`Birth-Death 3DGS`、`Provable Pruning via Coresets`、`EDGS`；精確對照 ECCV 2026 *When 3DGS Recovers Real Surfaces*（人工合成高頻視差看板失效 vs. 真實世界拍攝設定維持表面一致性之雙面實證）與既存鏡面/反光幾何解耦先行文獻（`Ref-GS`、`Spec-Gaussian`、`EnvGS`、`PGSR`、`RaDe-GS`）及 `StopThePop`。
  - `LIB-907`：沉澱通用型 Pass 1–4 + 15 欄一手撞題矩陣、Representation Substitution Test、Failure-First 門檻遞進（`P0 -> G1 -> G2 -> G3 -> Novelty Gate`）、嚴格區分 `AUTHOR_REPORTED / TEAM_ESTIMATE / REPRODUCED_BY_TEAM / NOT_RUN`，嚴禁未實跑實驗標記為實測過關。
- **系統與網站同步升級（Eliminate Hardcoding）**：
  - 全數完成 13 卷雙向 DAG 依賴接線、`LIB-504` §6 與 `LIB-905` §5 一手 DOI/arXiv 補齊、`LIB-903`/`LIB-905` 歷史 RTX 4090 目標配置 vs 受限硬體基線顯式區隔。
  - 靜態網站（`site/`）重構消除元件內 `28 / 56 / 65` 硬編碼，升級至動態計算 **32 卷 / 64 雙語典籍 / 73 頁** 並擴充 RAG 雙語橋接詞與 Holdout 評估題庫。全庫正式推進至 **130 條決策合約不變量**。

---

## 🛡️ 四、核心規範與系統不變量約束 (System Invariants)

新接手的 Agent 必須無條件嚴格遵守以下六大規範：

1. **雙庫零漂移協定 (Zero-Drift Synchronization Rule)**：
   每次合併後依 §一非破壞性協定核對並同步本機開發倉與 OneDrive Obsidian 主庫；無存取權或有本地變更即標 BLOCKED 並保留義務，不能假定同步。
2. **標準證據分類學 (Canonical Evidence Taxonomy)**：
   僅允許使用標準證據標籤，嚴禁自創非規範標籤：
   - `[FACT]`：有可驗證事實或官方文件支持。
   - `[DERIVATION]`：數學公式或幾何邏輯推導。
   - `[LITERATURE_RESULT]`：同行評審頂級會議文獻發表之結論。
   - `[EMPIRICAL_RESULT]`：倉內本機可重現之實驗數據。
   - `[HEURISTIC]`：工程實務經驗法則。
   - `[DESIGN_DECISION]`：架構設計權衡決策。
   - `[TARGET]`：系統效能目標值。
   - `[SAFETY_BOUND]`：防禦性工程邊界與數值保護截斷。
   - `[HYPOTHESIS]`：待驗證之科研假設。
   - `[OPEN_QUESTION]`：目前學術界或工程界未解之公開問題。
3. **嚴格無環有向圖 (Strict DAG Topology)**：
   前置節點（`prerequisites`）與後續節點（`successors`）必須雙向對稱更新，禁止產生循環或孤立節點。
4. **雙語對稱性 (Bilingual Parity)**：
   繁體中文卷與英文卷必須維持元數據（Call Number、Status、Prerequisites、Successors、Invariants Count）與實質內容完全對齊。
5. **Git 與 PR 合併生命週期**：
   變更需建立功能分支 -> 執行單元與拓樸驗證 -> Commit (Conventional Commits) -> Push -> PR -> 通過適用檢查後合併 -> 遠端讀回 -> 雙庫非破壞性 fast-forward 同步及 HEAD 核對。
6. **四大工作維度與解耦治理原則 (Four-Tier Governance & Decoupling Principles)**：
   依據知識庫長期維護規範，後續工作嚴格劃分為四大優先級與治理維度，並遵循解耦原則：
   - **P0: 科研精確度 (Scientific Accuracy)**：第一性原理驗證、凸性與幾何極限、硬體微架構邊界條件。優先於任何文檔排版或格式修飾。
   - **P1: 文檔一致性 (Documentation Consistency)**：標準證據分類學（嚴格 10 種標籤，杜絕自創複合標籤）、中英雙語對稱性、符號與 LaTeX 語法一致性。
   - **P2: 基礎設施維護 (Infrastructure Maintenance)**：CI/CD Workflow、驗證腳本、依賴升級。**嚴格解耦原則**：基礎設施修改必須獨立成專門 PR 提交與審查，嚴禁與核心科學內容修改混雜提交。
   - **Research Milestone: 8–15 篇前沿文獻矩陣與防碰撞審計 (Novelty Collision Audit)**：新方法提出必須涵蓋同領域最新文獻比對。**科研誠信守則**：實驗驗證前所有方法與效果一律標註為 `Proposed / Hypothesized / Expected`，嚴禁在缺乏實證數據前宣稱新穎性或效能優勢。

---

## 🛠️ 五、Agent 技能調度手冊 (Skills Usage Guide)

新接手之 Agent 應依據任務特性主動調用對應技能工具：

- **`verification-before-completion`**：在向使用者宣告任務完成、或提交 PR 前，必須實際運行驗證命令確認結果。
- **`systematic-debugging`**：遇到測試失敗、腳本報錯或拓樸異常時，遵循系統化除錯流程（Reproduce -> Hypothesize -> Verify -> Fix）。
- **`codebase-recon` / `codegraph`**：進行新卷冊掛載、符號引用追蹤與跨檔案依賴探勘時使用。
- **`agent-team` / `dispatching-parallel-agents`**：當有 3 個以上獨立卷冊需並行撰寫或審查時調度。
- **`research` / `fact-check`**：涉及外部論文、會議出處、演算法數學公式查證時調用，杜絕幻覺與未受控宣稱。
- **`unslop` / `unslop-commit`**：編寫技術文檔與 Commit Message 時，剔除 AI 行話與空洞贅字，維持嚴謹科研工程風格。

---

## 📋 六、後續維護與研發待辦清單 (Future Roadmap)

1. **新主題候選擴充**：
   - 評估是否擴充多模態具身智慧（Embodied AI）或推論時計算（Test-Time Compute / Reasoning Tokens）專卷。
2. **消融實驗重現環境建置**：
   - 針對 LIB-901、LIB-905、LIB-906 中的基準實驗，評估建立自動化測試與消融驗證腳本。
3. **日常維護**：
   - 每次開啟新 Thread，第一步必須執行初始化自檢，確保環境處於最新 `main` 分支 HEAD，工作區乾淨無漂移。

---

## 七、增量維護工作帳（Library GEN 1.0，2026-12-09）

本節延續本文件的維護紀錄功能，不另設第二份動態主帳。以下為本輪新增追蹤 ID；尚未完成全部歷史義務比對，不能視為全局接任或全局結案。既有 §六 roadmap 及其他有效歷史義務仍保留。D-project 私有研究原件、通信及內部決策不公開於本庫；具體私有來源版本留在 Owner/Paper 的交付紀錄，不能以此公開工作帳替代其權威 STATE。

| ID | 優先級／影響範圍 | 現況與證據 | 完成／重開條件 |
| --- | --- | --- | --- |
| LG-01 | P0 全庫庫存、來源與歷史義務 | PARTIAL；32 卷／64 檔 frontmatter、來源連結計數、DAG、規則與語料雜湊結構盤點完成；科學主張逐項原件核對及歷史義務收斂仍 PARTIAL，具體待辦見 §7.5。 | 完成所需 metadata 與舊義務核對，記錄不可讀原件及影響。 |
| LG-02 | P0 LIB-502 雙目可識別性、度量與不確定性 | REMOTE_DELIVERED / LOCAL_SYNC_BLOCKED；PR #41、合併提交 `1dc4b0029433a0be21016e966b7823e6aa062a35`；證據見下。 | 遠端交付已核對；2026-12-10 Pages workflow 及公開 HTTP 抽查 PASS；雙庫同步仍 BLOCKED。科學內容僅在新證據、重大錯誤或需求變動時重開。 |
| LG-03 | P0 LIB-101/102/104 等可觀測性、可識別性 | PARTIAL；已合併 PR #43 補入 LIB-101 任務可識別性、零空間與條件數適用邊界；PR #50 候選補入已知 LTI 有限窗可觀測性、統計可識別性、Fisher 正則條件、輪廓似然與實際估計（正式交付見 PR 驗證）；其他動力、非線性及跨域應用仍依具體需求核對。 | 來源核對、形式定義、反例、雙語及必要檢索驗證。 |
| LG-04 | P0 LIB-301/503/801 等目標量、獨立真值與評估 | PARTIAL；已合併 PR #43 補入 LIB-102；已合併 PR #44 補入 LIB-301/801 目標量、獨立參考、表示限制、量測溯源、公差及選擇性風險。 已合併 PR #49 補入共同評估支援集與觀測至決策風險。完整歷史義務及其他卷冊適用性仍待核對。 | 可追溯方法、反例、統計與工程適用邊界，雙語及必要驗證。 |
| LG-05 | P0 LIB-903/904/905/907 科研方法、歷史案例 | PARTIAL；已合併 PR #46 定向修正 CRediT、效能／隱私保證與歷史 3DGS 案例；LIB-907 既有不得以算力任意淘汰研究主題規則保留。全面文獻及其餘歷史案例逐項核對仍待辦。 | 查核來源與當時適用條件；不得以歷史案例當現行決策。 |
| LG-06 | P0 LIB-603／RAG/CAG 時效與檢索 | PARTIAL；既有雙套件基準未退步、LIB-502 定向查詢 4/4、LIB-101/102 定向查詢 6/6 rank 1；PR #44 已合併，八項定向查詢通過、拒答回歸修復；20 組 CAG 合法請求與 4 組不合法請求已重現，已合併 PR #45 修復輸入契約；`snapshot_date` 取自 created 且未進序列化索引，未證實排序缺陷。實際模型 KV cache 未執行。 | 核對 metadata 下游、CAG 與代表查詢；證實缺陷才最小修復。 |
| LG-07 | P0 單一持久工作帳 | BASELINE_REGISTER_RECONCILED；原始 §六三項 roadmap 與 LG-01–08 已逐項保留及映射，見 §7.7；尚非歷史全局閉合。 | 本文件為唯一 Library 動態工作帳；保留歷史未核範圍及逐項狀態，不另造副本。新世代依同一指定版本獨立對帳。 |
| LG-08 | P1 雙目、點雲配準、遙測、小物件、資訊損失 | PARTIAL；已合併 PR #44 補入固定分組一標籤之零一錯誤下界（非 mIoU 或通用架構下界）；其餘按可重用價值與證據排序，無需硬湊新卷。 | 按個別受影響知識完成來源、雙語、驗證與交付。 |

### 7.1 LIB-502 首批交付證據

- 知識：理想校正雙目 `Z=fB/d` 之成立條件、尺度不可識別與純旋轉退化、一階協方差傳播、深度誤差隨距離增加的解析範例，以及獨立度量參考的限制。非科學實驗，未宣稱新穎性。
- 原始來源（查核日 2026-12-09）：[OpenCV 3.4.11 Depth Map from Stereo Images](https://docs.opencv.org/3.4.11/dd/d53/tutorial_py_depthmap.html)；[NIST TN 1297 Appendix A](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty)。
- [PR #41](https://github.com/OPluke11-abula/library/pull/41)：兩份雙語典籍與三份生成報告。候選 tree `130331b8fd70a4585428092d71afa22f22214f8c` 與合併 tree 完全一致；語料來源提交 `39927b21cc6aa8f097cf453bb62d633b87d7784a`，Canonical LF corpus SHA-256 `953aedba841bb373aed5a1f87a1c46ea9a3112925fcb783b93151f02f146c3c7`。
- [生成報告 CI](https://github.com/OPluke11-abula/library/actions/runs/48108043961)、[PR integrity CI](https://github.com/OPluke11-abula/library/actions/runs/48108464771)、[Main integrity CI](https://github.com/OPluke11-abula/library/actions/runs/48318093949) PASS；6/6 provenance、11 項 integrity、既有 16 題 Golden 與 32 題 Holdout，混合檢索品質指標未退步。
- [隔離網站與檢索驗證](https://github.com/OPluke11-abula/library/actions/runs/48108875774)：4/4 定向檢索 rank 1、53/53 既有回歸、8/8 雙語 Chromium viewport（桌機、手機、平板直橫向）及 build/paths PASS；非實體裝置驗收。隔離 workflow 不在 Main。未變更 Mermaid 區塊，未單獨重生成其快取。
- [Main Pages 部署](https://github.com/OPluke11-abula/library/actions/runs/48318093980) 遠端 Workflow 已完成，conclusion = success（公開網站的實際 HTTP 讀回未執行）。Windows 本機與 OneDrive HEAD / clean status 未驗證；禁止破壞性同步。

### 7.2 後續有界維護

優先 LG-03/04/05 的跨領域科學基礎與 LG-01 的必要證據核對；LG-06 的 metadata 缺陷需證實後才修。工作帳不因增加卷數或日期而宣稱知識更新完備。維持科學驗證、專案決策、工程交付三者分離。

### 7.3 數學基礎第二批（PR #43）

- [PR #43](https://github.com/OPluke11-abula/library/pull/43)：LIB-101/102 四份雙語典籍，新增任務可識別性、資料處理不等式與機率抽樣差值估計。理論均為既有原理及直接推導，不是新穎性或科研實測成果。可識別與穩定估計分開；固定處理器不增加獨立觀測資訊；固定預測與正納入機率下的差值估計設計無偏。
- 語料來源提交 `a4586fe768918b4dced327c842b041797c68681c`，Canonical LF corpus SHA-256 `765176300c27c0ef364b34a52f7bce906df73e88461060edb263c8733560240f`。原始來源：MIT OCW 18.06 Lecture 10/14、STAT 709 Lecture 6 §5.1、US EPA spsurvey HT technical details，均於 2026-12-09 核對。
- [初版隔離驗證](https://github.com/OPluke11-abula/library/actions/runs/48322519847) 網站回歸 52/53，因外部 MIT 引用以 .md 結尾觸發既有檢查；已換正式課程網頁，測試未放寬。[修正後隔離驗證](https://github.com/OPluke11-abula/library/actions/runs/48323088125) 11 項 integrity、6/6 provenance、6/6 定向檢索 rank 1、53/53 全站回歸、24/24 雙語 Chromium 章節渲染（3 章節 × 2 語言 × 4 viewport）、73 頁 build 皆 PASS。非實體裝置驗收。
- Golden/Holdout 混合檢索品質未退步（Holdout R@1 0.9643、R@5 1、拒答 1；1082 chunks）。早期單次延遲增加未在本輪重現。未新增規則、DAG、網站或正式 workflow 程式。隔離驗證分支不進 Main；本次交付以正式 PR 與合併後讀回為準。
- D-project 研究需求作為優先維護依據，將可公開且可跨領域重用的科學知識納入本庫；Library 提供理論、方法、反證及來源，不複製 D-project 私有 STATE、決策或研究原件。維持全館 CS/AI 基礎使命，不以尚未正式選定之題目限制全館範圍。新方向以實質需求、最新證據及一般科學價值作增量維護；無新證據不重跑已有效檢查。

### 7.4 量測與評估第三批及拒答回歸（PR #44）

- [PR #44](https://github.com/OPluke11-abula/library/pull/44) 擴充 LIB-301/801 四份雙語文件：目標量、獨立參考、共享誤差反例、固定群組零一誤差下界、量測溯源、公差與防護帶、選擇性預測及接受群體條件風險。來源 NIST Metrological Traceability、JCGM 106:2012、El-Yaniv & Wiener (2010)、Olofsson et al. (2014) 機構摘要（非出版社全文）；直接推導不是科學實驗或新穎性。
- 語料來源 `526beca54a45632687591e3579f26b50a59b4714`，Canonical LF SHA-256 `f0e66152f158957927a26e57e99b270630670f272ea086d13a27bb3e2cf91170`，1090 chunks。[原始隔離驗證](https://github.com/OPluke11-abula/library/actions/runs/48325659538) 11 項 integrity、6 provenance、8/8 定向 rank 1、53/53 網站、32/32 章節 viewport、73 頁建置通過，但既有拒答 4/4 降為 3/4，故未合併。
- [精確診斷](https://github.com/OPluke11-abula/library/actions/runs/48326475292)：H17 OOV 11/24 降至 10/24，跨越 0.45 門檻，實際內容仍未回答；高 BM25 掩蓋弱局部證據。[第一個修復候選](https://github.com/OPluke11-abula/library/actions/runs/48352692226) 恢復拒答但新增 6 個錯誤拒答（dense 4、BM25 1、hybrid 1），淘汰，原測試未放寬。
- [收窄候選](https://github.com/OPluke11-abula/library/actions/runs/48353251371) `d1d28c0e099d1a18722be817b72b40e39dcbce09`：僅於同語言 CJK 查詢含至少兩個互異、全未收錄的 ASCII 詞形且局部證據與既有綜合分數皆低時增設拒答。原有門檻、跨語言政策與語料保留；不是語義校準或普遍拒答保證。8/8 新測試、三模式 4/4 不可回答拒答、44 個既有可回答問題無新增錯誤拒答（dense 既有 1 例保留；hybrid/BM25 0），12 個額外探針通過，hybrid 既有品質指標未退步。該次報告 Git 寫回步驟 FAIL；[最終隔離重驗](https://github.com/OPluke11-abula/library/actions/runs/48353608688) 全部 PASS，確認僅 benchmark 報告有差異，其他兩份報告逐位元組不變；生成報告提交 `8c89ca6107c1d9b08ecf66ade97d4db3628505da`。
- 新增 `tests/test_rag_abstention_regression.py` 並納入既有正式 CI；不是對特定問題的 denylist。若新語料真正支援既有不可回答題目，需先核對實質證據再修訂標籤。網站證據僅重用同一語料、相同網站程式與相同索引資料範圍的既有結果；實體裝置未驗證。
- LG-01/03/04/05/06/07/08 尚有後續義務；§六具身智慧／推論時計算新卷評估、LIB-901/905/906 自動化消融腳本評估、雙庫初始化／同步規範保留。不可因本批交付或少量測試宣稱全館科學內容已驗證。D-project 私有來源與決策不入公開庫。

### 7.5 全館基準盤點與 CAG 輸入契約（2026-12-10）

**盤點基準**：Main `11d96a12a439ee5f1239fbf150c561a68d2f995a`、tree `d1e92f29ed715525931ee4f8233a6f1e83b2f540`；[全館唯讀盤點 #48355723253](https://github.com/OPluke11-abula/library/actions/runs/48355723253) 對 64 份原始文件逐檔解析 frontmatter、正文行數、標題、HTTP 連結與規則數，重建記憶體索引，驗證 32 節點 DAG（無環）、雙語 130 規則及 1090 chunks。語料 SHA-256 `f0e66152f158957927a26e57e99b270630670f272ea086d13a27bb3e2cf91170`。Main integrity [#48354223209](https://github.com/OPluke11-abula/library/actions/runs/48354223209) PASS。結構盤點不等於逐一讀完外部原件或科學敘述審查完畢。

- **LG-01／LG-07**：64 檔狀態與規則數雙語一致；17 卷 module、18 卷 category 字串不同，4 對 created 日期不同（LIB-001/406/704/901）；60/64 缺 updated。created 可為各語言實際建立日期，不直接當錯誤；不以本輪日期覆蓋未核實的來源更新日。中文 134／英文 150 個按文件去重之 HTTP 連結計數；除 LIB-000 導覽外 14 份文件無 HTTP 連結（LIB-405/406 en；407/408/506/704 雙語；507/508/901/907 zh），不等於無文獻（可能為裸 DOI 或書目）。先查核相關原始來源與現有 metadata 語意，禁止為對稱而偽造歷史或補造引用。LG-01 科學原件全面核實仍 PARTIAL；§六三項歷史待辦逐項保留：具身智慧／推論時計算新卷評估、LIB-901/905/906 消融腳本評估、雙庫初始化／同步。僅在科學價值或實質需求支持時新增卷；既有實驗未授權不執行。§三歷史里程碑不得視為現行選題決策。
- **LG-03／LG-04／LG-05／LG-08 P0 定向審查清單**：LIB-301 RULE-301-01 固定重建 MSE/Softmax 閾值不得當作捷徑或領域漂移的充分證據，L1 普通次梯度更新與精確稀疏化的差別；LIB-502 的 COLMAP 必要性絕對化；LIB-801 共形有限樣本分位數與高風險決策邊界；LIB-903 CRediT 與作者資格、零伺服器隱私保證；LIB-904 固定 Tensor Core/FP16 無條件 FPS 保證與生物辨識 HTER 保證；LIB-903/904/905/907 歷史研究例子與現行研究狀態區分。以上為具體文字風險／待原件核對項目，不宣稱其餘卷冊不存在問題。維持科學知識與專案選題分離，保留 3DGS 通用知識。
- **LG-06 CAG**：盤點 5 個代表卷 × 2 語言 × 2 模式 = 20 組合法請求通過拓樸及非空估算；4 組不合法請求（未知卷、已知+未知、無效語言、無效模式）原實作靜默推薦或忽略。獨立基礎設施 [PR #45](https://github.com/OPluke11-abula/library/pull/45) 候選 `a1970666533a6be9742a4359a0ccb2fc8d67d651` 新增輸入、依賴閉包、來源與 compact 規則檢查，標示 lexical 估算、routing heuristic、bundle scope、cache_materialized=false；不修改語料及 RAG 搜尋演算法。初版正式 CI [#48356214408](https://github.com/OPluke11-abula/library/actions/runs/48356214408) 6/6 provenance、8/8 RAG、6/6 CAG（含 20 合法子案例、CLI/MCP 錯誤傳遞）、11 integrity PASS。CAG 真模型 tokenizer、KV cache 執行及成本未實測；compact 僅規則與標題，不代表收錄全部新知識。snapshot_date 未進序列化索引，尚未確認排序缺陷。
- **LG-02／發布**：PR #44 合併 tree 已核對，Pages [#48354223160](https://github.com/OPluke11-abula/library/actions/runs/48354223160) 初次 build/upload PASS、部署找不到 artifact，單次重跑 build/upload PASS 但因同 run 有兩份同名 artifact 而部署 FAIL；不反覆重跑同 run，不刪除歷史 artifact 或修改權限。以後續 fresh Main run 及實際 HTTP 讀回為準。Windows 與 OneDrive 同步 BLOCKED。
- **治理偏差**：PR #44 將 RAG 基礎設施修復與核心科學內容一併合併，違反 §四 P2 獨立 PR 要求；已交付內容與測試證據保留，不重寫歷史。自 PR #45 起復原科學批次與基礎設施獨立交付；本節盤點紀錄不是第二個動態帳本。LG-01–08 均保留，尚未全局結案。

### 7.6 P0 科學主張校準（PR #46，2026-12-10）

- 盤點基準 Main `6685d80973c31a1bea48ff568c65de6f7826554a`；[Main CI #48356738139](https://github.com/OPluke11-abula/library/actions/runs/48356738139) PASS。PR #45 已合併且 CAG 輸入契約交付，不表示已實測模型 KV cache。其 Pages [#48356737759](https://github.com/OPluke11-abula/library/actions/runs/48356737759) 仍於 deploy 階段發生找不到 github-pages artifact，非知識完整性失敗；不以舊部署冒充本版成功。獨立部署問題、HTTP 讀回及雙庫同步保留。
- [PR #46](https://github.com/OPluke11-abula/library/pull/46) 六卷十二份雙語文件：LIB-301 L1 次梯度非精確稀疏、proximal soft threshold、L2/SGD 適用條件與 OOD 示例閾值；LIB-502 COLMAP 非普遍必要、同質 DLT 的零空間、有效秩診斷與退化、F/H 去正規化區分、近平面非固定公尺門檻；LIB-801 split conformal 有限樣本 order statistic 與空／單／多元素風險；LIB-903 CRediT 非作者資格／順序決定器、前端推論及效能非保證、學會規範按當期重核；LIB-904 固定 VRAM 非全局淘汰門檻、FPS 與 PAD/HTER 非架構保證；LIB-905 歷史候選與現行正式研究決策隔離。LIB-907 已有研究算力非淘汰規則保留。未改核心規則 ID/等級、DAG、RAG 程式、網站或正式 CI。既有安全義務保留，數值案例之經驗門檻不可冒充普遍充分條件。
- 2026-12-10 來源核對：Parikh & Boyd (2014) Proximal Algorithms 作者頁及近端推導；Hendrycks & Gimpel (2017) 原作者摘要；Hartley (1997) 出版社摘要及線代推導；NeRF/3DGS 原作者摘要；Angelopoulos & Bates (2023) 書目／摘要與有限樣本修正說明、排序直接推導；NISO CRediT 官方角色；ONNX Runtime Web、NVIDIA TensorRT benchmarking、NIST FATE PAD 官方頁。並非逐篇全文重審；歷史 FAR/HTER、GPU 效能、合成資料結果與 venue 歷史政策未獨立重新驗證，使用前按來源／版本重核。未執行科學實驗。
- 八點法 CPU 單元回歸：雙語精簡 SVD 在 8x9 矩陣漏掉第九右奇異向量；修正 full Vh for N<9、sigma8 rank guard、F rank2 guard。以 PyTorch 2.10.0+cpu、float64、seed 427，24 個 rand 3D 點（2*rand-1、Z+4），Y 軸旋轉 0.19 rad、平移 (-0.4,0.07,0.03)，焦距 800、主點 (320,240)，對 N=8/9/24 真實合成對應及重複點退化做單元驗證。由遠端擷取的 hartley_isotropic_normalize 與 estimate_fundamental_matrix_8point 文字 FNV-1a 32-bit（UTF-16 code units）舊 zh/en 807303b0/c6669ecd，新 369aaf98/a1e9b3ad，與本機執行文字一致；非 cryptographic hash。原 zh/en N=8 residual 0.07826503486522704（RED），修正版 8/9/24 平均代數殘差分別 2.72e-15、1.53e-15、1.92e-15，rank2 且重複點拒絕，雙語 8/8 GREEN。這是擷取函數的本機單元測試，非完整倉庫 GPU 或真實量測驗證；尚未建立持久化 PyTorch CI 測試。
- 語料提交 `7c7e0d105116d2e84f4fb992d7391acf296b96cb`、canonical LF SHA-256 `09971f0633dea2b838d612dd610d8b0b79403283137a141dc5821dcc5f077515`；[隔離驗證 #48376476224](https://github.com/OPluke11-abula/library/actions/runs/48376476224) rebuild PASS：11 integrity、6 provenance、8 RAG abstention、6 CAG；Golden/nonleaked/Holdout 混合檢索非延遲品質指標未下降。三份報告直接取自 `31c3e33560bf485f2334392ac8f28d0774291294`，不手寫測試結果。網站／正式交付須依同 PR 最終驗證結果，不先宣稱 PASS。
- LG-01～08 舊義務均保留。P0 定向科學錯誤已修正候選；全卷逐主張原件核對、動態／統計可識別性、其餘專卷來源、metadata 語意與更新歷史、歷史 roadmap 評估、發布和同步仍按各 ID 管理，不以本次修正宣稱全局完成。

### 7.7 日常基準維護準備與義務對帳（2026-12-10）

**基準提案當時裁決：REMOTE_BASELINE_MAINTENANCE_READY / OWNER_LIMITATION_ACCEPTANCE_PENDING / GLOBAL_SCOPE_PARTIAL。** 此為原 PR #47 提案快照，後續 Owner 接受及階段結案見 §7.9；不是全部科學主張、全部歷史義務、所有平台、原件及實體裝置完成。

**對帳依據**：初始化指定 Library Main `c79b837d79d347e3ee1ae6dcaf84f91e331b01b6`、原工作文件 blob `4ad937a7f57fa73f47217b2e16c5a3c8e25a900e`；本輪基準 Main `92efcca4e2fcc98b560b39fb1aa06161a3812fa5`、tree `75b4b35fb84a90f2408ccc27cf674f0f73790bc2`、前版工作文件 blob `f9535a8a7ce8363b48eb5e6453847247b99c134a`。原始 Master Initialization v1.0 (2026-12-09, Owner 已授權之聊天附件) 已重讀；對照 Git 23 commits（base behind 0）、24 個變更檔、24 個既有歷史里程碑標題完整保留；原 §六三項 roadmap 均可找到。LG-01～08 指定帳本 8/8 對帳、無缺失 ID，沒有新增 Owner-approved deferral。非所有舊聊天／原始文獻／全部歷史 commits 或跨代理接任雙重獨立審查；超出指定帳本的歷史範圍未核對。Paper/Plan Bee 的研究與通信義務不移轉。D-project 已唯讀核對最新 STATE、Owner 決策及相關研究增量；私有版本與檔案路徑在給 Owner/Paper 的交付紀錄，不寫入公開庫。

**交付及驗證**：PR #41–46 全部合併（#42 為工作帳／同步治理）；相較初始化共八卷十六份雙語核心知識文件更新，原 32 卷與 130 規則保留；三份報告與必要 RAG/CAG/CI 測試已交付。PR #46 定向修正、[隔離驗證 #48376476224](https://github.com/OPluke11-abula/library/actions/runs/48376476224) 完成：11 integrity、6 provenance、8 abstention、6 CAG、10/10 定向檢索 rank1（卷冊/指定章節層級非答案語義）、53/53 全站回歸、48/48 頁面 viewport（桌機、手機、平板直橫）、73 頁 build，既有混合檢索基準非延遲品質未退步。正式 [PR CI #48377156116](https://github.com/OPluke11-abula/library/actions/runs/48377156116)、[Main CI #48377294734](https://github.com/OPluke11-abula/library/actions/runs/48377294734)、[Pages #48377294911](https://github.com/OPluke11-abula/library/actions/runs/48377294911) 均 PASS，Main tree 與候選一致。先前 Pages 部署 artifact 錯誤已在 fresh Main run 未重現，不能證明平台根因消失。[公開讀回 #48478578081](https://github.com/OPluke11-abula/library/actions/runs/48478578081) 由隔離 GitHub runner 對公開網站實際發送 HTTP GET，首頁及 LIB-502/905 雙語 5/5 HTTP 200，後四頁含修正特徵文字；聊天 web 工具及本地容器 DNS 不可達，這不是所有公開端點或使用者裝置驗收。未修改部署架構。語料 SHA-256 `09971f0633dea2b838d612dd610d8b0b79403283137a141dc5821dcc5f077515`、1090 chunks；Holdout hybrid R@1 0.9643、R@5 1、4/4 庫外拒答。已知 dense-only 一例錯誤拒答仍保留。八點法 8/8 擷取函數 CPU 單元回歸見 §7.6，未納入持久化 PyTorch CI。非實體裝置、非科研實驗、非全面科學內容驗證。

**剩餘義務逐項處置（與上方單一工作帳 ID 一致，非第二份獨立帳本）**：

- LG-01 RETAINED/PARTIAL：結構盤點完成；metadata 語意及歷史來源、未有連結／裸 DOI 的書目、逐主張核實未完。created=建立日、updated=已知內容修改日、verified-as-of=特定主張／來源查核日；分別記錄，不補造日期。只有確認 metadata 實質錯誤或下游影響才更改，不能把表面對稱當成證據。
- LG-02 REMOTE_DELIVERED/LOCAL_SYNC_BLOCKED：雙目批次、後續八點法修正、最新部署及抽查已完成；本機及 OneDrive 零漂移未核，保留同步義務。新證據、重大錯誤或需求變化才重開科學內容。
- LG-03 RETAINED/PARTIAL：線性任務可識別性、條件數與資訊處理基礎交付；動態系統可觀測性與統計參數可識別性的一般區別、跨域反例仍待實質來源核實與增量補充。
- LG-04 RETAINED/PARTIAL：獨立參考、抽樣、表示限制、量測公差與條件風險交付；下一批按研究需求補充標籤映射／忽略類別與共同評估分母、原始樣本身份與群聚、獨立物理真值及成對觀測的失效歸因。不能從有限人／模型探針失敗推論物理資訊必然不存在。非選定題目或新穎性宣稱。
- LG-05 RETAINED/PARTIAL：P0 已定向修正，歷史案例與現行決策隔離；尚存歷史原始表格、文獻全文、舊政策、其他案例之核實；使用前依版本和研究問題重核。不要以舊選題或固定硬體限制科研上限。
- LG-06 RETAINED/PARTIAL：RAG 拒答回歸、CAG 輸入契約已修；現有有限測試不是語義校準、真模型 tokenizer/KV cache 或全問句覆蓋。timestamp 下游未證實排序缺陷；保留已知 dense-only 一例、PyTorch 持久回歸需求（不預設安裝大型依賴），以及實際使用回報的新缺陷。優先必要且有證據的修復。
- LG-07 BASELINE_REGISTER_RECONCILED：單一工作帳與指定版本 8/8 ID 保留；既有歷史義務映射於本節。不宣稱全歷史對帳或新世代接任。
- LG-08 RETAINED/PARTIAL：雙目、固定映射、抽樣及量測已有交付；跨感測器配準、遙測、小物件、資訊恢復等依需求與新證據逐項處理；原始任務允許完整科學規模，不因當前先導設定、免費額度或本機硬體設全局上限。

**原 §六 roadmap 對帳／初步評估**：
1. 新卷候選（映射 LG-01/08）：實際讀取 LIB-506 的具身導航/MPC/MPPI、LIB-602 的 test-time compute 段落、LIB-703 的代理規劃與 LIB-704 雙進程架構。已有宿主；現有證據不足以支持立即另立專卷，先保留候選 OPEN。若具身感知-行動閉環、通用控制／世界模型或推論時計算出現可驗證跨域知識缺口，重新按前沿原件評估。此次為結構與範圍評估，不是完整最新文獻調查，不宣稱選題飽和或研究停止。
2. 消融腳本（映射 LG-05/06）：實際查 tree，只有 LIB-501 moments benchmark、RAG benchmark 及 provenance/RAG/CAG 測試；LIB-901 有 ProductionMNISTEngine 範例，LIB-905 是歷史藍圖，LIB-906 明載 unverified hypothesis、未完成實證。未找到對三卷的獨立持久化完整消融腳本；不代表其他倉庫不存在。先以可用原件、資料授權、可重現性及決策價值確認具體測試契約，保留 OPEN/NOT_RUN；研究實驗與費用仍需原授權，不因此增加操作。
3. 日常初始化／雙庫同步（映射 LG-02/07）：遠端 bootstrap、現行 revision、單一帳與非破壞性同步規則已就緒；本機／OneDrive BLOCKED，無本機權限不得代操作。每次換 Thread 先讀指定工作帳版本及兩庫現行 Main，保留原 ID，若有本地環境再檢查 branch/remote/status/HEAD；同版本獨立對帳後才談接任。

### 7.8 日常維護操作基準（延續本帳，不新增排程）

- **觸發**：Owner/Paper 明確需求、可追溯的新原始證據、已重現錯誤或真實知識缺口、具決策影響的前沿變化。Foundation 依證據而非年份，Methodological 依實際方法/應用與反例，Frontier 依當日直接原件／版本／最強基準。無實質變化不製造提交、重複研究或機械更新日期。不啟用自動排程／背景監控。
- **入場與雙向協作**：查現行 Library Main/AGENTS/本帳及受影響 LIB；D-project 作唯讀需求來源，讀實際相關 STATE/Owner 決策/研究 revision；私有證據留在內部交付，不進公開庫。Paper/Owner 提供問題、原始 path/revision、證據層級、所需答案及優先度；Library 回傳 LIB/來源/版本/查核日/限制/影響/未結問題。現行研究狀態、方法決策與實驗由 Paper/Owner 管理，Plan Bee 管外部交流。科學來源有獨立權威，不把企業個別經驗當普遍結論，不把 Library 當選題或新穎性通過證明。
- **最小有價值批次**：先核對原始來源與當前實作，辨別事實、推導、文獻報告、假說、未核實；以最合適既有宿主為先，補定義、反例、假設、適用邊界、直觀及工程實作；雙語與穩定 LIB/RULE IDs/DAG 對齊。不為表面指標硬湊新卷。科學內容與基礎設施使用獨立 PR，修正僅限問題範圍；不改研究上限、付費、寄信或執行未授權科學實驗。
- **驗證與交付**：先核對 exact revision/diff；語料變更重建三份報告、檢查 corpus SHA/clean provenance，執行 validator、現行 CI、Golden+Holdout 與受影響雙語代表查詢，必要時對照錯誤拒答；涉及呈現跑 verify-paths/build/Playwright/相關 viewport，Mermaid 變更才 render-mermaid。保存真實命令、環境、版本、結果與未測範圍。只在 gate 過後合併、核對 main tree/CI/適用 Pages；依 §一安全同步，未能核對標 BLOCKED。文檔-only 且 corpus/site/engine 不變可沿用同範圍證據，不重建衍生報告製造差異。
- **停止與重開**：本批已達適用驗收、遠端讀回、工作帳記載及 Paper 回饋即可停止；局部阻塞不妨礙其他已授權工作。發現重大缺陷、證據失效、需求改變或尚未完成的具體義務才重開，避免無限審查。部分完成仍為 PARTIAL/NOT_RUN/BLOCKED；Owner 接受已知限制可作階段結案，但不能改寫未驗證為 PASS。若要全局結案或更換世代，依原始初始化要求獨立核對同一版本及全部 prior IDs；若範圍未核對則不得聲稱全局閉合。

### 7.9 Owner 接受與初始化階段結案（2026-12-10）

**現行裁決：BASELINE_MAINTENANCE_ACCEPTED_WITH_KNOWN_LIMITATIONS / LIBRARY_GEN_1_0_ACTIVE / GLOBAL_SCOPE_PARTIAL。**

- 授權依據：Owner 在本 Library GEN 1.0 對話中，對前一輪明列剩餘限制、提出接受後結束初始化與基準整備並轉入正常增量維護的提案，回覆「批准繼續」。此處按該提案理解為接受已知限制及階段結案，並非批准刪除義務、研究上限、額外操作、換代或全局閉合。
- 接受基準：PR #47 merged，Main `b3185af1f2269f180605e1f1a6cdc6f4f39f4fda`、tree `5db6ab5988987dbaac98b84badce22b810a28ba1`、工作帳 blob `f684a0f3ce78e00e91ea6c54ffbedaa8cb33e95c`；[PR CI #48478911172](https://github.com/OPluke11-abula/library/actions/runs/48478911172)、[Main CI #48478993851](https://github.com/OPluke11-abula/library/actions/runs/48478993851)、[Pages #48478993762](https://github.com/OPluke11-abula/library/actions/runs/48478993762) 均已實際讀回 success。既有公開 HTTP 5/5 讀回 #48478578081 是 PR #46 發布內容之抽查；PR #47 只改工作帳，語料、網站與引擎不變，不將舊 HTTP 結果說成新一次測試。報告 SHA-256 `09971f0633dea2b838d612dd610d8b0b79403283137a141dc5821dcc5f077515`、1090 chunks 讀回一致。
- 結案範圍：僅 Library GEN 1.0 初始化與遠端基準整備工作包；長期科學知識維護角色 ACTIVE，§7.8 為日常維護操作基準。不再要求每一輪重做初始化審查；按需求、實質證據和已確認缺陷增量處理。未啟動自動排程或背景任務。
- 固定義務對帳：LG-07 的指定基準帳本對帳已完成，保留持續維護責任；LG-02 遠端已交付、雙庫同步 BLOCKED；LG-01/03/04/05/06/08 原 PARTIAL 義務全部保留（詳 §7.7）。8/8 ID 不變；原 §六三項 roadmap 不變；無新增延期 ID、無刪除 ID、無缺失 ID。接受限制不等於延期或免除具體義務，不改寫原狀態為 PASS。
- 已接受的限制：Windows 主工作區與 OneDrive Obsidian 仍無本機存取證據；部分歷史原件、科學主張、metadata 語意及文獻全文未逐一核對；模型 tokenizer/KV cache 未實測；dense-only 既有一例錯誤拒答、八點法未持久化 PyTorch CI；實體裝置未驗。全部歷史聊天、未取得原件與歷史 commits 的全域範圍未核對。不得因此宣稱零漂移、全面科學驗證或全局結案。前次 PR #44 治理偏差及修正保留。未變更任何研究、費用、資料、實驗或外部通信授權。
- 後續首選：按最新研究需求與通用價值，優先 LG-04 標籤映射、獨立參考、成對觀測與失效歸因，其餘 LG 按真實證據處理，不另立固定研究上限。Paper/Plan Bee 仍各自維護權威狀態；Library 不修改 D-project。由 Owner/Paper 接收本次成果摘要後依權責同步其狀態。

### 7.10 日常維護第 1 批（LG-04，2026-12-10）

- 基準 Main `8765093d71f3aa4b1304b3537441f9c1f4b7c61f`，前版工作帳 `d394a753b96b141a13b414186703e8df47e41cf8`；PR #48 合併後 [Main CI #48484007308](https://github.com/OPluke11-abula/library/actions/runs/48484007308)、[Pages #48484007281](https://github.com/OPluke11-abula/library/actions/runs/48484007281) PASS。初始化已結案，GEN1 維護 ACTIVE；不重開基準或全局結案。LG-01～08 與原三項 roadmap 保留。D-project 最新研究需求已唯讀核對，私有資料與 revision 不入公開庫。
- [PR #49](https://github.com/OPluke11-abula/library/pull/49)：LIB-301/801 四份雙語文件，44 行增量；共同類別映射、固定有效支援集、IoU 混淆矩陣、空聯集及缺失預測、原始樣本 ID 及群聚單位；固定資訊／動作／損失下的最優風險包含關係與成對觀測的歸因限制。10 點 mIoU 0.4→1 例子為改變目標量的直接計數反例；決策風險不等式為可測規則合成直接推導，不是新定理。來源 scikit-learn Jaccard score 官方文件（2026-12-10 查核），其餘為數學推導和方法邊界。未執行科學實驗、未聲稱新穎性；未變更研究授權或上限。
- 語料提交 `9bba5b8a903e0f6d8f04f0e2a91296ef3c58ba9f`，canonical LF corpus SHA256 `6c27d37b8e4d3bff51171c6b1817b42ca4200d278f8e4c8637926eed18af1797`；[隔離驗證 #48493526480](https://github.com/OPluke11-abula/library/actions/runs/48493526480) rebuild 已通過 11 integrity、6 provenance、14 RAG/CAG tests 及既有混合檢索非延遲品質門檻；1094 chunks，Holdout R@1 0.9643、R@5 1、4/4 拒答。生成三報告原封取自 `c9c8660cec1daaf8ce40cf7f6fd1a773836726f7`。網站與定向檢索、正式 CI、合併後狀態以該 PR 的實際完成證據為準；不將尚未完成之驗證記為 PASS。
- LG-04 仍 PARTIAL：共通評估與風險診斷已形成候選知識；實際資料、標籤檔、感測器原件、模型、獨立真值及失效原因仍依真實研究證據核對。其他義務未變更；本機與 OneDrive BLOCKED，非實體裝置或真模型 KV cache 驗證。後續依 §7.8 有新證據再增量，無理由不重開已結初始化。

### 7.11 日常維護第 2 批（LG-03，2026-12-10）

- 基準 Main `e8634ff464a549ba3961ab8a056e1b38b93a03f6`，前版唯一工作帳 `dad247a50cb166214676b74ac618d7f0c6b0d414`；PR #49 已合併，Main CI [#48493892938](https://github.com/OPluke11-abula/library/actions/runs/48493892938)、Pages [#48493892874](https://github.com/OPluke11-abula/library/actions/runs/48493892874) 已實際讀回 PASS；定向 6/6 rank1、網站 53/53、viewport 16/16、73 pages 及正式 CI 的證據見 PR #49。初始化維持 CLOSED；D-project 最新研究紀錄唯讀核對，未改其權威狀態或公開私有來源。
- [PR #50](https://github.com/OPluke11-abula/library/pull/50) LIB-101/102 四份雙語文件，淨增 40 行。新增已知 LTI 觀測矩陣、有限窗秩與任務零空間條件、位置差分估速方差與已知協方差 GLS；觀測分布等價類、局部／全域統計識別、Fisher 正則條件、識別參數和的反例、三次均值模型奇異 Fisher 反例、profile likelihood 與先驗／資料區分。另修正 Fisher 局部 KL 二階展開不能證明普遍度量唯一性，正定與三階餘項適用條件。直接推導及既有理論，非新定理或科研實驗。
- 2026-12-10 核對 Stanford EE263 Lecture 20 課程逐字稿；Rothenberg (1971) 原文 §2–3/Theorem 1 文字可讀，PDF 截圖請求失敗；Raue et al. (2009) PubMed 原作者摘要可讀，出版社全文不可讀。來源與限制記入卷冊。不宣稱整篇全文或頁面圖像已查核。
- 語料提交 `da85029518c681653fb370163cf9c1c36676af14`、canonical LF corpus SHA-256 `2ca87ecaf2625a247e66b3e5166149e4e942549e7ce8042059c60074db519b2e`；[隔離驗證 #48495481552](https://github.com/OPluke11-abula/library/actions/runs/48495481552) rebuild PASS：11 integrity、6 provenance、14 RAG/CAG，既有混合檢索非延遲品質門檻通過，1098 chunks、Holdout R@1 0.9643、R@5 1、4/4 拒答。三份報告直接取自 `fe93c55957e99382dafe2a7e507b9d66856643e4`。Holdout hybrid mean latency 60.34→77.38 ms、p95 84.57→105.30 ms，為不同 runner 單次觀察，未控制環境，不宣稱延遲不退步或已確認因果。網站、定向檢索、正式 CI 與合併後狀態以實際完成證據為準。
- LG-03 保留 PARTIAL：本輪處理基本已知線性動態與統計模型識別義務，非所有非線性、未知動力、實際感測模型或因果識別均已驗證；LG-01～08 及原三項 roadmap 不變，不新增延期或關閉 ID。本機／OneDrive BLOCKED，實體裝置及實際模型 cache 未驗；日常維護仍依 §7.8，禁止無證據重審、擅定科研上限或變更研究／費用／資料／通信授權。

### 7.12 Library GEN 1.1 正式接任與既有交付讀回（2026-12-10）

**現行治理裁決：HANDOFF_ACCEPTED_WITH_KNOWN_LIMITATIONS / LIBRARY_GEN_1_1_ACTIVE / GEN_1_0_CLOSED / GLOBAL_SCOPE_PARTIAL。** 本節為 §7.9 角色狀態的後續有效決策，不重開初始化或覆寫歷史快照；GEN 1.1 為本唯一工作帳的唯一維護代理人，Owner 保留最終決策權。

- Owner 明確批准：「正式接任 Library GEN 1.1，接受上述已知限制，移轉唯一帳本維護權，並開始後續工作。」Owner 亦確認 GEN 1.0 已結案且不需再交付前任。獨立入場及增量審查已完成指定帳本核對，前任增量交叉回饋已核對；正式雙向獨立審查交換未完整執行，Owner 接受此限制，不記為 PASS、不重開前任。超出指定帳本之全域歷史範圍仍未核對，非全局結案。
- 固定接任 Library Main `a5a6cdc1fdc998856290a19465333802982ae0c7`、tree `c7dc19a1ae1a69b0a6cde09b2405015b0499f498`、前版帳本 blob `e7311b59a42f3f9c6bd82a294e45cca35f212ee7`；初始化基準 `c79b837d79d347e3ee1ae6dcaf84f91e331b01b6`、原帳 blob `4ad937a7f57fa73f47217b2e16c5a3c8e25a900e`。接任前再次核對遠端 Main 未移動，無介入 open PR。指定帳本 LG-01～08 8/8、§六 roadmap 3/3、歷史里程碑 24/24 保留；無缺失、刪除或新增批准延期 ID。LG-07 基準對帳完成但維護責任持續；LG-02 REMOTE_DELIVERED/LOCAL_SYNC_BLOCKED；LG-01/03/04/05/06/08 PARTIAL。原始使命、全庫知識維護範圍、雙語/DAG/RAG/CAG/網站及獨立科研品質契約不變；不把 D-project 選題與當前算力當作知識上限。
- §7.11 PR #50 已合併，候選 `a467528efb6e36a7cfea2e806be666ac1ca8f78f` 與接任 Main tree 一致；[PR CI #48495739103](https://github.com/OPluke11-abula/library/actions/runs/48495739103)、[Main CI #48495866963](https://github.com/OPluke11-abula/library/actions/runs/48495866963)、[Pages #48495866947](https://github.com/OPluke11-abula/library/actions/runs/48495866947) 已實際讀回 success。隔離驗證 #48495481552 的 11 integrity、6 provenance、14 RAG/CAG、53/53 browser、16/16 LIB-101/102 雙語四 viewport 及現行非延遲檢索門檻已由先前入場審查讀回；語料 SHA-256 `2ca87ecaf2625a247e66b3e5166149e4e942549e7ce8042059c60074db519b2e`、1098 chunks 為既有報告證據，非本輪重新計算。六項定向檢索 rank1 與 73 頁建置為 PR 記載及成功 job 證據，非本輪重新執行。延遲差異仍未受控；不聲稱無退步。最新公開 HTTP 未重新實測、實體裝置未驗。FINDING-03（§7.11 候選文字落差）以本段補正，保留原提案歷史。
- FINDING-02（LG-01）：固定基準 `site/DESIGN.md` 仍記 56 份；實際 32 卷/64 雙語檔與 AGENTS 及報告一致。本次候選僅修正該文檔陳述，未改網站呈現、科學內容或檢索程式；正式交付狀態以此修正 PR 與 Main 的實際 gate 為準。FINDING-04：PR #44 歷史知識/基礎設施混合治理偏差及後續修正保留，不重寫歷史。
- FINDING-01：D-project 現行狀態含過時 Library 初始化標記與提案準備標記；應由 Paper 依自身權責核對更新，Library 不修改 D-project、不公開私有 revision、路徑或內容、不代替研究選題/實驗/新穎性裁決。回饋由 Owner/Paper 接收，未確認對方更新前仍 OPEN。
- 既有未驗範圍全部保留：本機 Windows 與 OneDrive 雙庫同步 BLOCKED，歷史原件/全文/metadata/科學主張非全面重審，實際 tokenizer/KV cache NOT_RUN，dense-only 一例錯誤拒答、八點法未持久化 PyTorch CI，實體裝置未驗。未執行新科研實驗、未委派 Work/Codex、未建立排程、未新增費用或對外通信。依 §7.8 按證據及真實需求進行最小有價值批次，維護優先順序不等於新增延期或全局結案。

### 7.13 GEN 1.1 日常維護第 1 批（LG-04，2026-12-10）

- 基準 Main `0c94eab4dc5fadf472b6777dfdbd4f5f2cdee960`、前版帳本 blob `d4cc207aa8d50db87d0de724cd97c0fa0881e13d`；PR #51 已合併，候選與 Main tree `cdbdb94ad9343122985cb2f851d6cd6f77a970b3` 一致，[PR CI #48576818365](https://github.com/OPluke11-abula/library/actions/runs/48576818365)、[Main CI #48579657177](https://github.com/OPluke11-abula/library/actions/runs/48579657177)、[Pages #48579657219](https://github.com/OPluke11-abula/library/actions/runs/48579657219) 均實際讀回 success；FINDING-02/03 遠端修正完成。FINDING-01 待 Paper 核對，FINDING-04 歷史保留。未重新測公開 HTTP 或實體裝置。
- 本批 LIB-801 雙語新增 50 行：有限類別對數損失的條件熵、兩段條件互資訊與條件 KL 精確分解；完美校準但資訊丟失反例；成像設定與固定推論策略的成對交叉控制、風險尺度交互作用及群聚不確定性。直接推導與設計方法，不是新定理或科研實驗；不可推廣為 mIoU/零一損失等式或從有限探針推斷物理不可見性。Gneiting & Raftery (2007) p.365 Table 1/§4.1 實際核對頁面圖像與原文，NIST/SEMATECH e-Handbook §5.6.1.5 實際核對；非全文重審。
- 語料提交 `224a325fd9b179bb47bf1035de2de6d4ca3ae159`、canonical LF corpus SHA-256 `ee7781ce577b5ed4985fada01d767187b99d583cef38361b2c644271d271062e`；[隔離驗證 #48580768342](https://github.com/OPluke11-abula/library/actions/runs/48580768342) 實際日誌：11 integrity、6 provenance、14 RAG/CAG、混合檢索非延遲品質門檻 PASS、4/4 雙語定向 rank 1 且不拒答、73 頁、53/53 browser、8/8 LIB-801 中英桌機/手機/平板直橫 viewport（新節標題存在、無橫向溢出、KaTeX 錯誤 0、H1=1）。三份生成報告以原 blob 取自 `ce13c115a4ebfad50b1aa3611f3f52aa430fee56`，隔離工作流程不入正式交付。Holdout hybrid R@1 0.9643、R@5 1、4/4 庫外拒答；mean/p95 75.57/104.41 ms 對先前 77.38/105.30 ms，非受控延遲比較。正式 PR、合併及 Main 驗證以後續實際讀回為準。
- LG-04 仍 PARTIAL，需實際獨立真值、成對資料及干預控制方可驗證個案歸因；不代替 Paper 決策。LG-01～08、原三項 roadmap、既有未驗範圍均保留，無新增延期或刪除 ID。本機/OneDrive BLOCKED，真模型 tokenizer/KV cache NOT_RUN；未委派 Work/Codex、未新增付費或排程。

### 7.14 GEN 1.1 日常維護第 2 批（LG-04，2026-12-10）

- 基準 Main `603d4523526ca6570292b9e8e018d8f79ac06862`、前版帳本 blob `6f0cb69e37a18de9d54dbaa5817b1823e8058e72`；PR #52 已合併，Main tree `ce1e95eb27fd1bb21012c90500a746bc881dcbf4` 與候選一致；[PR CI #48582607001](https://github.com/OPluke11-abula/library/actions/runs/48582607001) 與 [Main CI #48583181823](https://github.com/OPluke11-abula/library/actions/runs/48583181823) PASS。 [Pages #48583181722](https://github.com/OPluke11-abula/library/actions/runs/48583181722) 第一次 build/upload PASS、deploy 找不到 github-pages artifact；限定重試 attempt 2 仍 FAIL，第二次詳細日誌讀取失敗，根因未確認。保留 LG-06 發布異常 OPEN（不新增獨立帳本或重寫前次歷史），不反覆重試、不宣稱公開網站最新；後續新版本正常部署或定向證據診斷，不阻斷遠端研究知識維護。
- 本批 LIB-102/801 四份雙語新增 48 行：精確單側二項界限、零事件樣本量條件與獨立單位；共同 FPR 描述性 ROC vs 凍結操作點、救回／新增漏檢配對轉移、McNemar 條件檢定及群聚限制。NIST Dataplot EXACT BINOMIAL、scikit-learn roc_curve、statsmodels mcnemar 官方頁實際核對；直接推導與方法邊界，不是新穎性或實驗結果。
- 語料提交 `bc6ec03f146acb14342776e856525a0355332c39`、canonical LF corpus SHA-256 `e291e1427ed857a37eca5eb17c7d2e75277db07dbd0b7f7fd5236e0ff19c1017`；[隔離驗證 #48584433964](https://github.com/OPluke11-abula/library/actions/runs/48584433964) 日誌：11 integrity、6 provenance、14 RAG/CAG、混合檢索非延遲品質門檻 PASS、4/4 定向 rank 1 且不拒答、73 頁、53/53 browser、16/16 LIB-102/801 雙語四 viewport（標題存在、無橫向溢出、KaTeX 錯誤 0、H1=1）。三份報告原 blob 取自 `4dfaabf3fc4d84ec41cfc693b4cc22bdf4be6aea`；隔離 workflow 不入正式交付。Holdout hybrid R@1 0.9643、R@5 1、4/4 庫外拒答；mean/p95 60.57/82.45 ms，非受控跨 runner 比較，不宣稱效能改善。正式 PR/合併/發布待實際證據。
- D-project 相關最新增量已唯讀核對；不公開其私有 revision、研究內容或決策細節。既有中央知識庫協作介面足夠，依 §7.8 做版本化增量回饋，由 Paper 維護其 STATE；FINDING-01 尚未確認接收或修正。Library 已正常執行需求與知識驅動的增量維護，不需以 LG 義務全部結案為前提；LG-03/08 的剛體任務幾何與共同參考誤差傳播仍保留，LG-04 PARTIAL，LG-01～08 及原三項 roadmap 全保留。無新增批准延期或刪除 ID；本機/OneDrive BLOCKED，實體裝置、真模型 tokenizer/KV cache 未驗；未執行科研實驗、未新增付費、Work/Codex 或週期性排程。

### 7.15 Library GEN 1.2 正式接任與日常整備結案（2026-12-11）

**治理裁決：HANDOFF_ACCEPTED_WITH_KNOWN_LIMITATIONS / LIBRARY_GEN_1_2_ACTIVE / GEN_1_1_CLOSED / GEN_1_0_CLOSED / GLOBAL_SCOPE_PARTIAL。** Owner 明確指示「正式批准 Library GEN 1.2 接任，接受已揭露的限制，關閉 GEN 1.1，移轉唯一帳本維護權，並執行帳本增量更新及後續日常維護。」自此 GEN 1.2 為唯一工作帳維護代理人；Owner 保留最終決策權。GEN 1.0 初始化及 GEN 1.1 日常維護整備 CLOSED_WITH_KNOWN_LIMITATIONS，不重開。此節為 §7.12–7.14 後續狀態，非全局結案。

- 固定交接基準 Main `f6fa3c73f7dcb5eb39314e9443a8a77e7383dcaf`、tree `904581f3c02efce6995d9738935e6fa4d306a719`、ledger blob `e5f54dd023e62934bc35698993a1c2d83667d7e9`、AGENTS blob `4bcafcd4de93672fa62fada8f34c68f6003e7e9a`。前後任採同版 v1.1 文件，完成原件核對與反向審查，無未解重大實質分歧。新任實際讀取 PR #42–53 合併版帳本並逐版確認 LG ID 8/8；固定版與原始版 roadmap 3/3、里程碑標題 24/24 一致。LG-01/03/04/05/06/08 RETAINED/PARTIAL；LG-02 RETAINED/REMOTE_DELIVERED/LOCAL_SYNC_BLOCKED；LG-07 RETAINED/BASELINE_REGISTER_RECONCILED，持續維護責任不結案。無已知缺失或新增批准延期 ID；原三項 roadmap 保留。前任報告提前進入新任 Thread，完整獨立盲審 NOT_ACHIEVED；Owner 明確接受限制，不追溯改寫 PASS。歷代義務語意、底層科研證據及全域歷史仍有未核對範圍，不能宣稱全局完整接任或閉合。
- §7.14 [PR #53](https://github.com/OPluke11-abula/library/pull/53) 已正式合併；候選 `bb8d00f5cd284681e6a679b413a258dbcca8f45e` 與上述 Main tree 一致。[PR CI #48585400674](https://github.com/OPluke11-abula/library/actions/runs/48585400674)、[Main CI #48590786483](https://github.com/OPluke11-abula/library/actions/runs/48590786483)、[Pages #48590786500](https://github.com/OPluke11-abula/library/actions/runs/48590786500) 已由新任直接讀取 run 狀態 success；#51–53 的 candidate/Main tree 和正式 run 狀態已核對。隔離驗證 #48584433964 success，細項沿用 §7.14 已記錄的適用歷史證據，非新任重跑或逐行重讀日誌。固定版三份報告直接讀回：corpus source `bc6ec03f146acb14342776e856525a0355332c39`、SHA-256 `e291e1427ed857a37eca5eb17c7d2e75277db07dbd0b7f7fd5236e0ff19c1017`、dirty=false 一致；32 卷、64 檔、130 規則/語系、522 parent sections、1104 chunks、11 integrity checks、0 errors/warnings；Holdout hybrid R@1=0.9643、R@5=1、MRR@5=0.9821、nDCG@5=0.9868、庫外拒答 4/4。報告讀回非重新計算 corpus hash 或 benchmark；不等同科學真理或實體裝置驗收。#52 Pages attempt 2 failure 歷史根因仍 OPEN，#53 成功不證明根治。
- FINDING-01：Paper 已接收 Library 既有增量回饋，相關過時狀態欄位已由其權威紀錄修正，新任已唯讀核對；此次同步義務 CLOSED，不重送、不重開。FINDING-02/03 已由 #51 交付，FINDING-04 歷史治理偏差保留。D-project 介入增量未改變 Library 固定基準、原始使命或權責，不接管其義務、不公開私有 revision/路徑/研究資料。Paper 仍負責選題、科學證據、資料、實驗及 STATE；Plan Bee 負責通信。未收到新的具體 Library 派工。
- 已知限制保留：Windows/OneDrive 雙庫 LOCAL_SYNC_BLOCKED；最新公開 HTTP、實體裝置、真 tokenizer/KV cache NOT_RUN/UNVERIFIED；dense-only 歷史一例錯誤拒答、八點法持久化 PyTorch CI 缺口、metadata 語義及歷史原始文獻/科學主張尚未全面核對；完整歷史 CI 日誌及程式邏輯未逐項重審。接受限制不等於豁免義務或宣稱零漂移。未新增科研實驗、算力、付費、資料取得、外部通信、Work/Codex 或背景排程授權。
- 日常維護遵循 §7.8：Foundation/Methodological/Frontier 兼顧，需求驅動與知識驅動並行；保留通用科學廣度及有效 3DGS 知識，不以專題、既有硬體或免費額度為上限。按真實需求與通用價值評估剛體/對稱幾何與共同參考誤差、部分觀測與計數可識別性、決策摘要與資訊限制等候選；非新增強制工作包、研究選題或固定優先級。此次交付僅追加唯一帳本，不修改科學語料、網站、檢索引擎或衍生報告；正式文件 PR/CI/合併及遠端讀回以實際證據為準。達標停止，不新增整備或形式審查；無實質需求不製造 Commit。

### 7.16 LG-06｜PR #54 發布異常補記（事件 2026-12-11，記錄 2026-12-13，Asia/Taipei）

- GEN 1.2：PR #54 已合併至 Main `a262a63dda171365c091f0d3018c7b3141d74594`，候選與 Main tree `14f86847033bdbd0ae4b6b5317260182cb371ee2` 一致，ledger blob `00c83e8900eadec7edfc7f7a929195caecab5a0c`。PR CI [#48598708657](https://github.com/OPluke11-abula/library/actions/runs/48598708657) 與 Main CI [#48598838020](https://github.com/OPluke11-abula/library/actions/runs/48598838020) success；Main 日誌 6/8/6 tests、11 invariants PASS。僅帳本 +10/−0，既有科學語料、網站、引擎、報告均未變。接任裁決維持 §7.15。
- [Pages #48598837983](https://github.com/OPluke11-abula/library/actions/runs/48598837983) FAIL：build/upload success，job 149338994616 日誌顯示 github-pages artifact 16429839716 成功 finalized，上傳大小 4138891 bytes，deploy 後查詢 Found 0 artifact(s)；事後同 run artifact API 可讀到該 artifact（未過期）。#53 成功 run 查到 1 artifact；與 #52 歷史現象相符。可見性延遲／競態為 HYPOTHESIS，根因未證實；不宣稱平台故障或根治。既有 LG-06 OPEN/PARTIAL，未修改 workflow、未重試 #54；後續有界評估同 run artifact 可見性檢查、有限等待及適用驗證，保持正式 gate；不以新版本成功抹除歷史 FAIL。最新公開 HTTP／實體裝置仍未驗。本補記僅文件，後續部署以其自身 run 原件為準，不為每次自動部署再製造空循環帳本提交。
- 2026-12-13 Owner 批准 Projects + GEN + Google Drive + GitHub 的導航及傳承建置，保留本檔唯一工作帳權威、所有 LG-01～08、原三項 roadmap、現任權責及獨立交接規範。Drive 公共索引與 CONTINUITY 僅導航及版本標記，不另立動態帳本，不承諾自動同步；私有 Drive 位置留在已授權工作區，不公開。未新增實驗、付費、排程、對外通信或其他專案寫入授權。

### 7.17 Library GEN 1.2｜通用知識擴展與維護任務流（2026-12-15，Asia/Taipei）

Owner 要求查核最新研究需求並安排 Library 擴展與維護。依 §7.8、AGENTS §9 與既有全庫維護授權，以下為 GEN 1.2 的近期有界執行順序，非研究選題、正式新卷承諾、義務結案或新增背景排程。保留 Foundation/Methodological/Frontier、knowledge-driven/demand-driven、全部 LG-01–08 與原三項 roadmap。私有需求與證據索引只留授權工作區；公開帳本只記通用知識任務。狀態：PLANNED（初步受影響宿主與公開來源定位已做；完整來源查核、語料修改及科研驗證未完成）。

| 子批次（既有 LG 下的工作索引，非新頂層義務） | 優先與相依 | 交付內容及最小判別驗收 |
|---|---|---|
| K1 / LG-03/04/08：觀測、計數及選擇母體 | 首批；不依賴新科研資料 | LIB-102/301/801/503：先查既有資料處理、差值估計、識別性及風險章節，只補缺口。分離實體、觀測、標籤、模型匹配、重複及誤報；固定母體與閾值下的選擇分層恆等式及未知分層風險界；不完全偵測與計數的識別條件、抽樣支撐及記錄/實體 ID 關係。比較設計式/模型輔助估計及重要性抽樣（公開來源起點 DISCount arXiv:2306.03151）；至少反例與邊界算例；不把資料列數當物體數或把標籤當物理真值。 |
| K2 / LG-03/08：任務幾何與度量參考 | K1 後可獨立切批 | LIB-502 為主要宿主，按需 LIB-104/801：SE(3) 擾動約定、指定點/法向雅可比與共同參考誤差、物件對稱與任務等價區別、配準後形狀與絕對座標誤差分離。核對 BOP/NIST 等公開強基準、推導與反例；不假定有限公差等價關係具遞移性、獨立真值或未測加工精度。八點法 CI 缺口保留、不將本批當 LG-02 重開。 |
| K3 / LG-04/08：成像條件與選擇性評估 | K1 之母體定義先行 | LIB-301/801/503：固定分數/閾值、獨立群聚及資料切分，釐清物理可見性/標籤篩選/模型分數與真值；既有 matched FPR、paired failures、交互作用只引用不重寫。公開來源起點 M2AD DOI:10.1016/j.patcog.2026.113666 與實際版本程式；選擇/未知分層、真瑕疵與背景干擾、測量成本、缺失評估支援集的邊界；不可由 AUROC 或 metadata 推論物理因果。 |
| K4 / LG-03/04/08：表示與生成資訊 | K1 後可獨立切批 | LIB-102/301 與適用視覺宿主：在現有 DPI、固定分組下界上補生成先驗與樣本特定新量測、條件資訊、時間及標註洩漏、配對增強與跨域控制；追蹤採樣/序列化/跳接/輸出對應及原始 ID，區分不可逆資訊損失與仍可恢復。具反例及任務級驗收，不以生成結果冒充真值。 |
| K5 / LG-01/05/06/07：研究證據與工具 | 獨立維護支線，按實質風險插入 | LIB-603/903/904/905/906 等以實際內容缺口定位：核對 AI 文獻/假說生成輸出的證據 ID、原始來源版本、重疊與反證、已知定理 vs 新假說；比較適當的檢索與引用完整性，不以自報 novelty、空反證陣列或 provider full-text 欄位代替查核。修正確證 metadata/檢索缺陷；不因工具而新增付費或實驗。 |
| M1 / LG-06：工程可靠性 | 獨立支線；不阻塞知識研究 | 依 §7.16 有界查核同 run artifact 可見性及有限等待的可行性、權限/版本及失敗模式；具證據才提交獨立 workflow PR，保留 #52/#54 FAIL；其餘既有 dense-only、真 tokenizer/KV、八點法回歸義務依具體證據排序，不降低 gate。 |
| F1 / LG-01/05/08：獨立基礎與前沿 | 各知識批之間保留知識驅動入口 | 保留既有 3DGS、Embodied AI / Test-Time Compute roadmap、LIB-901/905/906 重現環境及跨域新來源。按真實決策價值、原始證據與缺口選批；不限定近期應用、不因資料可得性任意降低科研抱負，不硬湊新卷或固定探索配額。 |

執行契約：K1 為下一實質知識批；每批先讀 exact source（含原文/版本/授權、現有雙語宿主），判別已知與真正缺口；有反證即修正，不能取得的證據保留 PARTIAL/BLOCKED，續做獨立可行項。形成雙語同義段落、穩定 LIB/RULE IDs、必要 DAG/引用與代表查詢；重建三份語料報告並核對 provenance/corpus hash，執行 validator、Golden/Holdout、受影響雙語查詢及適用網站/瀏覽器驗證，按 §7.8 經 PR/CI/Main/Pages/讀回交付後才標子批完成；工程修復另 PR。不可執行完整 gate 則保留未合併候選或 BLOCKED，不降低門檻。更新本帳及必要 Drive 導航，向研究權責 Thread 提供可追溯的 LIB 增量（不代選題、不傳私有資料、不新增實驗/資料取得/付費/通信/Work/Codex）。無實質缺口則 NO_CHANGE；按需求變化與證據重排，不機械追求完成七批或另建永久帳本。原義務未關閉、未新增批准延期；全域歷史範圍未核對。

### 7.18 K1 / LG-03/04/08｜不完全觀測、計數、選擇母體（2026-12-15，Asia/Taipei）

Owner 批准 §7.17 任務流；GEN 1.2 依既有權限執行 K1 有界知識批。候選只新增 LIB-102/301/503/801 四卷八份雙語段落（+68/−0 行），保留既有 LIB/RULE IDs、DAG、原章節與全部 LG/roadmap。補入：平均計數非識別與完整 Poisson thinning 反例、異質捕獲假設、逐抽次 IS vs HT 納入權重、非零支撐及 DISCount 條件無偏；記錄/實體/事件 ID 與一對一配對恆等式、相同總量掩蓋漏檢及重複；模型提議審查不可替代獨立參考；固定母體/閾值的未知分層 TPR/FPR 部分識別界非信賴區間。直接算術/定義、原作者摘要與原論文結果分開；2026-12-15 核對 [DISCount AAAI §§3.1–3.4](https://ojs.aaai.org/index.php/AAAI/article/view/30235) PDF 文字（截圖不可得）、[Link 2003 USGS 摘要](https://www.usgs.gov/publications/nonidentifiability-population-size-capture-recapture-data-heterogeneous-detection)、[Manski 2005 出版索引摘要](https://doi.org/10.1016/j.ijar.2004.10.006)（全文未取得）。未執行科研、取新資料、證明新穎性或外部委派。
- 語料 commit `048d82ad67f8f2a4b7b682d070e21a002e7f41ab`；corpus SHA256 `1209bdc9dd9e954dfb021b14b71b567c4c69322d4eecd5e13ec063be48b0c9b5`、clean；三份生成報告原 blob 取自隔離分支 `82b715be43be6c59795d0b69a959816e76302b7b`，候選讀回一致，32 卷/64 檔/130 規則每語系/1112 chunks。[隔離驗證 #49356612925](https://github.com/OPluke11-abula/library/actions/runs/49356612925) rebuild job PASS（11 integrity、6 provenance、14 RAG/CAG、現行 hybrid 非延遲品質 gate），定向八項雙語查詢 step success；Holdout hybrid R@1=.9643、R@5=1、MRR=.9821、nDCG=.9868、4/4 庫外拒答；延遲未受控，不宣稱效能改善。簡單解析算例以有限枚舉/算術檢查通過，非實測。既有 dense-only 例外不改。
- 候選撰寫時網站完整回歸及新增四卷四 viewport 雙語檢驗尚未取得最終結果。此為歷史候選狀態；實際驗收以同一隔離 run、正式 PR CI、Main tree/CI/Pages/讀回為準，未通過不得合併，不把候選視為已發布。K1 只閉合本次具體知識子批（若適用 gate 通過），LG-03/04/08 仍 PARTIAL、其餘 LG 與 roadmap 不變；K2 為後續候選順序，保留 K3–5/M1/F1。雙庫同步、實體裝置、真 tokenizer/KV 與歷史證據限制仍保留。

### 7.19 Library GEN 1.2｜K1 交付核對與感測／觀測知識任務流重排（2026-12-15，Asia/Taipei）

Owner 要求研究最新需求並重排任務流。此節更新 §7.17 工作順序，不撤銷既有 LG 或 roadmap、不重設 K1、不變更科學研究授權。公開帳本僅保存通用知識工作；私有研究版本與需求追溯留 Drive CONTINUITY。
- K1：PR #57 已正式合併，Main `ba2027622fde69cb56623c2ef4892652bf55aab8`、tree `cadea97197859a31652ec818f270b2bfe675bea4` 與候選一致；[隔離 #49356612925](https://github.com/OPluke11-abula/library/actions/runs/49356612925) 完整成功、直接日誌核對八項雙語查詢 rank 1/non-abstain、73頁 build、53/53 browser、32/32 四卷雙語桌機/手機/平板直橫；[PR CI #49357208233](https://github.com/OPluke11-abula/library/actions/runs/49357208233)、[Main CI #49498047392](https://github.com/OPluke11-abula/library/actions/runs/49498047392) success。K1 REMOTE_KNOWLEDGE_DELIVERED，整體發布仍 PARTIAL；既有 LG-03/04/08 不關閉。當前 corpus/報告仍 §7.18，非本輪重跑。
- [Pages #49498047436](https://github.com/OPluke11-abula/library/actions/runs/49498047436) FAIL，job 152381061280：build/upload success，artifact 16859401606 finalized、4148973 bytes；deploy 查得 0 artifacts，事後 API 同 artifact 存在且未過期。與 #52/#54 現象一致，根因仍未證實，不盲目 rerun、不刪 artifact、不改權限。本次將 M1 提升高優先獨立維護，優先核對同 run/attempt 的 artifact 唯一性、可見性、有界等待、API 權限、失敗模式與官方版本契約；具證據時最小獨立 workflow PR、測試正常/逾時/重複/錯 run/權限失敗，fresh run 及實際 HTTP 驗收。不以後續成功覆寫歷史 FAIL。
- 研究增量（公開先導來源，非完整綜述）：Woodham [Photometric Method for Determining Surface Orientation](https://www.cs.ubc.ca/~woodham/papers/Woodham80c.pdf) 1980 原文 §§I–II 與首頁截圖；Bouman 等 [Turning Corners into Cameras](https://openaccess.thecvf.com/content_ICCV_2017/papers/Bouman_Turning_Corners_Into_ICCV_2017_paper.pdf) ICCV 2017 原文導論、§§3–4、首頁截圖；Joshi & Boyd [Sensor Selection](https://web.stanford.edu/~boyd/papers/sensor_selection.html) 2009 作者摘要；Sitzmann 等 [End-to-End Optimization of Optics and Image Processing](https://web.stanford.edu/~boyd/papers/end_to_end_opt_optics.html) SIGGRAPH 2018 作者摘要；Mait 等 [Computational Imaging](https://doi.org/10.1364/AOP.10.000409) 2018 出版摘要、全文受限；[Overview of distributed acoustic sensing](https://pubs.aip.org/asa/jasa/article/158/1/801/3356371/Overview-of-distributed-acoustic-sensing-Theory) 2025 原文 §§I–II 文字，光纖回散射相位與應變、方向/耦合等限制。Akkaynak & Treibitz CVPR 2018 水下成像原件開啟失敗，保留候選查核，不以索引當全文。上述只建立成熟研究路線和局部反證，不將一般利用干擾/共同設計/主動感測視為新穎性，不複製私有構想。

| 子批次 | 最新次序與交付（§7.17 未列之既有要求仍保留） |
|---|---|
| K6a / LG-03/08：觀測與反問題基礎 | 新增有界子批，NEXT 知識工作。先核 LIB-101/102/104/501/502/408/801 既有內容；正向模型 y=H(x,theta,u)+noise、目標/干擾參數、任務可識別性、局部雅可比零空間與條件數、已知/未知噪聲及模型錯置、被動重解讀 vs 主動量測 vs 先驗/計算。以既有宿主補缺口；跨卷不足才依原規則評估獨立雙語卷，非預先指定新 ID。必要算例含同觀測不同目標、重複/互補觀測、目標與干擾混淆。已知定理/推導/假說分離。 |
| K6b / LG-03/04/08：物理成像、觀測設計與系統成本 | K6a 定義後按缺口分批；與 K2/K3 協同不作全量前置 gate。校準/線性化、反射/BRDF、光度立體、陰影/遮擋/間接訊號、散射/衰減、取樣與感測器共設計；既有設備的新讀取、受控視角/照明、額外硬體及重拍成本分離。比較任務級資訊、誤差與可行資源，Fisher/Schur 補或最適設計只在可證假設下使用。定義物理量、觀測、參考、控制、反例、不可取得觀測與停止條件；先查最強原件，非承諾所有技術有效。 |
| K2 / LG-03/08 | 維持 P0，與 K6a 共用任務可識別性；SE(3)、對稱/任務等價、指定點/法向、絕對度量/相對形狀與獨立參考按原規劃。不得以新視角取消原交付。 |
| K3 / LG-04/08 | 維持 P0，承接 K1 母體/配對及 K6b 可用成像原理，成像條件與分數/標註/物理真值、交互作用、成本及共同 FPR；補凍結舊輸出重算新協定的 protocol drift 控制，與同新協定模型比較分離，原始輸出不足或母體不可比明記限制。 |
| K4 / LG-03/04/08 | 保留 P1：生成先驗與實測、條件資訊/時間洩漏、點雲採樣/序列化及回填；與 K6a 共用前提，禁止生成或處理恢復資訊的無條件主張。 |
| K5 / LG-01/05/06/07 | 保留證據/RAG/工具支線，補測量、模型、方法、協定、結果之證據階層與 frozen-output 評估的版本/樣本/真值/原始輸出契約（LIB-301/801/907 既有宿主優先）。凍結重算只隔離 evaluator 變化，不能單獨識別新模型的因果增益。 |
| M1 / LG-06 | P0 獨立工程支線，按上列 Pages 復發證據先處理；其他既有檢索、真 tokenizer/KV、八點法 CI 缺口保留，無盲目升級或低價值全庫重跑。 |
| F1 / LG-01/05/08 | 繼續獨立基礎/前沿入口；保留原三項 roadmap 與通用3DGS，Embodied AI 主動感知與計算感測可連結但不取代 Test-Time Compute 等其他方向。不以近期需求或現有硬體限制整庫。 |

下一工作：K6a 與 M1 按實際證據/可行性獨立小批；K2 可並行準備，K6b/K3/K4/K5 不等待全知識支線結束，根據可用來源與實質需求排序。每次只交付有證據的最小完整雙語增量，適用 §7.8 的來源、DAG、報告、檢索、網站/跨裝置、PR/CI/Pages 與讀回；無新增知識則 NO_CHANGE。新子批均 PLANNED，未執行實驗、資料取得、硬體採購、付費、通信、背景排程或 Work/Codex；全部 LG-01–08 及原三項 roadmap 保留，無新增延期或全局結案。 

### 7.20 Library GEN 1.3 正式接任與唯一維護權移轉（2026-12-15，Asia/Taipei）

**治理裁決：HANDOFF_ACCEPTED_WITH_KNOWN_LIMITATIONS / LIBRARY_GEN_1_3_ACTIVE / GEN_1_2_CLOSED / GLOBAL_SCOPE_PARTIAL。** 交接 ID LIB-HO-1.2-1.3；Owner 明確批准「正式批准 Library GEN 1.3 接任，接受上述已揭露的限制，關閉 GEN 1.2，移轉唯一帳本維護權，依中央交接協定完成權威文件同步及讀回，並延續既有任務流。」依 Workspace §04 D/§04.1，離任者僅執行本次獲准之最終接任記錄與導航同步；本次移轉完成後不再維護帳本，GEN 1.3 為唯一維護代理人，Owner 保留最終決策權。此為角色結案，非全局結案或新研究授權。
- 共同固定審查 Main `bf4f99c0791512d47ae959be86bd13bdd7acccbb`、tree `78f7a686f3104ec7de14851a8c48ac3727b6bbc5`、ledger blob `e61b87f4d8c7f24e057f2b56d92cd4d8c94c1e4f`（541 行）、AGENTS blob `4bcafcd4de93672fa62fada8f34c68f6003e7e9a`；批准後重核 Main 未移動。相較 GEN1.2 接任基準 +5 commits、帳本 +58/−0；原 LG 八項、三項 roadmap、24 歷史里程碑標題及既有 FINDING 處置保留。候任與離任各讀同版，已完成原件交換與反向比對，無重大未解分歧；候任審查雜湊與收據一致，實際固定時間/全部閱讀順序未獨立證實，預先取得版本/狀態資訊，非完全盲審；歷代限制不改寫 PASS。具名審查原件/雜湊及私有路由保存在工作區，非第二工作帳。
- LG-01/03/04/05/06/08 RETAINED/PARTIAL；LG-02 RETAINED/REMOTE_DELIVERED/LOCAL_SYNC_BLOCKED；LG-07 RETAINED/BASELINE_REGISTER_RECONCILED，持續唯一維護權。固定頂層 ID：保留 8、關閉 0、批准延後 0、已知缺失 0；未知歷史 ID 數不明。原三 roadmap 不變；GEN1.0/1.1 已結角色與 FINDING-01/02/03 不重開，FINDING-04 歷史保留。K1 REMOTE_KNOWLEDGE_DELIVERED；#57 Pages FAIL 保留，#58 同語料 Pages PASS 不證根治或公開 HTTP 驗收。語料 64 路徑/blob 與三份報告 blob 共 67/67 對應原隔離生成版本；§7.18–7.19 原有 CI/測試證據保留，非本次重跑。
- 接續 §7.19：K6a NEXT、M1 P0 OPEN 獨立推進；K6b/K2–5/F1 保留，K3/K5 凍結輸出控制保留。公共導航 Rules 舊 v1.1 標記於本次同步修正為既有 v1.2，非規則改版；Node20 棄用告警納入 M1 按實際相容性處理，不盲升級；隔離測試啟動暫時 curl 失敗後成功，不重寫歷史。全域歷史、未取得科研原件、Windows/OneDrive、最新 HTTP、實體裝置、真 tokenizer/KV、八點法持久 CI、dense-only 及 metadata 等限制仍保留（範圍未核對 / NO_VERIFIED_REPLACEMENT 於未核範圍）。無新增付費、實驗、資料取得、對外通信、排程、Work/Codex 或其他 Thread 維護權。維護依 §7.8 與 AGENTS，不重建、不降 gate。此提交僅治理帳本增量；正式合併/CI 及 Drive 同步讀回以實際完成證據為準。

### 7.21 Library GEN 1.3｜K6a 觀測與反問題第一批候選驗證（2026-12-15，Asia/Taipei）

- LIB-K6A-20261215：LIB-101/104 中英四檔補觀測等價類、干擾參數投影、互補量測、Tikhonov 正則化與正向模型錯置；保留既有 LIB/RULE IDs、DAG 與全部正文。來源 Joshi & Boyd (2009), Bungert et al. (2020) 及直接數學推導；非實體感測或科研新穎性驗證。五項小型解析數值檢查 PASS。v1 e2d122cb19677e8504e2d3b0529766b2e95221d6 隔離 [49532194428](https://github.com/OPluke11-abula/library/actions/runs/49532194428) 與 [49532242810](https://github.com/OPluke11-abula/library/actions/runs/49532242810) FAIL，Holdout hybrid exact-rule R@5 0.9643→0.9286、chunk-rule MRR@5 0.9018→0.8839；初次 run 查詢暫空導致重複觸發，兩次失敗保留。
- [唯讀診斷 49534029914](https://github.com/OPluke11-abula/library/actions/runs/49534029914) PASS：固定兩版本同引擎及同 suite，32題規則順位/拒答差異僅 H28；LIB-101 新章擠出第5 chunk RULE-507-03，前4相同。H28 已供診斷，非未見獨立泛化證據。v2 cf07b5e83a200225137ac8dc4c96900ad3a1b416 僅將 LIB-101 中英新章拆三個 H3，逆轉標題編集可精確還原 v1 正文；未改引擎、門檻或測題，不以規則/題目 ID 特判。
- [v2 隔離驗證 49534344391](https://github.com/OPluke11-abula/library/actions/runs/49534344391) success；11 integrity、6 provenance、14 RAG/CAG、原品質 gate PASS；Golden R@1/R@5/exact-rule R@5 1，Holdout hybrid R@1 .9643、R@5 1、exact-rule R@5 .9643、chunk-rule MRR@5 .9018、4/4 abstain，原基準恢復；10/10定向中英查詢 rank1/non-abstain、verify-paths、73頁 build、53/53 browser、16/16 桌機手機平板直橫 viewport PASS（非實體裝置）；32卷64檔、130規則/語系、522 parents、1120 chunks。三報告來源 cf07b5e83a200225137ac8dc4c96900ad3a1b416、clean committed corpus、SHA256 3a9a61190750330ee358704e944333a481809b16c919c85047c552ddbcacb324；隔離生成 commit 6f99d45d1eca5bfb67b3604d1e765457bfae7508，64/64 corpus blob 相符，正式候選僅移入三報告，不合併隔離 workflow。延遲非受控比較；Holdout 為回歸非一般科研正確率。
- K6a 第一批 CANDIDATE_VERIFIED，正式遠端合併、Main CI、Pages、HTTP、Drive 讀回依實際證據後續記錄；不預先標 PASS。M1 P0 OPEN，K6b/K2–5/F1、LG-01–08、三 roadmap 及已揭露限制全部保留。無新實驗、付費、委派、排程、通信或其他 Thread 寫入。

### 7.22 Library GEN 1.3｜K6a 第一批遠端交付收據（2026-12-15，Asia/Taipei）

- §7.21 / [PR #60](https://github.com/OPluke11-abula/library/pull/60) 已 squash merge 至 Main `17ccc371dcf021ae3d680668ea49a1c8b209849c`，tree `fa06bb8857d9c0f605dce99b323c93ee2d12bfb4` 與候選 ba8a96af0c8d822cf47ca32255ea2891bb7e6a5e 一致、ledger blob 573926400f1b9c1e9a99213dca19f8f286586649。正式 [PR CI #49534871611](https://github.com/OPluke11-abula/library/actions/runs/49534871611)、[Main CI #49534961977](https://github.com/OPluke11-abula/library/actions/runs/49534961977)、[Pages #49534962148](https://github.com/OPluke11-abula/library/actions/runs/49534962148) success；前述隔離 v2 及三份生成報告不重跑。公開四個 LIB-101/104 中英頁面之外部讀取工具無法取得，HTTP_UNVERIFIED，非已確認網站 404 或發布失敗；實體裝置未測，M1 歷史 FAIL 與根因 OPEN 不變。
- K6a 本批 REMOTE_KNOWLEDGE_DELIVERED；已覆蓋 §7.19 的觀測契約、任務等價類、局部敏感度及干擾、重複/互補量測、噪聲/模型錯置、被動處理/新量測/先驗之基礎；LIB-101/102 既有識別與資訊理論不重複。K6b 具體物理成像及觀測設計、K2–5/F1 保留，下一有界實質工程工作 M1 P0（與知識支線獨立）。不宣稱全部 LG 結案或實體科研結果，八項 LG、三 roadmap 與歷史限制均保留。當次 Drive CONTINUITY 已讀回 PR#60 進度，Authority/History 遇 API 429，最終同步狀態以實際版本保護及讀回為準，不預先標 PASS。此收據僅增帳本，不更動語料、引擎、測題或 workflow；本提交自身的合併/CI/Pages 依對應 run 讀回。

### 7.23 Library GEN 1.3｜M1 Pages artifact 韌性候選（2026-12-15，Asia/Taipei）

- PR #61 已合併至 Main c42445c06f3641b90227f7bad071fe1ab3a1c5b2，PR CI #49535345430、Main CI #49535492122、Pages #49535492195 success。隔離 [M1 #49535951575](https://github.com/OPluke11-abula/library/actions/runs/49535951575) 由 runner 對公開 LIB-101/104 中英四頁 GET 並驗證新增 H3 文字，4/4 HTTP 200，補足 §7.22 K6a 該四頁公開讀回；非完整公開站或實體裝置驗收。
- 歷史 run #48354223160 attempt2：2 個同名 artifact；#48598837983、#49498047436 在 finalize 後約0.41/0.77秒 Found 0；#49534962148 約0.62秒 Found 1 並成功。官方 [deploy-pages v4 原始碼](https://github.com/actions/deploy-pages/blob/v4/src/internal/api-client.js) 以 Actions 內部 listArtifacts 查名稱；公開 [REST 文件](https://docs.github.com/en/rest/actions/artifacts#list-workflow-run-artifacts) 的可見性不同，public repo metadata 可匿名讀取。上游 [issue #451](https://github.com/actions/deploy-pages/issues/451) 亦報告同型現象，非本庫平台根因證明。不盲升 action 或重試部署 POST。
- 候選 c6c535f2425b1b917a56e8d78b68e5956101898c：保留官方 upload/deploy actions 與權限，name=github-pages-{run_id}-{run_attempt}，以 upload output ID、公開 REST 同 run/revision/name/ID、有效非空、唯一性檢查；6次有界查詢（0/1/2/4/8/16秒間隔，單次5秒 I/O timeout，step 2分鐘），成功後5秒緩衝，401/403/429/重複/錯身分 fail closed。新增10項持久 unit tests 及既有 validate workflow test step。隔離 run 10/10 PASS、真實測試 artifact ID 16877308041 上傳及 guard PASS，finalize 至 guard log 約36.94秒（含等待/請求時間，不代表內部可見性延遲）；未部署測試 artifact。公開 REST 限流/故障可形成新失敗模式，非同 backend 保證，正式部署仍可能失敗。無新權限、依賴、語料或 benchmark 改動；不宣稱根治。
- 正式 M1 PR、Main CI、fresh Pages及公開 HTTP 讀回待實際完成；先確認再裁決。Node20告警、其他 LG-06 及原 LG-01–08、三 roadmap 保留；CONTINUITY、Authority、History 已同步 PR#61 並讀回，候選更新須按實際證據。非全局結案。

### 7.24 Library GEN 1.3｜M1 Pages 韌性子批正式收據（2026-12-15，Asia/Taipei）

- §7.23 / [PR #62](https://github.com/OPluke11-abula/library/pull/62) 已合併至 Main a7c002c2c14f77b13363524bafed34fde8c837a0，tree f041683c6c1dda2883e943611196923caff22acc 與候選一致；PR CI #49536317036、Main CI #49536921331、[Pages #49536921267](https://github.com/OPluke11-abula/library/actions/runs/49536921267) success。原始日誌確認 artifact 16877728901、github-pages-49536921267-1、4162989 bytes，finalize 至 REST guard log 約37.08秒，內部查得1份並部署成功；[公開HTTP #49537331981](https://github.com/OPluke11-abula/library/actions/runs/49537331981) 2026-12-15T12:13:28Z 首頁及 LIB-101/104 中英4頁 5/5 GET 200，四頁新增標題核對 PASS。HTTP 內容未變不能獨自辨識 workflow revision，部署版由 run 綁定。非全站或實體裝置驗收；本地 DNS 失敗保留。
- M1 Pages 子批 REMOTE_MITIGATION_DELIVERED / HTTP_VERIFIED；非根因確證，REST 限流及內部可見性不等效、歷史 FAIL、Node20 棄用警告、dense-only、真 tokenizer/KV、八點法持久 CI 等仍 OPEN。CONTINUITY/Authority/History 已同步並讀回 PR#62。收據隨 K2 實質增量追加，避免單為自動部署成功再觸發空循環；原 §7.23 候選歷史保留。

### 7.25 Library GEN 1.3｜K2 任務幾何候選驗證（2026-12-15，Asia/Taipei）

- LIB-K2-20261215：LIB-502 中英 +52/−0，三個 H3：指定點/有向法向 SE(3) 左右擾動及 Adjoint、物件對稱與任務等價及公差非遞移反例、共同參考交叉協方差與配準/絕對誤差分離。來源 Solà et al. arXiv:1812.01537 App.D (169),(175),(181–183)、BOP tasks、NIST traceability policy，已核對原文；前輪 NumPy/SciPy 中心差分、adjoint、共同參考及對稱反例 PASS，解析算例非工業實測。本輪未重跑該數學算例。首次 JS replace 對數學雙美元符號的替換誤解被原文還原檢查攔下，未建立錯誤分支；位置拼接後逆向還原 PASS。候選 90164083e0d40577ac30462393855e7720be3851。
- [隔離驗證 49539056354](https://github.com/OPluke11-abula/library/actions/runs/49539056354) success：11 integrity、6 provenance、8 retrieval abstention regression、6 CAG compiler contract PASS；不是 LLM 端到端 RAG/CAG，hash vector 非 neural embedding、lexical MaxSim 非神經 ColBERT、真 tokenizer/KV NOT_RUN、ChatGPT 原生 MCP UNVERIFIED。原 hybrid 品質 gate PASS，Golden R@1/R@5/exact-rule R@5 1，Holdout R@1 .9643、R@5 1、exact-rule R@5 .9643、chunk-rule MRR@5 .9018、4/4 abstain；H28 已作診斷，非完全未見泛化。6/6 定向雙語 rank1/non-abstain、verify-paths、73頁 build、53/53 browser、8/8 viewport PASS（非實體裝置）。32卷64檔、130規則/語系、522 parents、1126 chunks；三報告 source 90164083e0d40577ac30462393855e7720be3851、clean committed corpus、SHA256 207e4af292624f9b8e83ea498b340572bd408e98dfd2fa984944737db8b053cc；生成 commit d115df29b5f0b09607dc5d63724492a3507bf3ed，64/64 corpus blob 相符，僅移入三報告不合併隔離 workflow。延遲非受控比較。此前「RAG/CAG 契約 PASS」專指上述檢索及編譯器測試，不代表模型生成或 cache 執行；既有未結義務不取消。
- K2 CANDIDATE_VERIFIED，正式 PR/Main/Pages/HTTP 及 Drive 同步依實際讀回，不預標 PASS。K6b/K3/K4/K5/F1 及 M1 其他工程義務獨立保留；全部 LG-01–08、三 roadmap、歷史限制不變；無新增付費、實驗、外部委派、排程、通信或其他 Thread 寫入。

### 7.26 Library Maintenance｜任務 A/B 衝刺批次候選（2026-12-26，Asia/Taipei）

- 本批為候選批次，待 PR/CI；尚未合併、部署或公開讀回，不預標 PASS。Owner 2026-12-26 批准 Library 復工後之知識建設與架構裁決：AI-first 三層、LIB-509 為 L1 機器層試點（frontmatter 新增 aliases／last_verified／sources／applicability，zh+en 同步；validator 接受額外欄位，未改 schema）；不全英文、不推倒現有架構。Owner 裁決移除網站與 AI 圖片，獨立基礎設施批次執行（本批不刪 site/assets，知識與基礎設施分開 PR）。
- 任務 A：新增 LIB-509 第一人稱情節記憶與視覺查詢定位（zh+en，33 卷／66 檔／137 規則）。ESOM（WACV 2026）全文與 Ego4D Episodic Memory 官方文件查核：Abstract Oracle 標籤與 Table 1 對調（OD Oracle 31.91%、OT Oracle 40.55%、Dual Oracle 81.92% 以表格為準）；real 配置 Succ 4.02% 且門檻為 spatiotemporal IoU ≥ 0.05，Oracle 為上界非可部署效能；Ego4D 資料須簽授權協議。DAG 雙向同步（503/502/603/801/102 successors、505/506/905 prerequisites，zh+en），總覽索引與 LIB-000 加列。硬體能力 UNVERIFIED，未宣稱裝置端可行性。
- 任務 B：12 候選典籍逐項對帳，目標誤述不存在，補齊缺席區分與修正過度宣稱。LIB-001 新增「知識住在哪裡」（參數／激活／Context／外部記憶／工具）、形狀最小範例、架構分類、教學方法與 RULE-001-06/07；LIB-405 新增 Causal/Padding Mask 節與程式碼遮罩修正；LIB-602 新增 Tokenization→Logits→Softmax→解碼→自迴歸生成主線；LIB-101/104/401 公式修正（奇異值能量平方、下降引理充分條件、條件數正定限定、AdaGrad 條件式、28% 算式、GAP 近似不變、RNN 雅可比）；LIB-203/301/603/703 小補與宣稱降格；觸及卷 LIB-001/405/602 順手加 aliases/last_verified。全部 zh+en 同批。
- 四篇指定文獻查核後收錄：LIB-906 新增「概念改變與知識修訂」節（Chi 1994 理論主張並列動態本體批評、Friedman & Forbus 2011、Friedman et al. 2018 全文查核、Zhang & Fiorella 2024 摘要層級與陰性結果），LIB-904 索引四篇（正式題名、作者、年份、DOI、判定）。不推定與個人經驗之因果。
- 本地驗證（候選工作樹）：validator 11 integrity PASS（33 卷、66 檔、137 規則/語系、DAG 零循環零不對稱、0 broken links）；回歸測試 29/30 PASS，唯一失敗為 provenance clean-committed gate（reports 為 uncommitted_working_tree，須於提交後以乾淨樹重建三報告再驗，非語料缺陷）；RAG build 543 parents、1185 chunks；Holdout hybrid R@1 .9643、R@5 1、MRR .9821、nDCG .9868、exact-rule R@5 .9643、chunk-rule MRR .9018、4/4 abstain，與前基準一致；Golden hybrid volume R@1/R@5 1、exact-rule R@5 .9375（15/16，新章節 chunk 擠出一位，卷冊召回未退步，保留觀察）。代表查詢：zh「視覺記憶 物件檢索」與 en「episodic memory visual query」皆 LIB-509 rank1，zh「權重矩陣 形狀」LIB-001 rank1，無關天氣查詢正確 abstain。site verify-paths/build NOT_RUN（Owner 已裁決移除網站，獨立基礎設施批次刪除）。
- 保留限制：GLOBAL_SCOPE_PARTIAL、SCOPE_NOT_FULLY_RECONCILED、NO_VERIFIED_REPLACEMENT；LG-01–08、三 roadmap、K6b/K3/K4/K5/F1、M1 根因、dense-only 例外、真 tokenizer/KV、實體裝置等既有限制不取消。本批無付費、實驗、外部委派、排程或通信。

### 7.27 Library Infrastructure｜移除網站與 AI 圖片資產收據（2026-12-26，Asia/Taipei）

- **Owner 裁決與基準**：依 Owner 2026-12-26 架構裁決（AI-first 三層架構，知識與基礎設施分開 PR），以 PR #64 合併後 `main` 提交 `1e96bf5125878c827c87fe8bc3d8afb975b22476`（33 卷 / 66 雙語檔 / 137 條不變量）為基準，於分支 `infra/remove-site-assets-20261226` 執行獨立基礎設施移除批次。
- **刪除清單（共 50 檔）**：`site/`（42 檔）、`assets/`（5 張 SVG：`00_grand_roadmap.svg`、`01_principles_navigator.svg`、`02_code_pipeline.svg`、`03_application_cv.svg`、`04_logic_calibration_frontiers.svg`）、`.github/workflows/deploy-pages.yml`（1 檔）、`scripts/pages_artifact_guard.py`（1 檔）、`tests/test_pages_artifact_guard.py`（1 檔）。
- **CI 與現行敘述同步**：`.github/workflows/validate.yml` 移除 `Run Pages Artifact Guard Regression` 步驟並保留其餘 4 項驗證步驟（Provenance、RAG Abstention、CAG Contract、Library Integrity Validator）；`AGENTS.md` 移除或標記網站呈現層相關規範已廢止並更新目錄樹與驗證規則；`README.md` 移除網站入口與 5 處 `assets/*.svg` 引用；`en/README.md` 移除 5 處 `../assets/*.svg` 引用並於 §5 改指 `LIB-000`；`README.en.md` 查核為純入口導向（無網站連結與頁數宣稱）未變動。全部 66 份卷冊正文（`LIB-*.md`）、三份已提交語料報告（`reports/*`）與既有歷史段落（§三、§7.1–§7.26）皆未改動。
- **本地驗證結果**：`python scripts/validate_library.py` 實測 `ALL 11 INTEGRITY INVARIANTS PASSED!`（33 卷 / 66 雙語檔 / 137 條不變量 / 0 循環 / 0 不對稱 / 0 斷鏈）；`python -m unittest -v tests/test_provenance_regression.py tests/test_rag_abstention_regression.py tests/test_cag_contract.py` 實測 `Ran 20 tests ... OK`（Provenance 6/6、RAG Abstention 8/8、CAG Contract 6/6 全數 PASS）。正式 PR CI、squash merge 與合併後 `main` 讀回依遠端實際執行結果確認，不預標 PASS。
- **未完成事項（需 Owner 手動關閉 Pages）與保留限制**：刪除 `.github/workflows/deploy-pages.yml` 與 `site/` 不會自動下線既已上線之 GitHub Pages 靜態站點，**需 Owner 於 GitHub Repository Settings → Pages 手動關閉／取消發布（Unpublish / Disable GitHub Pages）**。雙庫拓樸中 OneDrive Obsidian 主庫已同步至基準，但 §一所列 `d:\GitHub\library` 目錄於本機未存在，零漂移同步維持 `PARTIAL / UNVERIFIED`；LG-01–08（含原 M1 歷史 FAIL 紀錄保留，Pages 部署維護隨網站移除停止）、三項 roadmap 與 `GLOBAL_SCOPE_PARTIAL` 限制保留。本批無新增個人資訊、實驗、付費、排程或外部委派。
