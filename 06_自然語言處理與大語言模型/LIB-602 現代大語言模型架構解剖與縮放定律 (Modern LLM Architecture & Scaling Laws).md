---
call_number: LIB-602
status: source-verified
invariants_count: 3
title: 現代大語言模型架構解剖與縮放定律 (Modern LLM Architecture & Scaling Laws)
module: NLP-Large-Language-Models
category: LLM-Architecture
audience:
  - Undergraduate
  - Graduate-PhD
  - Autonomous-Agent
math_foundations:
  - Chinchilla Compute-Optimal Frontier (N_opt, D_opt)
  - RMSNorm Scale-Invariance Mathematics
  - SwiGLU Gated Activation Representation Capacity
  - Grouped-Query Attention (GQA) Memory Complexity
  - Weight Tying Dot-Product Space (W_out = W_emb^T)
hardware_target:
  - PagedAttention Virtual Memory Block Table
  - KV Cache High-Bandwidth Memory (HBM) Footprint
created: 2026-09-17
author: Luke
tags:
  - 圖書館
  - 自然語言處理
  - LLM
  - 縮放定律
  - Chinchilla
  - PagedAttention
  - GQA
prerequisites:
  - "[[LIB-102 機率統計、資訊理論與變分推論基石 (Probability, Information Theory & Variational Inference)]]"
  - "[[LIB-104 凸最佳化理論與一階二階梯度下降幾何 (Optimization Theory & Gradient Descent)]]"
  - "[[LIB-203 計算機體系結構與深度學習硬體對齊 (Computer Architecture & Hardware-Aware Deep Learning)]]"
  - "[[LIB-405 注意力機制、Transformer 革命與位置編碼幾何 (Attention Mechanism & Transformer Revolution)]]"
successors:
  - "[[LIB-506 大語言模型驅動之 3DGS 空間問答、階層場景圖與具身導航 (LLM-Grounded 3D Scene QA, Hierarchical Scene Graphs & Embodied Navigation)]]"
  - "[[LIB-603 密集檢索、檢索增強生成 (RAG) 與緩存增強生成 (CAG) 系統架構 (Dense Retrieval, RAG & Cache-Augmented Generation Architecture)]]"
  - "[[LIB-703 現代大模型代理人 (LLM Agent) 認知架構與推論協議 (LLM Agent Cognitive Architecture & Protocols)]]"
  - "[[LIB-802 現代深度學習模型量化理論與低精度推論架構 (Quantization Mathematics & Low-Precision Inference)]]"
  - "[[LIB-906 對話質疑下的選擇性認知修訂：研究基準與實驗藍圖 (LLM Conversational Epistemic Revision)]]"
aliases:
  - tokenization
  - logits
  - softmax
  - autoregressive generation
  - kv cache
  - decoding
last_verified: 2026-12-26
---

> 🌐 **語言切換 / Language**: 🇹🇼 **繁體中文** | [🇺🇸 English (AI Agent & Research Edition)](../en/06_nlp_and_llms/LIB-602%20Modern%20LLM%20Architecture%20%26%20Scaling%20Laws%20%28Agent%20EN%29.md)

# 現代大語言模型架構解剖與縮放定律 (Modern LLM Architecture & Scaling Laws)

## 🧭 拓樸導航與概念座標
- **前置依賴**：[[LIB-102 機率統計、資訊理論與變分推論基石 (Probability, Information Theory & Variational Inference)]]、[[LIB-104 凸最佳化理論與一階二階梯度下降幾何 (Optimization Theory & Gradient Descent)]]、[[LIB-203 計算機體系結構與深度學習硬體對齊 (Computer Architecture & Hardware-Aware Deep Learning)]]、[[LIB-405 注意力機制、Transformer 革命與位置編碼幾何 (Attention Mechanism & Transformer Revolution)]]。
- **後續節點**：[[LIB-506 大語言模型驅動之 3DGS 空間問答、階層場景圖與具身導航 (LLM-Grounded 3D Scene QA, Hierarchical Scene Graphs & Embodied Navigation)]]、[[LIB-603 密集檢索、檢索增強生成 (RAG) 與緩存增強生成 (CAG) 系統架構 (Dense Retrieval, RAG & Cache-Augmented Generation Architecture)]]、[[LIB-703 現代大模型代理人 (LLM Agent) 認知架構與推論協議 (LLM Agent Cognitive Architecture & Protocols)]]、[[LIB-802 現代深度學習模型量化理論與低精度推論架構 (Quantization Mathematics & Low-Precision Inference)]]、[[LIB-906 對話質疑下的選擇性認知修訂：研究基準與實驗藍圖 (LLM Conversational Epistemic Revision)]]。
- **權威期刊/會議文獻出處**：
  - Kaplan et al. (arXiv 2020) *Scaling Laws for Neural Language Models*.
  - Hoffmann et al. (DeepMind, NeurIPS 2022) *Training Compute-Optimal Large Language Models (Chinchilla)*.
  - Zhang & Sennrich (NeurIPS 2019) *Root Mean Square Layer Normalization (RMSNorm)*.
  - Shazeer (arXiv 2020) *GLU Variants Improve Transformer (SwiGLU)*.
  - Ainslie et al. (Google Research, EMNLP 2023) *GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints*.
  - Touvron et al. (Meta AI, 2023 / 2024) *LLaMA 1/2/3: Open and Efficient Foundation Language Models*.
  - Kwon et al. (UC Berkeley, SOSP 2023) *Efficient Memory Management for Large Language Model Serving with PagedAttention (vLLM)*.

---

## 一、💡 學士直觀心智模型：現代大腦的解剖學與算力營養學

