---
call_number: LIB-509
status: reviewed
invariants_count: 5
title: 第一人稱情節記憶與視覺查詢定位 (Egocentric Episodic Memory & Visual Query Localization)
module: Computer-Vision
category: Egocentric-Episodic-Memory-and-Visual-Query-Localization
audience:
  - Undergraduate
  - Graduate-PhD
  - Autonomous-Agent
math_foundations:
  - Streaming Memory Write/Read Contracts & Last-Observed Semantics
  - Data Association under Identity Uncertainty (IoU Gating vs. Probabilistic Association)
  - Spatiotemporal IoU Metrics & Loose-Threshold Success Semantics
  - Oracle Ablation Decomposition (Detection vs. Tracking Bottleneck Attribution)
hardware_target:
  - Wearable Egocentric Streaming (UNVERIFIED device capability; see §六)
  - Edge–Cloud Memory/Query Split (design space, not measured)
created: 2026-12-26
author: Library Maintenance
tags:
  - 圖書館
  - 計算機視覺
  - 第一人稱視覺
  - 情節記憶
  - 視覺查詢定位
  - Ego4D
  - ESOM
  - 物件關聯
  - 自適應記憶
prerequisites:
  - "[[LIB-503 現代物件偵測架構、定位不確定性與遮擋校準 (Modern Object Detection, Localization & Occlusion Reliability)]]"
  - "[[LIB-502 相機射影幾何、對極幾何與運動結構恢復 (Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion)]]"
  - "[[LIB-603 密集檢索、檢索增強生成 (RAG) 與緩存增強生成 (CAG) 系統架構 (Dense Retrieval, RAG & Cache-Augmented Generation Architecture)]]"
  - "[[LIB-801 現代深度學習之模型校準、不確定性估計與過度自信 (Model Calibration & Uncertainty Estimation)]]"
  - "[[LIB-102 機率統計、資訊理論與變分推論基石 (Probability, Information Theory & Variational Inference)]]"
successors:
  - "[[LIB-505 開放詞彙 3D 高斯潑濺與語意場景圖檢索 (Open-Vocabulary 3D Gaussian Splatting & Semantic Retrieval)]]"
  - "[[LIB-506 大語言模型驅動之 3DGS 空間問答、階層場景圖與具身導航 (LLM-Grounded 3D Scene QA, Hierarchical Scene Graphs & Embodied Navigation)]]"
  - "[[LIB-905 前沿視覺與具身多模態專題研發藍圖：五大題目技術全景與消融實證指南 (Frontier Vision & Multimodal Capstone Blueprints - Five Grand Research Specifications)]]"
aliases:
  - egocentric episodic memory
  - visual query localization
  - OVQ2D
  - online VQ2D
  - ESOM
  - Ego4D episodic memory
  - object retrieval
  - data association
  - adaptive visual memory
last_verified: 2026-12-26
sources:
  - "ESOM, WACV 2026 (Open Access PDF, full text verified 2026-12-26)"
  - "Ego4D Episodic Memory official benchmark documentation"
  - "EGO4D/episodic-memory repository (MIT code; dataset under license agreement)"
applicability:
  - egocentric-streaming
  - last-observed-location-semantics
  - oracle-results-are-upper-bounds-not-deployable
  - hardware-capability-unverified
---

> 🌐 **語言切換 / Language**: 🇹🇼 **繁體中文** | [🇺🇸 English (AI Agent & Research Edition)](../en/05_computer_vision/LIB-509%20Egocentric%20Episodic%20Memory%20%26%20Visual%20Query%20Localization%20%28Agent%20EN%29.md)

# 第一人稱情節記憶與視覺查詢定位 (Egocentric Episodic Memory & Visual Query Localization)

