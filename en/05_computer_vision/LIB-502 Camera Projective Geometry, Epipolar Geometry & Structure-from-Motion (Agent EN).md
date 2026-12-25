---
call_number: LIB-502
status: source-verified
invariants_count: 3
title: Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion (Agent Edition)
module: Multi-View-Geometry
category: 3D-Computer-Vision
audience:
  - Autonomous-Agent
  - Graduate-PhD
  - Senior-ML-Engineer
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
  - projective-geometry
  - epipolar-geometry
  - structure-from-motion
  - colmap
  - bundle-adjustment
  - essential-matrix
  - fundamental-matrix
prerequisites:
  - "[[LIB-101 Linear Algebra & High-Dimensional Geometry (Agent EN)]]"
  - "[[LIB-104 Convex Optimization & Gradient Descent (Agent EN)]]"
  - "[[LIB-501 CV Preprocessing & Center of Mass Alignment (Agent EN)]]"
successors:
  - "[[LIB-408 Context-Aware Object Generation, Illumination Estimation & Image Compositing (Agent EN)]]"
  - "[[LIB-504 3D Gaussian Splatting Theory & Rasterization (Agent EN)]]"
  - "[[LIB-507 Sparse-View 3DGS Geometry, Depth Priors & Reliability (Agent EN)]]"
  - "[[LIB-509 Egocentric Episodic Memory & Visual Query Localization (Agent EN)]]"
---

> 🌐 **Language / 語言**: [🇹🇼 繁體中文 (Traditional Chinese)](../../05_%E8%A8%88%E7%AE%97%E6%A9%9F%E8%A6%96%E8%A6%BA%E8%88%87%E9%AB%98%E7%B6%AD%E6%84%9F%E6%B8%AC/LIB-502%20%E7%9B%B8%E6%A9%9F%E5%B0%84%E5%BD%B1%E5%B9%BE%E4%BD%95%E3%80%81%E5%B0%8D%E6%A5%B5%E5%B9%BE%E4%BD%95%E8%88%87%E9%81%8B%E5%8B%95%E7%B5%90%E6%A7%8B%E6%81%A2%E5%BE%A9%20%28Camera%20Projective%20Geometry,%20Epipolar%20Geometry%20%26%20Structure-from-Motion%29.md) | 🇺🇸 **English (AI Agent & Research Edition)**

# Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion

## Conceptual Coordinates & Topological Navigation
- **Prerequisites**: [[LIB-101 Linear Algebra & High-Dimensional Geometry (Agent EN)]], [[LIB-104 Convex Optimization & Gradient Descent (Agent EN)]], [[LIB-501 CV Preprocessing & Center of Mass Alignment (Agent EN)]].
- **Successors**: [[LIB-408 Context-Aware Object Generation, Illumination Estimation & Image Compositing (Agent EN)]], [[LIB-504 3D Gaussian Splatting Theory & Rasterization (Agent EN)]], [[LIB-507 Sparse-View 3DGS Geometry, Depth Priors & Reliability (Agent EN)]], [[LIB-509 Egocentric Episodic Memory & Visual Query Localization (Agent EN)]].

---

## 1. Conceptual Mental Model

