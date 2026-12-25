---
call_number: LIB-001
status: source-verified
invariants_count: 7
title: 深度學習第一性原理先修精要：模型如何學習的六大基石 (Deep Learning First Principles - The Six Pillars of How Models Learn)
module: Fundamentals-First-Principles
category: Deep-Learning-Primer
audience:
  - Undergraduate
  - Beginner-CSIE
  - Autonomous-Agent
math_foundations:
  - High-Dimensional Vector Spaces & Linear Maps
  - Directional Derivatives & Negative Gradient Flow
  - Categorical Probability Distributions & Softmax Normalization
hardware_target:
  - CPU / GPU Tensor Cores
  - Dynamic Memory Allocation in PyTorch Autograd
created: 2026-09-22
author: Luke
tags:
  - 圖書館
  - 第一性原理
  - 深度學習入門
  - 神經網路
  - 損失函數
  - 反向傳播
  - 最佳化器
  - CNN特徵提取
  - 評估指標
prerequisites:
  - "[[LIB-000 圖書館總覽與拓樸導覽系統 (Grand Library Index & Navigator)]]"
successors:
  - "[[LIB-101 線性代數與高維幾何變換本質 (Linear Algebra & High-Dimensional Geometry)]]"
  - "[[LIB-102 機率統計、資訊理論與變分推論基石 (Probability, Information Theory & Variational Inference)]]"
aliases:
  - parametric knowledge
  - distributed representation
  - activations
  - context
  - external memory
  - weight matrix shape
  - architecture taxonomy
last_verified: 2026-12-26
---

> 🌐 **語言切換 / Language**: 🇹🇼 **繁體中文** | [🇺🇸 English (AI Agent & Research Edition)](../en/00_overview/LIB-001%20Deep%20Learning%20First%20Principles%20%28Agent%20EN%29.md)

# 深度學習第一性原理先修精要：模型如何學習的六大基石 (Deep Learning First Principles - The Six Pillars of How Models Learn)

## 🧭 拓樸導航與概念座標
- **前置依賴**：[[LIB-000 圖書館總覽與拓樸導覽系統 (Grand Library Index & Navigator)]]。
- **後續節點**：[[LIB-101 線性代數與高維幾何變換本質 (Linear Algebra & High-Dimensional Geometry)]]、[[LIB-102 機率統計、資訊理論與變分推論基石 (Probability, Information Theory & Variational Inference)]]。

> 「在急於推導微積分連鎖律與證明損失函數凸性之前，我們必須先回答一個最根本的物理問題：機器究竟是透過什麼機制，將隨機的雜訊旋鈕調整為能夠辨識貓狗、理解語言與生成藝術的神經網路？」
> —— *資訊工程與 AI 博士研究員導言*

---

## 🏛️ 前言：先搞懂模型怎麼學，再去看複雜公式

許多資工系同學在修習「機器學習」或「深度學習」課程時，往往在第一週就被高維空間投影、海森矩陣（Hessian Matrix）與測度論符號勸退。然而，現代人工智慧的本質並非晦澀難解的魔法，而是一套**極度簡潔、優雅且符合物理直覺的動態反饋系統**。

本卷專為**大二、大三資工系學生（如中原資工同學）、專題研究新手與自主 AI 代理人**量身打造。我們遵循**費曼學習法（Feynman Technique）與第一性原理**，暫時屏除繁瑣的符號包袱，從最底層的機械直覺切入，帶你徹底弄懂**模型是怎麼學會看懂世界、承認錯誤並持續進化的**。

---

## 🧭 一、六大核心基石循序深度解剖

```
┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
│ 1. 神經網路架構 │ ───>  │  2. 損失函數    │ ───>  │ 3. 反向傳播梯度 │
│ 旋鈕轉動與前向  │       │  嚴格監考官打分 │       │ 倒推連鎖律抓戰犯│
└─────────────────┘       └─────────────────┘       └─────────────────┘
         │                                                   │
         ▼                                                   ▼
┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
│ 6. 綜合評估指標 │ <───  │ 5. CNN 特徵抽取 │ <───  │  4. 最佳化器    │
│ Precision/Recall│       │ 邊緣到物體積木  │       │ 腳步大小與慣性輪│
└─────────────────┘       └─────────────────┘       └─────────────────┘
```

---

### 1. 神經網路本體 (Neural Network)
#### (1) 它到底是什麼？
神經網路不是科幻電影中有自我意識的仿生腦細胞，它本質上是**「一台內部裝有成千上萬個音量旋鈕的非線性特徵變換機」**。
你將一組代表現實世界的原始數字（例如圖片的像素灰階值、房子的坪數與屋齡）灌入機器前端，它透過層層旋鈕的加權放大與折疊，最終在出口端吐出另一組數字（例如這張圖屬於貓、狗或車的機率分配）。

#### (2) 資料流向：`input → layer → output`
* **輸入層 (Input Layer, $x$)**：現實資料的向量化表示。設輸入維度為 $d$，$x = [x_1, x_2, \dots, x_d]^T$。
* **隱藏層 (Hidden Layers, $h$)**：網路在內部自我提煉的中間特徵。第一層可能只在乎微小局部，第二層開始關注特徵組合。
* **輸出層 (Output Layer, $\hat{y}$)**：最終任務決策。若是迴歸任務，輸出連續數值；若是分類任務，輸出各類別的機率分佈。

#### (3) 核心旋鈕：Weight（權重）與 Bias（偏置）
* **權重 (Weight, $W$)**：每一條連線上的**「增益倍率（重要性）」**。如果某個特徵對預測結果有決定性影響，網路會將對應的 $W$ 調大；如果是無用雜訊，$W$ 會被調至接近 $0$。
* **偏置 (Bias, $b$)**：神經元的**「預設啟動門檻」**。即便所有輸入特徵皆為 $0$，該神經元本身依然保有的基礎傾向。
* **參數 (Parameters)**：全網路中所有 $W$ 與 $b$ 的集合。常聽到的「70B 大模型」，指的就是機器內部擁有 700 億個旋鈕。
* **非線性激活函數 (Activation Function, 如 ReLU)**：
  如果只有線性矩陣乘法 $z = Wx + b$，即便堆疊一百層，根據矩陣乘法的結合律，它本質上依然等價於單一線性變換。激活函數 $\text{ReLU}(z) = \max(0, z)$ 的作用是**「將高維幾何空間摺疊」**，賦予網路逼近任意複雜非線性決策邊界的能力。

#### (4) 生成模型中的 generator(z) 是什麼？
* **$z$ 是什麼？**：$z$ 是一組從簡單分佈（如高斯分佈 $\mathcal{N}(0, \mathbf{I})$）隨機抽樣的潛在特徵向量（Latent Vector）。你可以把它想像成**「一顆蘊含無限可能性的隨機種子」**。
* **人的工作 vs. 模型的自主學習**：
  * **人類工程師的工作**：設計生成器網路架構（Generator Architecture），例如決定堆疊多少層轉置卷積（ConvTranspose）、加入多少殘差塊與通道維度。
  * **神經網路自己的工作**：**「到底該怎麼把這串看似無意義的隨機雜訊數字 $z$，一步步精確轉換（Mapping）成一張栩栩如生的人臉或風景？」——這個高維幾何對應函數，完全是由模型在訓練過程中，透過反向傳播的梯度自我調整出來的！**

---

### 1.5 知識住在哪裡：參數／激活／Context／外部記憶／工具

上一節說參數是「全網路所有 $W$ 與 $b$ 的集合」。那模型的「知識」到底住在哪裡？這是理解現代 AI 系統最容易混淆、也最關鍵的一個區分。先給結論：**一個 AI 系統裡至少有五種不同的「狀態」，它們的持久性、來源與更新方式完全不同，混為一談就會推出錯誤結論**（例如「我把文件貼給模型，它就學會了」）。

#### (1) 參數知識（Parametric Knowledge）：壓縮進旋鈕裡的規律，不是資料庫

訓練結束後，模型學到的東西以**參數（Parameters）**的形式存在，也就是那幾十億個 $W$ 與 $b$ 的數值本身。這種知識稱為**參數知識（Parametric Knowledge）**，它有兩個重要性質：

* **不是逐條儲存**：模型內部沒有一張「事實表」可以 `SELECT`。訓練資料的規律被壓縮、攤分到所有參數的數值關係裡；問模型一個問題，它是即時用這些參數「算」出答案，而不是去查一條紀錄。這也是為什麼模型會一本正經地給出不存在的引用——它在生成「看起來合理的文字」，不是在回傳查到的列。
* **但可能記住特定訓練內容（Memorization）**：壓縮不等於完全遺忘。重複出現、或模型容量相對資料過大時，某些訓練片段（例如常見的程式碼片段、公開文本段落）可能被近乎原樣記住並重現。所以正確說法是「通常不是逐條儲存，但不保證不記憶特定內容」。

參數知識的持久性最高：它跟著模型權重檔走，換一台機器載入同一個權重檔，知識還在；但它也最難修改——改一個事實通常不能只動一個參數，要重新訓練或微調（Fine-tuning），而且可能牽動其他能力。

#### (2) 分散式表示（Distributed Representation）：一個概念不住在單一神經元裡

參數知識之所以不是資料庫，根源在**分散式表示（Distributed Representation）**：一個概念（例如「貓」、「過去式」）不是由某一個專屬神經元負責，而是由**許多神經元的激活模式共同編碼**；反過來，每個神經元也同時參與許多概念的表示。

最小範例：假設某層只有 3 個神經元，概念 A 的表示是模式 $[0.9, 0.1, 0.5]$、概念 B 是 $[0.8, 0.2, 0.1]$。沒有哪個神經元「等於」A 或 B；A 與 B 相似，是因為它們的模式向量接近。這帶來兩個後果：(i) 系統對局部損傷有韌性，少幾個神經元不會讓某個概念整批消失；(ii) 你無法指著某個參數說「這就是它記住的那句話」——知識是攤開的，不是定址的。

#### (3) 參數（Parameters）vs 激活值（Activations）：旋鈕設定 vs 電流讀數

* **參數**是訓練後固定下來的旋鈕設定，不隨輸入改變。同一顆模型、同一份權重，參數永遠一樣。
* **激活值（Activations）**是某一次輸入通過網路時，各層神經元當下算出的中間數值（例如第 1 節的隱藏層 $h$）。換一個輸入，激活值全部換一組；運算結束，它們原則上就消失了（除非被刻意快取，例如 LLM 的 KV Cache，那是工程快取，不是知識儲存，見 LIB-602）。

用電路比喻：參數是電阻值的設定，激活值是這次通電時的電流讀數。把兩者混淆，會誤以為「模型這次想到了某件事，所以它永久記住了」——激活只證明這次算出了這個中間結果，不證明任何持久改變。