## 🧭 拓樸導航與概念座標
- **前置依賴**：[[LIB-503 現代物件偵測架構、定位不確定性與遮擋校準 (Modern Object Detection, Localization & Occlusion Reliability)]]（偵測與定位不確定性）、[[LIB-502 相機射影幾何、對極幾何與運動結構恢復 (Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion)]]（第一人稱相機幾何）、[[LIB-603 密集檢索、檢索增強生成 (RAG) 與緩存增強生成 (CAG) 系統架構 (Dense Retrieval, RAG & Cache-Augmented Generation Architecture)]]（記憶檢索）、[[LIB-801 現代深度學習之模型校準、不確定性估計與過度自信 (Model Calibration & Uncertainty Estimation)]]（信心校準與拒答）、[[LIB-102 機率統計、資訊理論與變分推論基石 (Probability, Information Theory & Variational Inference)]]（關聯不確定性的機率語言）。
- **後續節點**：[[LIB-505 開放詞彙 3D 高斯潑濺與語意場景圖檢索 (Open-Vocabulary 3D Gaussian Splatting & Semantic Retrieval)]]、[[LIB-506 大語言模型驅動之 3DGS 空間問答、階層場景圖與具身導航 (LLM-Grounded 3D Scene QA, Hierarchical Scene Graphs & Embodied Navigation)]]、[[LIB-905 前沿視覺與具身多模態專題研發藍圖：五大題目技術全景與消融實證指南 (Frontier Vision & Multimodal Capstone Blueprints - Five Grand Research Specifications)]]。
- **核心定位**：既有 32 卷無視覺記憶專卷 `[FACT]`。本卷建立「**串流第一人稱影片中，查詢到來之前先決定記什麼、查詢到來之後只能用記憶回答**」的問題形式化，以 Ego4D Episodic Memory benchmark 為任務權威、ESOM（WACV 2026）為目前已查核的線上方法樣本，並把作者報告、已驗證事實與 UNVERIFIED 嚴格分開。本卷不宣稱任何可部署的尋物效能 `[SAFETY_BOUND]`。

> **證據分級約定**：`[FACT]`＝已對原始來源查核；`[LITERATURE_RESULT]`＝作者報告數值，未經本館重現；`UNVERIFIED`＝原始來源未明示或本館尚未查核。效能與效率數字除非另註，皆為作者報告。

---

## 一、💡 學士直觀心智模型：為什麼「記得看過」不等於「知道在哪」？

想像你戴著眼鏡走進廚房，把鑰匙放在流理台上，十分鐘後問：「我的鑰匙在哪？」

1. **離線尋物是開卷考試，線上尋物是閉卷考試**：離線方法可以把整段影片重看很多遍、慢慢找；線上（串流）方法在你放下鑰匙的那一刻還不知道未來會被問什麼，必須**當下就決定要記住什麼**，之後只能翻自己的筆記，不能重看影片 `[FACT]`。這是本卷所有困難的根源。
2. **「最後看到的位置」不是「現在的位置」**：鑰匙可能在你沒看見時被家人拿走。誠實的記憶系統只能回答「最後一次觀測到它在流理台，時間是十分鐘前」，不能宣稱「它現在在流理台」。把推論講成事實，是這類系統最危險的錯誤 `[SAFETY_BOUND]`。
3. **漏看一次，可能永遠找不回來**：如果放下鑰匙的那幾秒偵測器沒認出它、記憶沒寫入，之後再聰明的查詢也無從檢索——寫入端的漏檢在串流設定下是**不可逆**的 `[FACT]`。這與離線方法「重看一次就好」有本質差異。

---

## 二、🎓 任務定義：VQ2D、OVQ2D 與三種位置語意

### 1. 離線 VQ2D（Visual Query 2D Localization）`[FACT]`
Ego4D Episodic Memory 的 VQ2D 任務：輸入一段第一人稱影片 clip 與一張 query 物件裁切圖（query crop），輸出 **response track**——該物件在影片中最後一次出現期間、逐幀的 2D bounding box 軌跡。離線設定允許方法反覆存取整段 clip（包含 query 時點之後的幀），因此本質上是「事後檢索」。