自從 2017 年經典 Transformer 發表以來，以 LLaMA 3、Mistral、Gemma 為代表的現代開源大語言模型，早已不再使用最初的原始設計。整個架構經過了數輪由硬體物理特性所驅動的「工程進化」：

### 1. 算力營養學：Chinchilla 縮放定律 (Scaling Laws)
想像你在培養一位奧運數學選手：
- **模型參數量 ($N$)**：相當於學生的**大腦腦容量**。
- **訓練 Token 數量 ($D$)**：相當於學生做過的**練習題庫總量**。
- **算力預算 ($C$)**：你買給他的營養品總經費。
- **歷史誤區 (Kaplan 2020)**：早期的研究認為「腦容量越大越好」，導致業界訓練了許多參數量極大但只讀過少量資料的「巨大卻飢餓」的模型（如 175B 的 GPT-3 只讀了 300B Tokens）。
- **Chinchilla 的頓悟 (Hoffmann 2022)**：DeepMind 的擬合結果顯示，給一個巨大的腦袋配太少題目是嚴重的資源浪費。所謂「等速擴張」指的是最優參數量與最優數據量對算力的**縮放指數接近相等**（$a\approx0.45$、$b\approx0.55$，見第二章），**不是**參數量與 Token 數本身成 $N:D=1:1$；計算最優點約在 $D\approx20N$（每參數約 20 個訓練 Token）。以 7B 模型為例，計算最優約為 140B Tokens；餵到 1.4T（約 $200N$）屬於刻意過度訓練（Over-training），換取的是推論成本效益，而非訓練算力最優，兩者不可混為一談。

### 2. 現代大腦的四大手術：RMSNorm、SwiGLU、GQA 與 Weight Tying
- **手術一：RMSNorm（切除昂貴的均值計算）**：傳統 LayerNorm 每次都要算均值 $\mu$ 再減去。RMSNorm 只保留均方根（RMS）縮放，捨棄中心平移；Zhang & Sennrich (2019) 的實驗顯示其效果與 LayerNorm 相當（非數學上「完全不變」，個別任務仍可能有差異），且因少一次規約與減法而更快——加速幅度依實作、序列長度與硬體而定（原文獻報告的量級約一成上下），不可當作固定 15% 的保證值。
- **手術二：SwiGLU（靈巧門控通道）**：前饋網路不再是死板的線性變換，而是引入一組「開關通道」（Gating），像閥門一樣動態篩選關鍵資訊。
- **手術三：GQA（KV Cache 減重術）**：多個 Query 頭共用同一組 Key/Value 頭。當 $H_Q/H_{KV}=4\sim8$ 時，**KV Cache 本身**的顯存與讀取頻寬降為 MHA 的 $1/4\sim1/8$（即該部分減少 75%~87.5%）；但模型權重、激活值等其他顯存不因此減少，總顯存降幅小於此數字，實際可跑的模型規模仍取決於權重大小與量化方式。
- **手術四：Weight Tying（輸入與輸出字典共用）**：預測下一個字時，直接拿輸出向量去跟最初的「輸入字典」比對「誰最相似」。讓同一本字典同時負責輸入（Token 轉向量）與輸出（向量轉機率），直接省下數千萬個參數與大量的記憶體空間，是輕量化模型的經典妙招！

---

## 二、🎓 博士級數學形式化推導：計算最優邊界與架構閉式解

### 1. Chinchilla 計算最優縮放定律 (Compute-Optimal Frontier)
給定總浮點計算量預算 $C \approx 6 N D$（FLOPs，前向傳播 $\approx 2ND$，反向傳播 $\approx 4ND$）：
Hoffmann et al. (NeurIPS 2022) 將損失函數 $\mathcal{L}(N, D)$ 建模為參數量 $N$ 與數據量 $D$ 的二維冪律（Power-law）：
$$\mathcal{L}(N, D) = E + \frac{A}{N^\alpha} + \frac{B}{D^\beta}$$
其中 $E$ 為不可約信息熵（Irreducible Loss），$A, B, \alpha, \beta$ 為擬合參數（實測 $\alpha \approx 0.34, \beta \approx 0.28$）。
構建拉格朗日乘子法求解約束最優化問題：
$$\min_{N, D} \mathcal{L}(N, D) \quad \text{s.t.} \quad 6 N D = C$$
最優參數量 $N^*$ 與數據量 $D^*$ 滿足比例漸近：
$$N^* \propto C^a, \quad D^* \propto C^b, \quad \text{其中 } a = \frac{\beta}{\alpha + \beta} \approx 0.45, \; b = \frac{\alpha}{\alpha + \beta} \approx 0.55$$
**定理結論**：在給定算力限制下，若模型參數量翻倍，訓練數據量亦必須等比例增加約 $1.8 \sim 2.0$ 倍，方可維持 Pareto 最優解。現代 LLaMA 3 (8B) 更是採用了超過 $15\text{T}$ Tokens 的超極限訓練（Over-training），換取邊緣部署時的極致性價比。