#### (4) 訓練（Training）vs 推論（Inference）：只有前者改參數

* **訓練（Training）**：用資料算 Loss、反向傳播算梯度、Optimizer 更新參數（第 2–4 節的閉環）。這是唯一會改變參數知識的標準流程。
* **推論（Inference）**：參數凍結，只做前向計算，把輸入變成輸出。你和聊天模型的一問一答，絕大多數是純推論。

因此：**在對話裡糾正模型，不等於它學會了**。這次對話裡它改口，是因為你的糾正進了 Context（見下），影響了這次的激活計算；開一個新對話、Context 清空，它通常會回到參數知識的原樣。除非服務商另外把對話拿去訓練或寫入外部記憶，否則參數一個位元都沒變。

#### (5) Context、外部記憶、RAG、工具呼叫：推論時臨時借來的知識

推論時模型能用的資訊不只參數，還有四種「外掛」來源，必須分開：

* **Context（上下文）**：這次請求實際餵進模型的全部輸入——系統提示、對話歷史、你貼上的文件、檢索結果、工具回傳值，經 Tokenization 後成為輸入序列。它只活在這一次（或這串）請求裡，長度有上限，超出就被截斷或遺忘。
* **外部記憶（External Memory）**：存在模型之外的持久儲存，例如資料庫、檔案、向量索引、產品幫你保存的「記憶」條目。它跨對話存在，但**不在參數裡**；要用時必須先被讀出來、放進 Context，模型才看得到。
* **RAG（Retrieval-Augmented Generation，檢索增強生成）**：推論時先用查詢去外部記憶檢索相關片段，再把片段塞進 Context 讓模型據以回答（機制細節見 LIB-603）。RAG 改的是「這次看到什麼」，不是「模型知道什麼」。
* **Tool Calling（工具呼叫）**：模型輸出一個結構化請求，由外部程式實際執行（查資料庫、跑程式碼、呼叫 API），結果再以文字形式回到 Context。模型本身沒有執行任何事，它只是「開口要求」，執行與結果都在模型之外。

**最重要的一句**：外部資料經 Tokenization、Embedding 進入 Context 參與運算，**不代表模型參數已更新**。使用外部記憶或 RAG 是推論技巧，不等於完成參數學習；把文件貼給模型一百次，它的權重也不會因此改變。反過來，參數知識有截止日期、會過時，這正是 RAG 與工具存在的理由——用可即時更新的外部來源，補參數知識的靜態與不可定址。

| 狀態 | 住在哪裡 | 跨對話持久？ | 會改參數？ | 典型失效方式 |
| :--- | :--- | :--- | :--- | :--- |
| 參數知識 | 權重檔的 $W$、$b$ | 是（隨模型） | 只有訓練能改 | 過時、幻覺、記住訓練片段 |
| 激活值 | 這次運算的記憶體 | 否 | 否 | 輸入一換全部重算 |
| Context | 這次請求的輸入序列 | 否（除非重送） | 否 | 超長截斷、被無關內容稀釋 |
| 外部記憶 | 資料庫／檔案／向量索引 | 是 | 否 | 沒被檢索到就等於不存在 |
| 工具結果 | 外部程式執行後回傳 | 否（除非存檔） | 否 | 工具錯誤、結果未進 Context |

（五者狀態的系統架構版對照見 LIB-703；RAG 檢索機制見 LIB-603；「Training vs Inference 後果區分」的最精確表述見 LIB-906，建議交叉引用。）

#### (6) 形狀最小範例：一層全連接層的 $Y = XW + b$ 到底有幾個旋鈕

用最常見的寫法（資料在左、權重在右，俗稱 $XW$ 表示法）看一層普通全連接層：

$$Y = XW + b$$

設輸入特徵數為 4、輸出特徵數為 3。逐項數清楚：

* **權重形狀**：$W$ 是 $4 \times 3$（輸入維度 × 輸出維度），共 $4 \times 3 = 12$ 個權重。每個輸出特徵都連到全部 4 個輸入，所以是 3 組、每組 4 條連線。
* **偏置**：每個輸出特徵一個偏置，共 3 個。這一層參數總數 $= 12 + 3 = 15$。
* **一批資料**：若有 $N$ 筆資料，輸入 $X$ 是 $N \times 4$，則 $N \times 4$ 乘 $4 \times 3$ 得到輸出 $Y$ 為 $N \times 3$。中間的 4 必須對齊（輸入特徵數），$N$ 原樣通過——**批次大小不影響參數量**，參數只由特徵維度決定。
* **更高維輸入**：線性層沿最後一個維度運算。若輸入形狀是 $2 \times 3 \times 4$（可以想成 2 組、每組 3 個位置、每個位置 4 個特徵），套上同一個 $4 \times 3$ 的 $W$，輸出是 $2 \times 3 \times 3$：前面的維度原樣保留，只有最後的特徵維度 4 被換成 3。這正是 Transformer 裡每個 Token 共用同一組線性層權重的形狀基礎（見第 3 小節分類表）。

**框架轉置警告**：同一個數學層，不同框架的儲存形狀可以互為轉置。PyTorch 的 `nn.Linear(in_features=4, out_features=3)` 內部權重形狀是 $(out, in) = (3, 4)$，因為它算的是 $Y = XW^T + b$。所以看到權重形狀 $(3,4)$ 不代表「輸入 3、輸出 4」，要先確認該框架的約定。形狀本身不決定語意，約定才決定。

**五種「維度」不要混**：初學者最常把下面五件事都叫「維度」，但它們是五個不同的量：

| 量 | 意思 | 本範例的值 |
| :--- | :--- | :--- |
| 模型深度（Depth） | 層數（計數慣例各家不同，要註明） | 1 層 |
| 特徵維度（Feature Dimension） | 某一層每個位置的向量長度 | 輸入 4、輸出 3 |
| 資料張量形狀（Tensor Shape） | 一批資料實際的形狀 | $N \times 4$ 或 $2 \times 3 \times 4$ |
| 權重矩陣形狀（Weight Shape） | 單一層 $W$ 的形狀（依框架約定） | $4 \times 3$（PyTorch 存 $(3,4)$） |
| 參數空間維度（Parameter Space Dimension） | 全模型參數總數 $P$，即 $\theta \in \mathbb{R}^P$ 的 $P$ | 本層 15（全模型另計） |

另外兩個定義，現在先立好，後面第 2、3 節會用到：

* **偏微分（Partial Derivative）**：多變數函數對其中一個變數的局部變化率，定義上**其他獨立變數固定不動**。$\frac{\partial \mathcal{L}}{\partial w_i}$ 問的是「只把 $w_i$ 動一微米、其他旋鈕都不動，Loss 變多少」。注意「定義上固定」不等於「訓練只能更新一個參數」：梯度（Gradient）就是把每個參數的偏導數收集成的向量，反向傳播用連鎖律一次有效率地算出全部，不必為每個權重重跑一次完整模型；Optimizer 再依梯度（與可能的歷史狀態）同時更新所有參數。偏微分是定義、反向傳播是計算演算法、Optimizer 是更新規則，三者不是互相取代的技術。
* **Loss 可以是負數**：Loss 是否為負取決於它的定義（例如某些對數似然型目標、或帶正則項的複合目標），「Loss 是負的」本身不代表出錯，要看該 Loss 的定義域與相對變化。

---

### 2. 損失函數 (Loss Function)：模型怎麼知道自己錯了？
#### (1) 嚴格的監考官 (The Referee)
在剛開機時，網路內部的所有旋鈕都是隨機亂數（隨機初始化）。給它一張貓的圖片，它可能盲猜「這是波音 747 飛機」。
**損失函數（Loss Function, $\mathcal{L}$）就是負責給模型打考卷的監考官**。它拿模型的預測值 $\hat{y}$ 與真實標籤（Ground Truth, $y$）進行比對，計算出一個代表「當前預測有多糟糕」的單一純量懲罰分數（Scalar Loss）。
* **核心鐵律**：Loss 越低代表旋鈕配置越好；Loss 越高代表模型胡言亂語。

#### (2) 兩大經典任務的評分規則
1. **迴歸問題（猜測數值大小，如預測房價、物體邊界座標）**：
   * **MSE (Mean Squared Error，均方誤差)**：
     $$\mathcal{L}_{\text{MSE}} = \frac{1}{N} \sum_{i=1}^N (y_i - \hat{y}_i)^2$$
     *直覺*：就像打靶測量彈著點距離靶心差幾公分。差 1 公分罰 1 分，差 10 公分罰 100 分，差越遠懲罰呈平方倍暴增。
2. **分類問題（猜測物體類別，如貓/狗、良品/瑕疵品）**：
   * **Cross-Entropy Loss（交叉熵損失）**：
     $$\mathcal{L}_{\text{CE}} = -\sum_{c=1}^C y_c \log(\hat{y}_c)$$
     *直覺*：**賭盤賠率懲罰**。若真實標籤是「貓」，模型預測「是貓的機率為 99%」，$-\log(0.99) \approx 0.01$（懲罰微乎其微）；但若模型預測「是貓的機率僅 1%」，$-\log(0.01) \approx 4.6$（監考官重重扣分！）。模型越自信地猜錯，懲罰將呈現對數級劇烈爆炸。

#### (3) 深入第一性原理：為什麼分類 Loss 不用直覺的 1 - P，偏要用 -log(P)？
在機器學習初學者看來，若預測機率為 $P \in [0, 1]$，真實標籤為 $y = 1$，直覺上的線性誤差就是 $1 - P$。為什麼全人類的深度學習框架不採用 $\mathcal{L}_{\text{linear}} = 1 - P$，而必須採用負對數 $\mathcal{L}_{\text{CE}} = -\log(P)$？

這背後蘊含著微積分鏈鎖律、資訊理論與凸最佳化的三大數學本質：