### 2. 線上 OVQ2D（Online VQ2D，ESOM 提出）`[FACT]`
ESOM（WACV 2026）定義 OVQ2D：影片以串流方式到達，**每幀只看一次**；query 在任意時點到來時，系統只能使用先前累積的 compact memory，回答該物件最後一次出現的 response track。作者定位此任務為 application-driven（由穿戴式尋物應用驅動），並指出三個結構性困難：
- **Query 未知先決定記什麼**：寫入時不知道未來查詢的物件，記憶策略必須對未知 query 保持覆蓋。
- **預先維護多次出現**：同一物件多次出現的段落關係（哪段是「最後一次」）必須在串流中持續維護，不能事後整理。
- **預先綁定可檢索表徵**：記憶中的每筆紀錄必須在寫入時就綁好未來能與 query 比對的表徵，查詢時沒有原影片可重新編碼。

### 3. 三種位置語意（本卷的語意契約）`[SAFETY_BOUND]`
任何視覺記憶系統的回答必須區分，混用即為錯誤宣稱：
- **Last Observed Location（最後觀測位置）**：物件最後一次被實際觀測到的位置與時間。這是記憶能直接支持的最強陳述。
- **Inferred Location（推論位置）**：依模型、場景先驗或其他證據推測的當前位置。必須標示為推論並附不確定性，不得冒充觀測。
- **Unknown / Stale State（未知／過期狀態）**：資訊不足、或最後觀測已久到不可信。正確行為是拒答（abstention）或明示過期，而非給出高信心猜測。

高模型信心不改變資訊狀態：未被觀測的物件，其當前位置在資訊論上就是未知的 `[FACT]`。

---

## 三、Ego4D Episodic Memory：benchmark 權威 `[FACT]`

### 1. 四個任務
Ego4D Episodic Memory benchmark 含四個任務，合計約 74K queries、800 小時影片：
- **VQ2D**：視覺查詢 2D 定位（輸入 clip + query crop，輸出 response track 逐幀 bbox）。教授「AI 視覺記憶與尋物」方向對應此任務。
- **VQ3D**：視覺查詢 3D 定位。
- **NLQ**（Natural Language Queries）：自然語言查詢定位。
- **MQ**（Moments Queries）：時刻查詢。

四任務的輸入、輸出與指標不同，**不得跨任務比較數值** `[SAFETY_BOUND]`。

### 2. Response track 與指標
VQ2D 的輸出是逐幀 bbox 軌跡（response track），評分以時空重疊為準。官方 baseline（validation）：SiamRCNN success **43.244**，Improved 版 **47.903** `[FACT]`；其中 43.244 與 ESOM 論文 Table 2 所引數值一致，可交叉確認 `[FACT]`。離線兩階段 baseline 的成本約為 8-GPU 訓練／推論 24 小時加追蹤 1–2 小時（作者／官方文件報告）——這是離線方法的資源量級，不可與線上方法直接比效率而不註明設定差異。

### 3. 資料切分、授權與取得成本 `[FACT]`
- 切分：`vq_train` / `val` / `test_unannotated`，測試經 EvalAI 評估。
- 授權：資料須簽署 **Ego4D License Agreement**，核准約 48 小時，AWS 存取憑證效期 14 天；程式碼為 MIT，但**資料不是自由下載**。
- 容量：完整資料 >5TB，Full Primary 約 7.1TB，benchmark clips 約 1TB。VQ2D 最小必要量理論上只需 VQ clips 與標註，但官方流程先下載 full_scale 再切分（80-core 約 12–24 小時）；**實際最小下載量 UNVERIFIED**。不得把整個 Ego4D 容量誤述為 VQ2D 最小需求，也不得在未查核前宣稱最小量 `[SAFETY_BOUND]`。

---

## 四、ESOM 方法：Object Memory、OMP、QRL `[FACT]`

ESOM 是本館已查核的 OVQ2D 方法樣本，由三個部件組成。以下結構描述經論文全文查核；效能數字見 §五，皆為作者報告。

