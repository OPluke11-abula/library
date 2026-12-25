---
call_number: LIB-101
status: source-verified
invariants_count: 3
title: 線性代數與高維幾何變換本質 (Linear Algebra & High-Dimensional Geometry)
module: Mathematical-Foundations
category: Linear-Algebra
audience:
  - Undergraduate
  - Graduate-PhD
  - Autonomous-Agent
math_foundations:
  - Spectral Theorem & Orthogonal Diagonalization
  - Singular Value Decomposition (SVD)
  - Eckart-Young-Mirsky Low-Rank Approximation
hardware_target:
  - GPU Tensor Core (M, N, K Alignment)
  - BLAS Level 1/2/3 Memory Bound vs Compute Bound
  - CPU/GPU Cache-Line Stride-1 Access
created: 2026-09-17
author: Luke
tags:
  - 圖書館
  - 數學基石
  - 線性代數
  - 矩陣分解
  - SVD
  - LoRA
prerequisites:
  - "[[LIB-001 深度學習第一性原理先修精要：模型如何學習的六大基石 (Deep Learning First Principles - The Six Pillars of How Models Learn)]]"
successors:
  - "[[LIB-102 機率統計、資訊理論與變分推論基石 (Probability, Information Theory & Variational Inference)]]"
  - "[[LIB-104 凸最佳化理論與一階二階梯度下降幾何 (Optimization Theory & Gradient Descent)]]"
  - "[[LIB-203 計算機體系結構與深度學習硬體對齊 (Computer Architecture & Hardware-Aware Deep Learning)]]"
  - "[[LIB-301 資料分佈偏差、領域漂移與空間權重懲罰幾何 (Dataset Bias, Domain Shift & Spatial Penalties)]]"
  - "[[LIB-401 全連結網路空間極限與卷積神經網路理論必然性 (DNN Spatial Limits & CNN Inductive Bias)]]"
  - "[[LIB-405 注意力機制、Transformer 革命與位置編碼幾何 (Attention Mechanism & Transformer Revolution)]]"
  - "[[LIB-502 相機射影幾何、對極幾何與運動結構恢復 (Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion)]]"
  - "[[LIB-504 3D 視覺前沿：神經輻射場 (NeRF) 到 3D 高斯潑濺 (3DGS) 理論與光柵化 (3D Gaussian Splatting Theory & Rasterization)]]"
  - "[[LIB-802 現代深度學習模型量化理論與低精度推論架構 (Quantization Mathematics & Low-Precision Inference)]]"
---

> 🌐 **語言切換 / Language**: 🇹🇼 **繁體中文** | [🇺🇸 English (AI Agent & Research Edition)](../en/01_mathematics/LIB-101%20Linear%20Algebra%20%26%20High-Dimensional%20Geometry%20%28Agent%20EN%29.md)

# 線性代數與高維幾何變換本質 (Linear Algebra & High-Dimensional Geometry)

## 🧭 拓樸導航與概念座標
- **前置依賴**：[[LIB-001 深度學習第一性原理先修精要：模型如何學習的六大基石 (Deep Learning First Principles - The Six Pillars of How Models Learn)]]。
- **後續節點**：[[LIB-102 機率統計、資訊理論與變分推論基石 (Probability, Information Theory & Variational Inference)]]、[[LIB-104 凸最佳化理論與一階二階梯度下降幾何 (Optimization Theory & Gradient Descent)]]、[[LIB-203 計算機體系結構與深度學習硬體對齊 (Computer Architecture & Hardware-Aware Deep Learning)]]、[[LIB-301 資料分佈偏差、領域漂移與空間權重懲罰幾何 (Dataset Bias, Domain Shift & Spatial Penalties)]]、[[LIB-401 全連結網路空間極限與卷積神經網路理論必然性 (DNN Spatial Limits & CNN Inductive Bias)]]、[[LIB-405 注意力機制、Transformer 革命與位置編碼幾何 (Attention Mechanism & Transformer Revolution)]]、[[LIB-502 相機射影幾何、對極幾何與運動結構恢復 (Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion)]]、[[LIB-504 3D 視覺前沿：神經輻射場 (NeRF) 到 3D 高斯潑濺 (3DGS) 理論與光柵化 (3D Gaussian Splatting Theory & Rasterization)]]、[[LIB-802 現代深度學習模型量化理論與低精度推論架構 (Quantization Mathematics & Low-Precision Inference)]]。
- **難度等級**：學士進階 / 碩博基石。