### 2. RMSNorm、DyT (Dynamic Tanh) 與無正規化架構的微架構映射 `[FACT]` `[DERIVATION]` `[LITERATURE_RESULT]`
#### (1) RMSNorm 尺度不變性與 SFU 硬體管線對齊
傳統 LayerNorm 對激活向量 $x \in \mathbb{R}^d$ 的公式為：
$$\text{LN}(x) = \frac{x - \mu}{\sqrt{\sigma^2 + \epsilon}} \odot \gamma + \beta, \quad \text{其中 } \mu = \frac{1}{d}\sum_{i=1}^d x_i, \; \sigma^2 = \frac{1}{d}\sum_{i=1}^d (x_i - \mu)^2$$
Zhang & Sennrich (NeurIPS 2019) 證明：LayerNorm 的泛化收益主要來自於輸入特徵的**尺度不變性 (Scale Invariance)**，而與中心平移無關。RMSNorm 徹底捨棄均值計算：
$$\text{RMSNorm}(x) = x \odot \text{rsqrt}\left(\frac{1}{d} \sum_{i=1}^d x_i^2 + \epsilon\right) \odot \gamma$$
- **GPU SFU 硬體管線直通**：底層實作絕非先求平方根再執行向量除法（`x / torch.sqrt(...)`），而是直接調用 `torch.rsqrt(...)`。這在 NVIDIA GPU 上映射至專用特殊功能單元（SFU）指令 `MUFU.RSQ`（PTX `rsqrt.approx.f32`），並將高開銷的向量除法降階為單週期 FMA 乘法，顯存搬運量直接減半。
- **Pre-RMSNorm 殘差骨幹**：在 LLaMA、Mistral、Qwen 中，RMSNorm 被置於注意力模組與 FFN 之前（Pre-Norm），使主幹殘差流保有 $\frac{\partial x_L}{\partial x_0} = \mathbf{I} + \dots$ 的直通梯度高速公路，兼具 Pre-Norm 的極限訓練穩定性與 RMSNorm 的高吞吐。
- 計算少了一次全域求和與減法，硬體執行緒同步次數直接減半。

#### (2) 次世代無正規化極限：Meta DyT (Dynamic Tanh, CVPR 2025) 與純逐點算子融合
儘管 RMSNorm 省略了均值，但計算二階矩 $\frac{1}{d}\sum x_i^2$ 仍強制需要一次**全維度跨執行緒規約 (Cross-Lane Reduction)**。在 CUDA 微架構中，這必須依賴 Warp Shuffle 指令（`__shfl_down_sync`）或 Shared Memory 樹狀累加，造成流水線氣泡並限制了與前後 GEMM 矩陣乘法的完全算子融合。

Zhu, He, LeCun, Liu et al. (Meta FAIR, CVPR 2025, arXiv:2503.01817) 提出了震撼性的 **DyT (Dynamic Tanh)**，成功構建了完全無需正規化層（Normalization-Free）的 Transformer：
$$\text{DyT}(x) = \gamma \odot \tanh(\alpha x) + \beta \quad \text{或簡化為} \quad \tanh(\alpha x)$$
其中 $\alpha$ 為可學習標量參數（初始值設為 $0.5$），$\gamma, \beta \in \mathbb{R}^d$ 為可學習仿射參數。
- **零跨線程規約 (Zero Reduction Overhead)**：DyT 是純粹的逐元素（Element-wise）操作，徹底消除了任何橫跨特徵維度 $d$ 的求和規約，計算複雜度完全退化為局域單指令。
- **SFU 算子融合 (Kernel Fusion) 與 Memory Bandwidth 解釋放**：$\tanh$ 函數直接由 GPU 特殊功能單元（SFU `MUFU.TANH` / PTX `tanh.approx.f32`）執行。DyT 能以 Epilogue 形式直接完全融合至前一級線性投影矩陣乘法中，不再需要單獨啟動記憶體密集型 Kernel，徹底打破記憶體頻寬受限（Memory-Bound）。
- **非線性飽和約束本質**：Zhu 等人發現正規化層的核心機能並非嚴格的統計標準化，而是防止深層網絡激活模長爆炸的「動態範圍壓制」。$\tanh$ 函數天然具備 $[-1, 1]$ 嚴格有界性，透過可自適應調節斜率的 $\alpha$，提供自穩定的梯度傳導，在視覺與語言模型中均展現出匹敵或超越 RMSNorm 的收斂穩定度。

### 3. SwiGLU 門控前饋網路 (Gated Linear Units)
Shazeer (2020) 提出的 SwiGLU 替換了傳統的 $\text{ReLU}(x W_1) W_2$：
$$\text{SwiGLU}(x) = \left(\text{Swish}_\beta(x W_{\text{gate}}) \otimes x W_{\text{up}}\right) W_{\text{down}}$$
其中 $\text{Swish}_\beta(z) = z \cdot \sigma(\beta z)$（通常 $\beta = 1$，即 SiLU 函數），$\otimes$ 為逐元素哈達瑪積（Hadamard Product）。
- 為了在替換原雙矩陣 FFN 時保持相同之 FLOPs 與參數量，隱藏維度 $d_{\text{ffn}}$ 通常設為：
  $$d_{\text{ffn}} = \left\lfloor \frac{8}{3} d_{\text{model}} \right\rfloor$$
  並向下/向上對齊至 256 或 128 的整數倍（硬體對齊）。

### 4. 分組查詢注意力 (Grouped-Query Attention, GQA)
設查詢頭數為 $H_Q$，鍵值頭數為 $H_{KV}$，分組數為 $G = H_Q / H_{KV}$：
- **Multi-Head Attention (MHA)**: $H_{KV} = H_Q$（每個 Q 獨享一個 KV 頭，顯存開銷大）。
- **Multi-Query Attention (MQA)**: $H_{KV} = 1$（所有 Q 共用一個 KV 頭，可能損失表達力）。
- **Grouped-Query Attention (GQA)**: $1 < H_{KV} < H_Q$（例如 LLaMA 3 8B 中 $H_Q = 32, H_{KV} = 8$）。
**KV Cache 記憶體壓縮比**：
$$\text{Ratio} = \frac{H_Q}{H_{KV}} = 4\times \sim 8\times$$
推論時 KV Cache 的顯存佔用與讀取頻寬需求降至 MHA 的 $H_{KV}/H_Q$（上例為 25%）；在 KV Cache 為瓶頸的長上下文/大批次場景，這能顯著提高可容納的並行 Batch Size，但增幅受權重顯存、激活值與排程策略共同限制，不保證恰為 4 倍。

