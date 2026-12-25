---
call_number: LIB-301
status: source-verified
invariants_count: 4
title: Dataset Bias, Domain Shift & Spatial Penalties (Agent Edition)
module: ML-Statistical-Foundations
category: Theory-Perception
audience:
  - Autonomous-Agent
  - Graduate-PhD
  - Senior-ML-Engineer
math_foundations:
  - Covariate Shift vs Concept Drift
  - Maximum Mean Discrepancy (MMD) & Wasserstein Distance
  - Morphological Dataset Bias & Out-of-Distribution (OOD) Bounds
hardware_target:
  - Edge Embedded & Production Servers
created: 2026-09-17
author: Luke
tags:
  - dataset-bias
  - domain-shift
  - covariate-shift
  - spatial-penalties
  - ood-generalization
prerequisites:
  - "[[LIB-101 Linear Algebra & High-Dimensional Geometry (Agent EN)]]"
  - "[[LIB-102 Probability, Information Theory & Variational Inference (Agent EN)]]"
  - "[[LIB-104 Convex Optimization & Gradient Descent (Agent EN)]]"
successors:
  - "[[LIB-401 DNN Spatial Limits & CNN Inductive Bias (Agent EN)]]"
  - "[[LIB-801 Model Calibration & Uncertainty Estimation (Agent EN)]]"
---

> 🌐 **Language / 語言**: [🇹🇼 繁體中文 (Traditional Chinese)](../../03_%E6%A9%9F%E5%99%A8%E5%AD%B8%E7%BF%92%E8%88%87%E7%B5%B1%E8%A8%88%E5%AD%B8%E7%BF%92%E5%8E%9F%E7%90%86/LIB-301%20%E8%B3%87%E6%96%99%E5%88%86%E4%BD%88%E5%81%8F%E5%B7%AE%E3%80%81%E9%A0%98%E5%9F%9F%E6%BC%82%E7%A7%BB%E8%88%87%E7%A9%BA%E9%96%93%E6%AC%8A%E9%87%8D%E6%87%B2%E7%BD%B0%E5%B9%BE%E4%BD%95%20%28Dataset%20Bias%2C%20Domain%20Shift%20%26%20Spatial%20Penalties%29.md) | 🇺🇸 **English (AI Agent & Research Edition)**

# Dataset Bias, Domain Shift & Spatial Penalties in Neural Perception

## Conceptual Coordinates & Topological Navigation
- **Prerequisites**: [[LIB-101 Linear Algebra & High-Dimensional Geometry (Agent EN)]], [[LIB-102 Probability, Information Theory & Variational Inference (Agent EN)]], [[LIB-104 Convex Optimization & Gradient Descent (Agent EN)]].
- **Successors**: [[LIB-401 DNN Spatial Limits & CNN Inductive Bias (Agent EN)]], [[LIB-801 Model Calibration & Uncertainty Estimation (Agent EN)]].

## 1. Conceptual Mental Model

Models do not fail because deep learning is flawed; models fail because the **empirical training distribution $P_{\text{train}}(X)$ does not equal the production inference distribution $P_{\text{test}}(X)$**. In handwritten digit recognition, the benchmark MNIST dataset reflects historical sampling from NIST Special Database 1 (Census Bureau employees) and Special Database 3 (high school students) `[LITERATURE_RESULT]`, where the digit "7" is predominantly written with a pronounced slant ($\sim 60^\circ$) or continental European crossbar. When presented with upright, uncrossed handwritten "7"s (common in digital ink and standard upright penmanship), models trained without geometric augmentation suffer severe covariate shift, falsely misclassifying "7" into the negative spatial weight regions of "7" and triggering false predictions as "8" or "1" with high uncalibrated confidence.

---

## 2. Mathematical Formalization

### 1. Covariate Shift vs Concept Shift `[FACT]`

Decreasing training loss $\hat{R}(f)$ only means fitting the training sample better; it does not imply better generalization — an over-capacity model can memorize noise ($\hat{R} \to 0$) while target-domain error rises. Generalization must be measured on held-out data aligned with the deployment distribution.
Let $(X, Y) \sim P(X, Y) = P(Y|X) P(X)$.
- **Covariate Shift**: The marginal input distribution drifts, while the underlying conditional label mapping remains invariant:
  $$P_{\text{train}}(X) \neq P_{\text{test}}(X), \quad P_{\text{train}}(Y|X) = P_{\text{test}}(Y|X)$$
