---
call_number: LIB-104
status: source-verified
invariants_count: 4
title: 凸最佳化理論與一階二階梯度下降幾何 (Optimization Theory & Gradient Descent)
module: Mathematical-Foundations
category: Optimization
audience:
  - Undergraduate
  - Graduate-PhD
  - Autonomous-Agent
math_foundations:
  - Lipschitz Continuity & Gradient Bound
  - Hessian Condition Number & Ill-Conditioned Ravines
  - Decoupled Weight Decay Mathematics (AdamW)
  - Second-Order Natural Gradient & Matrix Orthogonalization (SOAP/Muon)
hardware_target:
  - GPU VRAM Optimizer Footprint (8 Bytes/param for AdamW)
  - FP32 Master Weights & Numerical Stability Underflow
created: 2026-09-17
author: Luke
tags:
  - 圖書館
  - 數學基石
  - 最佳化理論
  - 梯度下降
  - AdamW
  - Muon
prerequisites:
  - "[[LIB-101 線性代數與高維幾何變換本質 (Linear Algebra & High-Dimensional Geometry)]]"
  - "[[LIB-102 機率統計、資訊理論與變分推論基石 (Probability, Information Theory & Variational Inference)]]"
successors:
  - "[[LIB-301 資料分佈偏差、領域漂移與空間權重懲罰幾何 (Dataset Bias, Domain Shift & Spatial Penalties)]]"
  - "[[LIB-406 生成模型前沿：從隨機微分方程 (SDE) 擴散模型到最佳傳輸流匹配 (Flow Matching) 與 DiT 革命 (Generative Frontiers - From Score-Based SDE Diffusion to Optimal Transport Flow Matching & DiT Revolution)]]"
  - "[[LIB-502 相機射影幾何、對極幾何與運動結構恢復 (Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion)]]"
  - "[[LIB-508 高斯最佳化理論、MCMC 稠密化、表面不變量與快速收斂 (Gaussian Optimization, Densification, Surface Fidelity & Fast Iteration)]]"
  - "[[LIB-602 現代大語言模型架構解剖與縮放定律 (Modern LLM Architecture & Scaling Laws)]]"
  - "[[LIB-801 現代深度學習之模型校準、不確定性估計與過度自信 (Model Calibration & Uncertainty Estimation)]]"
---

> 🌐 **語言切換 / Language**: 🇹🇼 **繁體中文** | [🇺🇸 English (AI Agent & Research Edition)](../en/01_mathematics/LIB-104%20Convex%20Optimization%20%26%20Gradient%20Descent%20%28Agent%20EN%29.md)

# 凸最佳化理論與一階二階梯度下降幾何 (Optimization Theory & Gradient Descent)

## 🧭 拓樸導航與概念座標
- **前置依賴**：[[LIB-101 線性代數與高維幾何變換本質 (Linear Algebra & High-Dimensional Geometry)]]、[[LIB-102 機率統計、資訊理論與變分推論基石 (Probability, Information Theory & Variational Inference)]]。
- **後續節點**：[[LIB-301 資料分佈偏差、領域漂移與空間權重懲罰幾何 (Dataset Bias, Domain Shift & Spatial Penalties)]]、[[LIB-406 生成模型前沿：從隨機微分方程 (SDE) 擴散模型到最佳傳輸流匹配 (Flow Matching) 與 DiT 革命 (Generative Frontiers - From Score-Based SDE Diffusion to Optimal Transport Flow Matching & DiT Revolution)]]、[[LIB-502 相機射影幾何、對極幾何與運動結構恢復 (Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion)]]、[[LIB-508 高斯最佳化理論、MCMC 稠密化、表面不變量與快速收斂 (Gaussian Optimization, Densification, Surface Fidelity & Fast Iteration)]]、[[LIB-602 現代大語言模型架構解剖與縮放定律 (Modern LLM Architecture & Scaling Laws)]]、[[LIB-801 現代深度學習之模型校準、不確定性估計與過度自信 (Model Calibration & Uncertainty Estimation)]]。
- **權威期刊/會議文獻出處**：
  - Polyak (USSR Comput. Math. Math. Phys. 1964) *Some methods of speeding up the convergence of iteration methods* (Heavy-ball Momentum).
  - Nesterov (Soviet Math. Dokl. 1983) *A method of solving a convex programming problem with convergence rate O(1/k^2)* (Nesterov Accelerated Gradient).
  - Kingma & Ba (ICLR 2015) *Adam: A Method for Stochastic Optimization*.
  - Loshchilov & Hutter (ICLR 2019) `[LITERATURE_RESULT]` *Decoupled Weight Decay Regularization (AdamW)*.
  - Vyacheslav, et al. (ICML 2024) *SOAP: Improving and Accelerating Optimization with Preconditioning in the Eigenbasis*.
  - Jordan et al. (2024) *Muon: An optimizer for hidden layers in neural networks using Newton-Schulz matrix orthogonalization*.