---

## 一、💡 學士直觀心智模型：矩陣不是數字表格，而是空間的拉伸與扭曲

在傳統大學線性代數課堂上，許多學生被淹沒在繁複的高斯消去法與行列式手算中，誤以為「矩陣只是一個裝滿浮點數的二維陣列」。然而在深度學習與電腦視覺中，這種靜態視角會讓你完全失去對神經網路的空間感知。

### 1. 矩陣乘法的動態幾何圖景
當我們計算 $y = A x$ 時：
- 向量 $x$ 是高維空間中的一個**位置向量**（一根帶有方向與長度的箭頭）。
- 矩陣 $A$ 是一個**空間轉換算子 (Spatial Transformer)**。它將原本空間的標準正交基底（如 $\hat{i}, \hat{j}$），拉伸、旋轉、壓縮並投影為新的基底向量（即 $A$ 的各個行向量 Column Vectors）。
- 神經網路的每一層全連結層 $y = \sigma(W x + b)$，本質上就是在高維空間中進行：**線性空間旋轉拉伸 ($W$) $\rightarrow$ 空間平移 ($b$) $\rightarrow$ 空間彎折折疊 ($\sigma$, 激活函數)**。

#### 同一層的兩種寫法：$Wx+b$ 與 $XW+b$（形狀與轉置）

上面是單一樣本的欄向量寫法 $y = Wx + b$。實作時通常把 $N$ 個樣本堆成資料矩陣 $X \in \mathbb{R}^{N \times d_{\text{in}}}$（每列一個樣本），同一層寫成列批次形式：
$$Y = XW + b, \qquad X \in \mathbb{R}^{N \times d_{\text{in}}},\; W \in \mathbb{R}^{d_{\text{in}} \times d_{\text{out}}},\; b \in \mathbb{R}^{d_{\text{out}}},\; Y \in \mathbb{R}^{N \times d_{\text{out}}}$$
例：輸入特徵 4、輸出特徵 3 時，$W$ 形狀為 $4 \times 3$，共 12 個權重，偏置另有 3 個；$N \times 4$ 乘 $4 \times 3$ 得到 $N \times 3$。若輸入是 $2 \times 3 \times 4$ 張量，線性層沿最後一個維度作用，輸出為 $2 \times 3 \times 3$（前兩個維度只是批次/位置索引，不參與矩陣乘法）。

**框架儲存方向不同，數學相同。** PyTorch `nn.Linear(d_in, d_out)` 內部以轉置方向儲存權重，`weight.shape == (d_out, d_in)`，前向計算等價於 $Y = X W_{\text{stored}}^T + b$。看到權重形狀與公式「相反」時，先確認是儲存慣例還是真的寫反，不要直接判定錯誤。

**五種不可混淆的「維度」：** (1) 模型深度＝層數；(2) 每層特徵維度＝該層向量長度；(3) 資料張量形狀＝含批次軸的各軸長度；(4) 權重矩陣形狀＝（輸入特徵 × 輸出特徵）或其轉置儲存；(5) 參數空間維度＝全部可訓練參數總數。形狀本身不決定每個軸的語意，語意由資料定義與模型結構賦予；二維圖片張量也不自動等於「多筆獨立資料」。

### 2. 奇異值分解 (SVD) 的物理想像：切西瓜與主成分
任何一個複雜的高維幾何形變矩陣 $A \in \mathbb{R}^{m \times n}$，都可以被拆解為極其優雅的三步舞曲：
$$\text{旋轉/正交投影 } V^T \longrightarrow \text{各軸縮放 } \Sigma \longrightarrow \text{再次旋轉 } U$$
- 奇異值（Singular Values, $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$）就是這個空間在不同方向上被拉伸的倍率。
- 矩陣的 Frobenius 能量是奇異值**平方**和：$\|A\|_F^2 = \sum_i \sigma_i^2$。若前 $k$ 個奇異值的平方和佔總能量 95%（即 $\sum_{i=1}^k \sigma_i^2 / \sum_i \sigma_i^2 = 0.95$），表示截斷至秩 $k$ 的 Frobenius 重構誤差只剩總能量的 5%，矩陣的有效作用集中在低維子空間附近。注意「奇異值總和佔比」與「能量（平方和）佔比」是兩個不同量，不可混用；本卷程式碼 `energy_preserved` 用的正是平方和，與此一致。