### 1. Object Memory（物件記憶）
- 每筆實例紀錄為 `[t, bbox, RGB 幀, relevance]`：時間、邊界框、原始 RGB 幀、相關性標記。
- **只保留最近連續段**：write 斷裂（物件消失）時，刪除先前連續出現段——歷史 episode 被主動丟棄。這是 Last Observed 語意的直接實作：系統只能回答「最後一次」，「上上次放在哪」在結構上不可答 `[FACT]`。
- 儲存 RGB 幀帶來隱私與容量成本（見 §六）。

### 2. OMP（Object Memory Population，記憶寫入）
- **OT（Object Tracking）**維護既有物件 ID：信心 > λ_ot 的追蹤結果延續寫入。
- **OD（Object Discovery）**發現新物件：偵測信心 > λ_od 且與既有紀錄 IoU ≤ λ_iou（去重門檻）才寫入新實例。關聯判準是 **IoU 幾何重疊**，不是機率式身分推論。
- **無跨消失 re-identification**：物件消失後重現會被寫成新 ID，同一實體的身分連續性靠查詢端 QRL 表徵比對找回，而非寫入端保證。
- **Relevance 二元過濾**：寫入時以二元 relevance 決定是否保留。消融（作者報告）：關閉 relevance，Succ 由 4.02% 降至 2.68%，查詢時間由 3.1s 增至 24.8s `[LITERATURE_RESULT]`——過濾同時影響準確率與延遲，且幅度都大，顯示記憶內容選擇是系統的一級設計變數。

### 3. QRL（Query Retrieval & Localization，查詢檢索定位）
- Query 特徵與記憶中 c=1 patch 計算相似度，以物件為單位平均，最大值 > λ_ret 判定命中，輸出該物件的 response track。
- 表徵選擇影響顯著：Siam-RCNN 優於 DINOv2（dual-oracle 設定下 81.92% vs 76.00%，作者報告）`[LITERATURE_RESULT]`。注意此比較在 oracle 條件下進行，不代表 real 配置的相對關係必然相同。

### 4. 指標定義（引用時必須連同門檻）`[FACT]`
ESOM 報告 %tAP25、%stAP25、**%Succ**、Size、Time。其中 Succ 定義為 spatiotemporal IoU ≥ **0.05** 即算成功——門檻寬鬆，引用任何 Succ 數字必須明示此門檻，否則會系統性高估定位品質 `[SAFETY_BOUND]`。資料規模為 Ego4D VQ2D 433 小時／54 scenarios／22K queries（作者報告）；**使用 split 未明示，UNVERIFIED**。Size 的分母與 Time 的量測硬體未明示，**UNVERIFIED**。

---

## 五、結果表：real 效能、oracle 上界與不可比對照

### 1. Real 配置 vs Oracle 上界（作者報告，Succ 門檻 IoU ≥ 0.05）`[LITERATURE_RESULT]`

| 配置 | Succ | 說明 |
|---|---|---|
| YOLO + EgoSTARK（real 最佳） | **4.02%** | 記憶 1.7GB、查詢 3.1s（Size 分母／Time 硬體 UNVERIFIED） |
| GDINO 配置（real） | ≤0.72% | 開放詞彙偵測在此管線表現更差 |
| OD Oracle + EgoSTARK（完美偵測） | 31.91% | Oracle 上界，非可部署效能 |
| YOLO + OT Oracle（完美追蹤／關聯） | 40.55% | Oracle 上界，非可部署效能 |
| Dual Oracle（完美偵測＋完美追蹤） | 81.92% | 雙 oracle 上界，仍非 100% |