---

## 一、💡 學士直觀心智模型：在伸手不見五指的大霧峽谷中下山

想像你被空降在一座崎嶇複雜的高山山谷中，濃霧瀰漫，你的能見度只有腳下半公尺。你的任務是找到谷底（損失函數最小點）。

### 1. 純梯度下降 (Naive SGD) 的困境：狹長峽谷與劇烈震盪
- 如果山谷是個狹長的深溝（地質學稱為峽谷，數學上稱為**病態條件數曲面 Ill-conditioned Landscape**）：
  - 峽谷兩側的峭壁極其陡峭（梯度巨大）。
  - 沿著谷底往前走的坡度卻非常平緩（梯度微小）。
- 純粹沿著最陡方向邁步的 SGD，會像無頭蒼蠅一樣在兩側峭壁之間來回「劇烈反彈碰撞」，橫向步長浪費了 99% 的體力，而縱向朝出口的前進速度卻像蝸牛一樣慢。

### 2. 動量法 (Momentum) 的物理救贖：滾下山坡的重鐵球
- 給你的腳步加上「物理慣性」：
  - 如果連續好幾步都朝著峽谷縱向滾動，速度就會持續疊加（累積速度）。
  - 在兩側峭壁來回反彈的橫向震盪，因為正負方向相互抵消，速度被大幅壓制。
- 一顆沉重的鐵球能夠憑藉巨大的動量，一路衝過平緩的高原，甚至直接碾過微小的小坑洞（局部極小值 Local Minima）。

### 3. AdamW 的智慧：自適應阻尼與真正的權重衰減
- 針對不同參數方向的坡度差異，分別給予自適應調整（坡陡的地方縮小步長，坡緩的地方放大步長）。
- 最關鍵的昇華：**AdamW 將「權重衰減 (Weight Decay)」與「梯度自適應矩」徹底解耦**。讓正則化回歸其本質的幾何收縮，避免大梯度權重的衰減被自適應縮放削弱。

---

## 二、🎓 博士級數學形式化推導：Lipschitz 連續性 `[FACT]`、條件數與 2024 正交化前沿

### 1. Lipschitz 梯度連續性與下降引理 (Descent Lemma)
設損失函數 $f: \mathbb{R}^d \to \mathbb{R}$ 具備 $L$-Lipschitz 連續梯度，即對所有 $x, y \in \mathbb{R}^d$：
$$\|\nabla f(x) - \nabla f(y)\|_2 \le L \|x - y\|_2$$
由泰勒展開式推導可得著名的**下降引理 (Descent Lemma)**：
$$f(y) \le f(x) + \langle \nabla f(x), y - x \rangle + \frac{L}{2} \|y - x\|_2^2$$
若採用標準梯度下降更新步 $x_{t+1} = x_t - \eta \nabla f(x_t)$，代入引理：
$$f(x_{t+1}) \le f(x_t) - \eta \left(1 - \frac{\eta L}{2}\right) \|\nabla f(x_t)\|_2^2$$
**定理結論**：$0 < \eta < \frac{2}{L}$ 是函數值保證下降的**充分條件**（由上界 $\eta(1-\eta L/2) > 0$ 得出），不是必要條件：特定函數與特定起點下，更大的 $\eta$ 也可能實際下降，只是引理不再提供保證。$\eta = \frac{1}{L}$ 使「保證下降量」$\frac{1}{2L}\|\nabla f(x_t)\|^2$ 最大化；這是上界意義的最優，不保證該步的實際下降量最大。