Transitioning from 2D pixel processing (LIB-501) to 3D Gaussian Splatting (LIB-504) and metric depth object compositing (LIB-408) requires the mathematical bridge of **Multi-View Projective Geometry**:
1. **Perspective Division & Homogeneous Coordinates**: A pinhole camera projects 3D camera-frame coordinates $\mathbf{X}_c = (X_c, Y_c, Z_c)^\top$ onto the 2D image plane via non-linear perspective division $(x, y) = (f X_c / Z_c, f Y_c / Z_c)$ `[FACT]`. Embedding $\mathbb{R}^3$ into projective space $\mathbb{P}^3$ via homogeneous coordinates $\tilde{\mathbf{X}}_w = [X_w, Y_w, Z_w, 1]^\top$ unifies rigid-body transformation and perspective projection into a single $3 \times 4$ matrix operator $\lambda \tilde{\mathbf{u}} = \mathbf{K}[\mathbf{R}\mid\mathbf{t}]\tilde{\mathbf{X}}_w$.
2. **Epipolar Constraint (2D Search $\to$ 1D Line)**: Given a point $\tilde{\mathbf{u}}_1$ in View 1, its 3D pre-image lies along the optical ray passing through camera center $\mathbf{O}_1$. Projected into View 2, this ray forms an **epipolar line** $\mathbf{l}_2 = \mathbf{F}\tilde{\mathbf{u}}_1$, restricting the correspondence $\tilde{\mathbf{u}}_2$ to the algebraic constraint $\tilde{\mathbf{u}}_2^\top \mathbf{F}\tilde{\mathbf{u}}_1 = 0$ `[FACT]`.
3. **Structure-from-Motion (SfM) & Bundle Adjustment**: COLMAP is one common estimator of camera poses and sparse points, not a universal prerequisite. Original NeRF uses images and known poses, not a required sparse point cloud; original 3DGS initializes from sparse calibration points. Other calibrated pose or point sources may be appropriate. Estimated poses and sparse points are not independent ground truth; monocular SfM generally has similarity gauge freedom unless scale is fixed. [NeRF (ECCV 2020)](https://www.ecva.net/papers/eccv_2020/papers_ECCV/html/1473_ECCV_2020_paper.php); [3DGS (2023)](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/) (author abstracts checked 2026-12-10).

---

## 2. Mathematical Formalization

### 1. Pinhole Camera Model, $SE(3)$ Extrinsics & Local Affine Jacobian $\mathbf{J}$
Let $\mathbf{X}_w \in \mathbb{R}^3$ denote a 3D world point. The rigid transformation into camera frame $\mathbf{X}_c = [X_c, Y_c, Z_c]^\top$ is parameterized by $[\mathbf{R}\mid\mathbf{t}] \in SE(3)$ with $\mathbf{R} \in SO(3)$ ($\mathbf{R}^\top\mathbf{R} = \mathbf{I}_3, \det(\mathbf{R}) = +1$) and camera optical center $\mathbf{C}_w = -\mathbf{R}^\top\mathbf{t}$ `[DERIVATION]`:
$$\lambda \begin{bmatrix} u \\ v \\ 1 \end{bmatrix} = \mathbf{K}(\mathbf{R}\mathbf{X}_w + \mathbf{t}), \qquad \mathbf{K} = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}, \qquad \lambda = Z_c > 0$$
Linearizing the non-linear perspective map $\pi(\mathbf{X}_c) = [f_x X_c / Z_c + c_x,\ f_y Y_c / Z_c + c_y]^\top$ around $\mathbf{X}_c$ yields the **Local Affine Projection Jacobian** $\mathbf{J}(\mathbf{X}_c) \in \mathbb{R}^{2 \times 3}$ (Zwicker et al., 2002; Kerbl et al., 2023 in LIB-504) `[DERIVATION]`:
$$\mathbf{J}(\mathbf{X}_c) = \frac{\partial (u, v)}{\partial (X_c, Y_c, Z_c)} = \begin{bmatrix} \frac{f_x}{Z_c} & 0 & -\frac{f_x X_c}{Z_c^2} \\ 0 & \frac{f_y}{Z_c} & -\frac{f_y Y_c}{Z_c^2} \end{bmatrix}$$
which projects 3D world covariance $\boldsymbol{\Sigma}_w$ into 2D screen covariance $\boldsymbol{\Sigma}_{2\text{D}} = \mathbf{J}\mathbf{W}\boldsymbol{\Sigma}_w\mathbf{W}^\top\mathbf{J}^\top$.

