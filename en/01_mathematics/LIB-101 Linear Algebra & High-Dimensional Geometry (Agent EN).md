---
call_number: LIB-101
status: source-verified
invariants_count: 3
title: Linear Algebra & High-Dimensional Geometry (Agent Edition)
module: Math-Foundations
category: Theory-Core
audience:
  - Autonomous-Agent
  - Graduate-PhD
  - Senior-ML-Engineer
math_foundations:
  - Spectral Theorem & Orthogonal Diagonalization
  - Singular Value Decomposition (SVD)
  - Low-Rank Matrix Approximation (Eckart-Young Theorem)
  - Moore-Penrose Pseudoinverse
hardware_target:
  - GPU Tensor Core GEMM Tiling (WMMA)
created: 2026-09-17
author: Luke
tags:
  - linear-algebra
  - svd
  - spectral-decomposition
  - high-dimensional-geometry
prerequisites:
  - "[[LIB-001 Deep Learning First Principles (Agent EN)]]"
successors:
  - "[[LIB-102 Probability, Information Theory & Variational Inference (Agent EN)]]"
  - "[[LIB-104 Convex Optimization & Gradient Descent (Agent EN)]]"
  - "[[LIB-203 Computer Architecture & Hardware-Aware Deep Learning (Agent EN)]]"
  - "[[LIB-301 Dataset Bias, Domain Shift & Spatial Penalties (Agent EN)]]"
  - "[[LIB-401 DNN Spatial Limits & CNN Inductive Bias (Agent EN)]]"
  - "[[LIB-405 Attention Mechanism & Transformer Revolution (Agent EN)]]"
  - "[[LIB-502 Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion (Agent EN)]]"
  - "[[LIB-504 3D Gaussian Splatting Theory & Rasterization (Agent EN)]]"
  - "[[LIB-802 Quantization Mathematics & Low-Precision Inference (Agent EN)]]"
---

> 🌐 **Language / 語言**: [🇹🇼 繁體中文 (Traditional Chinese)](../../01_%E6%95%B8%E5%AD%B8%E8%88%87%E7%90%86%E8%AB%96%E5%9F%BA%E7%9F%B3/LIB-101%20%E7%B7%9A%E6%80%A7%E4%BB%A3%E6%95%B8%E8%88%87%E9%AB%98%E7%B6%AD%E5%B9%BE%E4%BD%95%E8%AE%8A%E6%8F%9B%E6%9C%AC%E8%B3%AA%20%28Linear%20Algebra%20%26%20High-Dimensional%20Geometry%29.md) | 🇺🇸 **English (AI Agent & Research Edition)**

# Linear Algebra & High-Dimensional Geometry for Deep Learning

## Conceptual Coordinates & Topological Navigation
- **Prerequisites**: [[LIB-001 Deep Learning First Principles (Agent EN)]].
- **Successors**: [[LIB-102 Probability, Information Theory & Variational Inference (Agent EN)]], [[LIB-104 Convex Optimization & Gradient Descent (Agent EN)]], [[LIB-203 Computer Architecture & Hardware-Aware Deep Learning (Agent EN)]], [[LIB-301 Dataset Bias, Domain Shift & Spatial Penalties (Agent EN)]], [[LIB-401 DNN Spatial Limits & CNN Inductive Bias (Agent EN)]], [[LIB-405 Attention Mechanism & Transformer Revolution (Agent EN)]], [[LIB-502 Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion (Agent EN)]], [[LIB-504 3D Gaussian Splatting Theory & Rasterization (Agent EN)]], [[LIB-802 Quantization Mathematics & Low-Precision Inference (Agent EN)]].

## 1. Conceptual Mental Model

In deep learning, data matrices are not static tabular sheets; they represent metric spaces and geometric point clouds residing on low-dimensional submanifolds embedded in $\mathbb{R}^D$. For a batch $X \in \mathbb{R}^{N \times d_{\text{in}}}$, a linear layer is $Y = XW + b$ with $W \in \mathbb{R}^{d_{\text{in}} \times d_{\text{out}}}$ (e.g. $4 \to 3$: $W$ is $4 \times 3$, 12 weights + 3 biases; $N \times 4$ times $4 \times 3$ gives $N \times 3$). PyTorch `nn.Linear` stores the transpose, `weight.shape == (d_out, d_in)`, computing $Y = X W_{\text{stored}}^T + b$ — same mathematics, different storage convention. Do not conflate depth (layers), feature dimension, tensor shape, weight shape, and parameter-space dimension (total parameter count).