### 2. Hessian 矩陣與幾何條件數 (Condition Number)
對於二階可微函數，其在局部極值點附近的二階泰勒展開為：
$$f(w) \approx f(w^*) + \frac{1}{2} (w - w^*)^T H (w - w^*)$$
其中 $H = \nabla^2 f(w^*)$ 為 Hessian 矩陣。**當 $H$ 正定**（$\lambda_{\min} > 0$，如強凸函數在極小點附近）時，幾何條件數定義為 $\kappa = \lambda_{\max}/\lambda_{\min}$。一般矩陣（非對稱、半正定或不定）的 2-範數條件數以奇異值定義：$\kappa_2(A) = \sigma_{\max}/\sigma_{\min}$（$\sigma_{\min}$ 為最小奇異值；奇異矩陣 $\kappa_2 = \infty$）。Hessian 不定時 $\lambda_{\min} < 0$，$\lambda_{\max}/\lambda_{\min}$ 為負、無條件數意義，必須改用奇異值比或先區分曲率方向。
- 當 $\kappa \approx 1$ 時，等高線接近各向同性圓形，梯度下降以線性速率快速收斂。
- 當 $\kappa \gg 1$ 時收斂變慢。精確的收縮因子只在**強凸二次型**（或等價的正定 Hessian 固定）下成立：取最佳固定步長 $\eta^* = 2/(\lambda_{\max}+\lambda_{\min})$，誤差範數每步收縮因子為 $\frac{\kappa-1}{\kappa+1}$，函數值間隙 $f(x_t)-f^*$ 的收縮因子為其平方 $\left(\frac{\kappa-1}{\kappa+1}\right)^2$。引用時須註明是範數還是函數值、以及強凸二次型前提；一般非凸曲面不適用此速率宣稱。

### 補充：局部極小值、全域最佳、鞍點，以及 Loss 可以是負數

梯度為零的點（駐點）不只有極小值：**局部極小值**在鄰域內最低；**全域最小值**在整個定義域最低；**鞍點**沿某些方向上升、另一些方向下降（Hessian 特徵值有正有負）。一階方法在駐點附近只看得到局部資訊：梯度小只代表「附近平坦」，不代表接近全域最佳。

大型非凸神經網路的損失曲面通常**無法保證找到全域最佳解**，實務上也不以此為目標：訓練找到的是泛化表現足夠好的解。局部極小值未必有害（高維中許多局部極小值的損失相近），鞍點與平坦高原反而常是拖慢訓練的主因；動量、隨機梯度噪聲與自適應步長都是在實務上幫助通過這些區域的手段，但都不構成全域最佳保證。

另外，**Loss 是否可為負取決於定義**：交叉熵、MSE 等常見損失非負，但負對數似然的變體、對比學習目標、含熵正則或獎勵項的目標函數都可以取負值。看到負 Loss 先查定義，不要直接判定程式錯誤；同理 Loss 下降只表示目標函數變小，不自動等於泛化或真實任務能力提升（見 [[LIB-301 資料分佈偏差、領域漂移與空間權重懲罰幾何 (Dataset Bias, Domain Shift & Spatial Penalties)]]）。

### 3. Adam vs AdamW：L2 正則化與解耦權重衰減的數學分歧
Loshchilov & Hutter (ICLR 2019) 揭示了深度學習工程界長達數年的核心誤區：

在標準 Adam 中，若將 L2 正則化 $\frac{\lambda}{2} \|\theta\|_2^2$ 直接混入損失函數，梯度變為 $g_t = \nabla f_t(\theta) + \lambda \theta$。更新公式為：
$$m_t = \beta_1 m_{t-1} + (1-\beta_1) g_t, \quad v_t = \beta_2 v_{t-1} + (1-\beta_2) g_t^2$$
$$\theta_t = \theta_{t-1} - \frac{\eta}{\sqrt{\hat{v}_t} + \epsilon} \hat{m}_t$$
**病因推導**：若某個權重經常產生巨大梯度，$v_t$ 數值極大，導致分母的縮放因子 $\frac{1}{\sqrt{\hat{v}_t}}$ 極小。結果原本希望受到強烈 L2 懲罰的權重，其正則化效果反而被 $\sqrt{\hat{v}_t}$ **無情削弱**！