1. **微積分鏈鎖律的神級對消 vs. 致命梯度飽和 (The Gradient Cancellation)** `[DERIVATION]`：
   在神經網路中，機率 $P$ 是未歸一化 Logit 分數 $z$ 經由 Sigmoid 激活得出的：
   $$P = \sigma(z) = \frac{1}{1 + e^{-z}}, \quad \frac{\partial P}{\partial z} = P(1 - P)$$
   * **若採用直覺線性損失 $\mathcal{L}_{\text{linear}} = 1 - P$**：
     對 Logit $z$ 求導：
     $$\frac{\partial \mathcal{L}_{\text{linear}}}{\partial z} = \frac{\partial \mathcal{L}}{\partial P} \cdot \frac{\partial P}{\partial z} = (-1) \cdot P(1 - P) = \mathbf{-P(1 - P)}$$
     🚨 **`[SAFETY_BOUND]` 梯度飽和陷阱**：若模型犯下離譜錯誤（例如真實值為 1，但模型預測 $z = -10$，機率 $P \approx 0.000045$），此時梯度大小為 $-0.000045 \times (1 - 0.000045) \approx \mathbf{0}$！模型錯得越徹底，Sigmoid 越深陷平坦飽和區，**反向傳播的推動力反而歸零（梯度消失／網絡腦死）**，參數徹底卡死無法修正。
   * **若採用負對數交叉熵 $\mathcal{L}_{\text{CE}} = -\log(P)$**：
     對 Logit $z$ 求導：
     $$\frac{\partial \mathcal{L}_{\text{CE}}}{\partial z} = \frac{\partial \mathcal{L}}{\partial P} \cdot \frac{\partial P}{\partial z} = \left(-\frac{1}{P}\right) \cdot P(1 - P) = \mathbf{P - 1} = \mathbf{P - y}$$
     ✨ **`[FACT]` 完美對消**：對數求導產生的倒數項 $\frac{1}{P}$，在代數上**精準消滅了** Sigmoid 導函數中的 $P$！
     - 當模型錯得極其離譜（$P \to 0$）時，梯度大小為 $|0 - 1| = \mathbf{1}$（保持最大極限修正力道，全力推進！）。
     - 當模型預測完全正確（$P \to 1$）時，梯度平滑歸零（$1 - 1 = 0$）。
     - 梯度與未歸一化誤差呈現乾淨的線性關係，徹底消除了輸出層的梯度飽和。

2. **夏農資訊理論與驚奇度 (Surprisal & Relative Entropy)** `[FACT]`：
   - 根據夏農資訊理論，事件的自資訊（驚奇度）定義為 $I(x) = -\log P(x)$。預測大概率事件（$P \to 1$）幾乎不包含額外資訊量；而以極低機率預測真實事件（$P \to 0$）意味著巨大的不確定性破壞，懲罰呈對數級無界發散（$-\log P \to \infty$）。
   - 最小化交叉熵等價於極大似然估計（Maximum Likelihood Estimation, MLE），在分佈層面等價於最小化真實分佈與模型分佈之間的相對熵（Kullback-Leibler 散度 $D_{\text{KL}}(y \parallel P)$）。

3. **最佳化景觀的嚴格凸性與深度網路非凸邊界 (Strict Convexity & Non-Convex Boundaries)** `[DERIVATION]`：
   - 若採用線性損失 $\mathcal{L}_{\text{linear}}(z) = 1 - \sigma(z)$ 或在分類中搭配 MSE，對 Logit $z$ 而言是非凸函數，且在嚴重錯誤處導函數 $\sigma'(z) \to 0$ 會誘發大片平坦的梯度死區與不良鞍點。
   - 交叉熵損失對純量 Logit $z$ 展開為：$-\log \sigma(z) = \log(1 + e^{-z})$（即 Softplus 函數），其二階導數 $\frac{\partial^2}{\partial z^2} = P(1 - P) > 0$ 在有限定義域上滿足**嚴格凸性（Strictly Convex）**。
   - **`[SAFETY_BOUND]` 理論邊界界定**：
     - 在**單層廣義線性模型（經典邏輯迴歸 $z = w^T x + b$）**中，Affine 變換保持凸性，損失對參數 $(w, b)$ 呈現凸性（若特徵矩陣滿秩則為嚴格凸），消除了 MSE 的非凸鞍點困境；但若資料嚴格線性可分，未正則化的最大似然估計會使權重向量發散（$\|w\| \to \infty$），實務上必須加入 $L_2$ 正則化以保證有限極值點。
     - 在**多層深度神經網路**中，非線性隱藏層的複合映射使整體參數景觀呈現高度非凸性（Non-convex）。此時交叉熵的核心優勢在於輸出層梯度的代數對消 $\frac{\partial \mathcal{L}}{\partial z} = P - y$，使模型在嚴重犯錯時仍具備恆定的線性推動力，杜絕輸出層梯度飽和與腦死，而非賦予深層網路全域凸性。
     - **教材常見迷思勘誤（單調激活函數 vs. 損失函數凸性）** `[FACT]` `[SAFETY_BOUND]`：部分入門教材或簡報常宣稱「當激活函數具有單調性（Monotonicity）時，能保證網路的損失函數是凸函數」。嚴格數理上，此命題**僅在單層廣義線性模型（Single-layer GLM）搭配指數族自然配對損失（如邏輯迴歸搭配二元交叉熵）時成立**；一旦進入 $L \ge 2$ 之多層神經網路，即便激活函數嚴格單調，層間權重矩陣乘積 $W^{(2)} \sigma(W^{(1)} x)$ 與隱藏層神經元排列對稱性（Permutation Symmetry）必然產生大量鞍點與非凸極值區。
   - **Sigmoid 非零中心化輸出（Non-Zero-Centered Output）導致權重梯度同號與 Zig-Zag 鋸齒收斂證明** `[DERIVATION]`：
     為何隱藏層應避免使用 Sigmoid $\sigma(u) \in (0, 1)$？設下一層某神經元之線性組合為 $z = \sum_{i=1}^d w_i a_i + b$，其中輸入激活值 $a_i = \sigma(u_i) > 0$ **恆為正數**。對第 $i$ 個權重求偏導：
     $$\frac{\partial \mathcal{L}}{\partial w_i} = \frac{\partial \mathcal{L}}{\partial z} \cdot \frac{\partial z}{\partial w_i} = \delta \cdot a_i, \quad \text{其中 } \delta = \frac{\partial \mathcal{L}}{\partial z}$$
     由於 $a_i > 0$ 恆正，同一神經元所有權重梯度的正負號完全受單一純量 $\delta$ 綁定：
     $$\text{sign}\left(\frac{\partial \mathcal{L}}{\partial w_i}\right) = \text{sign}(\delta), \quad \forall i \in \{1, \dots, d\}$$
     這意味著在單次梯度更新中，權重向量 $\Delta \mathbf{w} = -\eta \delta \mathbf{a}$ **要麼全部分量同時增加（$\Delta w_i > 0, \forall i$），要麼全部同時減少（$\Delta w_i < 0, \forall i$）**，幾何上被禁錮於全正象限或全負象限（Orthant Restriction）。若真實最優權重方向需要 $w_1$ 增加而 $w_2$ 減少，模型無法沿對角線直達，只能被迫以低效的「Z 字形鋸齒路徑（Zig-Zagging Dynamics）」緩慢逼近（LeCun et al., *Efficient BackProp*, 1998）。改用零均值激活函數（如 Tanh、ELU、GELU）或引入 BatchNorm / LayerNorm 將特徵拉回零中心（$\mathbb{E}[a_i] \approx 0$），即可解放全象限自由更新。
   - **`from_logits=True` 融合算子與 Log-Sum-Exp 防下溢數值穩定性** `[DERIVATION]` `[SAFETY_BOUND]`：
     在工程實作中，若先獨立計算 $\hat{y}_c = \frac{e^{z_c}}{\sum_j e^{z_j}}$ 再代入 $-\log(\hat{y}_c)$，當某類別 Logit $z_c \ll 0$（例如 $z_c = -100$）時，FP32 指數運算 $e^{-100} \approx 3.7 \times 10^{-44}$ 會直接發生浮點數下溢（Underflow）歸零為 `0.0`，隨即觸發 `log(0.0) = -inf` 與 `NaN` 崩潰。因此，生產級代碼必須將未歸一化 Logits 直接傳入 `F.cross_entropy(logits, target)`（或 Keras `from_logits=True`），在底層透過減去最大值 $M = \max_k z_k$ 的 **Log-Sum-Exp 恆等式**完成單趟數值穩定計算：
     $$\mathcal{L}_{\text{CE}}(z, c) = -\log \frac{e^{z_c - M}}{\sum_{j=1}^K e^{z_j - M}} = -z_c + M + \log \sum_{j=1}^K e^{z_j - M}$$
     確保指數項最大為 $e^0 = 1$、對數內總和嚴格介於 $[1, K]$ 之間，徹底根除上下溢。

---

### 3. 反向傳播與梯度 (Backpropagation / Gradient)
#### (1) 梯度 (Gradient, $\nabla \mathcal{L}$)：多維濃霧中的指路羅盤
* **生活直覺：盲人下山**。
  想像你雙眼被蒙住，置身於濃霧瀰漫的崎嶇山頂（高 Loss 區域）。你的目標是走到地勢最低的山谷底部（最小化 Loss）。
  你雖然看不見山谷在哪裡，但雙腳可以感受腳下每踩一步的**傾斜坡度**：
  * **梯度（Gradient）是一根指向「地勢爬升最快」的向量**。
  * 因此，如果你想要盡快下山，你的本能是轉身朝著**「梯度的反方向（負梯度方向，$-\nabla \mathcal{L}$）」**邁出腳步！

#### (2) 反向傳播 (Backpropagation)：微積分連鎖律倒推抓戰犯
既然監考官算出模型錯了 100 分，我們該如何知道**到底是第 1 層的第 3 個旋鈕該調，還是第 5 層的第 8 個旋鈕該調？**
* **直覺比喻**：一家大企業年底虧損一億元，董事長向下追究財務長責任，財務長追究研發主管責任，研發主管追究基層工程師責任。
* 在數學上，這透過微積分的**連鎖律 (Chain Rule)** 實現：
  $$\frac{\partial \mathcal{L}}{\partial W_l} = \frac{\partial \mathcal{L}}{\partial a_L} \cdot \frac{\partial a_L}{\partial a_{L-1}} \cdots \frac{\partial a_{l+1}}{\partial z_l} \cdot \frac{\partial z_l}{\partial W_l}$$
* **前向傳播 (Forward Pass)**：訊號從左向右流動，計算各層輸出與最終 Loss。
* **反向傳播 (Backward Pass)**：誤差從右向左流動，利用連鎖律把總損失分攤到每一個旋鈕上，計算出偏微分 $\frac{\partial \mathcal{L}}{\partial W}$（即「這個旋鈕若往右轉一微米，整體 Loss 會上升或下降多少」）。

---

### 4. 最佳化器 (Optimizer) 與學習率 (Learning Rate)
知道了每個旋鈕該往哪個方向旋轉，接下來的問題是：**每次旋轉的幅度應該跨多大？**

#### (1) 學習率 (Learning Rate, $\eta$)：邁出的步伐大小
$$\text{新旋鈕設定} = \text{舊旋鈕設定} - \eta \cdot \text{梯度}$$
* **學習率過大 ($\eta = 10.0$)**：盲人一步跨出十里，直接跨過山谷摔上對面峭壁，甚至摔出地圖外，導致 Loss 爆炸變成 `NaN`（數值溢位）。
* **學習率過小 ($\eta = 10^{-7}$)**：盲人每次只挪動一奈米，耗費一百年還走不出山頂平原，陷入訓練停滯。
* **合適的學習率 ($\eta = 10^{-3} \sim 10^{-4}$)**：步伐沉穩、精準下山。