---

## 二、🎓 博士級數學形式化推導：譜定理、SVD 與低秩逼近

### 1. 譜定理 (Spectral Theorem) 與對稱矩陣正交對角化 `[FACT]`
若矩陣 $S \in \mathbb{R}^{n \times n}$ 為實對稱矩陣（$S = S^T$），則存在正交矩陣 $Q$（滿足 $Q^T Q = I$）與實對角矩陣 $\Lambda = \text{diag}(\lambda_1, \dots, \lambda_n)$，使得：
$$S = Q \Lambda Q^T = \sum_{i=1}^n \lambda_i q_i q_i^T$$
其中 $q_i$ 為彼此正交的單位特徵向量，$\lambda_i$ 為對應之實特徵值。這保證了在協方差矩陣與二次型損失曲面中，我們永遠能找到一組完全獨立的正交軸來解構幾何特性。

### 2. 奇異值分解 (Singular Value Decomposition, SVD) `[FACT]`
對於任意實矩陣 $A \in \mathbb{R}^{m \times n}$（不要求方陣或對稱），均存在正交矩陣 $U \in \mathbb{R}^{m \times m}$、$V \in \mathbb{R}^{n \times n}$ 以及半正定對角矩陣 $\Sigma \in \mathbb{R}^{m \times n}$，使得：
$$A = U \Sigma V^T$$
- $U$ 的列向量稱為**左奇異向量 (Left Singular Vectors)**，為 $A A^T$ 的特徵向量。
- $V$ 的列向量稱為**右奇異向量 (Right Singular Vectors)**，為 $A^T A$ 的特徵向量。
- $\Sigma$ 對角線上的非負元素 $\sigma_i = \sqrt{\lambda_i(A^T A)}$ 即為奇異值。

### 3. Eckart-Young-Mirsky 低秩逼近定理 (The Fundamental Theorem of Low-Rank Approximation) `[DERIVATION]`
令 $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$（其中 $k < \text{rank}(A)$）為保留前 $k$ 個最大奇異值的截斷 SVD 矩陣。則對於任意秩不大於 $k$ 的矩陣 $B \in \mathbb{R}^{m \times n}$（即 $\text{rank}(B) \le k$），在 Frobenius 範數與譜範數（$L_2$ 算子範數）下，$A_k$ 均為 $A$ 的全域最優逼近：
$$\min_{\text{rank}(B) \le k} \|A - B\|_F = \|A - A_k\|_F = \sqrt{\sum_{i=k+1}^r \sigma_i^2}$$
$$\min_{\text{rank}(B) \le k} \|A - B\|_2 = \|A - A_k\|_2 = \sigma_{k+1}$$

**與 LoRA 的關係 `[HEURISTIC]`**：Eckart-Young-Mirsky 定理證明的是「給定一個已知矩陣 $A$，截斷 SVD 是其最佳秩 $k$ 逼近」。LoRA 並不是先算出完整的 $\Delta W$ 再做截斷，而是直接以低秩參數化 $\Delta W = BA$（$B \in \mathbb{R}^{d \times r}, A \in \mathbb{R}^{r \times k}, r \ll \min(d, k)$）從頭訓練；「微調更新具有低內在維度」是 Hu et al. (2022) 提出的經驗假說與實驗觀察，不是 Eckart-Young 的推論。定理提供的只是動機：若某個更新矩陣的奇異值能量確實集中於少數方向，低秩表示在逼近意義下損失有限；實際表現仍取決於任務、秩 $r$ 與訓練設定，須以實驗驗證。

### 4. 任務可識別性、零空間與數值穩定性 (Task Identifiability, Null Space & Conditioning)