**AdamW 的解耦修復**：直接在參數更新步上施加獨立的衰減比例：
$$\theta_t = \theta_{t-1} - \eta \lambda \theta_{t-1} - \frac{\eta}{\sqrt{\hat{v}_t} + \epsilon} \hat{m}_t$$
這使衰減比例不再被 $\sqrt{\hat{v}_t}$ 逐座標縮放（衰減項為 $\eta\lambda\theta_{t-1}$，與梯度歷史解耦）。Loshchilov & Hutter (2019) 在其實驗設定下報告 AdamW 泛化優於 Adam+L2；這是文獻實驗結果 `[LITERATURE_RESULT]`，不是「徹底恢復泛化」的保證，實際效果仍取決於 $\lambda$、學習率排程與任務。

### 4. 2024 前沿突破：Muon 矩陣正交化更新 (Jordan et al., 2024)
在 2024 年的大模型訓練前沿中，Keller Jordan 提出的 **Muon 最佳化器** 震動了社群：
- 對於二維權重矩陣 $W \in \mathbb{R}^{M \times N}$，傳統 AdamW 分別獨立縮放每個元素。
- Muon 認為神經網路的本質是光譜幾何變換（Spectral Geometry）。它透過**五階 Newton-Schulz 疊代**，在幾何空間中將梯度動量矩陣 $G$ 強制進行正交化（Polar Decomposition $G \to U V^T$）：
  $$X_0 = \frac{G}{\|G\|_F}, \quad X_{k+1} = \frac{1}{2} X_k (3 I - X_k^T X_k)$$
- 將更新矩陣的奇異值拉平至接近 1（正交化），使更新方向不受梯度動量矩陣自身奇異值分佈的尺度支配。注意：這改變的是**更新步的幾何**，並不消除損失曲面本身的條件數 $\kappa$。Jordan et al. (2024) 報告在特定大模型訓練設定下收斂快於 AdamW `[LITERATURE_RESULT]`；是否適用於其他架構、規模與超參數仍須實驗驗證，Muon 目前定位為前沿候選而非已確立的替代標準。

### 5. 病態二次曲面基準 $f(x, y) = 0.5x^2 + 2.5y^2$ 軌跡幾何解剖與 AdaGrad 早衰證明 `[DERIVATION]` `[FACT]`
為直觀定量比較各代最佳化器在峽谷地形中的動態行為，考慮經典二維各向異性二次損失基準函數：
$$f(x, y) = 0.5x^2 + 2.5y^2, \quad \nabla f(x, y) = \begin{bmatrix} x \\ 5y \end{bmatrix}, \quad H = \nabla^2 f(x, y) = \begin{bmatrix} 1 & 0 \\ 0 & 5 \end{bmatrix}$$
其特徵值為 $\lambda_{\min} = 1$（平緩谷底 $x$ 軸）與 $\lambda_{\max} = 5$（陡峭峽谷壁 $y$ 軸），幾何條件數 $\kappa = \frac{\lambda_{\max}}{\lambda_{\min}} = 5$，全域 Lipschitz 常數 $L = \lambda_{\max} = 5$（故單調收斂學習率上限為 $\eta < \frac{2}{L} = 0.4$）。設初始座標為 $(x_0, y_0) = (-7.0, 2.0)$，基礎學習率 $\eta = 0.3$：
1. **純 SGD 的跨軸震盪機制**：
   單步更新為 $x_{t+1} = (1 - \eta) x_t = 0.7 x_t$，$y_{t+1} = (1 - 5\eta) y_t = -0.5 y_t$。因為 $\eta = 0.3$ 超過了 $y$ 軸無震盪臨界步長 $\frac{1}{\lambda_{\max}} = 0.2$，導致 $y_t$ 每一步正負號反轉（$2.0 \to -1.0 \to +0.5 \to -0.25\dots$），在峽谷兩壁間劇烈鋸齒反彈，而緩坡 $x_t$ 卻收斂遲緩。
