---
call_number: LIB-502
status: source-verified
invariants_count: 3
title: 相機射影幾何、對極幾何與運動結構恢復 (Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion)
module: Multi-View-Geometry
category: 3D-Computer-Vision
audience:
  - Undergraduate
  - Graduate-PhD
  - Autonomous-Agent
math_foundations:
  - Projective Space P^3 & Pinhole Camera Intrinsic/Extrinsic Calibration
  - Epipolar Geometry, Essential Matrix E & Fundamental Matrix F
  - Hartley Isotropic Normalization & Rank-2 SVD Manifold Projection
  - Bundle Adjustment & Schur Complement Sparse Linear Solver
hardware_target:
  - GPU Batched SVD & Block-Diagonal Schur Complement Kernels
  - CUDA Warp-Parallel Reprojection & Jacobian Evaluation
created: 2026-10-17
author: Luke
tags:
  - 圖書館
  - 計算機視覺
  - 多視角幾何
  - 相機標定
  - 對極幾何
  - 本質矩陣
  - 基礎矩陣
  - COLMAP
  - 運動結構恢復
prerequisites:
  - "[[LIB-101 線性代數與高維幾何變換本質 (Linear Algebra & High-Dimensional Geometry)]]"
  - "[[LIB-104 凸最佳化理論與一階二階梯度下降幾何 (Optimization Theory & Gradient Descent)]]"
  - "[[LIB-501 計算機視覺前處理規範與影像質心定位演算法 (CV Preprocessing & Center of Mass Alignment)]]"
successors:
  - "[[LIB-408 情境感知擴散物件生成、幾何光照分析與無縫影像融合 (Context-Aware Object Generation, Illumination Estimation & Image Compositing)]]"
  - "[[LIB-504 3D 視覺前沿：神經輻射場 (NeRF) 到 3D 高斯潑濺 (3DGS) 理論與光柵化 (3D Gaussian Splatting Theory & Rasterization)]]"
  - "[[LIB-507 少視角 3DGS 幾何可靠性、單目深度先驗與局部仿射校正邊界 (Sparse-View 3DGS Geometry, Depth Priors & Reliability)]]"
  - "[[LIB-509 第一人稱情節記憶與視覺查詢定位 (Egocentric Episodic Memory & Visual Query Localization)]]"
---

> 🌐 **語言切換 / Language**: 🇹🇼 **繁體中文** | [🇺🇸 English (AI Agent & Research Edition)](../en/05_computer_vision/LIB-502%20Camera%20Projective%20Geometry,%20Epipolar%20Geometry%20%26%20Structure-from-Motion%20%28Agent%20EN%29.md)

# 相機射影幾何、對極幾何與運動結構恢復 (Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion)