#### (2) 常見最佳化器家族演進
* **SGD (Stochastic Gradient Descent)**：老老實實的一階步伐。缺點是在峽谷地形容易在兩壁來回震盪，前進緩慢。
* **Momentum（動量）**：替盲人裝上**具備物理質量的滾動保齡球**。順著斜坡往下滾時會累積慣性速度，遇到小型坑洞（局部凹陷）能靠動量直接衝過。
* **Adam (Adaptive Moment Estimation)**：**動量慣性 + 獨立自適應油門**。
  * Adam 會替全網路的每一個旋鈕記錄歷史梯度。
  * 頻繁劇烈變動的旋鈕，自動幫它踩煞車防止失控；極少變化的平緩旋鈕，自動加大油門推進。是現代深度學習（LLM、Vision Transformer）工程實作的第一首選。

#### (3) 🌟 工程實踐心態校正：寫程式不用手刻數學，那我們到底在學什麼？
* **現代深度學習框架已經替你封裝了底層數學**：
  在 PyTorch 或 TensorFlow 中，`nn.Linear()` 已經把底層 BLAS 矩陣乘法完全封裝；`loss.backward()` 已經在底層建立了動態計算圖，自動推導微積分連鎖律；`optimizer.step()` 已經替你執行了高維梯度的數值位移。
* **身為現代 AI 工程師與研究員，你的核心職責不是當人肉計算機，而是掌控三大靈魂**：
  1. **模型架構設計 (Model Architecture)**：如何組織網路拓樸（CNN、Transformer、殘差連線、正規化）。
  2. **損失函數制定 (Loss Function)**：如何為任務設計精準的監考官（交叉熵、IoU Loss、對抗損失）。
  3. **訓練與資料流把控 (Training & Data Pipeline)**：學習率排程、Batch Size、正規化與資料增強。

#### (4) 既然不用手刻數學，為什麼數學仍然無比重要？（Debug 的四大多維透視鏡）
**「學數學不是為了每行 Code 都自己手算，而是幫你理解模型為什麼有效，以及在訓練崩潰時提供一雙能看穿黑盒子的眼睛！」**
當你在實務中遇到以下四大災難時，不懂數學的人只能在黑暗中亂猜，懂數學的人一眼就能定位問題所在：
1. **梯度消失 (Gradient Vanishing) 與爆炸 (Exploding)**：
   * *現象*：網路深層的 Loss 突然變成 `NaN`，或者網路前幾層的權重動也不動。
   * *數學透視*：連鎖律是多個雅可比矩陣的連乘。若激活函數導數小於 1（如 Sigmoid），連乘 10 層後梯度趨近於 0；若權重奇異值大於 1，連乘後數值指數量級溢位。解決之道是改用 ReLU、加入殘差連線（ResNet）或使用 LayerNorm。
2. **模式崩潰 (Mode Collapse)**：
   * *現象*：生成模型永遠只生成同一張人臉，喪失所有多樣性。
   * *數學透視*：生成器找到了判別器的一個局部脆弱極小點，生成分佈的支撐集發生維度坍縮，目標分佈的熵值驟降。
3. **Loss 卡在平原動彈不得 (Loss Plateau / Stagnation)**：
   * *現象*：訓練了好幾個 Epoch，Loss 絲毫不降。
   * *數學透視*：高維空間中極少出現純局部極小點，絕大多數都是「鞍點（Saddle Point）」。梯度的模長接近 0，但海森矩陣特徵值正負交錯。SGD 在鞍點寸步難行，必須切換為具備二階估計與自適應油門的 Adam。
4. **特徵條件數惡化 (Ill-conditioned Surface)**：
   * *現象*：學習率稍微設大一點 Loss 就暴衝，設小一點又走不動。
   * *數學透視*：特徵未做標準化，導致損失曲面像一個極端狹長的狹谷（長短軸比例失衡，條件數過大）。梯度方向與山谷底部的真實方向幾乎垂直，造成兩壁瘋狂震盪。解法是強制加入 Batch Normalization 或 LayerNorm。
5. **In-place 原地操作（結尾帶底線 `_`）的記憶體機制與 Autograd 致命雷區**：
   * *現象*：為了節省顯存，將操作全改成 `add_`、`mul_`，結果模型在 `loss.backward()` 時突然拋出：
     `RuntimeError: one of the variables needed for gradient computation has been modified by an inplace operation...`
   * *底層機制與安全界限* `[FACT]` `[SAFETY_BOUND]`：
     - **記憶體分配原理**：常規操作 `y = x + 1` 會向 CUDA Caching Allocator 申請全新顯存區塊（`StorageImpl`）；而帶底線的原地操作 `x.add_(1)` 直接在原顯存緩衝區上改寫數值，不產生中繼張量，確實可顯著降低顯存峰值。
     - **反向鏈鎖律的現場依賴**：微積分求導通常需要前向傳播的原始輸入值（例如 $y = x^2$ 的導數為 $2x$）。若在計算圖中執行 In-place 塗改，原始數值被摧毀，反向傳播將無法正確求導。
     - **PyTorch 版本計數器哨兵 (`version_counter_`)**：每個張量均維護版本號，任何 In-place 修改使版本號遞增。若 Autograd 節點發現被依賴張量的版本已被修改，便會觸發硬性防禦拋出 RuntimeError。
     - **工程決策邊界** `[DESIGN_DECISION]`：
       1. **強制使用 In-place**：優化器權重與動量更新（`with torch.no_grad(): p.add_(-lr * grad)`），防止百億參數模型每步更新複製權重導致 OOM；推論階段（`@torch.inference_mode()`）；LLM KV-Cache 靜態槽位填入。
       2. **嚴格禁用 In-place**：模型前向傳播（Forward Pass）中參與梯度的路徑，尤其是殘差連線（Residual Stream）與分支跳躍結構。
       3. **編譯器時代優化**：在 PyTorch 2.0+ `torch.compile` 下，優先保持純函數式（Out-of-place）代碼，使 TorchInductor 能自由進行垂直循環融合與自動緩衝區復用（Buffer Reuse），兼具代碼純粹性與零多餘記憶體開銷。

---

### 5. CNN 與特徵抽取 (Feature Hierarchy)
全連接網路（DNN）若處理高解析度圖片（如 $1920 \times 1080 \times 3$），展開為一維向量會產生數百萬個輸入，破壞像素在二維空間中的鄰近幾何關聯。**卷積神經網路 (CNN) 透過滑動窗口（卷積核 Filter）掃描整張影像，完美模擬了人類視覺皮層的層次化特徵提取**。

#### 影像如何被一層層組裝成認知？（樂高積木原理）
```
[原始像素矩陣] ──> [第一層卷積核: 邊緣幾何] ──> [中間層卷積核: 紋理部件] ──> [深層卷積核: 語意物件]
 1920x1080x3           水平線/垂直線/邊界             圓弧/格子/毛皮斑紋            輪胎/車窗/動物五官
```

1. **淺層特徵 (Low-level: Edges & Gradients)**：
   * 卷積核（通常為 $3 \times 3$ 矩陣）在影像上做滑動點積。
   * 淺層卷積核自發學會類似影像處理的 Sobel 濾鏡：左側權重為負、右側為正，滑過明暗邊界時輸出極大值，精準抓出**水平線、垂直線條與高對比角點**。
2. **中層特徵 (Mid-level: Textures & Motifs)**：
   * 將淺層抽取出的線條加以組合，產生「同心圓」、「棋盤格」、「多邊形」與「毛髮紋理」。
3. **深層特徵 (High-level: Parts & Semantic Objects)**：
   * 隨著多層池化（Pooling）或步長卷積，神經元的**感受野 (Receptive Field)** 逐步擴大至整張影像。
   * 網路開始辨識「車輪」、「車門」、「貓耳」與「眼睛」等具備完整物理意義的語意部件，最後拍板定案分類類別。

---

### 5.5 架構分類地圖：DNN 是總稱，Attention 是機制

初學者常把 DNN、MLP、CNN、RNN、Transformer 當成五個互斥的選項，好像一個模型只能選一個標籤。實際關係是「總稱／家族／機制」三個不同層次：

| 名詞 | 層次 | 是什麼 | 與其他名詞的關係 |
| :--- | :--- | :--- | :--- |
| DNN（Deep Neural Network） | 總稱 | 泛指「深層」神經網路（多層非線性變換的網路） | MLP、CNN、RNN、Transformer 只要夠深，都可以是 DNN；DNN 與它們**不是互斥分類** |
| MLP（Multilayer Perceptron） | 家族 | 全連接層堆疊（第 1 節的 $Y=XW+b$ 加激活） | 最基本的 DNN 形態；常作其他架構內部的子模組（如 Transformer 的 FFN） |
| CNN（Convolutional Neural Network） | 家族 | 用卷積做局部連接與權重共享（第 5 節） | 可與 Attention 混用；現代視覺模型常是 CNN＋Transformer 混合體 |
| RNN（Recurrent Neural Network） | 家族 | 沿序列逐步遞迴、隱藏狀態傳遞 | 處理序列的舊主流；與 Transformer 是「同任務、不同機制」，也可混合 |
| Transformer | 家族（完整架構） | 以 Attention 為核心、加上殘差、正規化、FFN 等組成的完整架構 | 內部含 MLP 子模組；「用了 Attention」不等於「是 Transformer」 |
| Attention（注意力機制） | **機制**（不是完整架構） | 依 Query 與 Key 的相似度，對 Value 做加權混合的運算 | 可裝進 CNN、RNN、Transformer 或其他架構；單獨的 Attention 不構成一個完整模型 |

兩個最常混淆的點，單獨說清：

* **逐 Token 共用權重 vs Attention 交互**：Transformer 裡的線性層（Q/K/V 投影、FFN）是對每個 Token **獨立套用同一組權重**（形狀上就是第 1.5 節的 $2 \times 3 \times 4 \to 2 \times 3 \times 3$，位置維度原樣通過，Token 之間不交換資訊）。真正讓 Token 彼此「看見」對方的是 Attention 的加權混合那一步。把兩者分開，才看得懂為什麼 Transformer 能平行處理整段序列、又能建模長距離依賴（機制細節見 LIB-405）。
* **相鄰層全連接矩陣不是通用形式**：$Y=XW+b$ 的稠密矩陣只是 MLP 的權重形式。CNN 的權重是小型卷積核（靠滑動共享）、RNN 的權重是遞迴矩陣、Attention 的核心是 Q/K/V 投影加資料相依的混合權重（混合權重由輸入即時算出，不是固定參數）。看到「權重」先問是哪一種架構的權重，不要預設都是一張大矩陣。

---