---

## 2. Mathematical Formalization

### 1. The Spectral Theorem for Symmetric Matrices `[FACT]`
Let $A \in \mathbb{R}^{n \times n}$ be a symmetric matrix ($A = A^T$). There exists an orthonormal basis of eigenvectors $q_1, \dots, q_n \in \mathbb{R}^n$ with real eigenvalues $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$ such that:
$$A = Q \Lambda Q^T = \sum_{i=1}^n \lambda_i q_i q_i^T, \quad Q Q^T = Q^T Q = I$$

### 2. Singular Value Decomposition (SVD) `[FACT]`
For any arbitrary matrix $A \in \mathbb{R}^{m \times n}$ of rank $r \le \min(m, n)$:
$$A = U \Sigma V^T$$
where:
- $U \in \mathbb{R}^{m \times m}$ is orthogonal ($U^T U = I_m$), spanning the left singular vectors (eigenvectors of $A A^T$).
- $\Sigma \in \mathbb{R}^{m \times n}$ is diagonal, containing singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$.
- $V \in \mathbb{R}^{n \times n}$ is orthogonal ($V^T V = I_n$), spanning the right singular vectors (eigenvectors of $A^T A$).

**Energy is squared.** $\|A\|_F^2 = \sum_i \sigma_i^2$; the fraction of energy retained by rank-$k$ truncation is $\sum_{i\le k}\sigma_i^2 / \sum_i \sigma_i^2$, not the ratio of singular-value sums.

### 3. Eckart-Young-Mirsky Theorem (Optimal Low-Rank Approximation) `[DERIVATION]`
For any target rank $k < r$, the truncated SVD matrix $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$ is the unique minimizer of the reconstruction error under Frobenius and spectral norms:
$$\min_{\text{rank}(B) \le k} \|A - B\|_F = \|A - A_k\|_F = \sqrt{\sum_{i=k+1}^r \sigma_i^2}$$
This theorem motivates, but does not prove, **LoRA (Low-Rank Adaptation)** `[HEURISTIC]`: Eckart–Young optimally approximates a *known* matrix, whereas LoRA *trains* a low-rank parameterization $\Delta W = BA$ from scratch. That fine-tuning updates have low intrinsic dimension is an empirical hypothesis (Hu et al., 2022), to be validated per task and rank.

### 4. High-Dimensional Geometry & Curse of Dimensionality
In high dimensions ($d \gg 100$):
1. **Hypersphere Volume Concentration**: The volume of a $d$-dimensional hypersphere is concentrated entirely in an infinitesimally thin outer crust. Ratio of shell volume of thickness $\epsilon$:
   $$\frac{V_d(R) - V_d(R(1-\epsilon))}{V_d(R)} = 1 - (1 - \epsilon)^d \xrightarrow{d \to \infty} 1$$
2. **Orthogonality of Random Vectors**: Two independent random vectors drawn uniformly from the unit sphere $\mathbb{S}^{d-1}$ are almost surely orthogonal:
   $$\mathbb{E}[\langle u, v \rangle] = 0, \quad \text{Var}(\langle u, v \rangle) = \frac{1}{d} \xrightarrow{d \to \infty} 0$$

### 5. Task Identifiability, Null Space & Conditioning

`[DERIVATION]` For noiseless linear observations $y=J\theta$ and task quantity $q=G\theta$, let fixed matrices $J\in\mathbb{R}^{m\times n}$ and $G\in\mathbb{R}^{k\times n}$ act on the full parameter space $\mathbb{R}^n$. The task is uniquely determined by the observation if and only if

$$\ker J\subseteq\ker G \quad\Longleftrightarrow\quad \operatorname{row}(G)\subseteq\operatorname{row}(J) \quad\Longleftrightarrow\quad G=GJ^\dagger J.$$

Proof: the difference $v$ between two states with identical observations satisfies $Jv=0$; their task quantities coincide exactly when $Gv=0$. Row-space equivalence follows from orthogonal complements of null spaces. The Moore–Penrose pseudoinverse $J^\dagger$ gives the orthogonal row-space projection $J^\dagger J$. Thus $q=GJ^\dagger y$ under the condition, even if the full state is nonunique.