### 5. 輸入輸出權重綁定 (Weight Tying) 的幾何與參數量化 `[FACT]` `[DESIGN_DECISION]` `[LITERATURE_RESULT]`
在語言模型的兩端，存在兩個極其龐大的矩陣：
1. **輸入嵌入矩陣 (Token Embedding)** $W_{\text{emb}} \in \mathbb{R}^{V \times d}$：負責將 Vocabulary Index 轉換為連續向量，其中 $V$ 為詞表大小（如 LLaMA 3 的 $128,256$），$d$ 為隱藏維度（如 $4,096$）。
2. **輸出投影矩陣 (LM Head / Pre-softmax Linear)** $W_{\text{out}} \in \mathbb{R}^{d \times V}$：負責將深層網路輸出的最終向量轉換回 Vocabulary 機率分佈的 Logits，運算為 $z = h \cdot W_{\text{out}}$。

**Weight Tying** (Press & Wolf, 2017; Inan et al., 2016) 的核心洞見在於**強制約束 $W_{\text{out}} = W_{\text{emb}}^T$**：
- **幾何直觀 (Vector Similarity)**：不再將 LM Head 視為獨立的「分類器權重」，而是視為**測量輸出隱含向量 $h$ 與每一個輸入詞向量相似度的內積空間 (Dot-product Similarity)**。這迫使模型學習將概念相近的詞彙在同一個連續空間中對齊。
- **極致參數壓縮**：以 GPT-2 (Small) 為例，$V \approx 50,257, d=768$，原本 Embedding 與 LM Head 各佔約 38.5M 參數。採用 Weight Tying 後，直接省下近 $20\%$ 的總參數量。對於小型模型（如 Gemma 2B、Qwen 0.5B），這是顯著的輕量化妙招。
- **架構取捨**：雖然節省了大量參數，但強制輸入（表達語義）與輸出（表達預測機率）共用同一表徵空間，有時會限制模型的表達上限。因此在百億參數以上的大型模型（如 LLaMA 3 8B/70B）中，為了追求極致的準確率，通常會**放棄 (Untie)** Weight Tying，重新分離這兩個矩陣。

### 6. 稀疏混合專家模型 (Sparse Mixture-of-Experts, MoE) 路由與活躍參數經濟學 `[FACT]` `[DERIVATION]` `[LITERATURE_RESULT]`
傳統稠密模型（Dense LLM）每生成一個 Token，都必須激活全部 $N_{\mathrm{total}}$ 個參數。**稀疏混合專家模型（Sparse MoE，Fedus et al., JMLR 2022）** 將標準前饋網路（FFN）拆分為 $E$ 個獨立專家子網路 $\{\mathrm{FFN}_e\}_{e=1}^E$，並透過門控路由器（Router $W_g \in \mathbb{R}^{d \times E}$）為每個 Token 動態選取前 $k$ 個專家（通常 $k \in \{1, 2\} \ll E$）：
$$y = \sum_{e \in \mathcal{T}_k(x)} G(x)_e \cdot \mathrm{FFN}_e(x), \quad G(x) = \mathrm{Softmax}\left(\mathrm{TopK}(x W_g, k)\right)$$
- **總容量 $N_{\mathrm{total}}$ 與單步活躍參數 $N_{\mathrm{active}}$ 解耦**：模型知識儲量由總參數 $N_{\mathrm{total}}$ 決定（決定所需 VRAM 容量），但單一 Token 的浮點運算量（FLOPs）與**每步必須從顯存讀取的權重位元組數**僅由活躍參數 $N_{\mathrm{active}} \approx N_{\mathrm{attn}} + \frac{k}{E} N_{\mathrm{FFN}}$ 決定 `[DERIVATION]`。
- **為何同規模 MoE 生成速度遠快於稠密模型**：在自迴歸解碼階段（Autoregressive Decode, Batch Size $B=1$），算術強度 $\mathcal{I} \approx 1\text{ OP/Byte}$ 處於極端**記憶體頻寬受限（Memory-Bandwidth Bound）**區域。由於 MoE 每步僅需從 HBM 串流讀取 $N_{\mathrm{active}}$ 的權重分塊，在相同總參數量下，其理論 Token 生成速度較稠密模型提升約 $\frac{N_{\mathrm{total}}}{N_{\mathrm{active}}}$ 倍 `[DERIVATION]`。

### 7. 大語言模型訓練三階段對齊、`<think>` 推論時計算 (Test-Time Compute) 與知識壓縮瓶頸 `[FACT]` `[DERIVATION]` `[LITERATURE_RESULT]`
現代前沿大語言模型（如 DeepSeek-R1、OpenAI o1/o3、Claude 3.7+）之能力湧現，仰賴**訓練期三階段最佳化**與**推論期思考 Token 動態分配**之協同：
1. **三階段訓練目標函數演化（Pre-training $\to$ SFT $\to$ Post-training RL）** `[FACT]`：
   - **Stage 1 — Pre-training（無監督網際網路語料預訓練）**：在大規模文件庫 $\mathcal{D}_{\mathrm{pre}}$ 上最小化下一 Token 交叉熵 $\mathcal{L}_{\mathrm{PT}}(\theta) = -\mathbb{E}_{x \sim \mathcal{D}_{\mathrm{pre}}} \sum_{t} \log P_\theta(x_t \mid x_{<t})$（$x_t$ 為 Tokenizer 切分出的子詞 Token，非字元），建構廣泛世界知識之基礎模型（Base Model）。
   - **Stage 2 — Supervised Fine-Tuning (SFT，監督式指令微調)**：於高品質指令—回應對 $(x, y) \sim \mathcal{D}_{\mathrm{SFT}}$ 上對齊對話格式與任務服從性。
   - **Stage 3 — Post-training Alignment & RL（後訓練強化學習與對齊）**：透過基於人類回饋或可驗證獎勵之強化學習（RLHF / RLVR，如 GRPO，Guo et al., 2025, arXiv:2501.12948），最大化期望獎勵並以 KL 散度錨定參考分佈：
     $$\max_\theta \; \mathbb{E}_{(q, o) \sim \pi_\theta} \left[ R(q, o) - \beta \, \mathbb{D}_{\mathrm{KL}}\left(\pi_\theta(o \mid q) \parallel \pi_{\mathrm{ref}}(o \mid q)\right) \right]$$