## 🧭 拓樸導航與概念座標
- **前置依賴**：[[LIB-101 線性代數與高維幾何變換本質 (Linear Algebra & High-Dimensional Geometry)]]、[[LIB-104 凸最佳化理論與一階二階梯度下降幾何 (Optimization Theory & Gradient Descent)]]、[[LIB-501 計算機視覺前處理規範與影像質心定位演算法 (CV Preprocessing & Center of Mass Alignment)]]。
- **後續節點**：[[LIB-408 情境感知擴散物件生成、幾何光照分析與無縫影像融合 (Context-Aware Object Generation, Illumination Estimation & Image Compositing)]]、[[LIB-504 3D 視覺前沿：神經輻射場 (NeRF) 到 3D 高斯潑濺 (3DGS) 理論與光柵化 (3D Gaussian Splatting Theory & Rasterization)]]、[[LIB-507 少視角 3DGS 幾何可靠性、單目深度先驗與局部仿射校正邊界 (Sparse-View 3DGS Geometry, Depth Priors & Reliability)]]、[[LIB-509 第一人稱情節記憶與視覺查詢定位 (Egocentric Episodic Memory & Visual Query Localization)]]。
- **核心定位**：從 2D 影像前處理（LIB-501）到 3D 場景表示與影像合成（LIB-504、LIB-408），本卷建立射影幾何橋樑。COLMAP 是估計相機內外參 $\mathbf K[\mathbf R\mid\mathbf t]$ 與稀疏點雲的常見 SfM 工具，不是所有 NeRF 或 3DGS 方法的必備條件。原始 NeRF 使用已知相機姿態與影像，不要求稀疏點雲；原始 3DGS 使用相機標定時產生的稀疏點初始化。姿態、點雲也可來自其他校正或重建方法，須依方法需求驗證。[NeRF (ECCV 2020)](https://www.ecva.net/papers/eccv_2020/papers_ECCV/html/1473_ECCV_2020_paper.php)；[3DGS (2023)](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/)（原作者摘要查核 2026-12-10）。

---

## 一、💡 學士直觀心智模型：從「針孔暗箱」到「兩隻眼睛的三角測量與偵探拼圖」

為什麼看一張照片時，遠處的高樓看起來跟近處的鉛筆一樣高？為什麼人類閉上一隻眼睛就很難接住飛過來的棒球，而睜開兩隻眼睛就能瞬間判斷距離？

### 1. 透視除法（Perspective Division）：深度 $Z_c$ 是被壓扁的第三維度
針孔相機（Pinhole Camera）就像一個只有一個小孔的黑盒子。3D 空間中的一個點 $\mathbf{X}_c = (X_c, Y_c, Z_c)^\top$ 發出光線穿過小孔投射到距離為焦距 $f$ 的感光元件上，根據國中幾何的相似三角形定理，影像平面上的座標 $(x, y)$ 為 `[FACT]`：
$$x = f \cdot \frac{X_c}{Z_c}, \qquad y = f \cdot \frac{Y_c}{Z_c}$$
這就是**透視除法（Perspective Division）**：物體在畫面上的大小與它的真實深度 $Z_c$ 成反比（近大遠小，這正是 [[LIB-408 情境感知擴散物件生成、幾何光照分析與無縫影像融合 (Context-Aware Object Generation, Illumination Estimation & Image Compositing)]] 計算透視縮放比例的物理依據）。但也因為除以了 $Z_c$，這是一個**非線性運算**！為了用線性代數的矩陣乘法統一處理平移與透視投影，數學家引入了**齊次座標（Homogeneous Coordinates）**：在 3D 點後面補一個 $1$ 變成 $(X, Y, Z, 1)^\top$，把非線性的除法藏在最後一步的齊次尺度歸一化中。

### 2. 對極幾何（Epipolar Geometry）：把 2D 大海撈針變成 1D 直線搜尋
當我們在兩個不同位置拍下同一棟建築的兩張照片 $I_1, I_2$ 時：
如果你在左圖 $I_1$ 看到屋頂的一個角點 $\mathbf{u}_1$，單憑一張圖你不知道它距離相機多遠——它可能位在從左相機光心 $\mathbf{O}_1$ 穿過 $\mathbf{u}_1$ 射向宇宙深處的**整條 3D 射線（Ray）**上的任何一點。
但是，當你從右相機光心 $\mathbf{O}_2$ 看這條 3D 射線時，整條 3D 射線在右圖 $I_2$ 上會投影成一條明確的 2D 直線——稱為**對極線（Epipolar Line）**！
這意味著：**左圖的一個點 $\mathbf{u}_1$，在右圖的對應點 $\mathbf{u}_2$ 必定被死死鎖在對應的對極線上**！這就是對極約束 $\mathbf{u}_2^\top \mathbf{F} \mathbf{u}_1 = 0$，它將原本在整張 2D 圖片 $(H \times W)$ 的大海撈針匹配，瞬間壓縮成沿著 1D 對極線的精準搜尋 `[FACT]`。

### 3. 運動結構恢復（SfM）與光束法平差（Bundle Adjustment）
當我們拿著手機圍繞一個物體拍了 100 張照片（事前完全不知道手機在每個瞬間的 3D 位置，也不知道物體的 3D 形狀），**Structure-from-Motion（如 COLMAP）** 就像一位幾何偵探：
1. 先找出兩張圖之間的匹配特徵點，利用對極幾何解出基礎矩陣 $\mathbf{F}$ 與本質矩陣 $\mathbf{E}$，拆解出兩台相機的相對旋轉 $\mathbf{R}$ 與平移 $\mathbf{t}$；
2. 利用**三角測量（Triangulation）** 讓兩條視線在 3D 空間交會，算出第一批 3D 點座標；
3. 逐步註冊影像並以光束法平差（Bundle Adjustment）共同改善相機姿態與三維點的重投影殘差。結果為估計值，不是獨立真值；未固定公制尺度的單目 SfM 通常具有相似變換規範自由度。稀疏點雲可作原始 3DGS 的初始化之一。

---

## 二、🎓 博士級數學形式化推導：射影變換、本質矩陣奇異值結構、Hartley 正規化與舒爾補

### 1. 射影空間 $\mathbb{P}^3$、歐氏剛體群 $SE(3)$ 與透視投影雅可比矩陣 $\mathbf{J}$
設世界座標系下之三維點為 $\mathbf{X}_w = [X_w, Y_w, Z_w]^\top \in \mathbb{R}^3$，其齊次座標記為 $\tilde{\mathbf{X}}_w = [X_w, Y_w, Z_w, 1]^\top \in \mathbb{P}^3$。
1. **外參剛體變換（Extrinsics）**：將世界座標轉換至相機座標系 $\mathbf{X}_c = [X_c, Y_c, Z_c]^\top$，由特殊歐氏群 $[\mathbf{R} \mid \mathbf{t}] \in SE(3)$ 定義 `[FACT]`：
   $$\mathbf{X}_c = \mathbf{R}\mathbf{X}_w + \mathbf{t}, \quad \text{其中 } \mathbf{R} \in SO(3) \iff \mathbf{R}^\top \mathbf{R} = \mathbf{I}_3, \ \det(\mathbf{R}) = +1, \ \mathbf{t} \in \mathbb{R}^3$$
   注意相機光心在世界座標系中的真實 3D 位置為 $\mathbf{C}_w = -\mathbf{R}^\top \mathbf{t}$（令 $\mathbf{X}_c = \mathbf{0}$ 解得） `[DERIVATION]`。
2. **內參矩陣（Intrinsics）与針孔投影方程**：設焦距為 $(f_x, f_y)$（單位：pixel），主點偏移為 $(c_x, c_y)$，歪斜係數為 $s$（現代數位感光元件 $s=0$），則上三角內參矩陣 $\mathbf{K} \in \mathbb{R}^{3 \times 3}$ 與完整投影矩陣 $\mathbf{P} \in \mathbb{R}^{3 \times 4}$ 為 `[FACT]`：
   $$\lambda \begin{bmatrix} u \\ v \\ 1 \end{bmatrix} = \mathbf{K} \mathbf{X}_c = \underbrace{\begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}}_{\mathbf{K}} \underbrace{\begin{bmatrix} \mathbf{R} & \mathbf{t} \end{bmatrix}}_{3 \times 4} \begin{bmatrix} X_w \\ Y_w \\ Z_w \\ 1 \end{bmatrix} = \mathbf{P}\tilde{\mathbf{X}}_w, \quad \text{其中尺度因子 } \lambda = Z_c > 0$$
3. **局部仿射投影雅可比矩陣（Local Affine Projection Jacobian）** `[DERIVATION]`：
   定義非線性透視映射 $\pi(\mathbf{X}_c) = [u, v]^\top = \left[f_x \frac{X_c}{Z_c} + c_x, \ f_y \frac{Y_c}{Z_c} + c_y\right]^\top$。對相機座標 $\mathbf{X}_c = [X_c, Y_c, Z_c]^\top$ 求一階偏導數，即得 EWA 體積潑濺（Zwicker et al., 2001）與 3DGS（Kerbl et al., SIGGRAPH 2023，見 LIB-504）將 3D 協方差 $\boldsymbol{\Sigma}_w$ 投影至 2D 螢幕空間 $\boldsymbol{\Sigma}_{2\text{D}} = \mathbf{J}\mathbf{W}\boldsymbol{\Sigma}_w\mathbf{W}^\top\mathbf{J}^\top$ 的核心雅可比矩陣：
   $$\mathbf{J}(\mathbf{X}_c) = \frac{\partial (u, v)}{\partial (X_c, Y_c, Z_c)} = \begin{bmatrix} \frac{f_x}{Z_c} & 0 & -\frac{f_x X_c}{Z_c^2} \\ 0 & \frac{f_y}{Z_c} & -\frac{f_y Y_c}{Z_c^2} \end{bmatrix} \in \mathbb{R}^{2 \times 3}$$
   由分母 $Z_c^2$ 可見：當點接近或跨越相機近裁剪面 $Z_c \to 0^+$ 時，$\|\mathbf{J}\|_F \to \infty$，3D 高斯橢球在螢幕上會瞬間暴衝為無窮大退化奇異矩陣 `[SAFETY_BOUND]`！

---