**Analytic counterexamples:** with $J=[1,0]$, the observation of $\theta=(a,b)^T$ is only $a$. The task $G=[1,0]$ is identifiable; $G=[0,1]$ is not. For $J_\epsilon=\operatorname{diag}(1,\epsilon)$ with $\epsilon>0$, the full state is identifiable but a second-direction observation error $\delta$ is amplified to $\delta/\epsilon$. Identifiability is not stable estimation.

For $y=J\theta+\eta$, fixed $J,G$, zero-mean noise covariance $\Sigma$, and the above linear estimator satisfying the null-space condition:

$$\operatorname{Cov}(\hat q)=GJ^\dagger\Sigma(J^\dagger)^TG^T.$$

This is not a minimum-variance guarantee among all estimators; compare weighted least squares for heteroscedastic noise. Interpret near-degeneracy singular values after accounting for units, parameter scaling, and the noise model, not an unconditional fixed eigenvalue threshold.

`[SAFETY_BOUND]` Jacobians of nonlinear $y=h(\theta)$ and $q=g(\theta)$ give only a first-order criterion at the specified linearization point, not global uniqueness, finite-noise accuracy, or model validity. For example, $h(t)=t^2$ has zero derivative at $t=0$; exact observations still determine $q=t^2$, but generally cannot distinguish positive from negative $t$. For constrained feasible domains, examine observation equivalence classes directly instead of applying the full-space null-space criterion unconditionally. Dynamic-system observability requires specified state transitions, measurements, and a time window; it is not synonymous with single-frame parameter identifiability.

Applications include sensor fusion, industrial rigid registration, robotic state estimation, inverse problems, and model parameters. Lower global residuals do not guarantee more accurate task-critical dimensions or poses; evaluate against independent task references and measurement uncertainty, not the registration residual itself as ground truth.

Source: MIT OpenCourseWare 18.06 (2010), [Lecture 10: Four Fundamental Subspaces](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-10-the-four-fundamental-subspaces/index.html) and [Lecture 14: Orthogonal Vectors and Subspaces](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-14-orthogonal-vectors-and-subspaces/) (checked 2026-12-09). The task criterion and examples are direct derivations of established linear algebra, not a new theorem or experiment.

### 6. Dynamic Observability & Finite-Horizon Estimation

`[DERIVATION]` Consider a known discrete linear time-invariant system $x_{k+1}=Ax_k+Bu_k,\ y_k=Cx_k$, state dimension $n$, known input sequence, and observations at $k=0,\ldots,H-1$. Subtract known input contributions and stack to obtain $\tilde y=\mathcal O_H x_0$, where

$$\mathcal O_H=\begin{bmatrix}C\\CA\\\vdots\\CA^{H-1}\end{bmatrix},\qquad W_H=\mathcal O_H^\top\mathcal O_H.$$

