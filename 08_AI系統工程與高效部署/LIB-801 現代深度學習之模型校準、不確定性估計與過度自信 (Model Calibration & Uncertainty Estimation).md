---
call_number: LIB-801
status: source-verified
invariants_count: 3
title: 現代深度學習之模型校準、不確定性估計與過度自信 (Model Calibration & Uncertainty Estimation)
module: AI-Systems-Engineering
category: Model-Calibration
audience:
  - Undergraduate
  - Graduate-PhD
  - Autonomous-Agent
math_foundations:
  - Expected Calibration Error (ECE) Formal Formulation
  - Platt Scaling & Temperature Scaling Optimization
  - Conformal Prediction Finite-Sample Coverage (1 - alpha)
hardware_target:
  - Log-Sum-Exp Numerically Stable Operators
  - Low-Latency Inference Calibration Sidecar
created: 2026-09-17
author: Luke
tags:
  - 圖書館
  - AI系統工程
  - 模型校準
  - ECE
  - 溫度縮放
  - 共形預測
  - RLCD
prerequisites:
  - "[[LIB-102 機率統計、資訊理論與變分推論基石 (Probability, Information Theory & Variational Inference)]]"
  - "[[LIB-104 凸最佳化理論與一階二階梯度下降幾何 (Optimization Theory & Gradient Descent)]]"
  - "[[LIB-301 資料分佈偏差、領域漂移與空間權重懲罰幾何 (Dataset Bias, Domain Shift & Spatial Penalties)]]"
successors:
  - "[[LIB-503 現代物件偵測架構、定位不確定性與遮擋校準 (Modern Object Detection, Localization & Occlusion Reliability)]]"
  - "[[LIB-507 少視角 3DGS 幾何可靠性、單目深度先驗與局部仿射校正邊界 (Sparse-View 3DGS Geometry, Depth Priors & Reliability)]]"
  - "[[LIB-704 雙進程神經代理人：S1 非自迴歸型態決策引擎 (Jev) 與字節級介面反射模型 (CUA-S1) 深度解剖 (Dual-Process Neural Agent - S1 Non-Autoregressive Typed Decision Engine (Jev) & Byte-Level Interface Reflex Model (CUA-S1))]]"
  - "[[LIB-802 現代深度學習模型量化理論與低精度推論架構 (Quantization Mathematics & Low-Precision Inference)]]"
  - "[[LIB-901 經典專案實證復盤：從課堂作業到生產級 MNIST 手寫辨識系統 (Classic Project Post-Mortem - From Class Assignment to Production MNIST System)]]"
  - "[[LIB-906 對話質疑下的選擇性認知修訂：研究基準與實驗藍圖 (LLM Conversational Epistemic Revision)]]"
  - "[[LIB-509 第一人稱情節記憶與視覺查詢定位 (Egocentric Episodic Memory & Visual Query Localization)]]"
---

> 🌐 **語言切換 / Language**: 🇹🇼 **繁體中文** | [🇺🇸 English (AI Agent & Research Edition)](../en/08_ai_systems_engineering/LIB-801%20Model%20Calibration%20%26%20Uncertainty%20Estimation%20%28Agent%20EN%29.md)

# 現代深度學習之模型校準、不確定性估計與過度自信 (Model Calibration & Uncertainty Estimation)

## 🧭 拓樸導航與概念座標
- **前置依賴**：[[LIB-102 機率統計、資訊理論與變分推論基石 (Probability, Information Theory & Variational Inference)]]、[[LIB-104 凸最佳化理論與一階二階梯度下降幾何 (Optimization Theory & Gradient Descent)]]、[[LIB-301 資料分佈偏差、領域漂移與空間權重懲罰幾何 (Dataset Bias, Domain Shift & Spatial Penalties)]]。
- **後續節點**：[[LIB-503 現代物件偵測架構、定位不確定性與遮擋校準 (Modern Object Detection, Localization & Occlusion Reliability)]]、[[LIB-507 少視角 3DGS 幾何可靠性、單目深度先驗與局部仿射校正邊界 (Sparse-View 3DGS Geometry, Depth Priors & Reliability)]]、[[LIB-704 雙進程神經代理人：S1 非自迴歸型態決策引擎 (Jev) 與字節級介面反射模型 (CUA-S1) 深度解剖 (Dual-Process Neural Agent - S1 Non-Autoregressive Typed Decision Engine (Jev) & Byte-Level Interface Reflex Model (CUA-S1))]]、[[LIB-802 現代深度學習模型量化理論與低精度推論架構 (Quantization Mathematics & Low-Precision Inference)]]、[[LIB-901 經典專案實證復盤：從課堂作業到生產級 MNIST 手寫辨識系統 (Classic Project Post-Mortem - From Class Assignment to Production MNIST System)]]、[[LIB-906 對話質疑下的選擇性認知修訂：研究基準與實驗藍圖 (LLM Conversational Epistemic Revision)]]、[[LIB-509 第一人稱情節記憶與視覺查詢定位 (Egocentric Episodic Memory & Visual Query Localization)]]。
- **主要文獻與官方來源**：
  - Guo, Pleiss, Sun, Weinberger (Cornell University, ICML 2017) *On Calibration of Modern Neural Networks*.
  - Angelopoulos & Bates (UC Berkeley, Foundations and Trends in Machine Learning 2023) *Conformal Prediction: A Gentle Introduction*.
  - Diogo Almeida / TypeSafe AI (2026) *Introducing System One Models & Jev*. TypeSafe AI 官方發布.
  - Platt (1999) *Probabilistic Outputs for Support Vector Machines and Comparisons to Regularized Likelihood Methods*.