三點判讀：
- **Real 與 oracle 之間有數量級落差**（4.02% vs 31.91%–81.92%）：目前瓶頸在感知與關聯品質，不在查詢介面。4.02% 是寬鬆門檻（IoU ≥ 0.05）下的 benchmark 數字，**不是可部署尋物效能** `[SAFETY_BOUND]`。
- **追蹤／關聯是比偵測更緊的瓶頸**：完美追蹤（40.55%）> 完美偵測（31.91%）。在其他部件不變下，把關聯做到完美的收益大於把偵測做到完美——這是 oracle 分解的正確讀法，也是本卷對研究方向最重要的一條證據 `[FACT]`（數值對應經查核，見下 erratum）。
- **Dual Oracle 81.92% 仍非 100%**：即使偵測與追蹤都完美，仍有約 18% 失敗，餘誤差在 QRL 檢索與記憶表示。記憶與查詢設計本身是獨立的誤差來源，不是感知修好就自動消失。

### 2. Abstract 標籤對調（erratum 性質）`[FACT]`
ESOM 論文 Abstract 寫 "perfect object tracking (31.91%), discovery (40.55%)"，但 Table 1（row 7–9）、§1、§6.1 一致顯示：**OD Oracle（完美偵測／discovery）+ EgoSTARK = 31.91%，YOLO + OT Oracle（完美追蹤）= 40.55%**，Table 3/5 同組數值一致。Abstract 的 tracking/discovery 標籤與表格相反。引用時以 Table 1／§6.1 為準並註明此對調；若依 Abstract 引用，會把瓶頸歸因完全講反 `[SAFETY_BOUND]`。

### 3. 離線對照不可直接比較 `[FACT]` `[LITERATURE_RESULT]`
離線方法 PRVQL 報告 57.93%、記憶 12.1GB（基於 5 分鐘 clip 假設）、時間 41s–8.3min。ESOM 作者宣稱省 7× 記憶、快 13×，但準確率存在數量級差距，且兩者資訊可用性根本不同（離線可重看全 clip、線上每幀一次）。兩面必須同時寫：效率優勢是真的（作者報告），準確率代價也是真的；把 57.93% 與 4.02% 並列而不註明離線／線上設定差異，是誤導性比較 `[SAFETY_BOUND]`。同理，Ego4D 官方離線 baseline 43.244／47.903（§三）與 OVQ2D 數字不可直接比較。

### 4. 模組指標與下游效能反相關（HOTA 陷阱）`[LITERATURE_RESULT]`
- OD（YOLO）：AP 13.6、Recall 30.7（作者報告）。
- OT 比較：MASA 的 HOTA 50.1 為各追蹤器最高，但其下游 Succ 僅 9.38，遠低於 EgoSTARK 的 31.91（同為 OD Oracle 條件）。作者解釋：OVQ2D 需要的關聯品質（AssA）遠勝偵測品質（DetA），而 HOTA 的合成方式掩蓋了這個權重。
- 教訓：**孤立模組指標（HOTA、AP）不能預測記憶系統的下游效能**。選型與消融必須以下游 Succ／response track 品質為準，模組指標只能作診斷 `[SAFETY_BOUND]`。

---

## 六、失敗模式與缺口 `[FACT]`

1. **漏檢不可逆**：寫入端沒偵測到的物件永遠不在記憶中，查詢端無從補救。OD Recall 30.7（作者報告）意味著大量實例在寫入端就已遺失。
2. **關聯錯誤的連鎖效應**：IoU 關聯錯誤造成身分碎裂、重複紀錄與記憶膨脹；無 re-identification，消失重現即新 ID，身分連續性沒有寫入端保證。
3. **無不確定性量化與校準**：λ_ot／λ_od／λ_iou／λ_ret 為固定門檻，λ_ret 的校準未報告（UNVERIFIED）；系統不輸出「這次回答有多可信」，也沒有 abstention 機制——記憶中沒有的物件與記憶中有但比對失敗的物件，系統行為無法區分。
4. **記憶無界增長**：記憶隨串流長度增長，real 配置因重複物件進一步膨脹；無遺忘、壓縮或容量上限策略。這正是「自適應視覺記憶」要解的問題，目前樣本未解。
5. **只記最後段的語意代價**：歷史 episode 主動丟棄使「上上次」不可答；這是設計選擇而非 bug，但引用時必須明示其語意範圍。
6. **RGB 幀儲存的隱私成本**：記憶保存原始影像幀，第一人稱影片含他人臉孔與私人空間，部署前需隱私設計；論文未處理。
7. **評估範圍限制**：單一 benchmark、split 未明示（UNVERIFIED）、baseline 為作者適配版本；ESOM 程式碼／權重是否公開 UNVERIFIED。
8. **硬體與即時性 UNVERIFIED**：OMP 的即時性、功耗、裝置端可行性未報告；wearable 是研究動機，不是已驗證的部署形態。教授設備型號與權限同樣 UNVERIFIED，不得以本卷宣稱任何特定眼鏡／手機／遠端 GPU 配置可行 `[SAFETY_BOUND]`。