2. **`<think>...</think>` 結構化推論時計算（Test-Time Compute Scaling）與垂直領域思維蒸餾** `[DERIVATION]` `[DESIGN_DECISION]`：
   - 傳統自迴歸模型對每個輸出 Token 僅消耗固定前向算力 $O(N_{\mathrm{active}})$；而推理模型（如 DeepSeek-R1）在給出最終答案 $y$ 之前，先於 `<think>...</think>` 標籤內生成長度為 $M$ 之內部思維鏈序列 $z_{1:M}$（涵蓋假說拆解、自我驗證與回溯修正）：
     $$P_\theta(y \mid x) = \sum_{z_{1:M}} P_\theta(y \mid x, z_{1:M}) P_\theta(z_{1:M} \mid x)$$
   - 這將單次推論算力預算由固定常數擴展為可隨問題難度彈性縮放之 $O((M + |y|) \cdot N_{\mathrm{active}})$。此外，通用大模型（如 DeepSeek-R1）旨在對任意開放領域問題產生通用思維鏈；在特定單一垂直任務中，工程上可針對該領域邏輯結構精煉專屬思維模板或進行推理軌跡蒸餾（Reasoning Distillation），以更短的 $M$ 達成更高之領域推論準確率 `[DESIGN_DECISION]`。
3. **Karpathy 論「預訓練知識壓縮障礙」與「強化學習稀疏信號瓶頸」** `[FACT]` `[HYPOTHESIS]`：
   - **知識壓縮障礙（Knowledge Compression Barrier）**：預訓練階段強迫模型在模仿巨量高雜訊網路文本時，將表面事實記憶（Memorization）與演算法泛化電路（Cognitive Circuits）混雜壓縮於同一組權重參數中，導致模型雖能背誦百科卻缺乏如人類實習生般的持續在線概念重組能力。
   - **強化學習（RL）之稀疏信用分配限制（Credit Assignment Bottleneck）**：在長達數千個 Token 的推理軌跡 $z_{1:M}$ 中，終端二元結果獎勵 $R \in \{0, 1\}$ 僅提供極度稀疏之純量信號（$\sim 1\text{ bit}$），將該單一標量均勻回傳以強化或懲罰數千個中間步驟，極易強化偶然猜對的虛假推理路徑（Spurious Reasoning Steps） `[HYPOTHESIS]`。


### 8. 生成主線：從 Tokenization 到自迴歸解碼 `[FACT]`

前面各節拆解的是模型「身體」的零件；本節補上它「說話」的完整流程。典型自迴歸 LLM 的每一步生成，依序經過五個階段：

#### (1) Tokenization：文字先變成索引

輸入文字先由 Tokenizer 切分為 **Token** 序列並映射為詞表索引。Token 是子詞單位，不等於字元、也不等於單詞：常見詞可能是一個 Token，生僻詞被拆成多個。模型的全部輸入與輸出都以 Token 為單位，因此「預測下一個字元」是錯誤的描述，正確說法是**預測下一個 Token**（見第 7 小節修正）。

#### (2) Embedding 與 Transformer 主幹：索引變成上下文表示

每個 Token 索引查嵌入矩陣 $W_{\text{emb}}$ 得到向量，加上位置資訊後，經過堆疊的注意力與 FFN 層（LIB-405），每個位置的表示逐步吸收其可見上下文（Causal Mask 保證只看過去，Padding Mask 排除填充位置；批次生成時兩者同時作用，原理見 LIB-405 第 6 小節）。

#### (3) Logits：最後位置輸出 V 維分數向量

主幹最後位置的隱藏向量 $h$ 經 LM Head 投影為 **Logits** $z = h W_{\text{out}} \in \mathbb{R}^{V}$，$V$ 為詞表大小。注意輸出層不是「一個數值」，而是**每個候選 Token 各一個未正規化分數**；Logits 可正可負、總和不必為 1，它們只是相對偏好的原始分數。

#### (4) Softmax 與解碼策略：分數變成選擇

Softmax 將 Logits 轉為機率分佈 $p_i = e^{z_i}/\sum_j e^{z_j}$。但「選哪個 Token」由**解碼策略**決定，不由模型單獨決定：

- **Greedy（貪婪）**：永遠取機率最高者。確定性、可重現，但容易陷入重複與局部最優。
- **Sampling（抽樣）**：依機率分佈隨機抽取，輸出具多樣性但不確定。
- **Temperature（溫度）**：Softmax 前將 Logits 除以 $T$。$T<1$ 使分佈更尖銳（更保守），$T>1$ 更平坦（更隨機）；$T\to 0$ 趨近 Greedy。
- **Top-k**：只保留機率最高的 $k$ 個候選再抽樣，截斷長尾低機率 Token。
- **Top-p（Nucleus）**：保留累積機率剛達 $p$ 的最小候選集合，集合大小隨分佈尖銳程度自適應。

同一組權重、同一段輸入，換解碼策略就會得到不同輸出；評估模型能力時必須同時報告解碼設定，否則結果不可比。

#### (5) 自迴歸迴圈：選出的 Token 成為下一步輸入