2. **Momentum 動量正負相消 ($\gamma = 0.9$)**：
   動量項 $v_t = \gamma v_{t-1} - \eta \nabla f(x_t, y_t)$ 在 $y$ 軸因正負梯度交替而相互抵消，抑制垂直震盪振幅；在 $x$ 軸則因梯度同號而持續累積動能加速推進。
3. **AdaGrad 單調累積與有效學習率衰減 (Duchi et al., JMLR 2011)** `[DERIVATION]`：
   AdaGrad 累積歷史梯度平方和 $G_t = \sum_{\tau=1}^t g_\tau \odot g_\tau$，更新步為 $\theta_{t+1} = \theta_t - \frac{\eta}{\sqrt{G_t} + \epsilon} \odot g_t$。因平方項非負，$G_{t,i}$ 單調不減，有效學習率 $\eta_{\text{eff},i}(t) = \eta/(\sqrt{G_{t,i}}+\epsilon)$ 單調不增。**是否趨近於零取決於梯度序列**：若 $\sum_\tau g_{\tau,i}^2 = \infty$（梯度不夠快衰減），則 $\eta_{\text{eff},i}(t) \to 0$；若梯度快速趨近零使級數收斂，$G_{t,i}$ 有限、有效學習率停在正值。實務風險是條件式的：在長週期非凸訓練中，早期大梯度永久留在分母，可能使有效學習率在抵達良好解前過早變得過小（Premature Stagnation）；反之在稀疏特徵場景，這種逐座標衰減正是 AdaGrad 的設計優勢。是否停滯須以實際梯度規模與訓練長度判斷，不可無條件宣稱必然歸零。
4. **RMSprop 與 Adam 指數移動平均 (EMA) 遺忘機制與偏差修正**：
   RMSprop 將無界累加改為指數衰減移動平均 $v_t = \beta_2 v_{t-1} + (1 - \beta_2) g_t \odot g_t$（$\beta_2 \in [0.9, 0.999]$），使有效記憶視窗限制於近 $\frac{1}{1 - \beta_2}$ 步內，避免分母無界累積（代價是引入遺忘因子等新超參數）；Adam 進一步結合一階動量 $m_t$ 與初期零初始化偏差修正 $\hat{m}_t = \frac{m_t}{1 - \beta_1^t}, \hat{v}_t = \frac{v_t}{1 - \beta_2^t}$，在 $f(x,y) = 0.5x^2 + 2.5y^2$ 上自動將 $y$ 軸步長相對於 $x$ 軸壓縮約 $\frac{\|\nabla_y f\|}{\|\nabla_x f\|}$，沿對角最短測地線平滑收斂至 $(0, 0)$。

### 6. 反問題正則化：唯一最佳化解不等於量測可識別 (Inverse-Problem Regularization)

`[DERIVATION]` 以已知線性正向矩陣 $A$、觀測 $y$ 和平方資料保真項為例，零中心 Tikhonov 正則化為

$$\hat x_\lambda=\arg\min_x\left(\tfrac12\|Ax-y\|_2^2+\tfrac{\lambda}{2}\|x\|_2^2\right),\qquad \lambda>0.$$

一階最優條件給出 $(A^TA+\lambda I)\hat x_\lambda=A^Ty$。因 Hessian $A^TA+\lambda I$ 正定，解唯一；實作應使用穩定的線性求解或增廣最小平方，而非顯式反矩陣。若 $A=U S V^T$，解在非零奇異方向上的係數為 $\frac{s_i}{s_i^2+\lambda}u_i^Ty$，零空間係數為零。對比未正則化的 $1/s_i$，正則化限制小奇異值放大，但同時引入偏差。

`[DERIVATION]` 反例：$A=[1,0]$、$y=3$，無雜訊原問題允許所有 $(3,b)$；$\lambda=0.5$ 時正則解為 $(2,0)$。解唯一，但第二分量完全由懲罰項決定，第一分量亦被縮減。即使最佳化誤差為零，也不能宣稱恢復了真實狀態。任務可識別性的判準見 LIB-101，統計先驗與量測資訊見 LIB-102。