`[DERIVATION]` 設無雜訊線性觀測 $y=J\theta$、任務量 $q=G\theta$，其中 $J\in\mathbb{R}^{m\times n}$、$G\in\mathbb{R}^{k\times n}$ 固定，且參數可取整個 $\mathbb{R}^n$。任務量能由觀測唯一確定的充要條件為

$$\ker J\subseteq\ker G \quad\Longleftrightarrow\quad \operatorname{row}(G)\subseteq\operatorname{row}(J) \quad\Longleftrightarrow\quad G=GJ^\dagger J.$$

證明：相同觀測的兩個狀態之差 $v$ 滿足 $Jv=0$；兩者任務量相同當且僅當 $Gv=0$。行空間等價性來自零空間的正交補；$J^\dagger$ 是 Moore–Penrose 偽逆，$J^\dagger J$ 為行空間正交投影。因此條件成立時 $q=GJ^\dagger y$，即使完整 $\theta$ 不唯一也可以確定任務量。

**解析反例**：若 $J=[1,0]$，則任意 $\theta=(a,b)^T$ 的觀測僅為 $a$。取 $G=[1,0]$ 可識別 $a$；取 $G=[0,1]$ 則 $b$ 不可識別。令 $J_\epsilon=\operatorname{diag}(1,\epsilon)$，$\epsilon>0$ 時完整狀態可識別，但第二方向觀測誤差 $\delta$ 會放大為 $\delta/\epsilon$。可識別不等於穩定估計。

對 $y=J\theta+\eta$、固定 $J,G$ 與零均值雜訊協方差 $\Sigma$，使用上述線性估計器且滿足零空間條件時：

$$\operatorname{Cov}(\hat q)=GJ^\dagger\Sigma(J^\dagger)^TG^T.$$

此式不是任意估計器的最小方差保證；異方差下可另比較加權最小平方法。以奇異值診斷近退化時須先考慮單位、參數尺度及雜訊模型，不能使用不帶條件的固定特徵值門檻。

`[SAFETY_BOUND]` 非線性模型 $y=h(\theta)$、$q=g(\theta)$ 的 Jacobian 僅提供指定線性化點的**一階**判準，不保證全域唯一性、有限雜訊精度或模型正確；例如 $h(t)=t^2$ 在 $t=0$ 的一階導數為零，仍可能由精確觀測確定 $q=t^2$，但一般不能區分正負 $t$。對受約束可行域須直接檢查觀測等價類，不可無條件套用全空間零空間判準。動態系統的可觀測性需指定狀態轉移、量測與時間窗；它不是單一影格參數可識別性的同義詞。

應用於感測融合、工業剛體配準、機器人狀態估計、逆問題與模型參數：整體殘差較小不保證任務關鍵尺寸或姿態較正確；以獨立任務參考及量測不確定性檢驗，而非以配準自身殘差作真值。

來源：MIT OpenCourseWare 18.06 (2010), [Lecture 10: Four Fundamental Subspaces](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-10-the-four-fundamental-subspaces/index.html) and [Lecture 14: Orthogonal Vectors and Subspaces](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-14-orthogonal-vectors-and-subspaces/)（2026-12-09 查核）；上式任務判準與例子為既有線性代數直接推導，非新定理或實驗。

### 5. 動態系統可觀測性與有限時間窗 (Dynamic Observability & Finite-Horizon Estimation)

`[DERIVATION]` 對已知離散線性時不變系統 $x_{k+1}=Ax_k+Bu_k,\ y_k=Cx_k$，令狀態維度為 $n$，輸入序列已知，觀測 $k=0,\ldots,H-1$。扣除已知輸入對輸出的貢獻，堆疊得到 $\tilde y=\mathcal O_H x_0$，其中

$$\mathcal O_H=\begin{bmatrix}C\\CA\\\vdots\\CA^{H-1}\end{bmatrix},\qquad W_H=\mathcal O_H^\top\mathcal O_H.$$

