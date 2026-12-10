---
call_number: LIB-801
status: source-verified
invariants_count: 3
title: Model Calibration, Uncertainty Estimation & Overconfidence (Agent Edition)
module: Systems-Reliability
category: Engineering-Core
audience:
  - Autonomous-Agent
  - Senior-ML-Engineer
  - Reliability-Architect
math_foundations:
  - Expected Calibration Error (ECE) & Reliability Diagrams
  - Maximum Calibration Error (MCE)
  - Temperature Scaling Optimization via Negative Log-Likelihood (NLL)
hardware_target:
  - Mission-Critical Autonomous Inference Nodes
created: 2026-09-17
author: Luke
tags:
  - calibration
  - ece
  - temperature-scaling
  - uncertainty-estimation
  - reliability
prerequisites:
  - "[[LIB-102 Probability, Information Theory & Variational Inference (Agent EN)]]"
  - "[[LIB-104 Convex Optimization & Gradient Descent (Agent EN)]]"
  - "[[LIB-301 Dataset Bias, Domain Shift & Spatial Penalties (Agent EN)]]"
successors:
  - "[[LIB-503 Modern Object Detection, Localization & Occlusion Reliability (Agent EN)]]"
  - "[[LIB-507 Sparse-View 3DGS Geometry, Depth Priors & Reliability (Agent EN)]]"
  - "[[LIB-704 Dual-Process Neural Agent S1-Jev & Reflex CUA-S1 (Agent EN)]]"
  - "[[LIB-802 Quantization Mathematics & Low-Precision Inference (Agent EN)]]"
  - "[[LIB-901 Classic Project Post-Mortem - Production MNIST (Agent EN)]]"
  - "[[LIB-906 LLM Conversational Epistemic Revision (Agent EN)]]"
---

> 🌐 **Language / 語言**: [🇹🇼 繁體中文 (Traditional Chinese)](../../08_AI%E7%B3%BB%E7%B5%B1%E5%B7%A5%E7%A8%8B%E8%88%87%E9%AB%98%E6%95%88%E9%83%A8%E7%BD%B2/LIB-801%20%E7%8F%BE%E4%BB%A3%E6%B7%B1%E5%BA%A6%E5%AD%B8%E7%BF%92%E4%B9%8B%E6%A8%A1%E5%9E%8B%E6%A0%A1%E6%BA%96%E3%80%81%E4%B8%8D%E7%A2%BA%E5%AE%9A%E6%80%A7%E4%BC%B0%E8%A8%88%E8%88%87%E9%81%8E%E5%BA%A6%E8%87%AA%E4%BF%A1%20%28Model%20Calibration%20%26%20Uncertainty%20Estimation%29.md) | 🇺🇸 **English (AI Agent & Research Edition)**

# Model Calibration, Uncertainty Estimation & Overconfidence in Deep Learning

## Conceptual Coordinates & Topological Navigation
- **Prerequisites**: [[LIB-102 Probability, Information Theory & Variational Inference (Agent EN)]], [[LIB-104 Convex Optimization & Gradient Descent (Agent EN)]], [[LIB-301 Dataset Bias, Domain Shift & Spatial Penalties (Agent EN)]].
- **Successors**: [[LIB-503 Modern Object Detection, Localization & Occlusion Reliability (Agent EN)]], [[LIB-507 Sparse-View 3DGS Geometry, Depth Priors & Reliability (Agent EN)]], [[LIB-704 Dual-Process Neural Agent S1-Jev & Reflex CUA-S1 (Agent EN)]], [[LIB-802 Quantization Mathematics & Low-Precision Inference (Agent EN)]], [[LIB-901 Classic Project Post-Mortem - Production MNIST (Agent EN)]], [[LIB-906 LLM Conversational Epistemic Revision (Agent EN)]].

## 1. Conceptual Mental Model

In high-stakes mission-critical systems (medical imaging, autonomous driving, financial transactions, AI agents), a model must not only be accurate—it must **know when it does not know**. Modern deep neural networks (ResNets, Transformers) exhibit a pathological flaw: they achieve high classification accuracy while suffering from extreme **overconfidence** (e.g., predicting an out-of-distribution input with $99.9\%$ confidence). Model calibration aligns predicted probabilities with true empirical correctness frequencies.

---

## 2. Mathematical Formalization