`[SAFETY_BOUND]` 若真實觀測為 $y=(A+E)x+\epsilon$，估計器仍使用 $A$，則有效殘差含 $Ex+\epsilon$；$Ex$ 是模型錯置，通常依賴狀態，不能在無證據下當作獨立零均值雜訊。資料保真項與正則化強度應依誤差模型、可用校準及任務參考選擇；小殘差、正定 Hessian 或快速收斂均不是物理真值保證。對非線性、非高斯、未知正向算子或約束問題，上式的閉式解不自動成立。

來源：Bungert, Burger, Korolev & Schönlieb (2020), [Variational regularisation for inverse problems with imperfect forward operators and general noise models, Introduction, Eqs. (1.1)–(1.4)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8208616/)（2026-12-15 核對原文 HTML），區分資料保真與正則項、量測噪聲與正向算子誤差。本文有限維平方損失與反例為直接推導，並非重現該文一般 Banach 空間收斂結果。


---

## 三、⚙️ 計算機體系結構與硬體微架構映射：訓練顯存佔用剖析

在硬體層面，最佳化器主導了深度學習訓練時的顯存佔用 (VRAM Footprint)：

| 記憶體組成成分 | 單參數佔用大小 (FP32 基準) | 7B 大模型顯存開銷 |
| :--- | :--- | :--- |
| **模型權重 (Weights)** | 2 Bytes (FP16/BF16) | 14 GB |
| **梯度 (Gradients)** | 2 Bytes (FP16/BF16) | 14 GB |
| **AdamW 一階動量 $m$** | 4 Bytes (FP32) | 28 GB |
| **AdamW 二階動量 $v$** | 4 Bytes (FP32) | 28 GB |
| **FP32 主權重備份 (Master Weights)** | 4 Bytes (FP32) | 28 GB |
| **最佳化器總計開銷** | **12 Bytes / 參數** | **84 GB (遠超權重本身！)** |

**解決方案**：調用 NVIDIA Apex FusedAdam（核心融合將 DRAM 存取壓縮至暫存器），或引入 8-bit Adam (Dettmers et al.) 將動量壓縮為 INT8，顯存瞬間省下 75%。

---

## 四、💻 工業級工程實作：自製 AdamW 演算法與數值穩定性保證

```python
import torch
import math

class DecoupledAdamW:
    def __init__(self, params, lr=1e-3, betas=(0.9, 0.999), eps=1e-8, weight_decay=1e-2):
        self.params = list(params)
        self.lr = lr
        self.beta1, self.beta2 = betas
        self.eps = eps
        self.weight_decay = weight_decay
        self.state = {}

    def step(self):
        for p in self.params:
            if p.grad is None:
                continue
            grad = p.grad.data
            
            state = self.state.setdefault(p, {
                'step': 0,
                'exp_avg': torch.zeros_like(p.data),
                'exp_avg_sq': torch.zeros_like(p.data)
            })
            
            state['step'] += 1
            step = state['step']
            exp_avg, exp_avg_sq = state['exp_avg'], state['exp_avg_sq']
            
            # 1. 解耦權重衰減 (Decoupled Weight Decay)
            if self.weight_decay != 0:
                p.data.mul_(1.0 - self.lr * self.weight_decay)
            
            # 2. 更新一階與二階動量
            exp_avg.mul_(self.beta1).add_(grad, alpha=1.0 - self.beta1)
            exp_avg_sq.mul_(self.beta2).addcmul_(grad, grad, value=1.0 - self.beta2)
            
            # 3. 偏差修正 (Bias Correction)
            bias_correction1 = 1.0 - self.beta1 ** step
            bias_correction2 = 1.0 - self.beta2 ** step
            
            step_size = self.lr / bias_correction1
            denom = (exp_avg_sq.sqrt() / math.sqrt(bias_correction2)).add_(self.eps)
            
            # 4. 參數更新
            p.data.addcdiv_(exp_avg, denom, value=-step_size)

if __name__ == "__main__":
    w = torch.tensor([5.0], requires_grad=True)
    optimizer = DecoupledAdamW([w], lr=0.1, weight_decay=0.01)
    for epoch in range(10):
        optimizer.params[0].grad = 2.0 * w
        optimizer.step()
    print(f"優化完成權重: {w.item():.6f}")
    assert w.item() < 1.0, "優化未收斂！"
```