### 2. Essential Matrix $\mathbf{E}$, Fundamental Matrix $\mathbf{F}$ & Spectral Manifold
In normalized camera coordinates $\mathbf{x}_i = \mathbf{K}_i^{-1}\tilde{\mathbf{u}}_i$, coplanarity of baseline $\mathbf{t}$ and rays $\mathbf{R}\mathbf{x}_1, \mathbf{x}_2$ yields the Longuet-Higgins (1981) equation `[LITERATURE_RESULT]`:
$$\mathbf{x}_2^\top (\mathbf{t} \times \mathbf{R}\mathbf{x}_1) = 0 \iff \mathbf{x}_2^\top \mathbf{E}\mathbf{x}_1 = 0, \qquad \mathbf{E} \triangleq [\mathbf{t}]_\times \mathbf{R}$$
By the Huang-Faugeras Theorem (1989), $\mathbf{E} \in \mathbb{R}^{3 \times 3}$ is a valid Essential Matrix if and only if its singular values satisfy $\boldsymbol{\Sigma} = \mathrm{diag}(\sigma, \sigma, 0)$ ($\mathrm{rank}(\mathbf{E}) = 2, \mathrm{DoF} = 5$) `[DERIVATION]`. Substituting $\mathbf{x}_i = \mathbf{K}_i^{-1}\tilde{\mathbf{u}}_i$ yields the **Fundamental Matrix** $\mathbf{F} = \mathbf{K}_2^{-\top}\mathbf{E}\mathbf{K}_1^{-1}$ satisfying $\tilde{\mathbf{u}}_2^\top \mathbf{F}\tilde{\mathbf{u}}_1 = 0$ and $\det(\mathbf{F}) = 0$ ($\mathrm{rank}(\mathbf{F}) = 2$) `[DERIVATION]`.