全狀態在此無雜訊時間窗內可唯一恢復當且僅當 $\operatorname{rank}\mathcal O_H=n$（等價於 $W_H\succ0$）；若只需要線性任務量 $Gx_0$，則較弱的 $\ker\mathcal O_H\subseteq\ker G$ 即為充要條件。由 Cayley-Hamilton 定理，對已知 LTI 系統 $H=n$ 已足以判定全狀態是否可觀測，並非要求實際估計只用 $n$ 筆。參考 Stephen Boyd, [Stanford EE263 Lecture 20](https://see.stanford.edu/materials/lsoeldsee263/transcripts/IntroToLinearDynamicalSystems-Lecture20.html)（2026-12-10 核對課程逐字稿）。

`[DERIVATION]` 例：位置與速度狀態 $(p,v)$，$A=\begin{bmatrix}1&\Delta t\\0&1\end{bmatrix}$，$C=[1,0]$，兩次位置觀測得到 $\mathcal O_2=\begin{bmatrix}1&0\\1&\Delta t\end{bmatrix}$。只要 $\Delta t\ne0$，理想上可求 $v=(y_1-y_0)/\Delta t$；若兩筆位置誤差獨立、零均值且方差皆 $\sigma^2$，速度估計方差為 $2\sigma^2/\Delta t^2$。因此可觀測不等於短時間窗下穩定估計。

`[SAFETY_BOUND]` 若堆疊誤差的已知協方差 $\Sigma\succ0$，滿列秩線性廣義最小平方法的估計協方差為 $(\mathcal O_H^\top\Sigma^{-1}\mathcal O_H)^{-1}$（零均值、正確模型、無額外未知量）。數值條件須依單位、雜訊與任務量評估，不能直接由滿秩宣稱精度。未知輸入、未知動力參數、過程雜訊、非線性與不同觀測時刻需要各自的模型；上述矩陣不自動解決聯合狀態／參數識別、非線性全域可觀測或因果歸因。靜態不可補拍任務不得假設新增時間觀測可取得。


### 6. 觀測設計與等價類 (Observation Design & Equivalence Classes)

**觀測契約**：在指定可行域、時間窗及量測設計下，寫成 $y=H(x,\theta,u)+\epsilon$，其中 $x$ 為待研究狀態、$\theta$ 為校準或干擾參數、$u$ 為已知觀測控制（例如照明或視角）、$\epsilon$ 為量測誤差；任務量 $q=g(x,\theta)$ 需明確定義。正向問題預測觀測，反問題從觀測估計狀態或任務量。加性誤差僅是模型選擇；飽和、遮擋或訊號相依雜訊需另建觀測分布。固定 $u$ 的無雜訊觀測等價類為所有產生相同 $H$ 的可行 $(x,\theta)$；任務可識別當且僅當 $g$ 在每個等價類上恆定（證明直接來自唯一值定義）。隨機量測以完整聯合分布取代單一無雜訊輸出，參見 LIB-102 的統計可識別性。

### 7. 干擾參數與投影目標敏感度 (Nuisance Parameters & Projected Target Sensitivity)

`[DERIVATION]` 線性化後設 $\Delta y=J_x\Delta x+J_\theta\Delta\theta+\epsilon$，在已知正定雜訊協方差 $\Sigma$ 下白化，令 $A=\Sigma^{-1/2}J_x$、$B=\Sigma^{-1/2}J_\theta$、$P=I-BB^\dagger$。$P$ 為 $\operatorname{col}(B)$ 正交補上的投影；消除任意未知線性干擾參數後，殘餘目標敏感度為 $PA$。對全空間的線性增量與任務 $G\Delta x$，可識別充要條件為 $\ker(PA)\subseteq\ker G$：若 $PA v=0$，則 $Av$ 落在 $\operatorname{col}(B)$，可被某個干擾增量抵消；反向亦然。若 $PA$ 滿列秩，白化零均值誤差下的消干擾最小平方估計協方差為 $(A^TPA)^{-1}$，因 $P=P^T=P^2$。不滿秩時不能把逆矩陣當存在；回到任務零空間判準。非線性模型只在指定線性化點提供一階資訊，不是全域定理。

### 8. 互補量測與重複觀測 (Complementary Measurements & Repeated Observations)

`[DERIVATION]` 例：$y_1=x+\theta+\epsilon_1$，無雜訊時 $(1,2)$ 與 $(2,1)$ 皆產生 $3$，無法區分 $x$。對固定同一狀態與干擾重複 $n$ 次、獨立零均值同方差 $\sigma^2$ 雜訊，平均值方差降為 $\sigma^2/n$，但堆疊設計矩陣秩仍為 1。若可新增互補量測 $y_2=x-\theta+\epsilon_2$，且干擾在兩次量測中確實相同，則 $\hat x=(y_1+y_2)/2$、$\hat\theta=(y_1-y_2)/2$；獨立同方差時兩者方差均為 $\sigma^2/2$。這是解析設計算例，非真實感測器效益。若干擾隨量測改變、相關雜訊、控制不可取得或正向模型錯置，需重新核對結論。

`[SAFETY_BOUND]` 重解讀已保存觀測（被動處理）、取得新的物理量測（主動或額外觀測）、引入先驗或正則化是不同機制。固定資料的確定性處理不能消除原觀測等價類，但可能改善有限模型的任務表現；增加觀測不必然增加可識別方向；先驗可縮小可行域但不代表量測本身識別。見 LIB-102 資料處理不等式及 LIB-104 反問題正則化。感測設計應比較任務量、噪聲、取得成本、模型與獨立參考，不以全參數秩或低殘差取代任務驗收。

來源：Joshi & Boyd (2009), [Sensor Selection via Convex Optimization, §§I–II](https://stanford.edu/~boyd/papers/pdf/sensor_selection.pdf), DOI 10.1109/TSP.2008.2007095（2026-12-15 核對原文文字，頁面截圖不可得），在線性、獨立同分布高斯誤差的特定設定下研究感測器子集與估計協方差，近似選擇並非普遍最優保證。以上投影及兩量測例為直接線性代數推導，不是該論文實驗。


---

## 三、⚙️ 計算機體系結構與硬體微架構映射

在理論上，矩陣只是一串數學方程式；但在計算機晶片內部，矩陣的儲存佈局與記憶體階層直接決定了運算吞吐量：

### 1. 行優先 (Row-Major) vs 列優先 (Column-Major) 與快取行擊中 (Cache Hit)
- **C / C++ / PyTorch** 預設採用 **行優先 (Row-Major)** 儲存：記憶體中連續存放第 $i$ 列的所有元素。
- CPU 與 GPU 存取記憶體是以 **快取行 (Cache Line, 典型 64 或 128 Bytes)** 為單位。
- 若沿著列方向（跨行）遍歷矩陣，會引發嚴重的快取失效率（Cache Thrashing）。硬體友善的寫法必須保持記憶體步幅 (Stride) 為 1。

### 2. BLAS 運算層級與算術強度 (Arithmetic Intensity)
依據 BLAS (Basic Linear Algebra Subprograms) 規範：
- **Level 1 (向量-向量, $y = \alpha x + y$)**：計算量 $O(N)$，資料搬移 $O(N)$。算術強度 $\approx O(1)$（極度記憶體頻寬受限 Memory-Bound）。
- **Level 2 (矩陣-向量, $y = A x + y$)**：計算量 $O(N^2)$，資料搬移 $O(N^2)$。算術強度 $\approx O(1)$。
- **Level 3 (矩陣-矩陣 GEMM, $C = A B + C$)**：計算量 $O(N^3)$，資料搬移 $O(N^2)$。算術強度高達 $O(N)$！

這正是為什麼深度學習演算法總是想方設法把運算批次化 (Batching)，將多個矩陣-向量乘法打包成 GEMM（Level 3 BLAS），從而充分喂飽 GPU 的算力單元。

---

## 四、💻 工業級工程實作：SVD 截斷矩陣重構與 Frobenius 誤差檢驗

```python
import torch

def demonstrate_low_rank_approximation(matrix_dim: int = 512, rank_k: int = 16):
    """
    演示高維權重矩陣的 Eckart-Young-Mirsky 低秩截斷與重構誤差
    張量維度符號說明：
      matrix_dim: [M, N]
      rank_k: 截斷目標秩 r
    """
    torch.manual_seed(42)
    # 模擬具有內在低秩結構的神經網路權重
    U_true = torch.randn(matrix_dim, rank_k)
    V_true = torch.randn(matrix_dim, rank_k)
    W = torch.matmul(U_true, V_true.T) + 0.01 * torch.randn(matrix_dim, matrix_dim) # [M, M]
    
    # 執行 SVD 分解
    # U: [M, M], S: [min(M, M)], Vh: [M, M]
    U, S, Vh = torch.linalg.svd(W, full_matrices=False)
    
    # 截斷至 rank_k
    U_k = U[:, :rank_k]       # [M, k]
    S_k = S[:rank_k]          # [k]
    Vh_k = Vh[:rank_k, :]     # [k, M]
    
    # 重構低秩矩陣 W_k = U_k * diag(S_k) * Vh_k
    W_k = torch.matmul(U_k * S_k.unsqueeze(0), Vh_k) # [M, M]
    
    # 計算 Frobenius 範數誤差
    fro_error_empirical = torch.norm(W - W_k, p='fro').item()
    # 理論最優誤差 = sqrt(sum(sigma_{k+1}^2 ... sigma_r^2))
    fro_error_theoretical = torch.sqrt(torch.sum(S[rank_k:] ** 2)).item()
    
    energy_preserved = (torch.sum(S[:rank_k] ** 2) / torch.sum(S ** 2)).item() * 100.0
    
    print(f"原始矩陣維度: {W.shape}, 參數量: {W.numel()}")
    print(f"低秩因子維度: U_k={list(U_k.shape)}, Vh_k={list(Vh_k.shape)}, 參數量: {U_k.numel() + Vh_k.numel() + rank_k}")
    print(f"壓縮比: {W.numel() / (U_k.numel() + Vh_k.numel() + rank_k):.2f}x")
    print(f"保留奇異值能量比例: {energy_preserved:.2f}%")
    print(f"實測 Frobenius 誤差: {fro_error_empirical:.6f}")
    print(f"理論最優誤差界限: {fro_error_theoretical:.6f}")
    assert abs(fro_error_empirical - fro_error_theoretical) < 1e-4, "數值檢驗失敗！"

if __name__ == "__main__":
    demonstrate_low_rank_approximation()
```

---
---
---

## 五、🤖 AI Agent 推論協議與決策不變量 (Agent Invariants & Actionable Contracts)

### [RULE-101-01] 維度相容性與硬體對齊合約 (Dimension Compatibility & Tensor Core Alignment)
- **合約等級**: `CRITICAL_INVARIANT`
- **前置條件 (Pre-conditions)**: 執行矩陣乘法 $C = A \cdot B$，其中 $A \in \mathbb{R}^{M \times K}, B \in \mathbb{R}^{K \times N}$。
- **量化決策邊界 (Decision Thresholds)**:
  - 嚴格內積一致性：`A.shape[1] == B.shape[0] == K`。
  - 硬體加速對齊：在 GPU FP16/BF16 模式下，強制 $M \pmod{8} = 0, N \pmod{8} = 0, K \pmod{8} = 0$（建議對齊 16 之倍數）；在 INT8/FP8/INT4 模式下強制為 16 或 32 之倍數（參見 [[LIB-203 計算機體系結構與深度學習硬體對齊 (Computer Architecture & Hardware-Aware Deep Learning)]]）。
- **例外回退 (Fallback Protocol)**: 若維度不滿足對齊要求，Agent 必須自動插入零填充 (Zero-Padding) 或透過 `F.pad` 補齊至 8/16 之整數倍。
- **可執行斷言**:
```python
assert A.shape[1] == B.shape[0], f"內積維度不符: {A.shape[1]} vs {B.shape[0]}"
assert all(dim % 8 == 0 for dim in (A.shape[0], A.shape[1], B.shape[1])), "維度未對齊 8 之倍數，無法啟用 Tensor Cores！"
```

### [RULE-101-02] 奇異值條件數與數值病態熔斷合約 (Condition Number & Rank Collapse Guardrail)
- **合約等級**: `BOUNDARY_GUARD`
- **前置條件 (Pre-conditions)**: 特徵投影層輸出特徵協方差矩陣 $C = X^T X \in \mathbb{R}^{D \times D}$。
- **量化決策邊界 (Decision Thresholds)**:
  - 計算條件數 $\kappa = \sigma_{\max} / \sigma_{\min}$。
  - 熔斷閾值：$\kappa > 10^6$ 判定發生嚴重秩崩塌或數值病態 (Ill-conditioned)。
- **執行保證 (Post-conditions)**: 嚴禁直接調用 `torch.inverse(C)`。
- **例外回退 (Fallback Protocol)**: 自動切換為嶺迴歸/吉洪諾夫正則化 (Tikhonov Regularization)：$C_{\text{reg}} = C + \lambda I$，其中 $\lambda = 10^{-4} \cdot \text{Tr}(C) / D$，或切換至 Truncated SVD 降維。

### [RULE-101-03] LoRA 秩超參數與零初始化決策合約 (LoRA Rank Selection & Zero-Init Heuristic)
- **合約等級**: `OPTIMIZATION_HEURISTIC`
- **前置條件 (Pre-conditions)**: 大語言模型低秩微調（$W = W_0 + \frac{\alpha}{r} B A$），原始層特徵維度 $d_{\text{model}} = 4096$。
- **量化決策邊界 (Decision Thresholds)**:
  - 非對稱初始化：降維矩陣 $A \in \mathbb{R}^{r \times d_{\text{in}}}$ 採用高斯/Kaiming 隨機初始化，升維矩陣 $B \in \mathbb{R}^{d_{\text{out}} \times r}$ 強制初始化為全零（$B = 0$），確保訓練起始步 $\Delta W = 0$。
  - 常規微調 / 指令跟隨：$r \in \{8, 16\}$，$\alpha = 2r$。
  - 全新垂直領域知識注入：$r \ge 64$。
  - 壓縮比硬性約束：低秩參數量 $(2 \times d_{\text{model}} \times r) / d_{\text{model}}^2 \le 0.01$（小於原始參數 1%）。
- **例外回退 (Fallback Protocol)**: 若評測集損失無法下降，僅可微調 $r$ 至 32，嚴禁盲目增大至 $r > 128$ 以防過擬合與顯存溢出。
---

## 六、📚 權威論文、經典著作與同行評審文獻 (Canonical & Peer-Reviewed References)

1. **Eckart-Young-Mirsky 低秩逼近定理奠基作**
   - *Paper*: Eckart, C., & Young, G. (1936). "The approximation of one matrix by another of lower rank." *Psychometrika*, 1(3), 211-218. DOI: [10.1007/BF02288367](https://doi.org/10.1007/BF02288367).
   - *Core Contribution*: 首次以幾何嚴密性證明截斷奇異值分解 (Truncated SVD) 在最小二乘與 Frobenius 範數下為任意矩陣之最優低秩逼近，奠定低秩逼近之數學基礎（LoRA 的動機來源之一，非其效能證明）。
2. **奇異值數值計算經典**
   - *Paper*: Golub, G. H., & Kahan, W. (1965). "Calculating the singular values and pseudo-inverse of a matrix." *SIAM Journal on Numerical Analysis*, Series B, 2(2), 205-224. DOI: [10.1137/0702017](https://doi.org/10.1137/0702017).
   - *Core Contribution*: 提出數值穩定的雙對角化演算法 (Bidiagonalization)，為現代 LAPACK、PyTorch `torch.linalg.svd` 與 SciPy 之底層實作基石。
3. **線性代數聖經**
   - *Book*: Strang, G. (2016). *Introduction to Linear Algebra* (5th ed.). Wellesley-Cambridge Press. ISBN: 978-0980232776.
   - *Core Contribution*: 四大基本子空間 (Fundamental Subspaces) 之幾何正交直觀與動態空間轉換教學範式。
4. **LoRA 大模型低秩微調奠基作**
   - *Paper*: Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., & Chen, W. (2022). "LoRA: Low-Rank Adaptation of Large Language Models." *International Conference on Learning Representations (ICLR 2022)*. arXiv: [2106.09685](https://arxiv.org/abs/2106.09685).
   - *Core Contribution*: 實證證明過度參數化模型在微調時權重更新量具有本質低內在維度 (Low Intrinsic Dimension)，將凍結權重分解為 $\Delta W = B \cdot A$。