### 6. 模型評估指標 (Evaluation Metrics)：別被準確率騙了！
模型訓練完成後，我們不能只依賴單一 Loss 數值來驗收成效，必須透過具備嚴格統計意義的評估指標。

#### (1) 分類評估：Accuracy 陷阱與混淆矩陣
* **準確率 (Accuracy) 的欺騙性**：
  在極度不平衡的資料集（例如 1000 個人中只有 1 個罕見重症患者），模型只要投機取巧、盲目預測所有人「完全健康」，其 Accuracy 便高達 **99.9%**！但此模型在醫療實務上完全是致命的廢物。
* **混淆矩陣的兩大靈魂指標（抓小偷比喻）**：
  * **Precision（精確率 / 查準率）**：**「寧缺勿濫」**。
    * 當警報器大響喊「抓到小偷了！」，其中到底有幾成真的是小偷？
    * 公式：$\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}}$。
    * *關鍵場景*：垃圾郵件過濾（絕不能把教授或主管的重要錄取信誤殺至垃圾箱）。
  * **Recall（召回率 / 查全率）**：**「寧可抓錯，不可放過」**。
    * 全場所有混進來的小偷當中，警報系統成功揪出了幾成？漏掉了幾個？
    * 公式：$\text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}$。
    * *關鍵場景*：癌症篩檢、交通違規停車科技執法、動態唇紋生物特徵防偽。
  * **ROC 曲線門檻掃描幾何與 AUC 機率意義** `[FACT]` `[DERIVATION]`：
    * 二元分類器輸出連續分數 $s(x) \in [0, 1]$，隨判定門檻 $\tau$ 由 $1.0$ 逐步調降至 $0.0$，真正率 $\text{TPR}(\tau) = \frac{\text{TP}(\tau)}{P}$（縱軸，成功抓出多少正類）與假正率 $\text{FPR}(\tau) = \frac{\text{FP}(\tau)}{N}$（橫軸，誤抓多少負類）同步單調非減：每當門檻跨過一個真實正樣本，軌跡垂直向上移動 $\frac{1}{P}$；每跨過一個真實負樣本，軌跡水平向右移動 $\frac{1}{N}$，理想頂點為左上角 $(\text{FPR}=0, \text{TPR}=1)$。
    * **ROC-AUC（曲線下面積）之 Wilcoxon-Mann-Whitney 統計等價性**：$\text{AUC} = \int_0^1 \text{TPR}(\text{FPR}) \, d(\text{FPR}) = P(s(x^+) > s(x^-))$，即隨機抽取一個正樣本 $x^+$ 與一個負樣本 $x^-$ 時，模型給正樣本打分高於負樣本的機率（門檻無關之排序分辨力指標）。

#### (2) 物件偵測評估：框得準不準？
* **IoU (Intersection over Union，交併比)**：
  * 物件偵測模型輸出一個預測框（Bounding Box $B_{\text{pred}}$），人類標註標註出真實框（$B_{\text{gt}}$）。
  * **$\text{IoU} = \frac{\text{Area}(B_{\text{pred}} \cap B_{\text{gt}})}{\text{Area}(B_{\text{pred}} \cup B_{\text{gt}})}$**
  * 重疊比例越高，IoU 越接近 1.0；工業界一般規定 $\text{IoU} \ge 0.5$（或 $0.75$）才算成功擊中目標。
* **mAP (Mean Average Precision，平均精度均值)**：
  * 物件偵測（如 YOLOv8、RT-DETR）與頂級競賽唯一的黃金公認指標。
  * 它在多組不同的分類信心門檻與 IoU 門檻（如 $\text{mAP}_{50}$ 與嚴苛的 $\text{mAP}_{50:95}$）下，積分計算 Precision-Recall 曲線下的面積，代表模型在「位置框得準」與「類別認得對」上的全能綜合實力。

---

## 📐 二、數學先修三件套：只補直覺，不背公式

在進入更深層的理論推導前，腦海中只需烙印以下三個直觀幾何概念：

| 數學工具 | 在深度學習裡的角色 | 核心直覺心智模型 |
| :--- | :--- | :--- |
| **Vector（向量）** | **資料的特徵身份證** | 空間中的一根帶方向箭頭。一張圖片、一段文字或一組感測數據，本質上都是高維空間中的一個座標點。 |
| **Matrix（矩陣）** | **空間變換機 (Transform)** | 矩陣乘以向量 ($Ax$)，不是死板的九九乘法，而是將空間中的那根箭頭進行**「旋轉、拉伸、剪切與降維投影」**。 |
| **Gradient（梯度）** | **最陡峭的爬升方向** | 單變數叫切線斜率，多變數叫梯度向量。它永遠指向高維曲面上升最劇烈的地方；機器學習要降低誤差，所以必須**反向行走（負梯度）**。 |
| **Probability（機率）與 Softmax** | **不確定性分配與賭盤籌碼** | 模型最後算出來的原始數值（Logits）可能很大或有負數（如 $[3.2, -1.5, 0.4]$）。**Softmax 函數利用指數將它們映射為總和為 1.0 的機率值**，代表模型在各選項上下注的籌碼比例。 |

---

## 🗺️ 三、頂尖工程師必經的七階學習拓樸路徑

依據第一性原理，深度學習技術的演進並非隨機發生，每一代新架構都是為了解決前一代的痛點而生：

```mermaid
flowchart LR
    NN["1. Neural Network<br>(多層感知機 MLP)"] --> Loss["2. Loss & Target<br>(設定優化目標)"]
    Loss --> BP["3. Backpropagation<br>(梯度反傳抓戰犯)"]
    BP --> CNN["4. CNN & Features<br>(視覺局部空間先驗)"]
    CNN --> Det["5. Object Detection<br>(錨框、分類與邊框定位)"]
    Det --> Trans["6. Tracking & Transformer<br>(跨時空注意力對齊)"]
    Trans --> Gen["7. GAN & Diffusion<br>(生成式模型與流匹配)"]
```

1. **第一階：神經網路本體 (Neural Network)** $\to$ 搞懂線性變換與 ReLU 空間折疊。
2. **第二階：損失定義 (Loss Function)** $\to$ 搞懂監考官如何將現實問題抽象為純量懲罰分數。
3. **第三階：誤差反饋 (Backpropagation)** $\to$ 掌握連鎖律與梯度流動，理解旋鈕如何自主更新。
4. **第四階：卷積視野 (CNN & Features)** $\to$ 引入平移不變性與局部感受野，終結全連接網路參數量爆炸問題。
5. **第五階：物件偵測 (Object Detection)** $\to$ 從「整張圖是什麼」演進至「圖中有哪些東西、分別在哪裡」（對齊 YOLO 與高空遙感微小物件偵測研究）。
6. **第六階：連續追蹤與注意力 (Tracking & Transformer)** $\to$ 引入時間軸（連續訊框追蹤）與全局關聯（Self-Attention），消滅卷積長距離依賴盲區（對齊行人 ReID 與大語言模型）。
7. **第七階：生成革命 (GAN / Diffusion / Flow Matching)** $\to$ 從判別標籤躍升至學習真實分佈並從純雜訊中生成宇宙萬物（對齊館藏 [[LIB-406 生成模型前沿：從隨機微分方程 (SDE) 擴散模型到最佳傳輸流匹配 (Flow Matching) 與 DiT 革命 (Generative Frontiers - From Score-Based SDE Diffusion to Optimal Transport Flow Matching & DiT Revolution)|LIB-406]] 與 3DGS 視角生成）。

---

### 插節：怎麼學才學得進去——先定位障礙，再增加知識

本卷的寫法本身就是一種教學主張，這裡把它明說，方便讀者自學時套用、也方便教學者檢查。先聲明證據等級：以下方法來自**單一個人案例的理解突破經驗**（卡在「權重矩陣與相鄰神經網路層如何對應」，建立正確對應後貫通），**不是普遍有效性驗證**，不推定因果；與文獻的關係是「操作規則的銜接」，不是「文獻證明了本方法」。

1. **優先建立結構—資料—數學的對應**：先回答「這個符號對應到架構的哪一塊、資料的哪個維度」，再談公式推導。對應沒建立之前，堆更多公式只會增加負擔。
2. **明確解釋每個維度與符號代表什麼**：例如第 1.5 節的五種維度表——先分清「這次說的維度是哪一種」，一半的形狀困惑會自動消失。
3. **使用最小完整範例，避免頻繁更換案例**：一個 4→3 的小例子從頭用到尾（形狀、參數量、偏微分、更新），比十個各講一半的大例子有效。案例一換，讀者要重新對應，認知負擔花在搬家而不是理解。
4. **先定位理解障礙，再增加知識**：卡住時先診斷「到底是哪個對應錯了」，而不是把整章重講一遍。特別要分清：是**事實記錯**（補事實即可），還是**類別歸屬錯**（例如把 Context 當成參數知識、把激活值當成記憶）——後者補再多事實也無效，必須重新歸類（此診斷觀點銜接 Chi, Slotta & de Leeuw 1994 的概念改變理論；該文為理論主張而非實驗結論，且有動態本體觀的後續批評，詳見 LIB-906）。
5. **區分數學原理、演算法與硬體實作**：偏微分是數學定義、反向傳播是演算法、GPU 平行化是硬體實作；三層混講，讀者會以為「不用手刻數學」等於「數學不重要」（第 4 節 (3)(4) 已處理此誤解）。
6. **用新案例檢查理解與遷移，並分清近／遠遷移**：學完用一個沒見過的同型問題驗證（近遷移）；跨領域的遠遷移不會自動發生，需要另外設計練習與測量，不要用近遷移的成功宣稱遠遷移成立（銜接 Zhang & Fiorella 2024：鷹架式自我解釋提示改善錯誤修正與近遷移，遠遷移無效；該文為摘要層級查核，邊界見 LIB-906）。
7. **錯誤回饋要鷹架化，不要只叫人「自己想想」**：有效的自我解釋提示有結構——先定位錯誤在哪一步、再對照正確原理、最後做一題同型題確認。無結構的「請自我解釋」與不給提示無顯著差異（同上文獻的陰性結果）。
8. **保留競爭解釋，局部增量修訂**：修正理解時不要把舊想法整批刪掉，先保留「舊解釋在哪些情況成立、新解釋多解釋了什麼」，再局部更新。這既是學習方法，也是本圖書館修訂知識的原則（計算模型版見 Friedman & Forbus 2011、Friedman, Forbus & Sherin 2018 的知識修訂框架，詳見 LIB-906；四篇文獻索引見 LIB-904）。
9. **保留適用條件與必要例外**：每個結論都標明「在什麼條件下成立、例外是什麼」（例如「參數知識通常非逐條儲存，但可能記憶訓練片段」）。沒有條件的結論，遷移到新情境時最容易出錯。