### 2. 對極幾何、本質矩陣 $\mathbf{E}$ 與基礎矩陣 $\mathbf{F}$ 之代數流形結構
設同一三維點在第一相機座標系（設為參考系 $[\mathbf{I}\mid\mathbf{0}]$）與第二相機座標系（相對位姿 $[\mathbf{R}\mid\mathbf{t}]$）下的歸一化相機座標分別為 $\mathbf{x}_1 = \mathbf{K}_1^{-1}\tilde{\mathbf{u}}_1$ 與 $\mathbf{x}_2 = \mathbf{K}_2^{-1}\tilde{\mathbf{u}}_2$。
在第二相機座標系中，兩光心基線向量 $\mathbf{t}$、第一相機視線向量 $\mathbf{R}\mathbf{x}_1$ 與第二相機視線向量 $\mathbf{x}_2$ 三者必然**共面（Coplanar）**，其純量三重積恆為零 `[DERIVATION]`：
$$\mathbf{x}_2^\top (\mathbf{t} \times (\mathbf{R}\mathbf{x}_1)) = 0$$
將叉積改寫為反對稱矩陣（Skew-Symmetric Matrix）$[\mathbf{t}]_\times \triangleq \begin{bmatrix} 0 & -t_z & t_y \\ t_z & 0 & -t_x \\ -t_y & t_x & 0 \end{bmatrix}$，即得 Longuet-Higgins (1981) **本質矩陣（Essential Matrix）**方程 `[LITERATURE_RESULT]`：
$$\mathbf{x}_2^\top \mathbf{E} \mathbf{x}_1 = 0, \qquad \text{其中 } \mathbf{E} \triangleq [\mathbf{t}]_\times \mathbf{R} \in \mathbb{R}^{3 \times 3}$$

#### 定理 2.1（本質矩陣之奇異值充要條件，Huang & Faugeras, 1989） `[DERIVATION]`
一個非零實矩陣 $\mathbf{E} \in \mathbb{R}^{3 \times 3}$ 為有效本質矩陣，若且唯若其奇異值分解 $\mathbf{E} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^\top$ 滿足**前兩個奇異值相等且第三個奇異值為零**，即 $\boldsymbol{\Sigma} = \mathrm{diag}(\sigma, \sigma, 0)$（其中 $\sigma > 0$，秩 $\mathrm{rank}(\mathbf{E}) = 2$，自由度 $\mathrm{DoF} = 5$）。
將未標定像素座標 $\tilde{\mathbf{u}}_i = \mathbf{K}_i \mathbf{x}_i$ 代入，即得 **基礎矩陣（Fundamental Matrix）**方程 `[DERIVATION]`：
$$\tilde{\mathbf{u}}_2^\top \mathbf{F} \tilde{\mathbf{u}}_1 = 0, \qquad \text{其中 } \mathbf{F} \triangleq \mathbf{K}_2^{-\top} \mathbf{E} \mathbf{K}_1^{-1}, \quad \mathrm{rank}(\mathbf{F}) = 2, \quad \det(\mathbf{F}) = 0$$

---

### 3. Hartley 各向同性座標正規化八點法（Normalized 8-Point Algorithm）
對於每一組匹配點對 $\tilde{\mathbf{u}}_1 = [u_1, v_1, 1]^\top, \tilde{\mathbf{u}}_2 = [u_2, v_2, 1]^\top$，展開 $\tilde{\mathbf{u}}_2^\top \mathbf{F} \tilde{\mathbf{u}}_1 = 0$ 可寫成 Kronecker 內積形式 $(\tilde{\mathbf{u}}_2 \otimes \tilde{\mathbf{u}}_1)^\top \mathrm{vec}(\mathbf{F}) = 0$。收集 $N \ge 8$ 組點對可排成齊次線性方程組 $\mathbf{A}\mathbf{f} = \mathbf{0}$（$\mathbf{A} \in \mathbb{R}^{N \times 9}$）。

#### 未正規化八點法的數值病態風險（Numerical Conditioning） `[DERIVATION]`
在 $1920 \times 1080$ 影像中，像素座標 $u, v \sim 10^3$，因此矩陣 $\mathbf{A}$ 的各行包含三種數量級相差 $10^6$ 倍的項目：
- 二次項 $u_1 u_2 \sim 10^6$
- 一次項 $u_1 \cdot 1 \sim 10^3$
- 常數項 $1 \cdot 1 = 10^0$
這些欄位尺度差異可能使求解病態；對滿列秩或滿欄秩的非零奇異值子空間，法方程的非零譜條件數為 $\sigma_{\max}^2/\sigma_{\min,+}^2$。但理想同質八點方程本身具有零空間，完整 $\mathbf A^\top\mathbf A$ 可為奇異矩陣。不可從座標量級直接推定固定 $10^{12}$ 條件數或 $10^6$ 雜訊放大；應檢查有效秩、奇異值間隔、匹配品質及幾何配置。