### 3. Hartley's Isotropic Coordinate Normalization (TPAMI 1997)
Stacking $N\ge8$ correspondences forms $\mathbf A\mathbf f=0$. Raw pixel terms can have widely disparate scales. The squared singular-value ratio describes conditioning on a nonzero singular subspace; a homogeneous system can itself have a null space, so its full normal matrix can be singular. Neither a fixed $10^{12}$ condition number nor fixed noise amplification follows from pixel magnitude alone.
Hartley (1997), DOI [10.1109/34.601246](https://doi.org/10.1109/34.601246), normalizes each view's centroid and mean radius to $\sqrt{2}$. This generally improves conditioning but cannot guarantee a fixed condition number or resolve degenerate geometry. For exactly eight matches, an $8\times9$ design matrix requires the full right singular basis; reduced SVD omits its null direction. Check effective rank, then project to rank at most two and denormalize $\mathbf F=\mathbf T_2^\top\hat{\mathbf F}\mathbf T_1$. Reject rank-one degeneracy; this numerical example is not a differentiable training layer.

### 4. Bundle Adjustment & Schur Complement Marginalization
Jointly optimizing $M$ cameras $\mathbf{c} \in \mathbb{R}^{6M}$ and $N$ 3D points $\mathbf{p} \in \mathbb{R}^{3N}$ ($N \gg M$) via Levenberg-Marquardt yields the bipartite normal system `[DERIVATION]`:
$$\begin{bmatrix} \mathbf{U} & \mathbf{W} \\ \mathbf{W}^\top & \mathbf{V} \end{bmatrix} \begin{bmatrix} \Delta\mathbf{c} \\ \Delta\mathbf{p} \end{bmatrix} = \begin{bmatrix} \mathbf{e}_c \\ \mathbf{e}_p \end{bmatrix}$$
Because 3D points do not directly observe one another, $\mathbf{V} = \mathrm{blkdiag}(\mathbf{V}_1, \dots, \mathbf{V}_N) \in \mathbb{R}^{3N \times 3N}$ is strictly $3 \times 3$ block-diagonal `[FACT]`. Applying the **Schur Complement** eliminates $\Delta\mathbf{p}$ in $\mathcal{O}(N)$ parallel operations (Triggs et al., 1999) `[LITERATURE_RESULT]`:
$$\left(\mathbf{U} - \mathbf{W}\mathbf{V}^{-1}\mathbf{W}^\top\right)\Delta\mathbf{c} = \mathbf{e}_c - \mathbf{W}\mathbf{V}^{-1}\mathbf{e}_p, \qquad \Delta\mathbf{p} = \mathbf{V}^{-1}\left(\mathbf{e}_p - \mathbf{W}^\top\Delta\mathbf{c}\right)$$
reducing linear solver complexity from $\mathcal{O}((6M + 3N)^3)$ to $\mathcal{O}(M^3 + M^2 N)$.


### 5. Stereo Depth Identifiability & Measurement Uncertainty

**Intuition**: Disparity is the horizontal image displacement of the same point after rectification. Distant points have small disparities, so the same pixel localization uncertainty can cause much larger depth uncertainty. A smooth disparity map is not necessarily a reliable physical measurement.

**Model and scale** `[DERIVATION]`: Assume undistorted, horizontally rectified images, common horizontal focal length $f$ (pixels), common horizontal principal point, known baseline $B$ (meters), and correct correspondences of a static 3D point. Subtracting $u_R=f(X-B)/Z+c_x$ from $u_L=fX/Z+c_x$ gives positive disparity $d=u_L-u_R$:

$$d=\frac{fB}{Z},\qquad Z=\frac{fB}{d}.$$

With unequal rectified principal points, subtract their offset or use the correct reprojection matrix rather than this simplified formula. $Z$ is optical-axis depth, not arbitrary Euclidean range. If $B$ is unknown, scaling both $B$ and $Z$ by the same factor leaves $d$ unchanged: disparity alone does not identify absolute metric scale. Known $f,B$ and $d>0$ uniquely determine depth in the ideal model, but repetitive texture, occlusion and low disparity can cause mismatches or ill-conditioned estimates. Pure rotation (no translational baseline) cannot recover depth by this triangulation.

**Uncertainty propagation** `[DERIVATION]`: Let $\mathbf{q}=(f,B,d)^\top$ have covariance $\boldsymbol{\Sigma}_q$. First-order Taylor approximation gives

$$\mathbf{g}=\left(\frac{B}{d},\frac{f}{d},-\frac{fB}{d^2}\right),\qquad u_Z^2\approx\mathbf{g}\boldsymbol{\Sigma}_q\mathbf{g}^\top.$$

Here $u_Z$ is combined standard depth uncertainty. If the three input errors are uncorrelated and the estimate is away from the singularity $d=0$, then

$$\frac{u_Z^2}{Z^2}\approx\frac{u_f^2}{f^2}+\frac{u_B^2}{B^2}+\frac{u_d^2}{d^2}.$$

For disparity uncertainty alone, $u_Z\approx Z^2u_d/(fB)$. With illustrative $f=800$ px, $B=0.2$ m and $u_d=0.5$ px, depths of $Z=10$ m and $Z=20$ m correspond to disparities of 16 px and 8 px, and first-order standard depth uncertainties of 0.3125 m and 1.25 m, respectively. This is an analytic example, not a sensor measurement, error bound or confidence interval. Near zero disparity, mismatches, multimodality and occlusion can invalidate linearization or a single Gaussian approximation; confidence scores or disparity clipping cannot remove physical uncertainty. Shared calibration errors can correlate point measurements, so independence must not be assumed unconditionally.

**Research and implementation boundary** `[DESIGN_DECISION]`: Define the measurand, reference frame, units, tolerance and usable range first; record calibration, matching, visibility and reference measurement uncertainty. Left-right consistency, reprojection residuals or same-source SGM disparity can support internal diagnosis or method comparison but are not independent metric ground truth. Road-surface estimation is not a substitute for detached-object height truth. Evaluate missing predictions, mismatches, calibration bias and valid coverage separately using a task-appropriate reference with characterized errors. Depth confidence or mean pixel error cannot directly establish downstream geometric safety.

Sources checked 2026-12-09: ideal stereo relation in the [OpenCV 3.4.11 official tutorial](https://docs.opencv.org/3.4.11/dd/d53/tutorial_py_depthmap.html) and first-order covariance propagation in [NIST TN 1297 Appendix A](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty). Foundational/methodological knowledge, not a claim about current model capabilities, experimental performance or research novelty.

### 6. Task Point & Normal Perturbation Jacobians

`[DERIVATION]` Fix $T=(R,t)$ mapping object to reference coordinates, with object-fixed point $p$ and oriented unit normal $n$, $q=Rp+t,\ m=Rn$. Define $[a]_\times b=a\times b$ and increment $\xi=(\rho,\phi)$ (translation, rotation in radians), $\xi^\wedge=\begin{bmatrix}[\phi]_\times&\rho\\0&0\end{bmatrix}$. Left perturbation $T'=\exp(\xi_L^\wedge)T$ is in the reference frame; right perturbation $T'=T\exp(\xi_R^\wedge)$ is in the object frame. From $\exp(\xi^\wedge)\simeq I+\xi^\wedge$,

$$J_{q,L}=[I,-[q]_\times],\quad J_{q,R}=[R,-R[p]_\times],$$
$$J_{m,L}=[0,-[m]_\times],\quad J_{m,R}=[0,-R[n]_\times].$$

$\xi_L=\operatorname{Ad}_T\xi_R$, $\operatorname{Ad}_T=\begin{bmatrix}R &[t]_\times R\\0&R\end{bmatrix}$, hence $J_R=J_L\operatorname{Ad}_T$. Uncertain points/normals require their own derivatives and cross-covariances. For oriented unit normals, angle error is $\arccos(\operatorname{clip}(\hat m^Tm,-1,1))$; use absolute dot product only for genuinely sign-invariant tasks. Local first-order approximations are not global error bounds. Source: Solà, Deray & Atchuthan, [A micro Lie theory for state estimation in robotics](https://arxiv.org/abs/1812.01537), Appendix D (169),(175),(181)–(183), original text and page images checked 2026-12-15; right point and adjoint follow the source, left point and normal expressions follow by direct expansion.

### 7. Object Symmetry & Task Equivalence

`[DERIVATION]` Rigid symmetry $S\mathcal P=\mathcal P$ implies surface sets $T\mathcal P=TS\mathcal P$, but task quantity $g(T)$ need not equal $g(TS)$. Shape symmetry, observational indistinguishability and task equivalence are distinct; define the latter by identical task quantities or an explicit invariant group (see LIB-101). Example: a cylinder of radius $r$ rotated by $\pi$ about its axis retains its surface set; designated material point $(r,0,0)$ moves $2r$ and its oriented radial normal reverses. Include markers, machining holes and grasp targets in the actual task model. Proximity within tolerance need not be transitive: e.g. $0,0.8\tau,1.6\tau$ for $\tau>0$.

`[LITERATURE_RESULT]` [BOP official evaluation methodology](https://bop.felk.cvut.cz/tasks/) distinguishes VSD (visible surface discrepancy), MSSD (maximum symmetry-aware surface distance) and MSPD (maximum symmetry-aware projection distance), for pose evaluation with specified annotations, symmetry sets and thresholds. These scores are not a substitute for metric truth of a designated machining point/normal or actual process acceptance. Official tasks page checked 2026-12-15.

### 8. Shared Reference & Absolute Metric Error

`[DERIVATION]` In common coordinates, units and linearization convention, the covariance of $d=\hat q-q_{\rm ref}$ is

$$\Sigma_d=\Sigma_{\hat q}+\Sigma_{\rm ref}-C-C^T,\quad C=\operatorname{Cov}(\hat q,q_{\rm ref}).$$

The first-order shared contribution of calibration parameter $c$ is $(J_{\hat q,c}-J_{{\rm ref},c})\Sigma_c(J_{\hat q,c}-J_{{\rm ref},c})^T$; other correlated errors require full joint covariance, not an arbitrary $C=0$. Example: $\hat q=q_*+b+e_1,\ q_{\rm ref}=q_*+b+e_2$: common bias $b$ cancels in the difference, but both may deviate from truth. If $\hat{\mathcal P}=\mathcal P+t$, optimal rigid alignment can yield zero residual while corresponding points retain absolute error $\|t\|$. Report fixed-reference designated point/normal errors separately from permitted post-alignment shape errors.

`[SAFETY_BOUND]` Following [NIST metrological traceability policy](https://www.nist.gov/calibrations/traceability) and LIB-801, document measurand, independent or correlated reference, calibration chain, uncertainty, task tolerance and decision rule. Traceability does not automatically guarantee sufficient accuracy; fixed bias must be estimated or bounded separately. Do not label derivations, simulations or registration residuals as measured machining accuracy. Original policy checked 2026-12-15.


---

## 3. Systems & Hardware Alignment

1. **Frustum Near-Plane Guard & Cheirality Constraint**: Near-zero or negative camera depth can make perspective division unstable or invalid. Choose a positive near plane in the actual coordinate units and scene scale (0.2 is an illustrative default, not a universal metric bound); cull invalid points or use a numerical clamp plus validity mask. Do not interpret clamped invalid points as measurements. Large covariance, overflow and GPU workload depend on implementation; no fixed FPS consequence follows. In nondegenerate calibrated geometry, positive depth in both cameras helps disambiguate essential-matrix poses; noisy, pure-rotation or weak-baseline geometry may not support a reliable choice.
2. **Warp-Parallel $3 \times 3$ Block Inversion**: In GPU Bundle Adjustment, $\mathbf{V}^{-1}$ is computed by assigning one CUDA thread per 3D landmark to invert its $3 \times 3$ symmetric positive-definite block $\mathbf{V}_j$ directly in registers via closed-form cofactors, avoiding cuSOLVER kernel launch overhead and warp divergence `[DESIGN_DECISION]`.

---

## 4. Production PyTorch Implementation: Pinhole Jacobian & Hartley Normalized 8-Point Engine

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
    Projects 3D world points to 2D pixel coordinates and computes the local affine
    perspective Jacobian J required by 3D Gaussian Splatting (LIB-504).
    """
    assert points_w.dim() == 2 and points_w.shape[1] == 3
    assert R.shape == (3, 3) and t.shape == (3,) and K.shape == (3, 3)
    orth_err = torch.norm(R.T @ R - torch.eye(3, device=R.device, dtype=R.dtype))
    assert orth_err < 1e-4 and torch.det(R) > 0.0, f"Invalid rotation matrix R: {orth_err}"

    points_c = points_w @ R.T + t.unsqueeze(0)  # (N, 3)
    Xc, Yc, Zc = points_c[:, 0], points_c[:, 1], points_c[:, 2]

    # RULE-502-02: Enforce frustum near-plane guard to prevent 1/Zc^2 overflow
    valid_mask = Zc > z_near
    Zc_safe = torch.clamp(Zc, min=z_near)
    inv_z = 1.0 / Zc_safe
    inv_z2 = inv_z * inv_z

    fx, fy = K[0, 0], K[1, 1]
    cx, cy = K[0, 2], K[1, 2]

    uv = torch.stack([fx * Xc * inv_z + cx, fy * Yc * inv_z + cy], dim=-1)

    zeros = torch.zeros_like(Xc)
    J_row0 = torch.stack([fx * inv_z, zeros, -fx * Xc * inv_z2], dim=-1)
    J_row1 = torch.stack([zeros, fy * inv_z, -fy * Yc * inv_z2], dim=-1)
    J = torch.stack([J_row0, J_row1], dim=1)  # (N, 2, 3)

    assert torch.isfinite(uv).all() and torch.isfinite(J).all()
    return uv, J, valid_mask


def hartley_isotropic_normalize(uv: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
    """
    RULE-502-01: Hartley (TPAMI 1997) isotropic coordinate normalization:
    zero-centers centroid and scales mean distance from origin to sqrt(2).
    """
    assert uv.dim() == 2 and uv.shape[1] == 2 and uv.shape[0] >= 8
    centroid = uv.mean(dim=0)
    shifted = uv - centroid.unsqueeze(0)
    mean_dist = torch.norm(shifted, dim=-1).mean()
    scale = (2.0 ** 0.5) / torch.clamp(mean_dist, min=1e-8)

    T = torch.eye(3, device=uv.device, dtype=uv.dtype)
    T[0, 0] = scale
    T[1, 1] = scale
    T[0, 2] = -scale * centroid[0]
    T[1, 2] = -scale * centroid[1]

    ones = torch.ones((uv.shape[0], 1), device=uv.device, dtype=uv.dtype)
    uv_hom = torch.cat([uv, ones], dim=-1)
    return uv_hom @ T.T, T


def estimate_fundamental_matrix_8point(
    uv1: torch.Tensor,
    uv2: torch.Tensor,
) -> Tuple[torch.Tensor, Dict[str, float]]:
    """
    Computes Fundamental Matrix F via Hartley Normalized 8-Point Algorithm
    with Eckart-Young Rank-2 SVD projection (det(F) = 0).
    """
    assert uv1.shape == uv2.shape and uv1.shape[0] >= 8
    x1, T1 = hartley_isotropic_normalize(uv1)
    x2, T2 = hartley_isotropic_normalize(uv2)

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

    # Full Vh is required for the null direction of an 8x9 matrix.
    _, S_A, Vh_A = torch.linalg.svd(A, full_matrices=(A.shape[0] < A.shape[1]))
    sigma8 = S_A[7]
    tol = torch.finfo(A.dtype).eps * max(A.shape) * S_A[0]
    if sigma8 <= tol:
        raise ValueError("Degenerate eight-point design matrix: effective rank below 8")
    # Squared identifiable-subspace conditioning diagnostic.
    cond_number = float((S_A[0] / sigma8).item() ** 2)
    F_norm_raw = Vh_A[-1].reshape(3, 3)

    # RULE-502-01: Enforce Rank-2 manifold constraint (sigma_3 = 0)
    U_f, S_f, Vh_f = torch.linalg.svd(F_norm_raw)
    if S_f[1] <= torch.finfo(F_norm_raw.dtype).eps * 3 * S_f[0]:
        raise ValueError("Degenerate fundamental matrix: rank below 2")
    S_f_rank2 = torch.stack([S_f[0], S_f[1], torch.zeros_like(S_f[2])])
    F_norm = U_f @ torch.diag(S_f_rank2) @ Vh_f

    F_mat = T2.T @ F_norm @ T1
    F_mat = F_mat / torch.clamp(torch.norm(F_mat), min=1e-12)

    ones = torch.ones((uv1.shape[0], 1), device=uv1.device, dtype=uv1.dtype)
    p1 = torch.cat([uv1, ones], dim=-1)
    p2 = torch.cat([uv2, ones], dim=-1)
    algebraic_err = torch.abs((p2 * (p1 @ F_mat.T)).sum(dim=-1)).mean().item()

    return F_mat, {
        "normalized_cond_kappa": cond_number,
        "mean_epipolar_residual": float(algebraic_err),
        "det_F": float(torch.det(F_mat).item()),
    }
```

---

## 5. Agent Invariants & Decision Protocols

### [RULE-502-01] Hartley Isotropic Pre-Normalization & Rank-2 Manifold Invariant
- **Contract Level**: `CRITICAL_INVARIANT`
- **Specification**: For pixel-coordinate DLT, apply Hartley normalization. For $\mathbf F$, check effective rank, retain the full right basis for an $8\times9$ system, enforce rank two and denormalize $\mathbf F=\mathbf T_2^\top\hat{\mathbf F}\mathbf T_1$. For homography use its own DLT and $\mathbf H=\mathbf T_2^{-1}\hat{\mathbf H}\mathbf T_1$; never apply the fundamental-matrix rank-two constraint to a homography.
- **Violation Consequence**: Unnormalized data may be poorly conditioned; exact amplification depends on the sample. Normalization cannot repair degenerate geometry. Reject non-identifiable estimates.

### [RULE-502-02] Cheirality Positive-Depth & Near-Plane Guard Invariant
- **Contract Level**: `CRITICAL_INVARIANT`
- **Specification**: Before perspective division, enforce a positive near plane in actual coordinate units and a validity mask $Z_c>z_{\mathrm{near}}>0$; 0.2 is an illustrative default. Exclude invalid points rather than treating a clamp as physical data. Pose recovery from $\mathbf E$ must check cheirality and adequate nondegenerate support.
- **Violation Consequence**: Unprotected near-zero division risks unstable projections, covariance or gradients; this guard is not a universal GPU or geometry-error guarantee.

### [RULE-502-03] Bundle Adjustment Schur Complement Directive
- **Contract Level**: `STRATEGIC_DIRECTIVE`
- **Specification**: Non-linear least-squares Bundle Adjustment over $M$ cameras and $N$ 3D landmarks ($N \gg M$) MUST exploit the $3 \times 3$ block-diagonal sparsity of the landmark Hessian $\mathbf{V}$ via the Schur complement $(\mathbf{U} - \mathbf{W}\mathbf{V}^{-1}\mathbf{W}^\top)\Delta\mathbf{c} = \mathbf{e}_c - \mathbf{W}\mathbf{V}^{-1}\mathbf{e}_p$, rather than invoking dense $\mathcal{O}((6M + 3N)^3)$ Cholesky factorization.

---

## 6. Canonical & Peer-Reviewed References

1. **Hartley, R., & Zisserman, A.** (2004). *Multiple View Geometry in Computer Vision* (2nd ed.). Cambridge University Press.
2. **Hartley, R. I.** (1997). "In Defense of the Eight-Point Algorithm." *IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI)*, 19(6), 580–593. DOI: [10.1109/34.601246](https://doi.org/10.1109/34.601246).
3. **Longuet-Higgins, H. C.** (1981). "A computer algorithm for reconstructing a scene from two projections." *Nature*, 293(5828), 133–135. DOI: [10.1038/293133a0](https://doi.org/10.1038/293133a0).
4. **Schönberger, J. L., & Frahm, J.-M.** (2016). "Structure-from-Motion Revisited." *IEEE Conference on Computer Vision and Pattern Recognition (CVPR 2016)*, pp. 4104–4113. DOI: [10.1109/CVPR.2016.445](https://doi.org/10.1109/CVPR.2016.445).
5. **Triggs, B., McLauchlan, P. F., Hartley, R. I., & Fitzgibbon, A. W.** (1999). "Bundle Adjustment — A Modern Synthesis." *International Workshop on Vision Algorithms (ICCV 1999)*, LNCS vol. 1883, pp. 298–372. DOI: [10.1007/3-540-44480-7_21](https://doi.org/10.1007/3-540-44480-7_21).
6. **Zwicker, M., Pfister, H., Van Baar, J., & Gross, M.** (2002). "EWA Splatting." *IEEE Transactions on Visualization and Computer Graphics (TVCG)*, 8(3), 223–238. DOI: [10.1109/TVCG.2002.1021576](https://doi.org/10.1109/TVCG.2002.1021576).