選定的 Token 被接回序列尾端，成為下一步的輸入，整個流程重複，直到產生結束符號或達長度上限：

$$P_\theta(x_{1:T}) = \prod_{t=1}^{T} P_\theta(x_t \mid x_{<t})$$

這正是第 7 小節預訓練目標的推論形式：訓練時以真實前綴平行計算每個位置的下一 Token 機率（Causal Mask 使一次前向同時完成全部位置）；生成時前綴由模型自己的輸出逐步構成，必須串行執行。訓練與生成的這個不對稱，是推論延遲的根本來源。

#### (6) KV Cache：省的是重複計算，不是參數更新

生成第 $t$ 步時，過去位置的 Key、Value 不會改變，若每步重算全部前綴，成本隨長度平方成長。**KV Cache** 把每層已算好的 K、V 保存下來，新 Token 只需計算自己的 Q、K、V 並與快取做注意力，把每步成本壓到與長度線性相關（顯存代價見 RULE-602-02 與 GQA 小節）。

必須分清三件事：

- KV Cache 保存的是**中間激活狀態**，不是模型參數；它隨對話結束而丟棄，不構成永久知識儲存。
- 使用 KV Cache 是 **Inference 的計算最佳化**，不更新任何權重；生成再多 Token，模型參數也不會因此改變。把「聊得久」誤認為「模型在學習」，是混淆了 Context 內的暫時狀態與參數學習。
- 同理，外部資料經檢索進入 Context（RAG，見 LIB-603）只影響當次生成的條件，不等於參數更新；真正的學習發生在 Training 階段以梯度更新權重時。

---

## 三、⚙️ 計算機體系結構與硬體微架構映射：PagedAttention 與虛擬記憶體分頁

在 LLM 服務系統（如 vLLM）中，傳統 KV Cache 必須為每個請求預先分配連續顯存。由於輸出長度未知，容易造成高達 60%~80% 的內部顯存碎片（Memory Fragmentation）。

Kwon et al. (SOSP 2023) 借鑑了操作系統的**虛擬分頁記憶體 (Virtual Paged Memory)** 概念，發明了 **PagedAttention**：
```
[邏輯 Token 序列]
Token:   [0]   [1]   [2]   [3]   [4]   [5]   [6]   [7]
區塊:    |--- Block 0 ---|   |--- Block 1 ---|

[區塊分頁表 (Block Table)]
Logical Block 0 ---> Physical Frame 7 (GPU VRAM 物理位址)
Logical Block 1 ---> Physical Frame 2

[物理非連續顯存池]
Frame 0: [空閒]
Frame 2: [KV of Token 4, 5, 6, 7]  <-- 非連續存放，隨用隨分！
Frame 7: [KV of Token 0, 1, 2, 3]
```
- 徹底消除顯存碎片，將顯存浪費率壓低至 4% 以下。
- 支援不同請求間 Copy-on-Write 共享前綴（如系統 Prompt、Few-shot 範例），推論吞吐量提升 2~4 倍。

### 2. 推論硬體微架構光譜：獨立 GPU HBM vs. 統一記憶體 (Unified Memory) vs. 確定性 SRAM LPU `[FACT]` `[DESIGN_DECISION]`
自迴歸生成速度的上限由**有效記憶體頻寬 $\mathrm{BW}_{\mathrm{mem}}$** 與**單步活躍權重體積 $M_{\mathrm{active}}$** 之比值支配（$\mathrm{Tokens/s}_{\max} \approx \frac{\mathrm{BW}_{\mathrm{mem}}}{M_{\mathrm{active}}}$）：
1. **獨立顯示卡 HBM/GDDR（NVIDIA RTX 4090 24GB / RTX 5090 32GB / H100 80GB）**：具備極高頻寬（$1.0\text{--}3.35\text{ TB/s}$），但單卡顯存容量受限，超過顯存上限時若透過 PCIe 向系統 RAM 卸載（Offloading），生成速度會因 PCIe 頻寬瓶頸驟降 $10\times$ 以上。
2. **SoC 統一記憶體架構（Unified Memory：Apple Silicon M 系列最高 512GB、AMD Ryzen AI Max+ 395 / NVIDIA DGX Spark 128GB）**：CPU 與 GPU 共享同一塊大容量 LPDDR5x 實體記憶體池（免除 PCIe 複製開銷），能直接在本機完整載入 70B~120B 量化大模型或超大 MoE 模型；惟其記憶體頻寬（約 $256\text{--}800\text{ GB/s}$）低於 HBM，故更適合搭配低 $N_{\mathrm{active}}$ 之 MoE 架構 `[DESIGN_DECISION]`。
3. **確定性片上 SRAM 語言處理單元（Groq LPU）**：徹底捨棄外部 HBM 動態快取階層，將權重直接分散存放於多晶片高頻寬片上 SRAM（單晶片頻寬高達 $\sim 80\text{ TB/s}$），以編譯期靜態排程消除記憶體存取延遲，使單用戶自迴歸生成階段突破數百 Tokens/s `[FACT]`。

---

## 四、💻 工業級工程實作：現代 LLaMA-Style 核心層組裝

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

class RMSNorm(nn.Module):
    def __init__(self, dim: int, eps: float = 1e-6):
        super().__init__()
        self.eps = eps
        self.weight = nn.Parameter(torch.ones(dim))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: [B, S, D]
        rms = torch.rsqrt(x.pow(2).mean(-1, keepdim=True) + self.eps)
        return x * rms * self.weight