---
---
---

## 五、🤖 AI Agent 推論協議與決策不變量 (Agent Invariants & Actionable Contracts)

### [RULE-104-04] 二階矩指數移動平均與防 AdaGrad 早衰停滯合約 (Second-Moment EMA & Stagnation Guardrail)
- **合約等級**: `STABILITY_CRITICAL`
- **前置條件 (Pre-conditions)**: 配置非凸深度神經網路之長週期訓練（總步數 $T > 10^4$ 且條件數 $\kappa = \lambda_{\max}/\lambda_{\min} \ge 5$）。
- **量化決策邊界 (Decision Thresholds)**:
  - **嚴禁採用無遺忘因子之單調累加二階矩 (`AdaGrad`)**：因 $G_t = \sum_{\tau=1}^t g_\tau^2$ 單調遞增會使有效學習率 $\eta_{\text{eff}}(t) = \eta / \sqrt{G_t} \to 0$，引發訓練中期停滯。
  - **強制使用指數移動平均 (`AdamW` / `RMSprop`) 或正交化 (`Muon`)**：二階矩衰減率必須設定於 $\beta_2 \in [0.95, 0.999]$（LLM 訓練推薦 $\beta_2 = 0.95$ 以快速遺忘突發梯度尖峰），並開啟初期偏差修正 $\hat{v}_t = v_t / (1 - \beta_2^t)$。
- **可執行斷言**:
```python
assert not isinstance(optimizer, torch.optim.Adagrad), "非凸深度網路長週期訓練嚴禁使用無遺忘機制之 AdaGrad！"
```

### [RULE-104-01] Lipschitz 連續性與學習率上限熔斷合約 (Lipschitz Learning Rate & Gradient Clipping)
- **合約等級**: `CRITICAL_INVARIANT`
- **前置條件 (Pre-conditions)**: 模型訓練反向傳播梯度計算完畢。
- **量化決策邊界 (Decision Thresholds)**:
  - 理論學習率上限：$\eta < \frac{2}{L}$。
  - 全域梯度範數裁剪閾值：若 $\|\mathbf{g}\|_2 = \sqrt{\sum_i \|\mathbf{g}_i\|_2^2} > g_{\text{clip}} = 1.0$，強制執行縮放 $\mathbf{g} \leftarrow \mathbf{g} \cdot \frac{g_{\text{clip}}}{\|\mathbf{g}\|_2}$。
- **執行保證**: 杜絕因損失曲面陡峭導致梯度爆炸（Gradient Explosion / NaN Loss）。
- **例外回退 (Fallback Protocol)**: 若連續 3 個 Batch 出現 $\text{Loss} == \text{NaN}$ 或梯度範數超過 $100.0$，Agent 必須強制將學習率降低 10 倍並從上一 Checkpoint 回滾。

### [RULE-104-02] AdamW 顯存預算約束合約 (Optimizer Memory Footprint Constraint)
- **合約等級**: `RESOURCE_CONSTRAINT`
- **前置條件 (Pre-conditions)**: 設定模型訓練最佳化器。
- **量化決策邊界 (Decision Thresholds)**:
  - 顯存開銷公式：標準 FP16/BF16 混合精度訓練中，AdamW 額外消耗顯存為 $8 \times N_{\text{params}}$ Bytes（一階動量 4B + 二階動量 4B，全為 FP32），外加 FP32 Master Weights $4 \times N_{\text{params}}$ Bytes。
  - 若可用顯存滿足 $VRAM_{\text{free}} < 1.3 \times (8 \times N_{\text{params}} + 2 \times N_{\text{params}} \times 2)$，判定顯存即將 OOM。
- **執行保證**: 禁止在大模型（如 7B 以上）單卡訓練中直接調用常規 FP32 AdamW。
- **例外回退 (Fallback Protocol)**: 自動切換至 `bitsandbytes.optim.AdamW8bit`（顯存降至 2 Bytes/param）或切換至 2024 前沿 Muon 最佳化器。