---

## 一、💡 學士直觀心智模型：吹牛的考生 vs 誠實嚴謹的學者

在真實測試中，面對一張稍有傾斜的手寫數字 8：
- **未經正則化的 8 層深層模型**高談闊論：「我 **100% 絕對確定** 這是 3！是 8 的機率為 0.000%！」（結果大錯特錯，死記硬背引發盲目自信）。
- **加入 BatchNorm 與 Dropout 的 4 層優化模型**謙遜地給出機率分佈：「這張圖片有模糊性，**8 的機率是 57%（第一名命中！）**，7 的機率是 29%，9 的機率是 6%。」

### 1. 為什麼「信心度看似下降」反而證明模型更強大？
- 真實世界充滿了雜訊、筆劃殘缺與幾何模糊。
- 一個健康的智能系統，必須具備**「知其所不知（Uncertainty Awareness）」**的能力。
- 如果一個自動駕駛系統在前方暴風雪看不清時，依然以 99.99% 的盲目自信認定前面是一片平坦大道，將會引發災難性車禍；只有誠實回報信心度驟降至 50%，自駕系統才會緊急觸發煞車或移交人類司機。

---

## 二、🎓 博士級數學形式化推導：Guo et al. (ICML 2017) 論文、ECE 與共形預測

### 1. 經典文獻：現代神經網路的校準危機
Guo et al. 在 ICML 2017 發表里程碑論文 *《On Calibration of Modern Neural Networks》*，指出了深度學習界近十年的嚴峻現實：
> **自 2012 年 AlexNet 普及以來，隨著網路深度加深、ResNet 與歸一化層的引入，神經網路的 Top-1 分類準確率（Accuracy）大幅飆升；但其預測機率分佈的校準品質（Calibration）卻比 1990 年代的淺層網路糟糕數倍，普遍呈現極度危險的病態「過度自信（Overconfidence）」**。

### 2. 完美機率校準 (Perfect Calibration) 的形式化定義
令神經網路的預測類別為 $\hat{Y}$，其對應的 Softmax 信心度為 $\hat{P} = \max_k P(Y = k \mid X)$。
**定義**：當且僅當對所有可能的信心度水準 $p \in [0, 1]$，條件真實命中機率恰好等於 $p$ 時，稱模型具備完美校準：
$$\mathbb{P}(\hat{Y} = Y \mid \hat{P} = p) = p, \quad \forall p \in [0, 1]$$
即：如果模型以 70% 信心度預測了 100 張圖片，這 100 張圖片中應當恰好有 70 張真正分類正確。

### 3. 預期校準誤差 (Expected Calibration Error, ECE) 計算
將預測區間 $[0, 1]$ 等分為 $M$ 個區間（Bins）$B_m = (\frac{m-1}{M}, \frac{m}{M}]$。
- **區間準確率 (Accuracy in Bin)**：
  $$\text{acc}(B_m) = \frac{1}{|B_m|} \sum_{i \in B_m} \mathbf{1}(\hat{y}_i = y_i)$$
- **區間平均信心度 (Confidence in Bin)**：
  $$\text{conf}(B_m) = \frac{1}{|B_m|} \sum_{i \in B_m} \hat{p}_i$$
**預期校準誤差 (ECE)** 為各區間差距的樣本加權平均：
$$\text{ECE} = \sum_{m=1}^M \frac{|B_m|}{N} \left| \text{acc}(B_m) - \text{conf}(B_m) \right|$$
**最大校準誤差 (MCE, Maximum Calibration Error)**：
$$\text{MCE} = \max_{m \in \{1, \dots, M\}} \left| \text{acc}(B_m) - \text{conf}(B_m) \right|$$

### 4. 溫度縮放 (Temperature Scaling) 後處理最佳化
引入單一純量參數 $T > 0$（Temperature）：
$$\hat{q}_i = \frac{e^{z_i / T}}{\sum_{j=1}^K e^{z_j / T}}$$
- 透過在獨立驗證集上最小化負對數似然損失 (Negative Log-Likelihood, NLL) 求解全域最優 $T^*$：
  $$\min_{T > 0} -\sum_{i=1}^N \log\left(\frac{e^{z_{i, y_i} / T}}{\sum_{j=1}^K e^{z_{i, j} / T}}\right)$$
- 保持 Top-1 預測排序不變；在 Guo et al. (2017) 的實驗中，Temperature Scaling 通常能有效改善模型校準，但改善幅度依模型、資料集與 ECE 分箱設定而異。