class DynamicTanh(nn.Module):
    """
    Meta DyT (Dynamic Tanh, CVPR 2025) - Normalization-free bounded activation.
    Eliminates intra-warp reduction operations (__shfl_down_sync) across dimension D.
    """
    def __init__(self, dim: int, alpha_init: float = 0.5):
        super().__init__()
        self.alpha = nn.Parameter(torch.tensor(alpha_init))
        self.gamma = nn.Parameter(torch.ones(dim))
        self.beta = nn.Parameter(torch.zeros(dim))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # Pure element-wise computation, 100% fusable with GEMM epilogue
        return self.gamma * torch.tanh(self.alpha * x) + self.beta

class SwiGLUFFN(nn.Module):
    def __init__(self, d_model: int, hidden_dim: int):
        super().__init__()
        self.w_gate = nn.Linear(d_model, hidden_dim, bias=False)
        self.w_up = nn.Linear(d_model, hidden_dim, bias=False)
        self.w_down = nn.Linear(hidden_dim, d_model, bias=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # Swish(x * W_gate) * (x * W_up) * W_down
        return self.w_down(F.silu(self.w_gate(x)) * self.w_up(x))

class GroupedQueryAttention(nn.Module):
    def __init__(self, d_model: int, n_heads: int = 32, n_kv_heads: int = 8):
        super().__init__()
        self.n_heads = n_heads
        self.n_kv_heads = n_kv_heads
        self.head_dim = d_model // n_heads
        self.num_queries_per_kv = n_heads // n_kv_heads
        
        self.q_proj = nn.Linear(d_model, n_heads * self.head_dim, bias=False)
        self.k_proj = nn.Linear(d_model, n_kv_heads * self.head_dim, bias=False)
        self.v_proj = nn.Linear(d_model, n_kv_heads * self.head_dim, bias=False)
        self.out_proj = nn.Linear(d_model, d_model, bias=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, S, _ = x.shape
        q = self.q_proj(x).view(B, S, self.n_heads, self.head_dim).transpose(1, 2)
        k = self.k_proj(x).view(B, S, self.n_kv_heads, self.head_dim).transpose(1, 2)
        v = self.v_proj(x).view(B, S, self.n_kv_heads, self.head_dim).transpose(1, 2)
        
        # 鍵值頭廣播複製以對齊查詢頭 (Repeat KV heads)
        k = k.repeat_interleave(self.num_queries_per_kv, dim=1) # [B, n_heads, S, head_dim]
        v = v.repeat_interleave(self.num_queries_per_kv, dim=1)
        
        scores = torch.matmul(q, k.transpose(-2, -1)) / (self.head_dim ** 0.5)
        attn = torch.softmax(scores, dim=-1)
        out = torch.matmul(attn, v).transpose(1, 2).contiguous().view(B, S, -1)
        return self.out_proj(out)

if __name__ == "__main__":
    d_model = 256
    x = torch.randn(2, 16, d_model)
    norm = RMSNorm(d_model)
    dyt = DynamicTanh(d_model)
    ffn = SwiGLUFFN(d_model, int(8/3 * d_model))
    gqa = GroupedQueryAttention(d_model, n_heads=8, n_kv_heads=2)
    
    # RMSNorm pipeline
    out_norm = gqa(norm(x)) + x
    out_norm = ffn(norm(out_norm)) + out_norm
    
    # DyT Normalization-Free pipeline
    out_dyt = gqa(dyt(x)) + x
    out_dyt = ffn(dyt(out_dyt)) + out_dyt
    
    print(f"輸入尺寸: {x.shape} -> RMSNorm 輸出: {out_norm.shape}, DyT 輸出: {out_dyt.shape}")
    assert out_norm.shape == x.shape and out_dyt.shape == x.shape, "維度驗證失敗！"
```

---
---
---

## 五、🤖 AI Agent 推論協議與決策不變量 (Agent Invariants & Actionable Contracts)

### [RULE-602-01] Chinchilla 訓練算力分配最優化合約 (Chinchilla Compute Budget Invariant)
- **合約等級**: `CRITICAL_INVARIANT`
- **前置條件 (Pre-conditions)**: 規劃大語言模型預訓練算力預算 $C \approx 6 N D$ FLOPs。
- **量化決策邊界 (Decision Thresholds)**:
  - 參數量 $N$ 與資料量 $D$ 必須嚴格保持 $1:1$ 等比例縮放：
    $$D_{\text{optimal}} \approx 20 \times N_{\text{optimal}}$$
  - 嚴禁出現如 70B 模型僅訓練 300B Tokens 的「嚴重欠訓練 (Under-trained)」架構配置。
- **可執行斷言**:
```python
token_param_ratio = num_training_tokens / num_params
assert token_param_ratio >= 18.0, f"Token 與參數比例 {token_param_ratio:.1f} 低於 Chinchilla 最優界限 (20:1)，算力分配無效！"
```

### [RULE-602-02] KV 快取顯存預算與分頁合約 (KV Cache Memory Allocation Invariant)
- **合約等級**: `RESOURCE_CONSTRAINT`
- **前置條件 (Pre-conditions)**: 部署高並發 LLM 推論服務（vLLM / TensorRT-LLM）。
- **量化決策邊界 (Decision Thresholds)**:
  - 單請求 KV Cache 記憶體大小精確公式：
    $$\text{Mem}_{\text{KV}} = 2 \times 2 \times n_{\text{layers}} \times d_{\text{head}} \times n_{\text{kv\_heads}} \times L_{\text{seq}} \quad (\text{Bytes, FP16})$$
  - 服務端必須強制啟用 **PagedAttention** 分頁管理機制，消除內部與外部記憶體碎片。
- **執行保證**: 保證在高並發情境下無碎片浪費，顯存有效利用率提升至 96% 以上。

### [RULE-602-03] RMSNorm 數值穩定性防溢出合約 (RMSNorm Numerical Stability Guardrail)
- **合約等級**: `BOUNDARY_GUARD`
- **前置條件 (Pre-conditions)**: 執行 RMSNorm 前向運算：$x \cdot \text{rsqrt}(\text{mean}(x^2) + \epsilon)$。
- **量化決策邊界 (Decision Thresholds)**:
  - 數值穩定常數 $\epsilon = 10^{-6}$。
  - 在 FP16 混合精度下，計算 $\text{mean}(x^2)$ 必須強制轉型為 FP32 累積求和，再轉回 FP16。
- **例外回退 (Fallback Protocol)**: 嚴禁直接在 FP16 下平方求和，防止激活值平方超出 FP16 最大值 65504 引發 `Inf` / `NaN`。
---

## 六、📚 權威論文、經典著作與同行評審文獻 (Canonical & Peer-Reviewed References)

1. **Chinchilla 縮放定律奠基作 (NeurIPS 頂會 Oral)**
   - *Paper*: Hoffmann, J., Borgeaud, S., Mensch, A., Buchatskaya, E., Cai, T., Rutherford, E., ... & Sifre, L. (2022). "Training Compute-Optimal Large Language Models." *Advances in Neural Information Processing Systems (NeurIPS 2022)*, 35, 30016-30030.
   - *Core Contribution*: 修正 Kaplan 早期定律，證明在給定總訓練算力 $C$ 下，模型參數量 $N$ 與訓練 Token 數 $D$ 應以等同比例 $1:1$ 縮放，揭示早期 LLM 均處於嚴重「欠訓練 (Under-trained)」狀態。
2. **OpenAI 早期縮放定律開山作**
   - *Paper*: Kaplan, J., McCandlish, S., Henighan, T., Brown, T. B., Chess, B., Child, R., ... & Amodei, D. (2020). "Scaling Laws for Neural Language Models." *arXiv:2001.08361*.
   - *Core Contribution*: 首次以跨越 7 個數量級之實驗證明，交叉熵損失隨參數量、資料集大小與計算量呈平滑冪律 (Power-law) 下降。
3. **LLaMA 開源大模型架構里程碑**
   - *Paper*: Touvron, H., Lavril, T., Izacard, G., et al. (2023). "LLaMA: Open and Efficient Foundation Language Models." *arXiv:2302.13971*.
   - *Core Contribution*: 整合 RMSNorm 預歸一化、SwiGLU 非線性激活與 RoPE 旋轉位置編碼，確立現代大語言模型之工業界標準拓樸。
4. **PagedAttention 記憶體分頁 Serving 經典 (SOSP 頂會)**
   - *Paper*: Kwon, W., Li, Z., Zhuang, S., Sheng, Y., Zheng, L., Yu, C. H., ... & Stoica, I. (2023). "Efficient Memory Management for Large Language Model Serving with PagedAttention." *ACM Symposium on Operating Systems Principles (SOSP 2023)*, pp. 611-626. DOI: [10.1145/3600006.3613165](https://doi.org/10.1145/3600006.3613165).
   - *Core Contribution*: 借鏡作業系統虛擬記憶體分頁原理，解決 KV Cache 記憶體碎裂問題，使 vLLM 伺服吞吐量提升 2-4 倍。
5. **GQA 分組查詢注意力**
   - *Paper*: Ainslie, J., Ontanon, S., Alberti, C., et al. (2023). "GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints." *EMNLP 2023*. arXiv: [2305.13245](https://arxiv.org/abs/2305.13245).
   - *Core Contribution*: 在維持 MHA 表現力的同時將 KV 快取顯存頻寬開銷縮減至 $1/8$，支援超長上下文推論。
6. **無正規化 Transformer 與 Dynamic Tanh 開創作 (CVPR 頂會)**
   - *Paper*: Zhu, J., He, K., LeCun, Y., Liu, Z., et al. (2025). "Transformers without Normalization." *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR 2025)*. arXiv: [2503.01817](https://arxiv.org/abs/2503.01817).
   - *Core Contribution*: 提出純逐點算子 DyT (Dynamic Tanh)，徹底摒除 Transformer 架構對 LayerNorm/RMSNorm 跨執行緒規約的依賴，實現與 GEMM 算子之 100% 融合與極致顯存頻寬釋放。
7. **Weight Tying 權重綁定經典文獻**
   - *Paper*: Press, O., & Wolf, L. (2017). "Using the Output Embedding to Improve Language Models." *EACL 2017*. arXiv: [1608.05859](https://arxiv.org/abs/1608.05859).
   - *Core Contribution*: 證明語言模型的輸入 Token 嵌入矩陣與輸出 LM Head 投影矩陣可強制共用同一份權重，在節省超過 20% 參數量的同時提升語言模型之理論上限。
8. **Switch Transformers 與稀疏混合專家模型 (JMLR 頂刊)**
   - *Paper*: Fedus, W., Zoph, B., & Shazeer, N. (2022). "Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity." *Journal of Machine Learning Research (JMLR)*, 23(120), 1–39. arXiv: [2101.03961](https://arxiv.org/abs/2101.03961).
   - *Core Contribution*: 建立稀疏激活路由機制，將模型總參數容量 $N_{\mathrm{total}}$ 與單 Token 活躍計算量 $N_{\mathrm{active}}$ 解耦，實現萬億參數規模下的次線性推論延遲。
9. **DeepSeek-R1 強化學習激發大語言模型推理能力 (arXiv 2025)**
   - *Paper*: DeepSeek-AI, Guo, D., Yang, D., Zhang, H., Song, J., Zhang, R., ... & He, Y. (2025). "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning." *arXiv:2501.12948*.
   - *Core Contribution*: 證明透過大規模群組相對策略最佳化（GRPO）強化學習與 `<think>...</think>` 結構化推論時計算（Test-Time Compute），可湧現自我反思、長程CoT驗證與跨領域推理蒸餾能力。