讀者自學檢查法：每學完一節，試著用自己的話回答三問——(i) 這節的每個符號對應到什麼實物？(ii) 給我一個沒見過的同型例子，我算得出來嗎？(iii) 這個結論在什麼情況下不成立？三問都答得出，才算學進去；答不出，先定位是哪一問卡住，再回頭補那一塊，而不是整卷重讀。

---

## 💻 四、極簡可執行實作：25 行 PyTorch 玩具神經網路從零閉環訓練

以下代碼展示了一個完全自包含的神經網路最小閉環。請觀察權重旋鈕如何在計算 Loss、執行 `.backward()` 與 `optimizer.step()` 之後**自動發生數值位移**：

```python
import torch
import torch.nn as nn
import torch.optim as optim

# 1. 製造玩具資料：學習目標為 y = 2 * x_1 + 3 * x_2
torch.manual_seed(42)
X = torch.tensor([ [1.0, 2.0], [2.0, 3.0], [3.0, 1.0], [4.0, 3.0] ], dtype=torch.float32)
Y = torch.tensor([ [8.0], [13.0], [9.0], [17.0] ], dtype=torch.float32)

# 2. 定義極簡雙層神經網路 (包含線性旋鈕與 ReLU 折疊)
model = nn.Sequential(
    nn.Linear(2, 4),  # 第一層：2 個輸入特徵 -> 4 個隱藏神經元 (W1, b1)
    nn.ReLU(),        # 激活函數：折疊空間
    nn.Linear(4, 1)   # 第二層：4 個隱藏神經元 -> 1 個最終輸出 (W2, b2)
)

criterion = nn.MSELoss()                       # 監考官：均方誤差
optimizer = optim.SGD(model.parameters(), lr=0.01) # 最佳化器：SGD 下山步伐

# 3. 觀察訓練前第一層權重
w_before = model[0].weight.clone()

# 4. 執行一步完整的學習閉環
optimizer.zero_grad()               # [重要合約] 清空前一次的殘留梯度
predictions = model(X)              # 1. 前向傳播 (Forward Pass)
loss = criterion(predictions, Y)    # 2. 監考官計算錯誤 (Compute Loss)
loss.backward()                     # 3. 反向傳播抓戰犯 (Backward Pass)
optimizer.step()                    # 4. 最佳化器調整旋鈕 (Update Weights)

# 5. 驗證權重是否確實更新
w_after = model[0].weight
assert not torch.equal(w_before, w_after), "權重未更新，請檢查計算圖是否斷開！"
print(f"訓練成功！單步 Loss 由 {loss.item():.4f} 開始下降，權重旋鈕已自主更新。")
```

---

## 🤖 五、AI Agent 新手除錯與推論不變量合約

為保證自律 AI 代理人或學生在建構訓練腳本時不犯下隱蔽錯誤，所有程式碼必須遵守以下五條不變量合約：

### `[RULE-001-01]` 梯度歸零防累加不變量 (Zero Gradient Invariant)
* **合約等級**：`CRITICAL_INVARIANT`
* **規範**：在呼叫 `loss.backward()` 之前，必須嚴格執行 `optimizer.zero_grad(set_to_none=True)`。
* **物理違規後果**：PyTorch 預設會累加梯度。若未清除，上一個 Batch 的梯度將與當前 Batch 疊加，導致有效學習率變相擴大數倍，引發權重震盪與訓練發散。

### `[RULE-001-02]` 學習率診斷與數值爆炸防範不變量 (Learning Rate Stability)
* **合約等級**：`CRITICAL_INVARIANT`
* **規範**：若前 5 個 Epoch 內訓練 Loss 出現 `NaN` 或 `Inf`，Agent 必須強制將學習率降低一個數量級（除以 10），並檢查輸入特徵是否已執行標準化（Z-score 或 $[0, 1]$ Normalization）。
* **物理違規後果**：未標準化的過大輸入特徵搭配過激學習率，將使矩陣相乘瞬間超出 FP32/FP16 表示範圍。

### `[RULE-001-03]` 類別不平衡評估指標防詐欺不變量 (Metric Integrity)
* **合約等級**：`HIGH_INVARIANT`
* **規範**：當正負樣本比例失衡超過 $3:1$ 時，嚴禁單獨以 Accuracy（準確率）作為模型上線或收斂指標；必須強制回報 Precision, Recall, F1-Score 與混淆矩陣。
* **物理違規後果**：盲目追求高 Accuracy 將掩蓋模型在少數關鍵類別（如瑕疵、癌症）完全喪失召回率的致命缺陷。

### `[RULE-001-04]` 特徵感受野與張量維度對齊不變量 (Tensor Shape Trace)
* **合約等級**：`CRITICAL_INVARIANT`
* **規範**：在編寫任何自訂 CNN 或特徵提取層時，必須在註解中明確標註每一層的四維張量形狀 `(Batch, Channel, Height, Width)`，並驗證空間特徵圖在進入最終分類頭前不會坍縮至 $< 1 \times 1$。
* **物理違規後果**：過度的池化下採樣會導致微小目標（如遠距交通號誌、微小病灶）在進入深層前即因特徵圖縮減至 $1 \times 1$ 而徹底湮滅。

### `[RULE-001-05]` 零中心化隱藏層激活與融合 Logits 交叉熵數值穩定不變量 (Zero-Centered Activation & Fused Logit CE Invariant)
* **合約等級**：`STABILITY_CRITICAL`
* **規範**：(1) 深層網路之內部隱藏層嚴禁單獨採用非零中心化的 Sigmoid 激活函數（防止下游權重梯度 $\frac{\partial \mathcal{L}}{\partial w_i} = \delta \cdot a_i$ 因 $a_i > 0$ 被迫全同號而引發 Zig-Zag 鋸齒收斂），必須採用 ReLU/GELU/Tanh 或搭配 BatchNorm/LayerNorm；(2) 分類交叉熵損失必須直接接收未歸一化 Logits（PyTorch `F.cross_entropy(logits, y)` 或 Keras `from_logits=True`）以執行融合 Log-Sum-Exp 減最大值技巧，嚴禁手動先取 `softmax`/`sigmoid` 再呼叫 `torch.log()`。
* **物理違規後果**：手動分離計算 `log(softmax(z))` 在 $|z| > 88.7$（FP32）或 $|z| > 11.0$（FP16）時會因指數下溢為 `0.0` 直接產生 `-inf` 與 `NaN` 梯度崩潰。

### `[RULE-001-06]` 知識狀態類別不變量 (Knowledge-State Category Invariant)
* **合約等級**：`HIGH_INVARIANT`
* **規範**：Agent 在陳述模型「知道／記住／學會」某事時，必須標明該知識所屬狀態類別——參數知識、激活值、Context、外部記憶或工具結果——且嚴禁將 Context 內容、RAG 檢索結果或工具回傳宣稱為參數更新或模型已學習。未經訓練流程（Loss＋反向傳播＋Optimizer 更新）或外部記憶寫入，不得宣稱知識已持久化。
* **物理違規後果**：類別混淆會導致錯誤的系統決策，例如以為貼文件等於訓練、以為對話糾正會跨 session 生效，進而在新對話中重蹈同一錯誤且無從除錯。

### `[RULE-001-07]` 維度語意與框架轉置不變量 (Dimension Semantics & Framework Transpose Invariant)
* **合約等級**：`HIGH_INVARIANT`
* **規範**：Agent 在推導或除錯張量形狀時，必須逐項標明所指為深度、特徵維度、資料張量形狀、權重矩陣形狀或參數空間維度中的哪一種；引用權重形狀時必須註明框架約定（例如 PyTorch `nn.Linear` 存 $(out, in)$ 並計算 $Y = XW^T + b$），嚴禁僅憑形狀數字推定輸入／輸出語意。
* **物理違規後果**：維度混淆與轉置誤讀會使形狀推導整串錯位，輕則參數量估計錯誤，重則在形狀恰好可廣播時靜默算出語意錯誤的結果而不報錯。

---

## 📚 六、經典文獻與先驅典籍引證

1. **反向傳播算法奠基之作 (Nature 1986)**
   * *Paper*: Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). "Learning representations by back-propagating errors." *Nature*, 323(6088), pp. 533-536.
   * *Contribution*: 奠定微積分連鎖律於多層神經網路反向梯度更新的理論基礎。
2. **現代卷積神經網路開山之作 (IEEE 1998)**
   * *Paper*: LeCun, Y., Bottou, L., Bengio, Y., & Haffner, P. (1998). "Gradient-based learning applied to document recognition." *Proceedings of the IEEE*, 86(11), pp. 2278-2324.
   * *Contribution*: 提出 LeNet-5，確立卷積滑動、權重共享與池化下採樣的三大視覺黃金法則。
3. **自適應矩估計最佳化器經典 (Adam / ICLR 2015)**
   * *Paper*: Kingma, D. P., & Ba, J. (2015). "Adam: A Method for Stochastic Optimization." *International Conference on Learning Representations (ICLR 2015)*.
   * *Contribution*: 結合一階動量與二階中心矩，奠定現代深度學習主流 Optimizer 地位。
4. **殘差學習里程碑 (ResNet / CVPR 2016 最佳論文)**
   * *Paper*: He, K., Zhang, X., Ren, S., & Sun, J. (2016). "Deep Residual Learning for Image Recognition." *IEEE Conference on Computer Vision and Pattern Recognition (CVPR 2016)*, pp. 770-778.
   * *Contribution*: 提出 Shortcut 殘差連線，突破深層神經網路梯度消失瓶頸。
5. **深度學習實踐專著 (2022)**
   * *Book*: 《深度學習－使用TensorFlow 2.x》. 全華圖書, ISBN: 9786263282223.
   * *Contribution*: 深入淺出解析神經網路前向計算、反向自動微分與實務卷積視覺架構，對齊本卷教學實踐。

---

## 📖 七、權威公開課對齊與文字精華速讀手冊 (Open Courseware & Full Textual Digest)

> 💡 **學習提示**：本專題收錄由國際權威（Stanford Online / DeepLearning.AI Andrew Ng）講授之經典機器學習與深度學習課程影音對齊清單。若不習慣觀看英文影音，本手冊已將六大播放清單之**核心數理直觀、架構推導與工程經驗**全數萃取為以下高密度文字筆記，供直接閱讀自學。