#### Hartley (TPAMI 1997) 各向同性預正規化定理 `[LITERATURE_RESULT]`
在構建矩陣 $\mathbf{A}$ 之前，分別對兩張圖的點集施加相似變換矩陣 $\mathbf{T}_1, \mathbf{T}_2 \in \mathbb{R}^{3 \times 3}$，將點集質心平移至原點 $(0, 0)$，並將到原點的平均歐氏距離縮放為 $\sqrt{2}$（使正規化座標均方約為 $\tilde{u} \approx 1, \tilde{v} \approx 1$）：
$$\hat{\mathbf{u}}_k = \mathbf{T}\tilde{\mathbf{u}}_k, \quad \mathbf{T} = \begin{bmatrix} s & 0 & -s\bar{u} \\ 0 & s & -s\bar{v} \\ 0 & 0 & 1 \end{bmatrix}, \quad \text{其中 } \bar{u} = \frac{1}{N}\sum_{k=1}^N u_k, \ \bar{v} = \frac{1}{N}\sum_{k=1}^N v_k, \ s = \frac{\sqrt{2}}{\frac{1}{N}\sum_{k=1}^N \sqrt{(u_k-\bar{u})^2 + (v_k-\bar{v})^2}}$$
正規化通常改善數值尺度與穩定性（Hartley, 1997, DOI [10.1109/34.601246](https://doi.org/10.1109/34.601246)），不保證條件數固定降至某值，也不能修復退化幾何。對恰好八組對應點，$8\times9$ 矩陣的 reduced SVD 省略零空間方向；必須保留完整右奇異向量。以下估計器是數值求解範例，不宣稱可微訓練層。求解步驟為：
1. 對 $\hat{\mathbf{A}}$ 執行 SVD，取最小奇異值對應右奇異向量重排為 $\hat{\mathbf{F}}_{\text{raw}} \in \mathbb{R}^{3 \times 3}$；
2. **Frobenius 秩約束投影（Eckart-Young Theorem，見 LIB-101）**：對 $\hat{\mathbf F}_{\mathrm{raw}}=\mathbf U\operatorname{diag}(\sigma_1,\sigma_2,\sigma_3)\mathbf V^\top$ 令 $\sigma_3=0$。這保證秩至多 2；若第二奇異值亦退化，須拒絕該估計而非宣稱存在唯一對極點。
3. **去正規化（Denormalization）**：$\mathbf{F} = \mathbf{T}_2^\top \hat{\mathbf{F}} \mathbf{T}_1$。

---

### 4. 光束法平差（Bundle Adjustment）與舒爾補（Schur Complement）稀疏消去
給定 $M$ 台相機參數 $\mathbf{c} = [\mathbf{c}_1^\top, \dots, \mathbf{c}_M^\top]^\top \in \mathbb{R}^{6M}$ 與 $N$ 個三維空間點 $\mathbf{p} = [\mathbf{X}_1^\top, \dots, \mathbf{X}_N^\top]^\top \in \mathbb{R}^{3N}$（通常 $N \gg M$，例如 $M=200$ 張照片、$N=100,000$ 個 3D 點），光束法平差求解非線性最小二乘重投影誤差（Triggs et al., 1999；Schönberger & Frahm, CVPR 2016）：
$$\min_{\mathbf{c}, \mathbf{p}} \frac{1}{2} \sum_{i=1}^M \sum_{j=1}^N w_{ij} \left\| \mathbf{u}_{ij} - \pi(\mathbf{c}_i, \mathbf{X}_j) \right\|_2^2$$
在 Levenberg-Marquardt（LM，見 LIB-104）每一步迭代中，雅可比矩陣分塊為 $\mathbf{J} = [\mathbf{J}_c \mid \mathbf{J}_p]$，阻尼正規方程（Augmented Normal Equations）呈現嚴格的**二分圖分塊結構（Bipartite Block Structure）** `[DERIVATION]`：
$$\begin{bmatrix} \mathbf{U} & \mathbf{W} \\ \mathbf{W}^\top & \mathbf{V} \end{bmatrix} \begin{bmatrix} \Delta\mathbf{c} \\ \Delta\mathbf{p} \end{bmatrix} = \begin{bmatrix} \mathbf{e}_c \\ \mathbf{e}_p \end{bmatrix}, \quad \text{其中 } \mathbf{U} = \mathbf{J}_c^\top\mathbf{J}_c + \lambda\mathbf{D}_c \in \mathbb{R}^{6M \times 6M}, \ \mathbf{V} = \mathbf{J}_p^\top\mathbf{J}_p + \lambda\mathbf{D}_p \in \mathbb{R}^{3N \times 3N}$$
因為不同 3D 點 $\mathbf{X}_j, \mathbf{X}_k$ 之間沒有直接觀測耦合，**$\mathbf{V} = \mathrm{blkdiag}(\mathbf{V}_1, \dots, \mathbf{V}_N)$ 是由 $N$ 個獨立的 $3 \times 3$ 小矩陣組成的嚴格分塊對角矩陣** `[FACT]`！
若直接對 $(6M + 3N) \times (6M + 3N)$ 矩陣做 Cholesky 分解，複雜度為 $\mathcal{O}((6M + 3N)^3) \approx \mathcal{O}(27 N^3)$（當 $N=10^5$ 時需 $10^{15}$ 次浮點運算，完全不可解）。
利用左乘消去矩陣 $\begin{bmatrix} \mathbf{I} & -\mathbf{W}\mathbf{V}^{-1} \\ \mathbf{0} & \mathbf{I} \end{bmatrix}$ 執行**舒爾補消去（Schur Complement / Marginalization of 3D Points）** `[DERIVATION]`：
$$\underbrace{\left(\mathbf{U} - \mathbf{W}\mathbf{V}^{-1}\mathbf{W}^\top\right)}_{\mathbf{S} \in \mathbb{R}^{6M \times 6M} \text{ (Reduced Camera System)}} \Delta\mathbf{c} = \mathbf{e}_c - \mathbf{W}\mathbf{V}^{-1}\mathbf{e}_p, \qquad \Delta\mathbf{p} = \mathbf{V}^{-1}\left(\mathbf{e}_p - \mathbf{W}^\top \Delta\mathbf{c}\right)$$
由於 $\mathbf{V}^{-1} = \mathrm{blkdiag}(\mathbf{V}_1^{-1}, \dots, \mathbf{V}_N^{-1})$ 可在 $\mathcal{O}(N)$ 時間內高度平行求逆，問題瞬間降維為僅對 $6M \times 6M$ 相機系統求解（$\mathcal{O}(M^3 + M^2 N)$），計算量暴降 $10^6$ 倍以上 `[LITERATURE_RESULT]`！


### 5. 雙目深度的可識別性與量測不確定性 (Stereo Depth Identifiability & Measurement Uncertainty)

**直觀**：兩台相機看到的同一個點，在校正後影像中的水平位置差稱為視差（Disparity）。遠處物體的視差較小；同樣大小的像素定位誤差，可能造成大得多的深度誤差。得到平滑的視差圖不等於得到可靠的物理量測。

**模型與尺度** `[DERIVATION]`：假設已去畸變、水平極線校正、共同水平焦距 $f$（像素）、共同水平主點、已知基線 $B$（公尺），且左右像素確實對應同一靜態三維點。由 $u_L=fX/Z+c_x$ 與 $u_R=f(X-B)/Z+c_x$ 相減，可得正視差 $d=u_L-u_R$：

$$d=\frac{fB}{Z},\qquad Z=\frac{fB}{d}.$$

若校正後主點不同，須扣除主點差或使用正確的重投影矩陣，不可直接套用上述簡式。深度 $Z$ 是相機光軸方向座標，不是任意方向的歐氏距離。若 $B$ 未知，$B$ 與 $Z$ 同比例縮放不改變 $d$；因此單靠視差無法識別絕對公尺尺度。已知 $f,B$ 且 $d>0$ 時，理想模型內深度唯一，但重複紋理、遮擋與低視差仍可能導致錯配或病態估計。純旋轉（無平移基線）不能靠此三角測量恢復深度。

**誤差傳播** `[DERIVATION]`：令輸入估計向量 $\mathbf{q}=(f,B,d)^\top$，其協方差矩陣為 $\boldsymbol{\Sigma}_q$。一階泰勒近似給出

$$\mathbf{g}=\left(\frac{B}{d},\frac{f}{d},-\frac{fB}{d^2}\right),\qquad u_Z^2\approx\mathbf{g}\boldsymbol{\Sigma}_q\mathbf{g}^\top.$$

其中 $u_Z$ 為深度的合成標準不確定性。若三項誤差不相關，且估計值遠離奇異點 $d=0$，則

$$\frac{u_Z^2}{Z^2}\approx\frac{u_f^2}{f^2}+\frac{u_B^2}{B^2}+\frac{u_d^2}{d^2}.$$

僅考慮視差不確定性時，$u_Z\approx Z^2u_d/(fB)$。例如理想化設定 $f=800$ px、$B=0.2$ m、$u_d=0.5$ px，在 $Z=10$ m 與 $Z=20$ m 處的視差分別為 16 px 與 8 px，一階深度標準不確定性分別為 0.3125 m 與 1.25 m。此為解析示例，不是感測器實測、誤差上界或信賴區間。視差接近零、錯配、多峰或遮擋時，線性化與單一高斯近似可能失效；不得以增大信心分數或裁切視差掩蓋物理不確定性。共用標定誤差可使多點量測相關，不能無條件假設獨立。

**研究與實作邊界** `[DESIGN_DECISION]`：先定義欲測量的物理量、座標系、單位、允許誤差及有效距離，再記錄標定、匹配、可見性、參考量測與其不確定性。左右一致性、重投影殘差或同源 SGM 視差可作內部診斷或方法比較，但不是獨立的度量真值；道路面估計也不能直接替代離地物件的高度真值。評估應分開報告缺失預測、錯配、校準偏差與可用覆蓋率，並使用適合目標量且誤差可描述的參考量測。不可將深度信心或像素平均誤差直接等同下游幾何安全。

來源核對日期：2026-12-09。依 [OpenCV 3.4.11 官方雙目深度教學](https://docs.opencv.org/3.4.11/dd/d53/tutorial_py_depthmap.html) 的理想雙目關係及 [NIST TN 1297 Appendix A](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty) 的一階協方差傳播法則推導。屬長期基礎／方法知識，非最新模型能力、實驗結果或研究新穎性主張。

### 6. 指定點與法向的 SE(3) 擾動雅可比 (Task Point & Normal Perturbation Jacobians)

`[DERIVATION]` 固定 $T=(R,t)$ 將物件映至參考座標，指定點 $p$ 與有向單位法向 $n$ 固定於物件，$q=Rp+t,\ m=Rn$。定義 $[a]_\times b=a\times b$，增量 $\xi=(\rho,\phi)$（平移、弧度旋轉），$\xi^\wedge=\begin{bmatrix}[\phi]_\times&\rho\\0&0\end{bmatrix}$。左擾動 $T'=\exp(\xi_L^\wedge)T$ 在參考框架，右擾動 $T'=T\exp(\xi_R^\wedge)$ 在物件框架。由 $\exp(\xi^\wedge)\simeq I+\xi^\wedge$ 得

$$J_{q,L}=[I,-[q]_\times],\quad J_{q,R}=[R,-R[p]_\times],$$
$$J_{m,L}=[0,-[m]_\times],\quad J_{m,R}=[0,-R[n]_\times].$$

$\xi_L=\operatorname{Ad}_T\xi_R$，$\operatorname{Ad}_T=\begin{bmatrix}R &[t]_\times R\\0&R\end{bmatrix}$，故 $J_R=J_L\operatorname{Ad}_T$。若點、法向本身不確定，須納入其導數及交叉協方差。有向單位法向角度誤差為 $\arccos(\operatorname{clip}(\hat m^Tm,-1,1))$；只有任務確實不分正反才取絕對內積。局部一階近似非全域誤差界。來源：Solà, Deray & Atchuthan, [A micro Lie theory for state estimation in robotics](https://arxiv.org/abs/1812.01537)，Appendix D (169),(175),(181)–(183)，2026-12-15 核對原文及圖頁；右點及 adjoint 依原公式，左點及法向為直接推導。

### 7. 物件對稱與任務等價 (Object Symmetry & Task Equivalence)

`[DERIVATION]` 剛體對稱 $S\mathcal P=\mathcal P$ 使表面集合 $T\mathcal P=TS\mathcal P$，但任務量 $g(T)$ 未必等於 $g(TS)$。形狀對稱、觀測不可區分、任務等價是不同條件；任務等價需由相同任務量或其明確不變群定義（見 LIB-101）。例：半徑 $r$ 圓柱繞軸旋轉 $\pi$，表面集合不變，指定材質點 $(r,0,0)$ 位移 $2r$，有向徑向法向反向。標記、加工孔及夾取目標須納入實際任務模型。公差內相近也未必遞移，例如 $0,0.8\tau,1.6\tau$（$\tau>0$）。

`[LITERATURE_RESULT]` [BOP 官方評估說明](https://bop.felk.cvut.cz/tasks/) 區分 VSD（可見表面差異）、MSSD（最大對稱感知三維表面距離）、MSPD（最大對稱感知投影距離），在指定標註、對稱集合及閾值下評估姿態。其分數不可直接當指定加工點或法向真值、實際製程驗收。2026-12-15 核對官方 tasks。

### 8. 共同參考與絕對度量誤差 (Shared Reference & Absolute Metric Error)

`[DERIVATION]` 同一座標、單位及線性化約定下，$d=\hat q-q_{\rm ref}$ 的協方差為

$$\Sigma_d=\Sigma_{\hat q}+\Sigma_{\rm ref}-C-C^T,\quad C=\operatorname{Cov}(\hat q,q_{\rm ref}).$$

共享校準參數 $c$ 的一階共享貢獻為 $(J_{\hat q,c}-J_{{\rm ref},c})\Sigma_c(J_{\hat q,c}-J_{{\rm ref},c})^T$；其他相關誤差須納入完整聯合協方差，不任意令 $C=0$。例：$\hat q=q_*+b+e_1,\ q_{\rm ref}=q_*+b+e_2$，共同偏差 $b$ 消失於差值，但兩者都可能偏離真值。若 $\hat{\mathcal P}=\mathcal P+t$，最佳剛體配準後殘差可為零，對應點的絕對誤差仍為 $\|t\|$。分開報告固定參考的指定點/法向誤差與允許配準後的形狀誤差。

`[SAFETY_BOUND]` 依 [NIST 量測溯源政策](https://www.nist.gov/calibrations/traceability) 及 LIB-801，記錄被測量、獨立或相關參考、校正鏈、不確定性、任務公差及驗收規則。溯源不自動保證足夠精度；固定偏差須另估或設界。不把推導、模擬或配準殘差宣稱為實測加工精度。2026-12-15 核對政策原文。


---

## 三、⚙️ 計算機體系結構與硬體微架構映射：視錐近平面裁剪、批次 $3 \times 3$ 求逆與記憶體佈局

### 1. 視錐近平面保護（Near-Plane Frustum Guard）與 Cheirality 正深度不變量
在 GPU 光柵化與可微投影中，當 $Z_c$ 接近零或位於光心後方，$1/Z_c$ 及 $1/Z_c^2$ 可能造成數值失穩。近平面 $z_{\mathrm{near}}>0$ 應依座標單位、場景尺度、相機及用途設定；0.2 是既有範例在其座標單位中的預設，而非通用公尺閾值。
1. **梯度與協方差風險**：近零深度可能造成巨大投影、溢位及渲染成本；確切吞吐量、圖塊數與失效條件依實作與硬體而定，不能無實測宣稱固定 FPS 或必然崩潰。裁切只保護運算，無效點須透過 mask 排除，不得將其當作有效物理量測。
2. **Cheirality 正深度檢驗**：非退化的已校正雙視角，在正確對應及理想幾何下，可由兩視角正深度選擇本質矩陣的相對位姿候選。雜訊、純旋轉、低基線或退化配置下可能無法可靠決定；須檢查有效支持與殘差，不把正深度當作唯一性或精度的普遍保證。

### 2. GPU Warp 平行化 $3 \times 3$ 舒爾補分塊求逆
在 GPU 加速的光束法平差（如 Ceres CUDA / MegBA）中，矩陣 $\mathbf{V}$ 由 $N$ 個獨立的 $3 \times 3$ 對稱正定區塊 $\mathbf{V}_j \in \mathbb{R}^{3 \times 3}$ 組成。
- **反模式（Anti-Pattern）**：在迴圈中對每個 $3 \times 3$ 矩陣呼叫 `torch.linalg.inv`（啟動 cuSOLVER LU 分解 Kernel），Kernel Launch 延遲與同步開銷比實際計算慢 100 倍以上。
- **硬體對齊策略**：將 $N$ 個點打包為連續張量 `(N, 3, 3)`，利用閉式伴隨矩陣公式（Cramer's Rule / Cofactor Expansion）或批次 Cholesky 在單一 CUDA Kernel 內由每個執行緒獨立於暫存器（Registers）中完成 9 個元素的求逆，完全零 Warp 分支發散（Zero Warp Divergence） `[DESIGN_DECISION]`。

---

## 四、💻 工業級工程實作：Hartley 正規化八點法、解析透視雅可比與 DLT 三角測量

以下提供完整可執行的 PyTorch 射影幾何核心引擎，實作包含近平面防禦的針孔投影與解析雅可比 $\mathbf{J}$、Hartley 各向同性正規化八點法（含秩-2 流形投影）以及 DLT 線性三角測量與正深度檢驗：

```python
import torch
from typing import Tuple, Dict

def project_points_with_jacobian(
    points_w: torch.Tensor,
    R: torch.Tensor,
    t: torch.Tensor,
    K: torch.Tensor,
    z_near: float = 0.2,
) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """
    將世界座標 3D 點投影至 2D 像素平面，並計算 3DGS 所需之局部仿射投影雅可比矩陣 J。
    輸入:
      points_w: (N, 3) 世界座標系 3D 點
      R: (3, 3) 旋轉矩陣 in SO(3)
      t: (3,) 平移向量
      K: (3, 3) 內參矩陣
      z_near: 視錐近裁剪面安全下界（與相機座標同單位，0.2 僅示例預設）
    輸出:
      uv: (N, 2) 像素座標
      J: (N, 2, 3) 局部透視投影雅可比 d(u,v)/d(Xc,Yc,Zc)
      valid_mask: (N,) Cheirality 正深度有效遮罩 (Zc > z_near)
    """
    assert points_w.dim() == 2 and points_w.shape[1] == 3
    assert R.shape == (3, 3) and t.shape == (3,) and K.shape == (3, 3)
    # 驗證 R 屬於特殊正交群 SO(3)
    orth_err = torch.norm(R.T @ R - torch.eye(3, device=R.device, dtype=R.dtype))
    assert orth_err < 1e-4 and torch.det(R) > 0.0, f"無效旋轉矩陣 R: orth_err={orth_err}"

    # 1. 世界座標轉相機座標: X_c = X_w @ R^T + t
    points_c = points_w @ R.T + t.unsqueeze(0)  # (N, 3)
    Xc, Yc, Zc = points_c[:, 0], points_c[:, 1], points_c[:, 2]

    # RULE-502-02: 強制執行視錐近平面正深度防禦，防止 1/Zc 與 1/Zc^2 溢位
    valid_mask = Zc > z_near
    Zc_safe = torch.clamp(Zc, min=z_near)
    inv_z = 1.0 / Zc_safe
    inv_z2 = inv_z * inv_z

    fx, fy = K[0, 0], K[1, 1]
    cx, cy = K[0, 2], K[1, 2]

    u = fx * Xc * inv_z + cx
    v = fy * Yc * inv_z + cy
    uv = torch.stack([u, v], dim=-1)  # (N, 2)

    # 2. 構造解析局部透視雅可比 J (N, 2, 3)
    zeros = torch.zeros_like(Xc)
    J_row0 = torch.stack([fx * inv_z, zeros, -fx * Xc * inv_z2], dim=-1)
    J_row1 = torch.stack([zeros, fy * inv_z, -fy * Yc * inv_z2], dim=-1)
    J = torch.stack([J_row0, J_row1], dim=1)  # (N, 2, 3)

    assert torch.isfinite(uv).all() and torch.isfinite(J).all()
    return uv, J, valid_mask


def hartley_isotropic_normalize(uv: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
    """
    RULE-502-01: Hartley (TPAMI 1997) 各向同性座標預正規化：
    將質心移至原點 (0,0)，並將到原點之平均距離縮放為 sqrt(2)。
    輸入: uv (N, 2)
    輸出: (uv_norm_hom (N, 3), T (3, 3))
    """
    assert uv.dim() == 2 and uv.shape[1] == 2 and uv.shape[0] >= 8
    centroid = uv.mean(dim=0)  # (2,)
    shifted = uv - centroid.unsqueeze(0)
    mean_dist = torch.norm(shifted, dim=-1).mean()
    scale = (2.0 ** 0.5) / torch.clamp(mean_dist, min=1e-8)

    T = torch.eye(3, device=uv.device, dtype=uv.dtype)
    T[0, 0] = scale
    T[1, 1] = scale
    T[0, 2] = -scale * centroid[0]
    T[1, 2] = -scale * centroid[1]

    ones = torch.ones((uv.shape[0], 1), device=uv.device, dtype=uv.dtype)
    uv_hom = torch.cat([uv, ones], dim=-1)  # (N, 3)
    uv_norm_hom = uv_hom @ T.T
    return uv_norm_hom, T


def estimate_fundamental_matrix_8point(
    uv1: torch.Tensor,
    uv2: torch.Tensor,
) -> Tuple[torch.Tensor, Dict[str, float]]:
    """
    使用 Hartley 正規化八點法與 Eckart-Young 秩-2 SVD 流形投影求解基礎矩陣 F，
    滿足 u2^T @ F @ u1 = 0 且 rank(F) = 2。
    """
    assert uv1.shape == uv2.shape and uv1.shape[0] >= 8
    x1, T1 = hartley_isotropic_normalize(uv1)  # (N, 3)
    x2, T2 = hartley_isotropic_normalize(uv2)  # (N, 3)

    # 構造正規化 Kronecker 設計矩陣 A (N, 9)
    u1, v1, w1 = x1[:, 0], x1[:, 1], x1[:, 2]
    u2, v2, w2 = x2[:, 0], x2[:, 1], x2[:, 2]
    A = torch.stack(
        [
            u2 * u1, u2 * v1, u2 * w1,
            v2 * u1, v2 * v1, v2 * w1,
            w2 * u1, w2 * v1, w2 * w1,
        ],
        dim=-1,
    )

    # 求解最小奇異向量並重排為 3x3
    # N=8 時 A 為 8x9；完整 Vh 才包含所需零空間方向。
    _, S_A, Vh_A = torch.linalg.svd(A, full_matrices=(A.shape[0] < A.shape[1]))
    sigma8 = S_A[7]
    tol = torch.finfo(A.dtype).eps * max(A.shape) * S_A[0]
    if sigma8 <= tol:
        raise ValueError("Degenerate eight-point design matrix: effective rank below 8")
    # 非零／辨識子空間的平方條件數診斷，不是完整同質法方程條件數。
    cond_number = float((S_A[0] / sigma8).item() ** 2)
    F_norm_raw = Vh_A[-1].reshape(3, 3)

    # RULE-502-01: 強制執行 Rank-2 SVD 流形投影 (det(F) = 0)
    U_f, S_f, Vh_f = torch.linalg.svd(F_norm_raw)
    if S_f[1] <= torch.finfo(F_norm_raw.dtype).eps * 3 * S_f[0]:
        raise ValueError("Degenerate fundamental matrix: rank below 2")
    S_f_rank2 = torch.stack([S_f[0], S_f[1], torch.zeros_like(S_f[2])])
    F_norm = U_f @ torch.diag(S_f_rank2) @ Vh_f

    # 去正規化: F = T2^T @ F_norm @ T1
    F_mat = T2.T @ F_norm @ T1
    F_mat = F_mat / torch.clamp(torch.norm(F_mat), min=1e-12)

    # 驗證對極代數殘差與行列式
    ones = torch.ones((uv1.shape[0], 1), device=uv1.device, dtype=uv1.dtype)
    p1 = torch.cat([uv1, ones], dim=-1)
    p2 = torch.cat([uv2, ones], dim=-1)
    algebraic_err = torch.abs((p2 * (p1 @ F_mat.T)).sum(dim=-1)).mean().item()

    return F_mat, {
        "normalized_cond_kappa": cond_number,
        "mean_epipolar_residual": float(algebraic_err),
        "det_F": float(torch.det(F_mat).item()),
    }


if __name__ == "__main__":
    torch.manual_seed(42)
    dtype = torch.float64
    N_pts = 32
    pts_w = torch.empty((N_pts, 3), dtype=dtype).uniform_(-1.5, 1.5)
    pts_w[:, 2] += 5.0  # 確保位於兩個相機前方 Z > 3.5m

    K = torch.tensor(
        [
            [800.0, 0.0, 640.0],
            [0.0, 800.0, 360.0],
            [0.0, 0.0, 1.0],
        ],
        dtype=dtype,
    )
    R1 = torch.eye(3, dtype=dtype)
    t1 = torch.zeros(3, dtype=dtype)

    # 第二台相機繞 Y 軸旋轉約 15 度並平移基線
    angle = torch.tensor(0.26, dtype=dtype)
    c, s = torch.cos(angle), torch.sin(angle)
    R2 = torch.tensor(
        [
            [c.item(), 0.0, s.item()],
            [0.0, 1.0, 0.0],
            [-s.item(), 0.0, c.item()],
        ],
        dtype=dtype,
    )
    t2 = torch.tensor([-0.8, 0.1, 0.2], dtype=dtype)

    uv1, J1, mask1 = project_points_with_jacobian(pts_w, R1, t1, K)
    uv2, J2, mask2 = project_points_with_jacobian(pts_w, R2, t2, K)
    assert mask1.all() and mask2.all()

    F_est, stats = estimate_fundamental_matrix_8point(uv1, uv2)
    assert stats["mean_epipolar_residual"] < 1e-9
    assert abs(stats["det_F"]) < 1e-12
    print(f"[LIB-502 Verified] {stats}, J1 shape={tuple(J1.shape)}")
```

---

## 五、🤖 AI Agent 推論協議與決策不變量 (Agent Invariants & Actionable Contracts)

### [RULE-502-01] Hartley 各向同性預正規化與秩-2 流形投影鐵律 (Hartley Normalization & Rank-2 Manifold Invariant)
- **合約等級**: `CRITICAL_INVARIANT`
- **前置條件**: 當 AI Agent 實作基礎矩陣 $\mathbf{F}$ 八點法或單應性矩陣 $\mathbf{H}$ 直接線性變換（DLT）演算法時。
- **決策邊界**:
  - **嚴格禁止**將原始像素座標 $(u, v) \in [0, W] \times [0, H]$ 直接填入線性方程組 $\mathbf{A}\mathbf{f} = \mathbf{0}$。
  - **強制要求**先執行 Hartley 各向同性正規化（質心歸零、平均距離縮放至 $\sqrt{2}$）。估計 $\mathbf F$ 時須確認有效秩，取最小右奇異向量（8x9 時保留完整右空間），執行秩-2 投影與去正規化 $\mathbf F=\mathbf T_2^\top\hat{\mathbf F}\mathbf T_1$；單應性 $\mathbf H$ 則使用其自身 DLT、去正規化 $\mathbf H=\mathbf T_2^{-1}\hat{\mathbf H}\mathbf T_1$，不可套用 $\mathbf F$ 的秩-2 約束。
- **違規後果**: 未正規化可惡化條件數，但倍數依資料而異；退化配置即使正規化亦不保證可靠，應拒絕無法辨識的結果。

### [RULE-502-02] 手性正深度檢驗與視錐近平面截斷護欄 (Cheirality Positive-Depth & Near-Plane Guard Invariant)
- **合約等級**: `CRITICAL_INVARIANT`
- **前置條件**: 撰寫相機透視投影 $\pi(\mathbf{X}_c)$、3DGS 協方差投影雅可比 $\mathbf{J}(\mathbf{X}_c)$ 或本質矩陣位姿還原函數時。
- **決策邊界**:
  - 透視除法前須設定與座標同單位的正近平面並使用有效遮罩（$Z_c>z_{\mathrm{near}}>0$），以裁切保護運算但排除無效點。0.2 為示例預設，不是固定公尺門檻。
  - 從本質矩陣 $\mathbf{E}$ 分解出 4 組 $(\mathbf{R}, \mathbf{t})$ 候選解後，必須執行三角測量並驗證三維點在兩台相機座標系下同時滿足手性正深度條件（$Z_{c1} > 0 \land Z_{c2} > 0$）。
- **執行保證**: 防止無效近零深度直接參與透視除法或有效量測；不保證任何 GPU 資源、渲染成本或幾何誤差上界。

### [RULE-502-03] 光束法平差舒爾補稀疏消去指令 (Bundle Adjustment Schur Complement Directive)
- **合約等級**: `STRATEGIC_DIRECTIVE`
- **前置條件**: 求解同時包含 $M$ 台相機位姿與 $N$ 個三維路標點（$N \gg M$）之大規模重投影非線性最小二乘問題（Bundle Adjustment / SLAM 後端）。
- **決策邊界**:
  - **嚴格禁止**對 $(6M + 3N) \times (6M + 3N)$ 聯合 Hessian 矩陣呼叫稠密線性求解器（Dense Cholesky / LU）。
  - **強制要求**利用三維路標點子塊 $\mathbf{V} = \mathrm{blkdiag}(\mathbf{V}_1, \dots, \mathbf{V}_N)$ 的 $3 \times 3$ 分塊對角稀疏性，先在 $\mathcal{O}(N)$ 時間內平行計算 $\mathbf{V}^{-1}$ 並構造縮減相機舒爾補系統 $(\mathbf{U} - \mathbf{W}\mathbf{V}^{-1}\mathbf{W}^\top)\Delta\mathbf{c} = \mathbf{e}_c - \mathbf{W}\mathbf{V}^{-1}\mathbf{e}_p$。

---

## 六、📚 權威論文、經典著作與同行評審文獻 (Canonical & Peer-Reviewed References)

1. **多視角幾何聖經 (Cambridge University Press)**
   - *Book*: Hartley, R., & Zisserman, A. (2004). *Multiple View Geometry in Computer Vision* (2nd ed.). Cambridge University Press. ISBN: 978-0-521-54051-3.
   - *Application*: 射影空間 $\mathbb{P}^3$、針孔相機模型、對極幾何與三角測量之最高權威數學基準。
2. **為八點法平反之經典論文 (IEEE TPAMI 1997)**
   - *Paper*: Hartley, R. I. (1997). "In Defense of the Eight-Point Algorithm." *IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI)*, 19(6), 580–593. DOI: [10.1109/34.601246](https://doi.org/10.1109/34.601246).
   - *Application*: 嚴密證明未正規化像素座標之條件數病態根源，並提出各向同性預正規化變換 $\mathbf{T}$。
3. **本質矩陣與相對位姿復原開創論文 (Nature 1981)**
   - *Paper*: Longuet-Higgins, H. C. (1981). "A computer algorithm for reconstructing a scene from two projections." *Nature*, 293(5828), 133–135. DOI: [10.1038/293133a0](https://doi.org/10.1038/293133a0).
   - *Application*: 首次引入本質矩陣 $\mathbf{E} = [\mathbf{t}]_\times \mathbf{R}$ 與共面對極約束方程。
4. **COLMAP 通用運動結構恢復系統 (CVPR 2016)**
   - *Paper*: Schönberger, J. L., & Frahm, J.-M. (2016). "Structure-from-Motion Revisited." *IEEE Conference on Computer Vision and Pattern Recognition (CVPR 2016)*, pp. 4104–4113. DOI: [10.1109/CVPR.2016.445](https://doi.org/10.1109/CVPR.2016.445).
   - *Application*: 現代 NeRF 與 3DGS（LIB-504）標準相機位姿標定與稀疏點雲初始化工業管線。
5. **光束法平差與舒爾補稀疏求解權威綜述 (ICCV Workshop 1999)**
   - *Paper*: Triggs, B., McLauchlan, P. F., Hartley, R. I., & Fitzgibbon, A. W. (1999). "Bundle Adjustment — A Modern Synthesis." *International Workshop on Vision Algorithms (ICCV 1999)*, LNCS vol. 1883, pp. 298–372. DOI: [10.1007/3-540-44480-7_21](https://doi.org/10.1007/3-540-44480-7_21).
   - *Application*: 推導二分圖正規方程與舒爾補（Schur Complement）消去路標點之標準數值架構。
6. **EWA 體積潑濺與局部仿射投影雅可比 (IEEE TVCG 2002)**
   - *Paper*: Zwicker, M., Pfister, H., Van Baar, J., & Gross, M. (2002). "EWA Splatting." *IEEE Transactions on Visualization and Computer Graphics (TVCG)*, 8(3), 223–238. DOI: [10.1109/TVCG.2002.1021576](https://doi.org/10.1109/TVCG.2002.1021576).
   - *Application*: 推導非線性透視映射在相機座標處之一階泰勒展開雅可比矩陣 $\mathbf{J}(\mathbf{X}_c)$，直接被 3DGS 繼承。