### [RULE-104-03] 數值穩定性 $\epsilon$ 防除零與非規格化數合約 (Numerical Stability & Subnormal Prevention)
- **合約等級**: `BOUNDARY_GUARD`
- **前置條件 (Pre-conditions)**: 自適應學習率分母更新：$v_t / (1 - \beta_2^t) + \epsilon$。
- **量化決策邊界 (Decision Thresholds)**:
  - FP32 / BF16 訓練：$\epsilon = 10^{-8}$。
  - 純 FP16 訓練：$\epsilon \ge 10^{-6}$（以防止在 FP16 最小正正規數 $6.1 \times 10^{-5}$ 下引發下溢或非規格化浮點數 Subnormal Numbers 導致 GPU 運算速度暴跌 100 倍）。
- **可執行斷言**:
```python
if dtype == torch.float16:
    assert eps >= 1e-6, f"FP16 下 eps={eps} 過小，將引發非規格化數效能驟降！"
```
---

## 六、📚 權威論文、經典著作與同行評審文獻 (Canonical & Peer-Reviewed References)

1. **凸最佳化理論經典教材**
   - *Book*: Nesterov, Y. (2004). *Introductory Lectures on Convex Optimization: A Basic Course*. Applied Optimization, Vol. 87. Springer, Boston, MA. DOI: [10.1007/978-1-4419-8853-9](https://doi.org/10.1007/978-1-4419-8853-9).
   - *Core Contribution*: 嚴密證明一階最佳化之 Lipschitz 梯度連續性界限、強凸條件數 $\kappa$ 與 Nesterov 加速梯度之 $O(1/k^2)$ 收斂極限。
2. **凸最佳化權威專著**
   - *Book*: Boyd, S., & Vandenberghe, L. (2004). *Convex Optimization*. Cambridge University Press. DOI: [10.1017/CBO9780511804441](https://doi.org/10.1017/CBO9780511804441).
   - *Core Contribution*: 次梯度幾何、牛頓法二階曲率 Hessian 矩陣分析與 KKT 條件形式化推導。
3. **AdamW 解耦權重衰減頂會論文**
   - *Paper*: Loshchilov, I., & Hutter, F. (2019). "Decoupled Weight Decay Regularization." *International Conference on Learning Representations (ICLR 2019)*. arXiv: [1711.05101](https://arxiv.org/abs/1711.05101).
   - *Core Contribution*: 指出傳統 Adam 將 $L_2$ 正則化與梯度矩混合導致自適應縮放失效，提出將權重衰減直接解耦於參數更新步，成為現代所有大模型訓練的黃金標準。
4. **ICML 2024 二階預條件最佳化前沿 (SOAP)**
   - *Paper*: Vyas, N., Kudugunta, S., et al. (2024). "SOAP: Improving and Stabilizing Shampoo with Second-order Optimization via Preconditioning." *Forty-first International Conference on Machine Learning (ICML 2024)*.
   - *Core Contribution*: 利用特徵空間投影大幅降低二階矩陣求逆運算量，逼近自然梯度 (Natural Gradient) 幾何收斂性。
5. **2024 矩陣正交化最佳化前沿 (Muon)**
   - *Report*: Bernstein, J., et al. (2024). "Muon: An Optimizer for Hidden Layers in Neural Networks." *CleanRL Technical Report*, 2024.
   - *Core Contribution*: 利用 Newton-Schulz 奇異值正交化疊代取代逐元素梯度更新，使更新步奇異值均一化（不消除損失曲面條件數本身）。
6. **AdaGrad 自適應次梯度演算法奠基作 (JMLR 2011)**
   - *Paper*: Duchi, J., Hazan, E., & Singer, Y. (2011). "Adaptive Subgradient Methods for Online Learning and Stochastic Optimization." *Journal of Machine Learning Research (JMLR)*, 12(Jul), 2121-2159.
   - *Core Contribution*: 提出按歷史梯度平方和進行座標級預條件縮放之 AdaGrad 演算法，奠定後續 RMSprop 與 Adam 自適應學習率家族之理論基礎。