### 5. 統計保證前沿：共形預測 (Conformal Prediction, Angelopoulos & Bates 2023)
單純調整溫度依然屬於啟發式方法。在醫療診斷、自駕感測等高風險領域，**共形預測 (Conformal Prediction)** 提供了數學上嚴格的**有限樣本無分佈統計覆蓋保證 (Distribution-Free Guarantee)**。其核心建立在校準資料與測試資料滿足**可交換性（Exchangeability，i.i.d. 為其常見充分條件）**基礎上：
對固定的非契合分數 $s(x,y)$（訓練後固定），令 $n\ge1$ 個校準分數由小到大排列，$k=\lceil(n+1)(1-\alpha)\rceil$，取第 $k$ 小分數 $\hat q$，若 $k=n+1$ 則取 $+\infty$；不可直接用普通 $1-\alpha$ 插值分位數代替。令 $\mathcal C(x)=\{y:s(x,y)\le\hat q\}$。由校準與測試分數可交換性，含 ties 的保守排序界得到以下邊際保證（Angelopoulos & Bates, 2023, [DOI 10.1561/2200000101](https://doi.org/10.1561/2200000101)；有限樣本修正見 [ConformalPrediction.jl](https://www.taija.org/ConformalPrediction.jl/dev/explanation/finite_sample_correction/)）：
$$\mathbb{P}\left(Y_{\text{test}} \in \mathcal{C}(X_{\text{test}})\right) \ge 1 - \alpha$$
**統計保證語意說明**：此處 $1 - \alpha$ 為覆蓋率之**邊際保證（Marginal Coverage）**，係針對校準資料與測試樣本聯合隨機抽樣之平均期望，而非針對特定單一測試樣本或特定預測集合（例如 $\{7, 8\}$）的條件機率保證。若實際部署環境出現任意未受控的資料分佈漂移（Distribution Shift），標準邊際覆蓋保證將不再自動成立；加權共形預測（Weighted Conformal Prediction）等擴展方法需依賴明確的結構假設（如已知或可精準估計的協變量漂移似然比），並非能無條件修復任意未知的領域漂移。

### 6. 前沿校準對齊探索：決策校準強化學習 (RLCD, Reinforcement Learning for Calibrated Decisions)
傳統對齊技術（如 RLHF）針對人類偏好獎勵標量進行最優化，常使模型策略為追求最大獎勵而導致預測分佈尖銳化（Entropy Collapse），加劇預測機率的過度自信（ECE 惡化）。
在 2026 年新一代代理人架構探索中（如 TypeSafe AI 提出的 Jev，詳見 [[LIB-704 雙進程神經代理人：S1 非自迴歸型態決策引擎 (Jev) 與字節級介面反射模型 (CUA-S1) 深度解剖 (Dual-Process Neural Agent - S1 Non-Autoregressive Typed Decision Engine (Jev) & Byte-Level Interface Reflex Model (CUA-S1))]]）：
- **公開文獻陳述 [FACT]**：TypeSafe AI 公開將 RLCD (Reinforcement Learning for Calibrated Decisions) 描述為一種旨在為 Jev 生成校準決策與機率的訓練方法。
- **未公開實作細節 [OPEN_QUESTION]**：在引述的官方資料中，其確切的獎勵函數、評分規則（Scoring Rule）、校準目標、損失函數形式以及策略梯度實作均未公開發表；如何在強化學習策略梯度中直接聯合最佳化具有離散、非平滑分箱特性的 ECE，在學界與產業界仍屬開放性研究挑戰。

### 7. 量測溯源、決策公差與防護帶 (Metrological Traceability, Tolerance & Guard Bands)

`[FACT]` NIST 依 VIM 2.41 指出，量測溯源性屬於量測結果，需有文件化、不中斷的校正鏈與各環節不確定性；儀器有校正證書不等於每次量測結果具溯源性或適合特定公差。重複性（repeatability）是指定重測條件下的精密程度，不能排除固定偏差。定義被測量、單位、參考、校正與不確定性預算，並按任務容許誤差檢查參考是否適用。

`[DERIVATION]` 設真實任務量 $q$、符合規格集合 $C$、觀測 $x$ 對應非空可行狀態集 $S(x)$，任務映射 $q(\theta)$。若真實狀態確在 $S(x)$，則 $q(S(x))\subseteq C$ 才能保證所有可行狀態均符合；$q(S(x))\cap C=\varnothing$ 保證均不符合；其餘需拒答／重測才能避免未證實的二元決策。這是集合包含的邏輯判準，非新演算法；機率覆蓋集合不能當作確定包含真實狀態。

JCGM 106:2012 §8.3.2 的 guarded acceptance：單側上限 $T_U$ 與接受限 $A_U=T_U-w$，其中 $w>0$ 為防護帶。例：$T_U=10.00$ mm、事先依決策風險設定 $w=0.10$ mm，則 $A_U=9.90$ mm；量測 9.95 mm 不通過此接受規則，但不能據此證明物件實際不合格。可設重測區。$w$ 須依量測模型、風險及成本訂定，並非固定通用值。

令 $D$ 為決策（接受／拒絕／重測），$F$ 為不符合事件。JCGM §9.3 的全局消費者風險是 $P(F,D=\mathrm{accept})$；特定已接受量測值的風險為 $P(F\mid x)$。已接受群體的錯誤率 $P(F\mid D=\mathrm{accept})$ 又是不同分母，三者不可混用。全局生產者風險為 $P(F^c,D=\mathrm{reject})$。加入重測時須另報重測率及時間。

來源：[NIST Metrological Traceability FAQ §5.1.1–5.1.7](https://www.nist.gov/metrology/metrological-traceability)、[JCGM 106:2012 §8.3.2、§9.3–9.5](https://www.bipm.org/en/doi/10.59161/JCGM106-2012)（2026-12-09 查核官方原文及印刷頁 21、25 圖文）。

### 8. 選擇性預測、風險覆蓋率與條件保證 (Selective Prediction, Risk-Coverage & Conditional Guarantees)

`[DERIVATION]` 設預測器 $f$、選擇函數 $a(X)\in\{0,1\}$、有界損失 $\ell\in[0,1]$。選擇覆蓋率 $c=\mathbb E[a(X)]$；當 $c>0$ 時，接受樣本風險為

$$R_{\mathrm{sel}}=\frac{\mathbb E[a(X)\ell(f(X),Y)]}{c}.$$

它和共形預測的集合覆蓋率 $P(Y\in\mathcal C(X))$ 不同。若僅知邊際失覆事件 $B$ 滿足 $P(B)\le\alpha$，則 $P(B\mid a=1)\le\min(1,\alpha/c)$；無法直接得出條件錯誤率為 $\alpha$。例：100 個等機率案例有 5 個集合失覆，若恰好接受這 5 個，邊際覆蓋仍為 95%，接受群體失覆率卻為 100%。此為解析反例，非共形方法的實測表現。即使集合包含真值，從多元素集合選一個標籤仍可能錯誤。

`[SAFETY_BOUND]` 於固定獨立測試集報告風險—覆蓋率曲線、實際接受數、拒答／重測成本、分組風險與不確定性；覆蓋率為零時條件風險未定義，不得標成零錯誤。比較相同接受覆蓋率或同等審查預算，保留漏檢及被拒答樣本的分母。閾值於校準集選定，不能用測試標籤事後調整。部署分布漂移與群聚相關性需重新評估；此處沒有宣稱自動取得任務安全保證。

來源：El-Yaniv & Wiener (2010), [On the Foundations of Noise-free Selective Classification](https://jmlr.csail.mit.edu/papers/v11/el-yaniv10a.html), Definition 2（2026-12-09 查核原文印刷頁 1607）；條件機率界及反例為直接推導，未將該文無雜訊學習定理推廣至任意有雜訊部署。

### 9. 觀測、表徵與決策風險的分層診斷 (Observation, Representation & Decision Risk)

`[DERIVATION]` 對共同目標 $Y$、固定母體、相同動作集合與損失 $\ell$，令 $X$ 為原始觀測，$Z=f(X)$ 為固定可測表徵，$S=g(Z)$ 為固定分數，且 $d$ 為分數上的可測決策規則。不增加額外資訊且允許所有相應可測規則時，令 $R^*(W)=\inf_h\mathbb E[\ell(h(W),Y)]$（假設風險有限）。由規則集合包含關係，

$$R^*(X)\le R^*(Z)\le R^*(S)\le\mathbb E[\ell(d(S),Y)].$$

證明：任一 $S$ 上的規則可與 $g$ 合成為 $Z$ 上的規則，再與 $f$ 合成為 $X$ 上的規則，得到相同損失；因此擴大可用規則集合不會增加 infimum。這是標準決策風險的直接推導，不是新定理。與 LIB-102 資料處理不等式互補；實際有限模型性能不是這些未知最優風險的估計等式。若取得額外感測、外部資料或成本改變，須重新定義資訊、動作與損失。

`[SAFETY_BOUND]` 同一影像上改變閾值、替換表徵／模型，以及同一物件改變成像條件，是三種不同干預。比較固定分數的操作點可診斷決策限制；同一影像的其他方法若在控制誤報且獨立真值一致時成功定位目標，是可用資訊的正面證據；有限人類／模型均失敗不能證明原始觀測不存在可用資訊。成對改善照明後同一模型成功，只支持對成像條件敏感，不足以單獨區分物理資訊損失與學得的外觀敏感性。用獨立物件／缺陷參考、同物件成對觀測、盲測影像判讀及正常對照；發展集固定閾值，測試集按物件隔離。不要用待評估模型的信心或定位成功率定義獨立可見性真值。保留未知／混合原因，報告相同誤報預算下漏檢、覆蓋、重拍／重測／適應成本與決策效益。若無獨立參考或原始影像，僅宣稱相應分數層／觀測範圍內的結果。

### 10. 對數損失分解與交叉控制 (Log-Loss Decomposition & Crossed Controls)

`[DERIVATION]` 令 $Y$ 為有限類別目標，沿用固定母體與 $Z=f(X), S=g(Z)$，$q(y\mid S)$ 為合法預測機率分布；假設真實條件機率為正之處 $q$ 亦為正，且期望對數損失有限。採自然對數與低損失為佳的慣例。Gneiting & Raftery (2007) 第 365 頁 Table 1、§4.1 說明對數評分與嚴格適當性；以下為對有限類別的直接推導：

$$
\begin{aligned}
L(q)&=\mathbb E[-\log q(Y\mid S)]\\
&=H(Y\mid S)+\mathbb E_S D_{\mathrm{KL}}(p(\cdot\mid S)\|q(\cdot\mid S))\\
&=H(Y\mid X)+I(Y;X\mid Z)+I(Y;Z\mid S)\\
&\quad+\mathbb E_S D_{\mathrm{KL}}(p(\cdot\mid S)\|q(\cdot\mid S)).
\end{aligned}
$$

先對 $S$ 條件化，將交叉熵拆成熵與 KL；再利用確定性映射使 $H(Y\mid X,Z)=H(Y\mid X)$、$H(Y\mid Z,S)=H(Y\mid Z)$，逐段相減即得。四項皆非負，分別是原觀測下的最優對數風險、表徵造成的任務資訊差、固定分數映射的資訊差、與真實分數條件後驗的預測差；單位均為 nats。此等式不是零一損失或 mIoU 分解，也不能把最後一項全歸因於校準、容量或訓練不足；任務、母體或資訊來源改變須重新定義。$H(Y\mid X)$ 不是物理不可見性的直接量測；未知的條件分布不會因有限模型失敗而被識別。

`[DERIVATION]` 反例：$Y=X$ 為公平二元變數，$Z=S=0$，$q(1\mid S)=1/2$。此預測完全校準，KL 項為零，但 $H(Y\mid X)=0$、$I(Y;X\mid Z)=\log 2$，全體對數損失仍為 $\log 2$。若原始影像與表徵不可得，不能從分數校準良好推斷資訊保留良好。

`[DESIGN_DECISION]` **交叉控制（Crossed Controls）**：在同一批獨立參考標註的物件上，交叉評估兩種成像設定 $a\in\{0,1\}$ 與兩種固定模型／推論策略 $b\in\{0,1\}$，用共同目標、支援集及損失定義 $R_{ab}=\mathbb E[\ell_{ab}]$。同物件取得兩種觀測、各自執行兩種策略；策略及其操作點在發展資料確定後凍結，控制順序與其他成像變數。成像效應在策略 $b$ 固定時為 $R_{1b}-R_{0b}$，交互作用對比為

$$\Delta=R_{11}-R_{10}-R_{01}+R_{00}.$$

例如四格風險 $(R_{00},R_{01},R_{10},R_{11})=(0.30,0.10,0.15,0.10)$ 時，$\Delta=0.15$，成像改善在兩策略下不相同；此為算術例而非實測。參見 NIST/SEMATECH e-Handbook §5.6.1.5 的因子交互作用分析。以原始物件／獨立群聚為統計單位，對完整成對差值計算不確定性；不可將重複影像當獨立樣本。若四格缺失或支援集不同，先限制可比較範圍並報告缺失，不以不同母體均值冒充交互作用。即使 $\Delta$ 非零也僅表示該損失尺度上的設定交互作用；無足夠干預控制不能識別因果效應，完整交叉亦不單獨識別物理資訊損失或最優風險。重訓與即時推論、重拍的成本與時間尺度須分開報告。

### 11. 共同誤報率與配對失效評估 (Matched False-Positive Rates & Paired Failures)

`[FACT]` 二元任務中令正類為目標事件、分數越高越傾向正類。固定獨立參考、有效支援集與評估單位，決策為 $d_t=1[S\ge t]$；$\mathrm{TPR}=TP/(TP+FN)$、$\mathrm{FPR}=FP/(FP+TN)$，分母為零時相應比率未定義。ROC 曲線比較不同閾值（scikit-learn 官方 ROC 定義）；整體 AUROC 較高不保證在指定低 FPR 範圍有較高 TPR。

`[DESIGN_DECISION]` 區分兩種比較：(a) 描述性測試 ROC：在相同參考與母體支援集上，以共同 FPR 預算比較可達 TPR，事先指定閾值、分數 ties 與插值政策；離散階梯未必能達成精確 FPR，報告各方法實際可達點。插值不是已實現的固定閾值。 (b) 操作性評估：在獨立開發／校準資料上為各策略選擇符合共同目標 FPR 的閾值，凍結後評估同一未見測試集的實際 FPR、TPR 與不確定性；實際 FPR 可以不同，不可再利用測試標籤調整閾值。若聚合規則比較要求固定熱圖或中間表徵，需保存逐單位輸入、輸出與配對 ID；閾值改變與固定表徵的分數聚合改變分開控制。僅有 AUROC 或兩個混淆矩陣不足以重建共同 FPR 的 ROC 或個別救回。

`[DERIVATION]` 在同一批 $n_+>0$ 個有獨立正類參考的單位上，令 $n_{ij}$ 為舊／新決策分別為 $i,j\in\{0,1\}$ 的計數。$n_{01}$ 為救回，$n_{10}$ 為新增漏檢，則 $\Delta\mathrm{TPR}=(n_{01}-n_{10})/n_+$；舊漏檢中的條件救回率為 $n_{01}/(n_{00}+n_{01})$（分母非零）。例如 100 個正類、$n_{00}=10,n_{01}=30,n_{10}=10,n_{11}=50$，TPR 從 60% 到 80%，淨增 20 個，但救回 30 個且新增漏檢 10 個。正常單位另報兩策略誤報轉移，不能以正類配對取代 FPR 評估。此為算術示例。

`[SAFETY_BOUND]` 獨立同分布完整配對、固定策略下，McNemar 精確檢定在邊際相等虛無假設下，以 discordant pairs 總數 $m=n_{01}+n_{10}$ 為條件，$n_{01}\mid m\sim\mathrm{Binomial}(m,1/2)$（statsmodels 官方文件）。它檢驗邊際差異，不是效果量區間或等效性證明；$m=0$ 無方向差異資訊。重複視角與群聚不可當作獨立配對，應依獨立物件／場景抽樣單位估計配對效果和不確定性，保留共同缺失／失敗、配對不完整與少量群聚的限制。低誤報率樣本精度見 LIB-102 的精確二項信賴界限。若只有分數、沒有獨立定位參考，不能從影像級救回推論瑕疵空間定位成功，也不能證明特定失效機制。

### 12. 選擇母體與未知分層的風險界 (Selected Population & Unknown-Stratum Risk Bounds)

`[DERIVATION]` 固定母體、目標事件 $Y=1$、決策閾值及權重；在 $P(Y=1)>0$ 下，令 $A$ 為保留/可評估分層指標，$q=P(A=1\mid Y=1)$、$t_a=P(d=1\mid Y=1,A=a)$。對兩分層正類質量非零時，全機率給出 $\mathrm{TPR}_{\rm all}=qt_1+(1-q)t_0$；空分層直接省略其零權重項。若只有 $q,t_1$ 可識別且 $q>0$，未知 $t_0\in[0,1]$，則 $qt_1\le\mathrm{TPR}_{\rm all}\le qt_1+1-q$。例：保留正類比例 $q=0.75$，保留 TPR $t_1=0.8$，全母體 TPR 只能界定為 $[0.6,0.85]$，不能直接填 0.8。$q=0$ 時保留 TPR 未定義且無限制界為 $[0,1]$；$q=1$ 時界收斂至 $t_1$。對負類 FPR 使用其自身分層比例，不共享正類 $q$。

`[SAFETY_BOUND]` 以上是精確母體比例、固定策略及二元事件下的部分識別界（partial identification bounds），不是抽樣信賴區間；若 $q,t_1$ 由有限資料估計，另處理聯合抽樣不確定性、群聚及參考誤差。一般有界損失 $L\in[a,b]$ 在相同母體上可類似分解 $E[L]=P(A=1)E[L\mid A=1]+P(A=0)E[L\mid A=0]$；未知分層均值落在 $[a,b]$。參考標籤未知時，正類母體及 $q$ 本身可能不可識別，不可把無標註當陰性或將標籤篩選比例直接當 $q$。區分物理可見性、人員標註、模型導出篩選、分數可用性與輸出拒答；不同策略若改變支援集或閾值，需回到共同母體比較。Manski (2005), [DOI 10.1016/j.ijar.2004.10.006](https://doi.org/10.1016/j.ijar.2004.10.006)（2026-12-15 核對出版社索引摘要，全文未取得）為缺失資料部分識別背景；本段由全機率與有界性直接推導，非新定理或實驗。



---

## 三、⚙️ 計算機體系結構與硬體微架構映射：Log-Sum-Exp 數值防下溢

在 GPU 執行 Softmax 時，大參數網路的 Logits（如 $z_i = 95.0$）會引發 IEEE 754 浮點數硬體溢出：
- FP32 數值上限為 $\approx 3.4 \times 10^{38}$，而 $e^{95} \approx 1.8 \times 10^{41} \to \text{Inf}$。
- **硬體對齊 Log-Sum-Exp 技巧**：
  $$\frac{e^{z_i}}{\sum_j e^{z_j}} = \frac{e^{z_i - c}}{\sum_j e^{z_j - c}}, \quad \text{其中 } c = \max_k(z_k)$$
  在 Warp 內部透過 `__shfl_sync` 快速廣播最大值 $c$，徹底杜絕硬體溢出與 NaN 崩潰。

---

## 四、💻 工業級工程實作：PyTorch 溫度縮放校準器與 ECE 計算引擎

```python
import torch
import torch.nn as nn
import torch.optim as optim

class TemperatureScaler(nn.Module):
    """實作 Guo et al. (ICML 2017) 溫度縮放後處理校準器。
    數學要求：T > 0 嚴格保證 Logits 的排序不變性與單調映射。
    工程啟發式約束：T 限制在 [0.1, 5.0] [HEURISTIC] [SAFETY_BOUND]，防止極端數值崩潰。
    透過 Sigmoid 參數化嚴格在數學上滿足該區間：T = 0.1 + 4.9 * torch.sigmoid(raw_temperature)。
    初始 raw_temperature = -0.9163 對應 T ≈ 1.5。
    註：NLL 最佳化在經驗上能顯著改善校準度，但在數學上並不保證離散分箱 ECE 的嚴格單調遞減。
    """
    def __init__(self):
        super().__init__()
        # raw_temperature = log((1.5 - 0.1) / (5.0 - 1.5)) = log(0.4) ≈ -0.9163
        self.raw_temperature = nn.Parameter(torch.tensor([-0.9163]))

    @property
    def temperature(self) -> torch.Tensor:
        return 0.1 + 4.9 * torch.sigmoid(self.raw_temperature)

    def forward(self, logits: torch.Tensor) -> torch.Tensor:
        return logits / self.temperature

    def fit(self, val_logits: torch.Tensor, val_labels: torch.Tensor, max_iter: int = 50):
        nll_criterion = nn.CrossEntropyLoss()
        optimizer = optim.LBFGS([self.raw_temperature], lr=0.01, max_iter=max_iter)

        def eval_loss():
            optimizer.zero_grad()
            loss = nll_criterion(self.forward(val_logits), val_labels)
            loss.backward()
            return loss

        optimizer.step(eval_loss)
        print(f"[+] 最佳校準溫度 T* = {self.temperature.item():.4f}")

def compute_ece(probs: torch.Tensor, labels: torch.Tensor, n_bins: int = 10) -> float:
    """計算預期校準誤差 ECE"""
    confidences, predictions = torch.max(probs, dim=1)
    accuracies = predictions.eq(labels)
    ece = torch.zeros(1, device=probs.device)
    bin_boundaries = torch.linspace(0, 1, n_bins + 1)

    for i in range(n_bins):
        bin_lower = bin_boundaries[i]
        bin_upper = bin_boundaries[i + 1]
        in_bin = confidences.gt(bin_lower.item()) * confidences.le(bin_upper.item())
        prop_in_bin = in_bin.float().mean()

        if prop_in_bin.item() > 0:
            accuracy_in_bin = accuracies[in_bin].float().mean()
            avg_confidence_in_bin = confidences[in_bin].mean()
            ece += torch.abs(avg_confidence_in_bin - accuracy_in_bin) * prop_in_bin

    return ece.item()

if __name__ == "__main__":
    val_logits = torch.randn(1000, 10) * 5.0
    val_labels = torch.randint(0, 10, (1000,))
    
    uncalibrated_probs = torch.softmax(val_logits, dim=-1)
    ece_before = compute_ece(uncalibrated_probs, val_labels)
    print(f"校準前 ECE: {ece_before * 100:.2f}%")
    
    scaler = TemperatureScaler()
    scaler.fit(val_logits, val_labels)
    
    calibrated_probs = torch.softmax(scaler(val_logits), dim=-1)
    ece_after = compute_ece(calibrated_probs, val_labels)
    print(f"校準後 ECE: {ece_after * 100:.2f}%")
    # [LITERATURE_RESULT] Guo et al. (2017) 的實驗顯示 Temperature Scaling 在多數受測資料集上能有效改善校準；但 NLL 最佳化不保證離散分箱 ECE 嚴格單調下降
    if ece_after > ece_before:
        print(f"[!] 警告: 分箱 ECE 未單調下降 (前: {ece_before:.4f}, 後: {ece_after:.4f})，此乃分箱邊界效應所致。")
```

---
---
---

## 五、🤖 AI Agent 推論協議與決策不變量 (Agent Invariants & Actionable Contracts)

### [RULE-801-01] ECE 模型校準檢驗與發布門檻合約 (ECE Calibration Release Gate)
- **合約等級**: `QUALITY_BOUND`
- **前置條件 (Pre-conditions)**: 模型完成訓練準備投入推論部署。
- **量化決策邊界 (Decision Thresholds)**:
  - 必須在獨立留出驗證集（Validation Set）上計算 15-bin 的期望校準誤差（ECE）。
  - 生產上線門檻：$\text{ECE} \le 0.05$（5%）`[DESIGN_DECISION]` `[TARGET]`。
  - 若 $\text{ECE} > 0.05$，**嚴禁直接發布**，必須強制進入溫度縮放（Temperature Scaling）後處理優化階段。
- **可執行斷言**:
```python
assert ece_val <= 0.05, f"模型校準度不足: ECE={ece_val:.4f} 超出 0.05 上限，禁止上線！"
```

### [RULE-801-02] 溫度縮放參數數值邊界合約 (Temperature Parameter Range Guardrail)
- **合約等級**: `BOUNDARY_GUARD`
- **前置條件 (Pre-conditions)**: 透過驗證集負對數似然（NLL）擬合溫度標量 $T$。
- **量化決策邊界 (Decision Thresholds)**:
  - 數學不變量：溫度標量必須滿足 $T > 0$，以保證 Logit 排秩與 Softmax 映射之嚴格單調性（Top-1 準確率完全守恆）。
  - 工程啟發邊界：$T \in [0.1, 5.0]$ 屬於工程防護邊界 `[HEURISTIC]` `[SAFETY_BOUND]`，由 Sigmoid 參數化 $T = 0.1 + 4.9 \cdot \sigma(\theta)$ 於數學上予以保證，防範極端分佈平滑或數值不穩定。
- **執行保證**: 杜絕過度平滑導致所有預測退化為均勻分佈。

### [RULE-801-03] 共形預測統計邊際覆蓋保證合約 (Conformal Prediction Coverage Guarantee)
- **合約等級**: `SAFETY_CRITICAL`
- **前置條件 (Pre-conditions)**: 應用於高風險醫療、自駕或工業視覺檢測，且校準資料與測試資料滿足**可交換性（Exchangeability，i.i.d. 為其常見充分條件）**假定。
- **量化決策邊界 (Decision Thresholds)**:
  - 設定顯著水準 $\alpha = 0.05$（獲得 $1 - \alpha = 0.95$ 之邊際覆蓋率保證）。注意：此保證為跨校準與測試抽樣之邊際統計覆蓋，非針對單一樣本的條件保證；且在任意未受控分佈漂移（Distribution Shift）下，標準邊際保證不再成立。
  - 0.05 與集合大小 $\ge3$ 為既有設計示例，而非通用安全門檻。使用有限樣本修正及固定的獨立校準程序；空集合須明確處理，單元素亦不等於個案正確，多元素集合不得未經風險評估硬選標籤。高風險部署須按任務損失設定覆核、拒答與重測規則，驗證接受群體與重要子群風險，不把邊際覆蓋當成安全認證。
---

## 六、📚 權威論文、經典著作與同行評審文獻 (Canonical & Peer-Reviewed References)

1. **現代神經網路校準開創巨作 (ICML 頂會)**
   - *Paper*: Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). "On Calibration of Modern Neural Networks." *Proceedings of the 34th International Conference on Machine Learning (ICML 2017)*, PMLR 70, 1321–1330.
   - *Core Contribution*: 首次揭露現代深層神經網路（如 ResNet）因過度參數化與跨熵最小化，雖然分類準確率極高但預測機率存在嚴重「過度自信」；實證證明溫度縮放 (Temperature Scaling) 為最簡潔有效的單參數校準法。
2. **共形預測 (Conformal Prediction) 權威綜述導論**
   - *Monograph*: Angelopoulos, A. N., & Bates, S. (2023). "Conformal Prediction: A Gentle Introduction." *Foundations and Trends in Machine Learning*, 16(4), 494-591. DOI: [10.1561/2200000101](https://doi.org/10.1561/2200000101).
   - *Core Contribution*: 提供無分佈假定 (Distribution-free) 之有限樣本覆蓋率保證 $1-\alpha$，將點預測升級為具有嚴密統計可靠性之預測集合 (Prediction Sets)。
3. **Platt 縮放奠基文獻**
   - *Paper*: Platt, J. (1999). "Probabilistic Outputs for Support Vector Machines and Comparisons to Regularized Likelihood Methods." *Advances in Large Margin Classifiers*, 10(3), 61-74.
   - *Core Contribution*: 提出利用 Sigmoid Logistic 變換將未校準分數映射為後驗機率之基礎原理。
4. **期望校準誤差 (ECE) 形式化指標作**
   - *Paper*: Naeini, M. P., Cooper, G., & Hauskrecht, M. (2015). "Obtaining well calibrated probabilities using Bayesian binning into quantiles." *AAAI Conference on Human Computation and Crowdsourcing (AAAI 2015)*.
   - *Core Contribution*: 提出將預測機率分箱以計算準確率與置信度絕對殘差之 ECE 指標，成為所有 AI 系統可靠性評估之工業標準。
5. **從影像分類 ECE 延伸至物件偵測定位校準與共形邊界框 (Cross-Volume Extension)**
   - 本卷聚焦影像分類與純機率輸出校準；若應用於**物件偵測邊界定位（`D-ECE`、`LaECE`、Loss-Attenuation 異質方差共形預測 `OD-CP`、兩階段共形邊界框與 `D-FINE` 離散分佈 `FDR`）**，請銜接閱讀 [[LIB-503 現代物件偵測架構、定位不確定性與遮擋校準 (Modern Object Detection, Localization & Occlusion Reliability)]]（Kuzucu et al. ECCV 2024 Oral; Timans et al. ECCV 2024 Oral; Ries et al. COPA 2026 Oral `arXiv:2605.07549`）。

6. **適當機率評分與因子交互作用**：Gneiting, T., & Raftery, A. E. (2007). Strictly Proper Scoring Rules, Prediction, and Estimation. *JASA*, 102(477), 359–378. [DOI](https://doi.org/10.1198/016214506000001437)；[作者 PDF](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf)，核對 p. 365 Table 1 與 §4.1（2026-12-10，非全文重審）。NIST/SEMATECH [e-Handbook §5.6.1.5](https://itl.nist.gov/div898/handbook/pri/section6/pri615.htm)，核對因子交互作用模型（2026-12-10）。

7. **ROC 與配對二元決策**：scikit-learn [roc_curve](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.roc_curve.html) 與 statsmodels [mcnemar](https://www.statsmodels.org/stable/generated/statsmodels.stats.contingency_tables.mcnemar.html) 官方文件，核對閾值／FPR／TPR 定義及精確二項檢定（2026-12-10）；配對轉移等式為直接計數推導。