### 1. Definition of Perfect Calibration
A classifier $\hat{y} = \arg\max_k f_k(x)$ with confidence $\hat{p} = \max_k f_k(x)$ is **perfectly calibrated** if:
$$\mathbb{P}(\hat{y} = y \mid \hat{p} = p) = p, \quad \forall p \in [0, 1]$$
If a model outputs a probability of $0.80$ across 100 samples, exactly 80 of those samples MUST be correct.

### 2. Expected Calibration Error (ECE)
To measure calibration empirically, predicted confidences are partitioned into $M$ equally-spaced bins $B_m = (\frac{m-1}{M}, \frac{m}{M}]$:
- **Accuracy within Bin $B_m$**:
  $$\text{acc}(B_m) = \frac{1}{|B_m|} \sum_{i \in B_m} \mathbb{I}(\hat{y}_i = y_i)$$
- **Confidence within Bin $B_m$**:
  $$\text{conf}(B_m) = \frac{1}{|B_m|} \sum_{i \in B_m} \hat{p}_i$$
The Expected Calibration Error (ECE) is the weighted average gap:
$$\text{ECE} = \sum_{m=1}^M \frac{|B_m|}{N} \left| \text{acc}(B_m) - \text{conf}(B_m) \right|$$

### 3. Temperature Scaling Post-Hoc Calibration (Guo et al., 2017)
Temperature Scaling introduces a single scalar parameter $T > 0$ applied to raw logits $z$:
$$\hat{p}_i = \frac{e^{z_i / T}}{\sum_{j=1}^K e^{z_j / T}}$$
- If $T > 1$: Softens logit distribution, deflating overconfident probabilities toward uniform.
- Top-1 prediction rank ordering remains unchanged ($\arg\max z_i = \arg\max z_i / T$), preserving top-1 accuracy.
- In empirical evaluations (Guo et al., 2017), Temperature Scaling can substantially improve calibration, but the magnitude of improvement depends on the model, dataset, validation distribution, and ECE binning configuration.
Parameter $T^*$ is optimized on a validation set by minimizing Negative Log-Likelihood (NLL):
$$T^* = \arg\min_T -\sum_{i=1}^N \log \left( \frac{e^{z_{i, y_i} / T}}{\sum_j e^{z_{i, j} / T}} \right)$$