The full state is uniquely recoverable in this noiseless window iff $\operatorname{rank}\mathcal O_H=n$ (equivalently $W_H\succ0$); for a linear task $Gx_0$, the weaker $\ker\mathcal O_H\subseteq\ker G$ is necessary and sufficient. By Cayley-Hamilton, $H=n$ suffices to test full-state observability of a known LTI system, not a requirement to use only $n$ samples in estimation. See Stephen Boyd, [Stanford EE263 Lecture 20](https://see.stanford.edu/materials/lsoeldsee263/transcripts/IntroToLinearDynamicalSystems-Lecture20.html) (lecture transcript checked 2026-12-10).

`[DERIVATION]` Example: position and velocity state $(p,v)$, $A=\begin{bmatrix}1&\Delta t\\0&1\end{bmatrix}$, $C=[1,0]$. Two position observations give $\mathcal O_2=\begin{bmatrix}1&0\\1&\Delta t\end{bmatrix}$. If $\Delta t\ne0$, ideally $v=(y_1-y_0)/\Delta t$; with independent zero-mean position errors each of variance $\sigma^2$, velocity-estimate variance is $2\sigma^2/\Delta t^2$. Observability thus does not imply stable short-horizon estimation.

`[SAFETY_BOUND]` Given known positive definite stacked-error covariance $\Sigma$, full-column-rank linear generalized least squares has estimator covariance $(\mathcal O_H^\top\Sigma^{-1}\mathcal O_H)^{-1}$ (zero-mean errors, correct model, no extra unknowns). Assess numerical conditioning in task units and with noise, not precision from rank alone. Unknown inputs, unknown dynamic parameters, process noise, nonlinear dynamics and distinct observation times need their own models; this matrix does not automatically solve joint state/parameter identification, global nonlinear observability or causal attribution. Do not assume extra temporal measurements are available in a fixed-observation task.


### 7. Observation Design & Equivalence Classes

**Observation contract:** for a specified feasible domain, time window and measurement design, write $y=H(x,\theta,u)+\epsilon$, where $x$ is the state of interest, $\theta$ denotes calibration or nuisance parameters, $u$ is a known observation control (e.g. illumination or viewpoint), and $\epsilon$ is measurement error; define the task quantity $q=g(x,\theta)$ explicitly. The forward problem predicts observations; the inverse problem estimates states or tasks from observations. Additive error is a modeling choice; saturation, occlusion or signal-dependent noise require an appropriate observation distribution. For fixed $u$, a noiseless observation equivalence class consists of feasible $(x,\theta)$ producing the same $H$; the task is identifiable iff $g$ is constant on each class (directly by the definition of a unique task value). For random measurements use the full joint distribution rather than one noiseless output; see statistical identifiability in LIB-102.

### 8. Nuisance Parameters & Projected Target Sensitivity

`[DERIVATION]` For the linearized model $\Delta y=J_x\Delta x+J_\theta\Delta\theta+\epsilon$, whiten with known positive definite noise covariance $\Sigma$: let $A=\Sigma^{-1/2}J_x$, $B=\Sigma^{-1/2}J_\theta$, and $P=I-BB^\dagger$. $P$ is the orthogonal projector onto the complement of $\operatorname{col}(B)$; the remaining target sensitivity after eliminating arbitrary unknown linear nuisance increments is $PA$. Over unrestricted linear increments with task $G\Delta x$, identifiability holds iff $\ker(PA)\subseteq\ker G$: if $PA v=0$, then $Av$ lies in $\operatorname{col}(B)$ and can be canceled by a nuisance increment, and conversely. If $PA$ has full column rank, nuisance-eliminated least squares has estimator covariance $(A^TPA)^{-1}$ under whitened zero-mean error, since $P=P^T=P^2$. If rank is deficient, do not assume the inverse exists; return to the task null-space criterion. Nonlinear models provide only first-order information at the chosen linearization point, not a global theorem.

### 9. Complementary Measurements & Repeated Observations

`[DERIVATION]` Example: $y_1=x+\theta+\epsilon_1$. Without noise, $(1,2)$ and $(2,1)$ both produce $3$, so $x$ is not distinguished. Repeating the same measurement $n$ times for a fixed state and nuisance, with independent zero-mean errors of variance $\sigma^2$, reduces the mean variance to $\sigma^2/n$ but the stacked design retains rank 1. If a complementary measurement $y_2=x-\theta+\epsilon_2$ is obtainable and the nuisance truly remains shared across the two measurements, then $\hat x=(y_1+y_2)/2$ and $\hat\theta=(y_1-y_2)/2$; both have variance $\sigma^2/2$ with independent equal-variance errors. This is an analytic design example, not measured sensor efficacy. Changing nuisance, correlated noise, unavailable controls or forward-model mismatch require reassessment.

`[SAFETY_BOUND]` Reinterpreting stored observations (passive processing), acquiring new physical measurements (active or additional observation), and imposing priors or regularization are different mechanisms. Deterministic processing of fixed data cannot eliminate original observation equivalence classes, though it can improve finite-model task performance. Additional observations need not add identifiable directions; a prior may restrict the feasible domain without the measurements themselves identifying the task. See LIB-102 on data processing and LIB-104 on inverse-problem regularization. Compare task quantities, noise, acquisition cost, the model and independent references; full-parameter rank or low residual is not a substitute for task acceptance.

Source: Joshi & Boyd (2009), [Sensor Selection via Convex Optimization, §§I–II](https://stanford.edu/~boyd/papers/pdf/sensor_selection.pdf), DOI 10.1109/TSP.2008.2007095 (original text checked 2026-12-15; page screenshot unavailable), studies sensor subsets and estimation covariance for a particular linear model with i.i.d. Gaussian errors; approximate selection is not a universal optimality guarantee. The projection and two-measurement example above are direct linear-algebra derivations, not experiments from the paper.


---

## 3. Production Matrix Operations & GPU GEMM Alignment

```python
import torch

def truncated_svd_projection(x: torch.Tensor, target_rank: int) -> torch.Tensor:
    """
    Performs optimal low-rank projection via SVD on GPU.
    Args:
        x: Tensor of shape [M, N]
        target_rank: int, k <= min(M, N)
    Returns:
        x_approx: Reconstructed tensor of shape [M, N] with rank k
    """
    # Full or compact SVD on CUDA device
    U, S, Vh = torch.linalg.svd(x, full_matrices=False)
    
    # Truncate to rank k
    U_k = U[:, :target_rank]      # [M, k]
    S_k = S[:target_rank]         # [k]
    Vh_k = Vh[:target_rank, :]    # [k, N]
    
    # Reconstruct: U_k @ diag(S_k) @ Vh_k
    x_approx = U_k @ torch.diag(S_k) @ Vh_k
    return x_approx
```

---

## 4. Agent Invariants & Decision Protocols

### [RULE-101-01] Dimension Compatibility & Tensor Core Alignment
- **Contract Level**: `CRITICAL_INVARIANT`
- **Specification**: Inner reduction dimensions $K$ and outer dimensions $M, N$ in matrix multiplications ($M \times K \times N$) MUST satisfy `A.shape[1] == B.shape[0] == K` and be integer multiples of 8 (recommended 16) for FP16/BF16, or 16/32 for INT8/FP8/INT4, to align with NVIDIA Tensor Core MMA micro-tile boundaries. If dimensions are unaligned, zero-padding (`F.pad`) MUST be applied automatically.
- **Violation Consequence**: Non-aligned matrix dimensions disable Tensor Core hardware fast paths, degrading GEMM compute throughput by up to $60\%$.

### [RULE-101-02] Condition Number & Rank Collapse Guardrail
- **Contract Level**: `BOUNDARY_GUARD`
- **Specification**: Prior to executing matrix inversion on feature covariance $C = X^T X \in \mathbb{R}^{D \times D}$ or solving linear systems, agents MUST evaluate the condition number $\kappa(C) = \sigma_{\max} / \sigma_{\min}$. If $\kappa(C) > 10^6$, explicit inversion (`torch.inverse`) is strictly prohibited; agents MUST fall back to Tikhonov regularization $C_{\text{reg}} = C + \lambda I$ ($\lambda = 10^{-4} \cdot \text{Tr}(C)/D$) or truncated SVD.
- **Violation Consequence**: Inverting ill-conditioned matrices amplifies floating-point roundoff errors exponentially, causing loss explosions and catastrophic numerical instability.

### [RULE-101-03] LoRA Rank Selection & Zero-Init Heuristic
- **Contract Level**: `OPTIMIZATION_HEURISTIC`
- **Specification**: In low-rank adaptation ($W = W_0 + \frac{\alpha}{r} B A$, e.g., $d_{\text{model}} = 4096$), adapter matrix $A \in \mathbb{R}^{r \times d_{\text{in}}}$ MUST be initialized from $\mathcal{N}(0, \sigma^2)$ (Kaiming) and matrix $B \in \mathbb{R}^{d_{\text{out}} \times r}$ MUST be initialized strictly to zero ($B = 0$) so $\Delta W = 0$ at $t = 0$. Default rank selection: $r \in \{8, 16\}$ ($\alpha = 2r$) for standard instruction tuning, $r \ge 64$ for vertical domain injection, enforcing parameter ratio $(2 d_{\text{model}} r) / d_{\text{model}}^2 \le 0.01$ and $r \le 128$.
- **Violation Consequence**: Non-zero initialization of $B$ perturbs pretrained parameter manifolds at step 0, while excessive rank ($r > 128$) induces overfitting and VRAM overflow.

---

## 5. Canonical & Peer-Reviewed References

1. **Eckart, C., & Young, G.** (1936). "The approximation of one matrix by another of lower rank." *Psychometrika*, 1(3), 211–218. DOI: [10.1007/BF02288367](https://doi.org/10.1007/BF02288367).
2. **Golub, G. H., & Van Loan, C. F.** (2013). *Matrix Computations* (4th ed.). Johns Hopkins University Press.
3. **Strang, G.** (2016). *Introduction to Linear Algebra* (5th ed.). Wellesley-Cambridge Press.
4. **Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., & Chen, W.** (2022). "LoRA: Low-Rank Adaptation of Large Language Models." *International Conference on Learning Representations (ICLR 2022)*. [arXiv:2106.09685](https://arxiv.org/abs/2106.09685).