- **Concept Shift**: The conditional decision boundary itself changes:
  $$P_{\text{train}}(Y|X) \neq P_{\text{test}}(Y|X)$$
  In Large Language Models, extreme asymmetry in pretraining corpus proportions across linguistic/cultural domains (e.g., Simplified vs. Traditional Chinese corpus density $P_{\text{train}}(\mathcal{D}_{\text{SC}}) \gg P_{\text{train}}(\mathcal{D}_{\text{TC}})$) embeds persistent conceptual priors and lexical framing into $P_\theta(Y|X)$ that post-hoc refusal abliteration (e.g., R1-1776) cannot erase `[FACT]` `[HEURISTIC]`.

### 2. Measuring Distribution Divergence: Maximum Mean Discrepancy (MMD) `[DERIVATION]`
In a Reproducing Kernel Hilbert Space (RKHS) $\mathcal{H}$ associated with kernel $k(\cdot, \cdot)$:
$$\text{MMD}^2(\mathcal{H}, P, Q) = \left\| \mathbb{E}_{X \sim P}[\phi(X)] - \mathbb{E}_{Y \sim Q}[\phi(Y)] \right\|_{\mathcal{H}}^2$$
Empirical estimator with $m$ source and $n$ target samples:
$$\text{MMD}_u^2 = \frac{1}{m(m-1)} \sum_{i=1}^m \sum_{j \neq i}^m k(x_i, x_j) + \frac{1}{n(n-1)} \sum_{i=1}^n \sum_{j \neq i}^n k(y_i, y_j) - \frac{2}{mn} \sum_{i=1}^m \sum_{j=1}^n k(x_i, y_j)$$

### 3. Spatial Weight Penalties & Loss Geometry
Standard cross-entropy treats all misclassifications symmetrically. When evaluating morphological domain shifts (such as distinguishing vertical uncrossed "7" from "1" or "8"), we incorporate a **Spatial Discriminative Penalty** $\Omega(x)$ based on the presence/absence of horizontal top strokes:
$$\mathcal{L}_{\text{total}}(x, y) = \mathcal{L}_{\text{CE}}(f(x), y) + \lambda \cdot \Omega_{\text{spatial}}(x, f(x))$$
where:
$$\Omega_{\text{spatial}}(x, \hat{y}) = \mathbb{I}(\hat{y} = 1 \land y = 7) \cdot \left\| \nabla_x \text{TopStroke}(x) \right\|_2^2$$