### 4. Conformal Prediction & Marginal Coverage (Angelopoulos & Bates, 2023)
While temperature scaling is heuristic, split conformal prediction can give finite-sample marginal coverage under exchangeability of calibration and test scores with a fixed trained scoring function $s(x,y)$. For $n\ge1$ sorted calibration scores set $k=\lceil(n+1)(1-\alpha)\rceil$, $\hat q=s_{(k)}$ if $k\le n$ and $+\infty$ otherwise; do not substitute the ordinary interpolated $1-\alpha$ quantile. Set $\mathcal C(x)=\{y:s(x,y)\le\hat q\}$. Exchangeable ranks with conservative handling of ties yield the following bound (Angelopoulos & Bates, 2023, [DOI 10.1561/2200000101](https://doi.org/10.1561/2200000101); see also [finite-sample correction](https://www.taija.org/ConformalPrediction.jl/dev/explanation/finite_sample_correction/)):
$$\mathbb{P}\left(Y_{\text{test}} \in \mathcal{C}(X_{\text{test}})\right) \ge 1 - \alpha$$
**Statistical semantics**: This is a **marginal coverage guarantee** over the joint randomness of calibration and test data draws, not a conditional guarantee for any specific test sample or realization. Standard marginal coverage does not hold under arbitrary distribution shift; extensions such as Weighted Conformal Prediction require specific structural assumptions (such as covariate shift with known or estimable likelihood ratios) rather than repairing arbitrary domain drift.

### 5. Frontiers in Calibrated Alignment: RLCD (Reinforcement Learning for Calibrated Decisions)
Conventional preference alignment (e.g., RLHF) optimizes scalar rewards, which can sharpen policy distributions (entropy collapse) and induce severe overconfidence.
Recent research initiatives (e.g., Jev, see [[LIB-704 Dual-Process Neural Agent S1-Jev & Reflex CUA-S1 (Agent EN)]]) investigate **RLCD**:
- **Publicly Documented Statement [FACT]**: TypeSafe AI publicly describes RLCD (Reinforcement Learning for Calibrated Decisions) as a training approach intended to produce calibrated decisions / probabilities for Jev.
- **Undisclosed Implementation Details [OPEN_QUESTION]**: The exact reward function, scoring rule, calibration objective, loss formulation, and policy-gradient implementation have not been publicly disclosed in the cited official material; jointly optimizing discrete, non-smooth binned ECE within end-to-end policy gradients remains an open research challenge.
---

### 6. Systems & Hardware Alignment: Log-Sum-Exp (LSE) Numerical Guardrails on GPU SFUs
- **Preventing IEEE 754 FP16/BF16 Overflow Under Temperature Scaling**: Dividing logits by small temperatures ($T \to 0.1$) amplifies logit magnitudes by $10\times$, pushing $|z_i / T|$ past the FP16 overflow ceiling ($65504 \approx e^{11.09}$) `[SAFETY_BOUND]`. Production kernels subtract the per-sample maximum $m = \max_k (z_k / T)$ prior to invoking GPU Special Function Unit (SFU) $\exp$ instructions:
  $$\log \hat{p}_i = \frac{z_i}{T} - m - \log \sum_{j=1}^K \exp\left(\frac{z_j}{T} - m\right)$$

### 7. Metrological Traceability, Tolerance & Guard Bands

`[FACT]` NIST, following VIM 2.41, treats traceability as a property of a measurement result supported by a documented continuous calibration chain and uncertainties at each step. An instrument's calibration certificate alone does not make every result traceable or fit for a tolerance. Repeatability describes precision under specified repeat conditions and does not exclude fixed bias. Specify measurand, unit, reference, calibration and uncertainty budget, and assess reference fitness for the task tolerance.

`[DERIVATION]` Let $q$ be the true task quantity, $C$ the conformance set, $S(x)$ a nonempty feasible state set given observation $x$, and $q(\theta)$ the task map. If the true state belongs to $S(x)$, then $q(S(x))\subseteq C$ guarantees conformance for all feasible states; $q(S(x))\cap C=\varnothing$ guarantees nonconformance for all; otherwise abstain/remeasure to avoid an unsupported binary decision. This is a set-inclusion criterion, not a new algorithm. A probabilistic coverage set is not deterministic containment of the true state.

JCGM 106:2012 §8.3.2 guarded acceptance: for upper tolerance $T_U$, choose acceptance limit $A_U=T_U-w$, with guard band $w>0$. Example: $T_U=10.00$ mm, $w=0.10$ mm preselected for decision risk, so $A_U=9.90$ mm; a measurement of 9.95 mm fails this acceptance rule but does not establish actual nonconformance. A remeasurement region may be specified. Choose $w$ from the measurement model, risk, and cost, not a universal constant.

Let $D$ be the decision (accept/reject/remeasure) and $F$ the nonconformance event. JCGM §9.3 global consumer risk is $P(F,D=\mathrm{accept})$; specific risk for a given accepted measurement is $P(F\mid x)$. The error rate among accepted items $P(F\mid D=\mathrm{accept})$ has yet another denominator; do not conflate them. Global producer risk is $P(F^c,D=\mathrm{reject})$. Report remeasurement rate and time separately when applicable.

Sources: [NIST Metrological Traceability FAQ §5.1.1–5.1.7](https://www.nist.gov/metrology/metrological-traceability), [JCGM 106:2012 §8.3.2, §9.3–9.5](https://www.bipm.org/en/doi/10.59161/JCGM106-2012) (official text and printed pp.21,25 figures/text checked 2026-12-09).

### 8. Selective Prediction, Risk-Coverage & Conditional Guarantees

`[DERIVATION]` Let $f$ be a predictor, $a(X)\in\{0,1\}$ a selection function, and $\ell\in[0,1]$ a bounded loss. Selection coverage is $c=\mathbb E[a(X)]$; for $c>0$, risk on accepted examples is

$$R_{\mathrm{sel}}=\frac{\mathbb E[a(X)\ell(f(X),Y)]}{c}.$$

This differs from conformal set coverage $P(Y\in\mathcal C(X))$. Given only marginal noncoverage $P(B)\le\alpha$, $P(B\mid a=1)\le\min(1,\alpha/c)$, not necessarily $\alpha$. If five of 100 equiprobable examples have noncoverage and precisely those five are accepted, marginal coverage remains 95% while accepted-group noncoverage is 100%. This is an analytic counterexample, not empirical conformal performance. Even when a set contains truth, selecting one label from a multi-element set can be wrong.

`[SAFETY_BOUND]` On fixed independent test data, report risk-coverage curves, accepted counts, abstention/remeasurement costs, group risks and uncertainty. At zero coverage conditional risk is undefined, not zero error. Compare at matched coverage or review budget, retaining denominators for omissions and abstained examples. Select thresholds on calibration data, not retrospectively on test labels. Reassess deployment shifts and cluster dependence; no automatic task-safety guarantee follows.

Source: El-Yaniv & Wiener (2010), [On the Foundations of Noise-free Selective Classification](https://jmlr.csail.mit.edu/papers/v11/el-yaniv10a.html), Definition 2 (printed p.1607 checked 2026-12-09). The conditional probability bound and counterexample are direct derivations, not extensions of their noise-free learning theorems to arbitrary noisy deployments.

### 9. Observation, Representation & Decision Risk

`[DERIVATION]` For common target $Y$, fixed population, identical action set and loss $\ell$, let $X$ denote raw observations, $Z=f(X)$ a fixed measurable representation, $S=g(Z)$ a fixed score, and $d$ a measurable score-based decision rule. With no additional information and allowing all corresponding measurable rules, define $R^*(W)=\inf_h\mathbb E[\ell(h(W),Y)]$ (assume finite risks). Inclusion of decision-rule sets gives

$$R^*(X)\le R^*(Z)\le R^*(S)\le\mathbb E[\ell(d(S),Y)].$$

Proof: every score-based rule composes with $g$ into a representation-based rule and with $f$ into a raw-observation rule, with identical loss; enlarging the rule set cannot increase the infimum. This is a direct derivation in standard decision theory, not a new theorem. It complements the data processing inequality (LIB-102); observed finite-model performance is not an equality estimating these unknown optimal risks. Additional sensors, external data or changed costs require redefining information, actions and loss.

`[SAFETY_BOUND]` Changing thresholds on fixed scores, replacing representations/models on the same image, and changing acquisition conditions on the same specimen are distinct interventions. Fixed-score operating points diagnose decision limitations. Success of another method on the same image, with controlled false alarms and independently confirmed localization, is positive evidence of usable information; failure of a finite human/model panel does not establish its absence. Success of the same detector after better lighting supports acquisition sensitivity but alone cannot distinguish physical information loss from learned appearance sensitivity. Use independent specimen/defect references, paired observations, blinded image-only judgment and normal controls; freeze thresholds on development data and isolate test specimens. Do not define independent visibility truth using the evaluated model's confidence or localization success. Preserve unknown/mixed causes; report misses at matched false-positive budgets, coverage, reacquisition/remeasurement/adaptation costs and decision benefit. Without independent references or raw images, restrict claims to the available score/observation scope.


---

## 3. Production PyTorch Temperature Scaler

```python
import torch
import torch.nn as nn
import torch.optim as optim

class TemperatureScaler(nn.Module):
    """
    Optimizes temperature parameter T on a validation set via NLL minimization.
    Mathematical requirement: T > 0 strictly preserves top-1 logit rank ordering.
    Project heuristic bound: T in [0.1, 5.0] [HEURISTIC] [SAFETY_BOUND] prevents degenerate calibration.
    Mathematically enforced via sigmoid reparameterization: T = 0.1 + 4.9 * torch.sigmoid(raw_temperature).
    Initial raw_temperature = -0.9163 yields T ≈ 1.5.
    """
    def __init__(self):
        super().__init__()
        # raw_temperature = log((1.5 - 0.1) / (5.0 - 1.5)) = log(1.4 / 3.5) = log(0.4) ≈ -0.9163
        self.raw_temperature = nn.Parameter(torch.tensor([-0.9163]))

    @property
    def temperature(self) -> torch.Tensor:
        return 0.1 + 4.9 * torch.sigmoid(self.raw_temperature)

    def forward(self, logits: torch.Tensor) -> torch.Tensor:
        # Scale logits: [B, K] -> [B, K]
        return logits / self.temperature

    def fit(self, val_logits: torch.Tensor, val_labels: torch.Tensor, max_iter: int = 50):
        nll_criterion = nn.CrossEntropyLoss()
        optimizer = optim.LBFGS([self.raw_temperature], lr=0.01, max_iter=max_iter)

        def eval_loss():
            optimizer.zero_grad()
            scaled_logits = self.forward(val_logits)
            loss = nll_criterion(scaled_logits, val_labels)
            loss.backward()
            return loss

        optimizer.step(eval_loss)
        return float(self.temperature.item())
```

---

## 4. Agent Invariants & Decision Protocols

### [RULE-801-01] Expected Calibration Error (ECE) Release Gate
- **Contract Level**: `QUALITY_BOUND`
- **Specification**: Classification models submitted for production release MUST report Expected Calibration Error (ECE) across a minimum of 15 bins alongside Top-1 Accuracy. Models exhibiting $\text{ECE} > 0.05$ (5%) MUST undergo post-hoc temperature scaling or conformal calibration `[DESIGN_DECISION]` `[TARGET]`.
- **Violation Consequence**: Uncalibrated models produce severe overconfidence on ambiguous edge-case inputs, creating critical reliability risks in automated decision systems.

### [RULE-801-02] Temperature Scaling Parameter Range Guardrail
- **Contract Level**: `BOUNDARY_GUARD`
- **Specification**: When optimizing temperature parameter $T$ via negative log-likelihood (NLL) minimization on a held-out validation set, $T$ MUST be strictly positive ($T > 0$) as a mathematical requirement to preserve logit rank ordering and strictly monotonic Softmax mapping. The bounded range $T \in [0.1, 5.0]$ is an engineering heuristic `[HEURISTIC]` `[SAFETY_BOUND]` enforced via bounded sigmoid parameterization ($T = 0.1 + 4.9 \cdot \sigma(\theta)$) to prevent numerical instability or probability collapse. Note: NLL minimization optimizes continuous likelihood, which empirically reduces calibration error but does NOT mathematically guarantee monotonic reduction of discrete binned ECE due to non-smooth bin boundary partitioning.
- **Violation Consequence**: Setting $T \le 0$ violates mathematical monotonicity and inverts top-1 predictions; unconstrained $T \gg 5$ collapses predictive distributions toward uniform entropy.

### [RULE-801-03] Conformal Prediction Distribution-Free Coverage Guarantee
- **Contract Level**: `SAFETY_CRITICAL`
- **Specification**: For a high-stakes classification pipeline using split conformal, use fixed scores, independent calibration and the finite-sample corrected rank under exchangeability. The illustrative $\alpha=0.05$ gives $95\%$ marginal coverage under these conditions, not conditional safety. The prior example review trigger $|\mathcal C(X)|\ge3$ is a configurable design choice, not a universal guard. Handle empty sets explicitly; singleton sets are not proof of correctness, and choosing a label from a multi-element set requires separate risk analysis. Set review/abstention/remeasurement policies from task loss and verify accepted-group and subgroup risks. Arbitrary shift invalidates the standard guarantee; weighted extensions need justified assumptions and weights.
- **Violation Consequence**: Relying on uncalibrated point predictions or assuming coverage under uncorrected distribution shifts provides false statistical confidence guarantees.

---

## 5. Canonical & Peer-Reviewed References

1. **Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q.** (2017). "On Calibration of Modern Neural Networks." *Proceedings of the 34th International Conference on Machine Learning (ICML 2017)*, PMLR 70, pp. 1321–1330.
2. **Angelopoulos, A. N., & Bates, S.** (2023). "Conformal Prediction: A Gentle Introduction." *Foundations and Trends in Machine Learning*, 16(4), 494–591. DOI: [10.1561/2200000101](https://doi.org/10.1561/2200000101).
3. **Platt, J.** (1999). "Probabilistic Outputs for Support Vector Machines and Comparisons to Regularized Likelihood Methods." *Advances in Large Margin Classifiers*, 10(3), 61–74.
4. **Naeini, M. P., Cooper, G., & Hauskrecht, M.** (2015). "Obtaining Well Calibrated Probabilities Using Bayesian Binning." *Proceedings of the AAAI Conference on Artificial Intelligence (AAAI 2015)*, 29(1), 2901–2907.
5. **Object Detection Calibration & Conformal Boxes (Cross-Volume Extension)**: For spatial localization reliability beyond image classification (`D-ECE`, `LaECE`, loss-attenuation scaled Conformal Boxes `OD-CP`, two-step RAPS + Conformal intervals, and discrete edge distributions `FDR`), continue directly to [[LIB-503 Modern Object Detection, Localization & Occlusion Reliability (Agent EN)]] (Kuzucu et al. ECCV 2024 Oral; Timans et al. ECCV 2024 Oral; Ries et al. COPA 2026 Oral `arXiv:2605.07549`).