---

## 七、與教授方向的知識缺口對照

教授 2026-12-24 提供的方向為四行：「AI 視覺記憶與尋物」、ESOM（WACV 2026）、Ego4D Episodic Memory、「基於不確定性感知物件關聯與自適應視覺記憶之第一人稱影片物件檢索研究」`[FACT]`。以下對照只做知識缺口定位，不替教授補充未提出的要求、不宣告研究貢獻（研究決策屬 D-project Research 權威）。

| 教授方向要素 | ESOM 現況（已查核） | 缺口性質 |
|---|---|---|
| 不確定性感知物件關聯 | IoU 硬門檻關聯、無身分機率、無 re-id；oracle 分解顯示關聯是最緊瓶頸（40.55% vs 31.91%） | **核心缺口**：關聯不確定性的表示、傳播與決策（何時合併／分裂／保留多假設）未被處理 |
| 自適應視覺記憶 | relevance 二元過濾有效（消融證據），但記憶無界增長、無遺忘／壓縮／容量預算 | **核心缺口**：有限預算下的寫入選擇、遺忘策略與查詢覆蓋率權衡未被處理 |
| 尋物回答的可信度 | 無不確定性輸出、無校準、無 abstention；Last Observed 與當前位置未在介面層區分 | **核心缺口**：回答語意契約（§二.3）與拒答機制未被處理 |
| 第一人稱影片物件檢索 | OVQ2D 任務定義與 benchmark 對接已建立；real Succ 4.02%（寬鬆門檻） | 任務框架可用，效能離可用有數量級距離；離線方法數字不可借用 |

三個核心缺口彼此耦合：關聯不確定性決定記憶寫入的品質，記憶預算決定能保留多少不確定性假設，回答校準決定系統何時該承認不知道。任一單點改進若不以下游 response track 與拒答品質評估，都可能重蹈 §五.4 的模組指標陷阱 `[SAFETY_BOUND]`。

---

## 八、🤖 AI Agent 推論協議與決策不變量 (Agent Invariants & Actionable Contracts)

### [RULE-509-01] Oracle 數值引用與 Abstract 對調防護合約 (Oracle Citation & Erratum Guard)
- **合約等級**: `CRITICAL_INVARIANT`
- **前置條件**: 引用 ESOM 或同類 oracle 分解結果時。
- **量化決策邊界**:
  - ESOM oracle 對應以 Table 1／§6.1 為準：完美偵測 31.91%、完美追蹤 40.55%、雙 oracle 81.92%；Abstract 標籤對調必須註明，嚴禁依 Abstract 歸因瓶頸 `[FACT]`。
  - Oracle 數字必須標示為上界，嚴禁寫成可部署效能或預期效能 `[SAFETY_BOUND]`。
- **執行保證**: 防止瓶頸歸因講反與上界冒充實績。

### [RULE-509-02] Succ 門檻與跨設定比較合約 (Loose-Threshold & Cross-Setting Comparison Guard)
- **合約等級**: `CRITICAL_INVARIANT`
- **前置條件**: 引用 VQ2D／OVQ2D 任何 Succ、AP 或延遲數字時。
- **量化決策邊界**:
  - ESOM Succ 必須連同「spatiotemporal IoU ≥ 0.05」門檻引用 `[FACT]`。
  - 離線（VQ2D、PRVQL、官方 baseline）與線上（OVQ2D）數字嚴禁直接比較；並列時必須註明資訊可用性差異（可重看全 clip vs 每幀一次）`[SAFETY_BOUND]`。
  - 四個 Episodic Memory 任務（VQ2D/VQ3D/NLQ/MQ）之間嚴禁跨任務比較數值。