### 4. Network Depth Capacity, $L_1 / L_2$ Weight Decay & `EarlyStopping` Rollback Mechanics `[DERIVATION]` `[FACT]` `[SAFETY_BOUND]`
1. **Depth Capacity vs. Decision Boundary Curvature**: Increasing ReLU network depth ($L = 2 \to 6$) exponentially increases piecewise-linear partitioning regions, causing unregularized deep models to carve high-curvature decision pockets around noisy training outliers (e.g., on 2D Moons manifolds).
2. **$L_2$ Proportional Weight Contraction vs. $L_1$ Subgradient Sparsity** `[DERIVATION]`:
    - Ordinary SGD on $\tilde{J}(W)=J(W)+\frac{\alpha}{2}\|W\|_2^2$ yields $W_{t+1}=(1-\eta\alpha)W_t-\eta\nabla J(W_t)$. With $0<\eta\alpha<1$, the penalty contributes proportional contraction; decision-boundary smoothing is not guaranteed, and this is not generally decoupled weight decay for adaptive optimizers. The earlier $10^{-5}$ to $10^{-2}$ and $0.1$ values are illustrative, not universal bounds; select by scale, normalization, optimizer and validation data.
    - Ordinary subgradient descent for $J(W)+\alpha\|W\|_1$ can overshoot zero and does not guarantee exact zeros. For differentiable $J$, proximal gradient takes $v=W_t-\eta\nabla J(W_t)$, then elementwise $W_{t+1}=\operatorname{sign}(v)\max(|v|-\eta\alpha,0)$ (soft thresholding), setting components with $|v|\le\eta\alpha$ exactly to zero. See Parikh & Boyd (2014), [Proximal Algorithms](https://stanford.edu/~boyd/papers/prox_algs.html). This does not guarantee global optima for nonconvex models.
3. **Inverted Dropout & `EarlyStopping(restore_best_weights=True)` Guardrail** `[SAFETY_BOUND]`:
   Inverted Dropout scales active training units by $\frac{1}{1-p}$ to break feature co-adaptation while preserving test-time expectation. When training with `EarlyStopping(patience=P)`, terminating at epoch $t^* + P$ without state rollback retains weights that have overfitted for $P$ epochs past optimal validation epoch $t^*$; pipelines MUST enforce `restore_best_weights=True`.

### 5. Estimand, Independent Reference & Evaluation Validity

`[FACT]` Define the estimand, population, units, spatial/temporal scope, and annotation policy before choosing metrics. Olofsson et al. (2014) distinguish sampling, reference interpretation, and statistical analysis for land-change assessment, accounting for reference errors and estimating area and uncertainty using an appropriate sampling design. Dataset annotations are not automatically physical truth.

`[DERIVATION]` Let $Y$ be the true target, $R=Y+e_r$ an available reference (scalar additive model with matching units), and $M=Y+e_m$ the model estimate. Then

$$\mathbb E[(M-R)^2]=\mathbb E[e_m^2]+\mathbb E[e_r^2]-2\mathbb E[e_me_r].$$

Shared systematic errors can make the discrepancy zero while both estimates miss the target. If $e_m=e_r=2$ mm, model-to-reference RMSE is zero but model-to-target RMSE is 2 mm. This is an analytic counterexample, not an experiment. Other models or same-sensor repeats do not automatically supply independent references. Independence here is a research-design requirement to control shared errors and circular validation, not a claim that all residuals are statistically independent.

`[SAFETY_BOUND]` Distinguish image-discernible annotation-eligible counts, physical inventory, area, and dimensions. Align annotation policy, occlusion, timing, calibration, and reference uncertainty with the target. Split data by appropriate independent scenes, objects, sessions, or parts; avoid overlapping patches, views of the same object, and repeated measurements across training/calibration/test. Respect cluster sampling instead of treating all pixels as independent. Separate targeted review from population inference (LIB-102); report omissions, false detections, subgroup performance, intervals, and cost on fixed evaluation support.

Source: Olofsson et al. (2014), DOI [10.1016/j.rse.2014.02.015](https://doi.org/10.1016/j.rse.2014.02.015) (author-affiliated SUNY abstract checked 2026-12-09; publisher full text not accessed). The equation is a direct algebraic expansion.

### 6. Representation Loss & Fixed-Group Error Floor

`[DERIVATION]` For a fixed set of $N>0$ original points or pixels with reference classes, partition them into disjoint exhaustive nonempty groups $v$, with exactly one output label $\hat c_v$ per group. Let $n_{vc}$ count reference class $c$ within group $v$. Pointwise zero-one error decomposes as

$$E=1-\frac{\sum_v\max_c n_{vc}}{N}+\frac{\sum_v(\max_c n_{vc}-n_{v,\hat c_v})}{N}.$$

The first term is the oracle minimum error imposed by this fixed one-label mapping; the second is excess prediction error relative to that oracle. Both are nonnegative. In a group with three A and one B, predicting A still errs on 1/4; predicting B errs on 3/4, including excess 2/4. This is a direct counting identity for a fixed partition.

`[SAFETY_BOUND]` The floor applies only to the specified hard mapping, complete reference, one-label-per-group output, and zero-one error. It is not an mIoU bound or a universal limit of neural or voxel architectures. If a decoder uses original positions, overlap, multiple views, or voting to emit distinct pointwise labels, model its actual final mapping. The oracle uses reference labels for predeclared diagnostics only; never tune representatives or parameters on test truth then claim independent evaluation. For raw point IDs, representative selection, permutation sensitivity, and native inference, control support, weights, and evaluation units; report repeated seeds, latency, memory, and mature baselines. Order sensitivity is not an observed physical failure.

Source: direct mathematical derivation from finite groups and zero-one loss, not a new algorithm or scientific experiment; applicable to point-cloud representatives, image blocks, and other many-to-one output mappings.

### 7. Label Mapping & Common Evaluation Support

`[DERIVATION]` Define stable original sample/point IDs, reference labels $y_i$, predictions $\hat y_i$, predeclared native-to-common class mapping $m$, and valid evaluation index set $V$. For common class $c$, on fixed $V$ let $C_{ab}=\sum_{i\in V}\mathbf1[m(y_i)=a,\ m(\hat y_i)=b]$ (use explicit separate reference and prediction mappings if their taxonomies differ). Then

$$\operatorname{IoU}_c=\frac{C_{cc}}{\sum_b C_{cb}+\sum_a C_{ac}-C_{cc}}.$$

Macro averaging over the predeclared class set gives mIoU; an empty union makes the metric undefined, requiring disclosure of the exclusion or assigned-value convention. See [scikit-learn Jaccard score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.jaccard_score.html) for metric and averaging definitions (checked 2026-12-10). Never silently discard unknown classes, missing predictions or unmapped predictions. For valid references without an output, retain an explicit abstention/unknown prediction column and report coverage; count the corresponding class false negatives and report abstention costs under the task protocol.

`[DERIVATION]` Example: ten valid original points contain two fine-class A and eight B; a model predicts B everywhere. Full two-class mIoU is $(0+8/10)/2=0.4$. Removing A reference points and evaluating B alone gives IoU 1; merging A and B into one common class also gives IoU 1. Outputs are unchanged but the estimand differs, so neither difference establishes model improvement. A one-vs-rest IoU for A must retain false positives from other valid classes, not calculate IoU only on the true-A subset.

`[SAFETY_BOUND]` Before cross-sensor or cross-dataset comparison, fix class semantics, native/common ID mappings, ignore policy, valid support and denominator. Distinguish native all-class evaluation from shared-subset evaluation. Shared-class scores cannot establish performance on excluded classes. Separate input selection, native internal representation and output assignment, tracing lost, duplicate and unpredicted points by original ID; do not equate postprocessed counts with raw counts. Split and quantify uncertainty at appropriate independent scene/specimen/session units, not patches, views or lighting configurations of the same original item.

### 8. Record, Entity & Linkage Population Contract

`[DESIGN_DECISION]` Define entity IDs, survey-event IDs, scene/sampling units, original record IDs, annotation policy and prediction IDs first. One entity may generate several views or observations; one image may contain several entities. Record counts are not entity counts. Preserve literal and normalized fields, source, time, coordinate system/uncertainty, independent field versus image-derived annotation provenance, candidate links and ambiguity. Do not infer identity solely from close timestamps, filenames or nearest coordinates. For moving entities, distinguish instantaneous inventory from event counts or distinct individuals over an interval and check closure assumptions (LIB-102).

`[DERIVATION]` Fix the auditable reference entity set and eligible predictions, then establish one-to-one primary matches using predeclared spatial, temporal and class criteria. Let $M$ count matched entities, $U$ unmatched reference entities, $D$ extra duplicate predictions of matched entities, and $F$ other confirmed non-target predictions. Under complete adjudication, no other categories and identical count units, $\hat C=M+D+F$ and $C_{\rm ref}=M+U$, hence $\hat C-C_{\rm ref}=D+F-U$. Example: $M=70,U=30,D=20,F=10$ yields two totals of 100 despite 30 misses and 30 excess predictions. Equal totals do not prove correct entity-level identification. Report ambiguous and unknown references separately, not forced into these four categories.

`[SAFETY_BOUND]` The identity concerns only adjudicated valid reference support, not invisible entities. Retain field-only, image-derived, placed-control and unknown provenance categories. For overlapping patches/views establish unique entity allocation or use an appropriate multiplicity sampling design. Unknown links and nonresponse can change population support; inverse-probability weights do not automatically correct them. Report frame coverage, matching policy, duplicates, misses, false positives and unknown counts. Evaluate image-record totals, visible unique-entity totals and physical population totals separately. See LIB-102 for estimation, LIB-503 for detection and LIB-801 for unknown-stratum risk bounds. This is a definition and algebraic derivation, not a dataset experiment.



---

## 3. Production Domain Adaptation Contract

```python
import torch
import torch.nn as nn

def compute_mmd_loss(source_features: torch.Tensor, target_features: torch.Tensor, kernel_mul: float = 2.0, kernel_num: int = 5) -> torch.Tensor:
    """
    Computes multi-scale Gaussian RBF Maximum Mean Discrepancy (MMD) loss
    between source domain features and unlabelled target domain features.
    """
    n_samples = int(source_features.size()[0])
    total = torch.cat([source_features, target_features], dim=0)
    
    # Pairwise L2 squared distance matrix
    total0 = total.unsqueeze(0).expand(total.size(0), total.size(0), total.size(1))
    total1 = total.unsqueeze(1).expand(total.size(0), total.size(0), total.size(1))
    l2_distance = ((total0 - total1) ** 2).sum(2)
    
    # Bandwidth heuristic
    bandwidth = torch.sum(l2_distance.data) / (total.size(0) ** 2 - total.size(0))
    bandwidth /= kernel_mul ** (kernel_num // 2)
    bandwidth_list = [bandwidth * (kernel_mul ** i) for i in range(kernel_num)]
    
    # Multi-kernel sum
    kernel_val = [torch.exp(-l2_distance / bw) for bw in bandwidth_list]
    XX = sum(kernel_val)[:n_samples, :n_samples]
    YY = sum(kernel_val)[n_samples:, n_samples:]
    XY = sum(kernel_val)[:n_samples, n_samples:]
    
    loss = torch.mean(XX) + torch.mean(YY) - 2 * torch.mean(XY)
    return loss
```

---

## 4. Agent Invariants & Decision Protocols

### [RULE-301-01] Covariate Shift & OOD Reconstruction Guardrail
- **Contract Level**: `CRITICAL_INVARIANT`
- **Specification**: For a calibrated pipeline with fixed preprocessing and reconstruction-error definition, monitor peak softmax $p_{\max}=\max_k P(y=k|x)$ and auxiliary autoencoder MSE. The existing case's illustrative trigger $p_{\max}>0.95$ and $\mathrm{MSE}(x,\hat{x})>0.08$ is not universal; choose thresholds on independent calibration data under a risk budget and measure misses, false alarms and deployment shift. [Hendrycks & Gimpel (2017)](https://arxiv.org/abs/1610.02136) support maximum softmax as an empirical baseline, not this fixed joint threshold. Triggered cases MUST be rejected or reviewed.
- **Violation Consequence**: A warning is not proof of shortcut learning, covariate shift or misclassification; absence of warning is not safety. Population shift and failure mechanisms require representative data and separate evidence.

### [RULE-301-02] Center of Mass Alignment Safeguard
- **Contract Level**: `BOUNDARY_GUARD`
- **Specification**: All isolated character/digit inputs MUST undergo center of mass (CoM) alignment via spatial moments (`LIB-501`) before entering feature extractors, positioning the pixel intensity centroid at $(13.5, 13.5)$ with residual tolerance $|\bar{x}_{\text{aligned}} - 13.5| \le 0.5\text{ px}$.
- **Violation Consequence**: Geometric bounding box center positioning leaves mass centroids eccentric, causing strokes to collide with spatial negative-weight hyperplanes.

### [RULE-301-03] Data Augmentation & Mass Preservation Invariant
- **Contract Level**: `OPTIMIZATION_HEURISTIC`
- **Specification**: Training pipelines exposed to morphological shifts MUST incorporate geometric augmentations (affine rotations $\theta \in [-15^\circ, +15^\circ]$, shear $\in [-10^\circ, +10^\circ]$, translations $\pm 8\%$) while preserving $\ge 90\%$ foreground ink mass within the central receptive zone.
- **Violation Consequence**: Omitting geometric augmentation causes coordinate memorization, while unbounded transforms truncate essential topological strokes.

### [RULE-301-04] Regularization Capacity & EarlyStopping Rollback Invariant
- **Contract Level**: `QUALITY_BOUND`
- **Specification**: Multi-layer networks ($L \ge 3$) trained on finite or noisy datasets MUST pair bounded weight decay ($\alpha \in [10^{-5}, 10^{-2}]$) and Inverted Dropout ($p \in [0.2, 0.5]$) with validation `EarlyStopping` configured with `restore_best_weights=True` (or explicit reload of the optimal epoch $t^* = \arg\min_t \mathcal{L}_{\text{val}}(t)$ checkpoint). Exporting terminal epoch $t^* + P$ weights after patience expiration is STRICTLY PROHIBITED.
- **Violation Consequence**: Leaving `restore_best_weights=False` exports parameters degraded by $P$ consecutive epochs of validation overfitting.

---

## 5. Canonical & Peer-Reviewed References

1. **Shimodaira, H.** (2000). "Improving predictive inference under covariate shift by weighting the log-likelihood function." *Journal of Statistical Planning and Inference*, 90(2), 227–244. DOI: [10.1016/S0378-3758(00)00115-4](https://doi.org/10.1016/S0378-3758(00)00115-4).
2. **Torralba, A., & Efros, A. A.** (2011). "Unbiased look at dataset bias." *IEEE Conference on Computer Vision and Pattern Recognition (CVPR 2011)*, pp. 1521–1528. DOI: [10.1109/CVPR.2011.5995347](https://doi.org/10.1109/CVPR.2011.5995347).
3. **Geirhos, R., Jacobsen, J. H., Michaelis, C., Zemel, R., Brendel, W., Bethge, M., & Wichmann, F. A.** (2020). "Shortcut learning in deep neural networks." *Nature Machine Intelligence*, 2(11), 665–673. DOI: [10.1038/s42256-020-00257-z](https://doi.org/10.1038/s42256-020-00257-z).