### 1. 權威影音文獻對齊索引 (Open Courseware Reference Index)
* 📺 **單元 0 [經典機器學習專項]**：[Machine Learning Specialization](https://www.youtube.com/playlist?list=PLkDaE6sCZn6FNC6YRfRQc_FbeQrF8BwGI)（線性迴歸、邏輯迴歸、正則化、決策樹、隨機森林、無監督聚類）
* 📺 **單元 1 [深度學習專項 C1]**：[Neural Networks and Deep Learning](https://www.youtube.com/playlist?list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0)（計算圖、向量化、激活函數、L 層神經網路）
* 📺 **單元 2 [深度學習專項 C2]**：[Improving Deep Neural Networks](https://www.youtube.com/playlist?list=PLkDaE6sCZn6Hn0vK8co82zjQtt3T2Nkqc)（偏差與方差、Dropout、Momentum、Adam、Batch Normalization）
* 📺 **單元 3 [深度學習專項 C3]**：[Structuring Machine Learning Projects](https://www.youtube.com/playlist?list=PLkDaE6sCZn6E7jZ9sN_xHwSHOdjUxUW_b)（正交化、單一指標、Data Mismatch、錯誤天花板分析）
* 📺 **單元 4 [深度學習專項 C4]**：[Convolutional Neural Networks](https://www.youtube.com/playlist?list=PLkDaE6sCZn6Gl29AoE31iwdVwSG-KnDzF)（Padding、Stride、LeNet/AlexNet/VGG/ResNet、YOLO 物件偵測、Siamese 與三元組損失）
* 📺 **單元 5 [深度學習專項 C5]**：[Sequence Models](https://www.youtube.com/playlist?list=PLkDaE6sCZn6F6wUI9tvS_Gw1vaFAx6rd6)（RNN、GRU、LSTM 門控、Word2Vec 詞嵌入、Scaled Dot-Product Attention 與 Transformer）

---

### 2. 六大單元文字精華速讀 (The Complete Textual Masterclass)

#### 🔹 單元 0：經典機器學習第一性原理 (Machine Learning Foundations)
> 📺 **本單元對應影音清單**：[Machine Learning Specialization 播放清單 (YouTube)](https://www.youtube.com/playlist?list=PLkDaE6sCZn6FNC6YRfRQc_FbeQrF8BwGI)

1. **線性迴歸與梯度下降 (Linear Regression & Gradient Descent)**：
   * 預測模型 $f_{w,b}(x) = wx + b$。代價函數（Cost Function）使用均方誤差 $\mathcal{J}(w,b) = \frac{1}{2m} \sum_{i=1}^m (f_{w,b}(x^{(i)}) - y^{(i)})^2$（除以 2 是為了求導時與平方項消去）。
   * 梯度下降更新規則：$w := w - \alpha \frac{\partial \mathcal{J}}{\partial w}$。學習率 $\alpha$ 過大會震盪發散，過小則收斂極慢。
   * **特徵縮放 (Feature Scaling)**：當各維度數值範圍差異過大（如房價坪數 20~100 與屋齡 1~50），損失曲面會變成極端狹長的橢圓山谷，導致梯度垂直震盪。透過 Z-score 標準化 $x_{\text{norm}} = \frac{x - \mu}{\sigma}$，可將等高線化為正圓，實現筆直快速下降。
2. **邏輯迴歸與分類決策 (Logistic Regression & Classification)**：
   * 透過 Sigmoid 激活函數 $g(z) = \frac{1}{1 + e^{-z}}$ 將線性實數映射至 $(0, 1)$ 機率區間：$f_{\vec{w},b}(\vec{x}) = g(\vec{w} \cdot \vec{x} + b) = P(y=1 \mid \vec{x})$。
   * 決策邊界（Decision Boundary）由 $\vec{w} \cdot \vec{x} + b = 0$ 決定。
   * **對數損失函數 (Binary Cross-Entropy Loss)**：若在二元分類中搭配 Sigmoid 採用 MSE，其導函數中包含的 $\sigma'(z) = P(1-P)$ 會在嚴重犯錯時趨近於 0，誘發平坦高原與非凸鞍點死區。改用對數損失 $\mathcal{L}(f, y) = -y \log(f) - (1-y) \log(1-f)$，能透過代數對消消除輸出層梯度飽和，並在線性特徵假設下享有參數空間的凸最佳化性質。
3. **過擬合防禦與正則化 (Overfitting & Regularization)**：
   * 高偏差（High Bias / 欠擬合）：模型過於簡單，無法捕捉資料規律。
   * 高方差（High Variance / 過擬合）：模型參數過多，強行死記訓練樣本雜訊，失去泛化力。
   * **$L_2$ 正則化 (Ridge)**：在代價函數中加入 $\frac{\lambda}{2m} \sum w_j^2$，懲罰過大權重，使決策曲面更平滑。
   * **$L_1$ 正則化 (Lasso)**：加入 $\frac{\lambda}{2m} \sum |w_j|$，促使次要特徵權重精確歸零，達到自動特徵篩選與稀疏化。
4. **決策樹與集成家族 (Decision Trees & Ensemble)**：
   * **決策樹**：以資訊熵（Entropy）$H(p) = -p \log_2(p) - (1-p) \log_2(1-p)$ 或吉尼不純度（Gini Impurity）為準繩，貪婪選取「資訊增益（Information Gain）」最大的特徵進行分支切分。
   * **隨機森林 (Random Forest / Bagging)**：透過 Bootstrap 自助抽樣產生多個獨立數據子集，並在節點切分時隨機限制候選特徵，訓練數百棵獨立樹投票表決，顯著降低模型方差。
   * **梯度提升樹 (XGBoost / Boosting)**：循序訓練樹模型，每一棵新樹專門擬合前一棵樹留下的殘差（Residuals），在表格化數據（Tabular Data）競賽中長年穩居霸主地位。
5. **無監督聚類與降維 (Clustering & Dimensionality Reduction)**：
   * **K-Means**：隨機初始化 $K$ 個質心，交替執行「將樣本指派至最近質心」與「重新計算簇內幾何重心」，以手肘法（Elbow Method）尋找失真度突變的最適 $K$ 值。
   * **主成分分析 (PCA)**：計算資料協方差矩陣的特徵向量，將數據正交投影至方差最大的低維子空間，保留最主要的資訊能量，消除共線性。

---

#### 🔹 單元 1：神經網路與深度學習底層 (Neural Networks & Deep Learning)
> 📺 **本單元對應影音清單**：[Deep Learning Course 1: Neural Networks and Deep Learning 播放清單 (YouTube)](https://www.youtube.com/playlist?list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0)

1. **單神經元到計算圖 (Computation Graph & Autograd)**：
   * 邏輯迴歸實質上就是一個單一神經元。前向傳播計算 $z = w_1 x_1 + w_2 x_2 + b$ 與 $a = \sigma(z)$；反向傳播依據連鎖律反向推演：$da = -\frac{y}{a} + \frac{1-y}{1-a} \implies dz = \frac{dL}{da} \frac{da}{dz} = a - y$。這個極度優雅的差值公式 $dz = a - y$，直接指引了梯度的物理大小與方向。
2. **向量化加速革命 (Vectorization via Matrix Broadcasting)**：
   * 在深度學習中**嚴格禁止使用 for 迴圈遍歷訓練樣本**。
   * 設輸入矩陣 $X \in \mathbb{R}^{n_x \times m}$（$m$ 為樣本數），權重 $W \in \mathbb{R}^{n_h \times n_x}$，偏置 $b \in \mathbb{R}^{n_h \times 1}$。
   * 一行矩陣向量化代碼 `Z = np.dot(W, X) + b`，在底層呼叫 BLAS / SIMD / GPU 並行指令集，速度比傳統雙層 for 迴圈快上 300 到 1000 倍。
3. **激活函數家族比較與選型策略**：
   * **Sigmoid**：$\sigma(z) = \frac{1}{1 + e^{-z}}$。輸出介於 $(0, 1)$。致命缺點：當 $|z| > 4$ 時，導數趨近於 0，深層網路產生「梯度消失」；且其輸出均值不為零（Non-zero centered）。現今僅用於二元分類輸出層。
   * **Tanh**：$\tanh(z) = \frac{e^z - e^{-z}}{e^z + e^{-z}}$。均值為 0，收斂速度優於 Sigmoid，但仍存在兩端梯度飽和問題。
   * **ReLU**：$\text{ReLU}(z) = \max(0, z)$。在 $z > 0$ 區間導數恆為 $1$，徹底破解深層反向傳播梯度消失；計算極快（單純判斷大於零）。缺點是存在「Dead ReLU」（若學習率過大，部分神經元永久處於 $z \le 0$，輸出與梯度恆為 0）。
   * **LeakyReLU / GELU**：引入負半軸微小斜率（如 $0.01z$），現代 Transformer 與大型模型全面普及 GELU（結合常態分佈累積分佈函數的平滑激活）。
4. **破除對稱性與權重初始化 (Weight Initialization)**：
   * **嚴禁將所有權重初始化為 0**：若所有權重初始為 0，隱藏層所有神經元將計算出完全相同的特徵值，反向傳播時獲得完全相同的梯度，對稱性永遠無法被打破（Symmetry Trap）。
   * **Xavier (Glorot) 初始化**（適用 Tanh/Sigmoid）：$W \sim \mathcal{N}\left(0, \sqrt{\frac{1}{n_{\text{in}}}}\right)$。保持各層激活值與梯度的方差一致。
   * **He (Kaiming) 初始化**（專為 ReLU 定制）：$W \sim \mathcal{N}\left(0, \sqrt{\frac{2}{n_{\text{in}}}}\right)$。因 ReLU 遮蔽了一半負數激活值，方差必須放大 2 倍以維護信號傳播強度。

---

#### 🔹 單元 2：深層網路優化與超參數調校 (Improving Deep Neural Networks)
> 📺 **本單元對應影音清單**：[Deep Learning Course 2: Improving Deep Neural Networks 播放清單 (YouTube)](https://www.youtube.com/playlist?list=PLkDaE6sCZn6Hn0vK8co82zjQtt3T2Nkqc)

1. **偏差與方差的系統化診斷處方 (Bias / Variance Recipe)**：
   * 步驟 1：檢查訓練集誤差（High Bias?）。若是，改用更大網路、增加隱藏層或訓練更久。
   * 步驟 2：檢查驗證集與訓練集差距（High Variance?）。若是，收集更多數據、加入正則化（$L_2$、Dropout）或修改網路架構。
2. **Dropout 正則化物理本質**：
   * 在訓練階段，對每一層以機率 $p$（如保留率 $keep\_prob = 0.8$）隨機將部分神經元置零，並使用 **Inverted Dropout** 將剩餘值除以 $keep\_prob$（確保前向傳播期望值不變）。
   * **物理直覺**：強迫神經元不能依賴任何單一輸入特徵，必須分散風險學會更穩健的表徵，等價於極度高效地集成了數千個瘦身子網路。**推論階段（Inference）必須嚴格關閉 Dropout**。
3. **高維最優化器演進路線**：
   * **Mini-batch SGD**：兼顧全資料集 Batch GD 的穩定向量化與純隨機 SGD 的高速更新。Batch 大小通常取 $2^n$（32, 64, 128, 256），精準對齊 GPU 記憶體架構。
   * **Momentum（動量梯度下降）**：計算梯度的指數加權移動平均 $v_{dW} = \beta v_{dW} + (1-\beta) dW$。在上下震盪維度正負相消，在朝向山谷底部的維度持續加速。
   * **RMSprop**：計算梯度平方的移動平均 $s_{dW} = \beta_2 s_{dW} + (1-\beta_2) (dW)^2$，更新時除以 $\sqrt{s_{dW} + \epsilon}$。有效壓抑陡峭維度的步幅，擴大平緩維度的探索。
   * **Adam**：集 Momentum（一階動量）與 RMSprop（二階中心矩）之大成，並加入「偏差修正（Bias Correction）」解決初期估計偏向 0 的問題，為當代預設最強黃金優化器。
4. **批量正規化 (Batch Normalization, BN)**：
   * 對隱藏層輸入 $z$ 在當前 Mini-batch 內計算均值 $\mu_B$ 與方差 $\sigma_B^2$，標準化為 $\tilde{z} = \frac{z - \mu_B}{\sqrt{\sigma_B^2 + \epsilon}}$，再透過可學習參數轉換：$z_{\text{norm}} = \gamma \tilde{z} + \beta$。
   * **核心價值**：大幅減弱內部協變量偏移（Internal Covariate Shift），使深層網路不再因淺層權重的微小變動而發生特徵分佈劇烈漂移；允許採用大上 10 倍的學習率，具備輕微正則化效果。

---

#### 🔹 單元 3：機器學習專案戰略結構 (Structuring Machine Learning Projects)
> 📺 **本單元對應影音清單**：[Deep Learning Course 3: Structuring Machine Learning Projects 播放清單 (YouTube)](https://www.youtube.com/playlist?list=PLkDaE6sCZn6E7jZ9sN_xHwSHOdjUxUW_b)

1. **正交化原則 (Orthogonalization)**：
   * 一套健康的系統，每一個旋鈕只負責單一目標。
   * 旋鈕 1（擬合訓練集）：加大網路、更換優化器（Adam）。
   * 旋鈕 2（擬合開發驗證集）：正則化、Dropout、收集更多資料。
   * 旋鈕 3（擬合測試集）：增大開發驗證集規模。
   * 旋鈕 4（真實世界表現）：修正開發/測試集標籤或損失函數目標。嚴禁調動一個超參數同時影響四個層面。
2. **單一評估指標與約束指標 (Satisficing vs Optimizing Metrics)**：
   * 團隊必須確立**單一優化指標（Optimizing Metric）**，例如 F1-score 或 Accuracy。
   * 其餘次要條件列為**滿意約束指標（Satisficing Metrics）**，例如「推論延遲必須 $\le 100\text{ms}$」、「模型檔案大小 $\le 50\text{MB}$」。在滿足約束的前提下，唯一衝刺優化指標。
3. **人類表現基準 (HLP) 與貝氏最優誤差 (Bayes Optimal Error)**：
   * 人類水準（HLP）常作為貝氏理論極限的代理指標。
   * 訓練誤差與 HLP 的差距稱為「可避免偏差（Avoidable Bias）」；驗證誤差與訓練誤差的差距稱為「方差（Variance）」。依據兩者相對大小決定下一步投資方向。
4. **資料分佈不匹配 (Data Mismatch) 診斷技術**：
   * 當訓練集來自網路高清抓圖（10 萬張），而使用者終端是手機模糊實拍照（1 萬張）時，千萬不能隨機混合打散。
   * 正確做法：將手機實拍照分出 5000 張作為 Dev/Test 集。另外從訓練集中抽取 5000 張建立 **Training-Dev 集**。
   * 若「訓練集」與「Training-Dev 集」差距大 $\implies$ **純方差問題（Overfitting）**。
   * 若「Training-Dev 集」與「Dev 集」差距大 $\implies$ **資料分佈漂移問題（Data Mismatch）**，需針對真實場景進行數據合成或特徵校準。
5. **錯誤分析天花板 (Ceiling Analysis)**：
   * 隨機抽取 100 個驗證集預測錯誤的樣本，手動建立表格分類（如：圖像模糊佔 61%、反光佔 18%、標籤標錯佔 5%）。一眼看清解決哪一類問題能換取最高的潛在準確率提升，避免盲目調參。

---

#### 🔹 單元 4：卷積神經網路全域精華 (Convolutional Neural Networks)
> 📺 **本單元對應影音清單**：[Deep Learning Course 4: Convolutional Neural Networks 播放清單 (YouTube)](https://www.youtube.com/playlist?list=PLkDaE6sCZn6Gl29AoE31iwdVwSG-KnDzF)

1. **卷積兩大核心優勢**：
   * **權重共享 (Parameter Sharing)**：一個 $3 \times 3$ 卷積核在影像左上角能抓邊緣，滑到右下角依然有效，參數量與輸入影像解析度無關。
   * **局部連接稀疏性 (Sparsity of Connections)**：每一個輸出特徵單元僅與前一層微小的受光野（Receptive Field）相連，徹底免除全連接層百萬權重的參數量詛咒。
2. **Padding 與 Stride 幾何計算**：
   * 設輸入維度 $n \times n$，卷積核 $f \times f$，填充 $p$，步長 $s$。
   * 輸出維度公式：$\lfloor \frac{n + 2p - f}{s} + 1 \rfloor \times \lfloor \frac{n + 2p - f}{s} + 1 \rfloor$。
   * **Same Padding**：設定 $p = \frac{f-1}{2}$（$f$ 通常為奇數 1, 3, 5），保證輸出尺寸與輸入尺寸完全一致。
3. **經典架構里程碑演進**：
   * **LeNet-5 (1998)**：Conv $\to$ Pool $\to$ Conv $\to$ Pool $\to$ FC，奠定手寫辨識與現代 CNN 雛形。
   * **AlexNet (2012)**：首次在 ImageNet 引入 ReLU、Dropout、GPU 並行訓練，引爆深度學習革命。
   * **VGG-16 (2014)**：證明兩個 $3 \times 3$ 卷積核堆疊具備與 $5 \times 5$ 相同的感受野，但參數量更少（$2 \times 9 = 18$ vs $25$）且多一次非線性激活，奠定純小卷積核標準。
   * **ResNet (2015)**：提出殘差跳躍連線（Skip Connection）$a^{[l+2]} = g(z^{[l+2]} + a^{[l]})$。即使網路深達 152 層，梯度仍可沿恆等映射（Identity Path）無損反傳，徹底消滅深層退化問題。
4. **物件偵測 (YOLO 演算法體系)**：
   * **網格切分與單次預測**：將影像切為 $S \times S$ 網格，若物體中心落在某格內，該格即負責輸出向量 $[p_c, b_x, b_y, b_h, b_w, c_1, c_2, \dots]$。
   * **交併比 (IoU)**：衡量預測框與真值框的重疊程度，工業門檻通常設為 $\ge 0.5$。
   * **非極大值抑制 (NMS)**：先篩除信心度 $p_c \le 0.6$ 的雜訊框；針對同一類別，挑選最高信心的預測框，並將與其 IoU 超過閾值的鄰近重疊框全數剔除，留下唯一最準邊界。
5. **人臉驗證與度量學習 (Face Recognition & Triplet Loss)**：
   * 人臉驗證屬於 One-shot Learning。網路不直接分類人名，而是透過卷積網路學習映射函數 $f(x) \in \mathbb{R}^{128}$。
   * **三元組損失 (Triplet Loss)**：挑選基準圖 Anchor ($A$)、同人正例 Positive ($P$) 與異人負例 Negative ($N$)，最小化目標：$\mathcal{L}(A, P, N) = \max(0, \|f(A)-f(P)\|^2 - \|f(A)-f(N)\|^2 + \alpha)$（$\alpha$ 為強制保持的邊際邊距 Margin）。

---

#### 🔹 單元 5：序列模型與注意力機制 (Sequence Models & Attention Mechanism)
> 📺 **本單元對應影音清單**：[Deep Learning Course 5: Sequence Models 播放清單 (YouTube)](https://www.youtube.com/playlist?list=PLkDaE6sCZn6F6wUI9tvS_Gw1vaFAx6rd6)

1. **循環神經網路 (RNN) 與長期記憶瓶頸**：
   * RNN 透過循環狀態向量處理變長序列：$a^{\langle t \rangle} = g(W_{aa} a^{\langle t-1 \rangle} + W_{ax} x^{\langle t \rangle} + b_a)$。
   * **致命缺陷**：隨時間步增長，反向傳播（BPTT）連乘導函數將引發指數級梯度消失，使一般 RNN 無法捕捉超過 10 個詞以上的長期依賴。
2. **門控狀態單元演進：GRU 與 LSTM**：
   * **GRU (Gated Recurrent Unit)**：引入重置門（Reset Gate）與更新門（Update Gate $z_t$），兼具長程記憶與運算簡練。
   * **LSTM (Long Short-Term Memory)**：設計獨立的「細胞狀態輸送帶（Cell State $C^{\langle t \rangle}$）」，並配置三大閘門：
     * **遺忘門 (Forget Gate $f$)**：決定拋棄多少舊記憶 $f_t = \sigma(W_f [a_{t-1}, x_t] + b_f)$。
     * **輸入門 (Input Gate $i$)**：決定寫入多少新候選記憶 $\tilde{C}_t$。
     * **輸出門 (Output Gate $o$)**：決定輸出多少細胞狀態至隱藏單元 $a_t$。
     * 細胞狀態主要做線性加法操作，梯度能像 ResNet 般平順穿越上百步時間軸。
3. **詞嵌入表示 (Word Embeddings)**：
   * 傳統 One-Hot 編碼維度巨大且詞與詞之間內積恆為 0（完全孤立）。
   * 詞嵌入將單字映射至低維連續稠密幾何空間（如 $\mathbb{R}^{300}$）。
   * **幾何類比性質**：$v_{\text{King}} - v_{\text{Man}} + v_{\text{Woman}} \approx v_{\text{Queen}}$，單字之間的餘弦相似度能精準反映語意關聯。
4. **注意力機制 (Attention Mechanism) 與 Transformer 序曲**：
   * 傳統 Seq2Seq 編碼器將整句長文壓縮為固定維度的單一上下文向量（Context Vector），成為資訊傳輸的巨大瓶頸。
   * **Attention 原理**：解碼器在生成每一個字時，自主計算與輸入句中各個字的注意力權重 $\alpha^{\langle t, t' \rangle}$，聚焦於最相關的上下文片段。
   * 隨後發展為 Vaswani 等人提出的 **Scaled Dot-Product Attention**：
     $$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d_k}}\right) V$$
     徹底拋棄循環架構，開啟現代大語言模型（LLM）與 Vision Transformer（ViT）的全新紀元。