- **執行保證**: 防止寬鬆門檻與設定差異造成的系統性高估。

### [RULE-509-03] 位置語意契約 (Last-Observed Semantics Contract)
- **合約等級**: `SAFETY_CRITICAL`
- **前置條件**: 設計或評估任何視覺記憶尋物系統的回答介面時。
- **量化決策邊界**:
  - 回答必須區分 Last Observed、Inferred、Unknown/Stale 三種語意（§二.3）；推論位置必須標示推論與不確定性，資訊不足或過期必須拒答或明示過期。
  - 嚴禁以模型信心宣稱未觀測物件的當前位置已知 `[SAFETY_BOUND]`。
- **執行保證**: 防止把記憶陳述冒充當前事實。

### [RULE-509-04] 模組指標選型防護合約 (Module-Metric Selection Guard)
- **合約等級**: `QUALITY_BOUND`
- **前置條件**: 為記憶系統選型偵測器／追蹤器或報告消融時。
- **量化決策邊界**:
  - 嚴禁僅以 HOTA／AP 等孤立模組指標選型或宣稱改進；必須報告下游 response track 指標（Succ 連同門檻）。ESOM 證據：HOTA 最高者下游 Succ 反而最低（9.38 vs 31.91，作者報告）`[LITERATURE_RESULT]`。
  - 關聯品質（AssA 類）與偵測品質（DetA 類）必須分開報告，不得以合成指標掩蓋權重。
- **執行保證**: 防止孤立評估誤導系統設計。

### [RULE-509-05] 未驗證範圍揭露合約 (Unverified-Scope Disclosure)
- **合約等級**: `BOUNDARY_GUARD`
- **前置條件**: 引用本卷涉及部署、硬體、資料取得或效率的陳述時。
- **量化決策邊界**:
  - 以下一律標 UNVERIFIED，不得補猜：ESOM split、Size 分母、Time 硬體、OMP 即時性／功耗／裝置端可行性、λ 值與校準、VQ2D 最小下載量、ESOM 程式碼／權重公開狀態、教授設備型號與權限。
  - Ego4D 資料引用必須註明授權門檻（簽署 License Agreement、核准約 48h、憑證 14 天），不得寫成自由下載 `[FACT]`。
- **執行保證**: 防止把動機、假設與未查核事項寫成事實。

---

## 九、📚 權威論文與同行評審文獻 (Canonical & Peer-Reviewed References)

1. **ESOM（WACV 2026）**
   - *Paper*: "Online Episodic Memory Visual Query Localization with Egocentric Streaming Object Memory" (ESOM), *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV 2026)*. [Open Access PDF](https://openaccess.thecvf.com/content/WACV2026/papers/Manigrasso_Online_Episodic_Memory_Visual_Query_Localization_with_Egocentric_Streaming_Object_WACV_2026_paper.pdf). 查核範圍：全文，含 Table 1/2/3/5、§1、§3、§6.1；Abstract oracle 標籤對調見 §五.2。程式碼／權重公開狀態 UNVERIFIED。
2. **Ego4D Episodic Memory Benchmark**
   - *Benchmark*: [Ego4D Episodic Memory 官方文件](https://ego4d-data.org/docs/benchmarks/episodic-memory/)（四任務、response track、切分、baseline）。*Code*: [`EGO4D/episodic-memory`](https://github.com/EGO4D/episodic-memory)（MIT；資料另受 Ego4D License Agreement 約束）。
3. **本館查核紀錄**
   - 批次 2 ESOM／Ego4D 原始來源查核（2026-12-26）：本卷全部 `[FACT]` 與 UNVERIFIED 分級的依據；效能數字為作者報告，未經本館重現。
