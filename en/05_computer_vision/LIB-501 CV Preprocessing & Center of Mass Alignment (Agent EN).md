---
call_number: LIB-501
status: source-verified
invariants_count: 4
title: CV Preprocessing & Center of Mass Alignment (Agent Edition)
module: Computer-Vision
category: Engineering-Perception
audience:
  - Autonomous-Agent
  - Senior-ML-Engineer
  - CV-Practitioner
math_foundations:
  - 2D Spatial Image Moments & Centroids
  - Bilinear Subpixel Coordinate Interpolation
  - Aspect Ratio Preserving Bounding Box Clamping
hardware_target:
  - Embedded Edge (Jetson Nano/Orin) & Web Canvas
created: 2026-09-17
author: Luke
tags:
  - computer-vision
  - preprocessing
  - center-of-mass
  - moments
  - mnist-deployment
prerequisites:
  - "[[LIB-401 DNN Spatial Limits & CNN Inductive Bias (Agent EN)]]"
successors:
  - "[[LIB-408 Context-Aware Object Generation, Illumination Estimation & Image Compositing (Agent EN)]]"
  - "[[LIB-502 Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion (Agent EN)]]"
  - "[[LIB-503 Modern Object Detection, Localization & Occlusion Reliability (Agent EN)]]"
  - "[[LIB-901 Classic Project Post-Mortem - Production MNIST (Agent EN)]]"
---

> 🌐 **Language / 語言**: [🇹🇼 繁體中文 (Traditional Chinese)](../../05_%E8%A8%88%E7%AE%97%E6%A9%9F%E8%A6%96%E8%A6%BA%E8%88%87%E9%AB%98%E7%B6%AD%E6%84%9F%E6%B8%AC/LIB-501%20%E8%A8%88%E7%AE%97%E6%A9%9F%E8%A6%96%E8%A6%BA%E5%89%8D%E8%99%95%E7%90%86%E8%A6%8F%E7%AF%84%E8%88%87%E5%BD%B1%E5%83%8F%E8%B3%AA%E5%BF%83%E5%AE%9A%E4%BD%8D%E6%BC%94%E7%AE%97%E6%B3%95%20%28CV%20Preprocessing%20%26%20Center%20of%20Mass%20Alignment%29.md) | 🇺🇸 **English (AI Agent & Research Edition)**

# Computer Vision Preprocessing Standards & Center of Mass Alignment

## Conceptual Coordinates & Topological Navigation
- **Prerequisites**: [[LIB-401 DNN Spatial Limits & CNN Inductive Bias (Agent EN)]].
- **Successors**: [[LIB-408 Context-Aware Object Generation, Illumination Estimation & Image Compositing (Agent EN)]], [[LIB-502 Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion (Agent EN)]], [[LIB-503 Modern Object Detection, Localization & Occlusion Reliability (Agent EN)]], [[LIB-901 Classic Project Post-Mortem - Production MNIST (Agent EN)]].

## 1. Conceptual Mental Model

In standard benchmark tutorials, handwritten digit recognition on MNIST achieves high validation accuracy. Yet when real users draw digits on a web canvas (such as Gradio or React sketchpads), naive deployments without centering and bounding-box normalization often suffer severe accuracy degradation due to spatial distribution shift. Why? Because the canonical MNIST dataset was preprocessed using a rigorous protocol established by LeCun et al. (1998): **tight bounding-box extraction, aspect-ratio preserved scaling into a $20 \times 20$ core zone, and translation of the ink center-of-mass directly to $(13.5, 13.5)$ on a $28 \times 28$ canvas**. Omitting this protocol introduces severe spatial distribution shift.

---

## 2. Mathematical Formalization

### 1. Spatial Image Moments & Centroid Equations
For a normalized grayscale intensity image $I(x, y) \in [0, 1]$ where $(x, y) \in [0, W-1] \times [0, H-1]$:
- Raw spatial moments $m_{p, q}$:
  $$m_{p, q} = \sum_{x=0}^{W-1} \sum_{y=0}^{H-1} x^p y^q I(x, y)$$
- Total ink mass: $m_{00} = \sum_x \sum_y I(x, y)$
- The ink Center-of-Mass (CoM) coordinates $(\bar{x}, \bar{y})$:
  $$\bar{x} = \frac{m_{10}}{m_{00}} = \frac{\sum_x \sum_y x I(x, y)}{\sum_x \sum_y I(x, y)}, \quad \bar{y} = \frac{m_{01}}{m_{00}} = \frac{\sum_x \sum_y y I(x, y)}{\sum_x \sum_y I(x, y)}$$

### 2. Centering Translation Vector & Clamping
The geometric center of a $28 \times 28$ discrete grid is $(c_x, c_y) = (13.5, 13.5)$.
The ideal shift vector:
$$\vec{v}_{\text{shift}} = (dx, dy) = (13.5 - \bar{x}, \quad 13.5 - \bar{y})$$
To prevent thin or eccentric strokes (such as an upright uncrossed "7" or period ".") from being shoved off the edge of the canvas, the shift vector MUST be clamped:
$$dx_{\text{clamped}} = \text{clip}(dx, -\tau_{\text{shift}}, +\tau_{\text{shift}}), \quad dy_{\text{clamped}} = \text{clip}(dy, -\tau_{\text{shift}}, +\tau_{\text{shift}})$$
where defensive safety bound $\tau_{\text{shift}} = 3.0\text{ px}$ `[SAFETY_BOUND]`. Note that while LeCun et al. (1998) defined translation of the center-of-mass to the canvas center, the $\pm 3.0\text{ px}$ clamping bound is a project-specific defensive engineering safety heuristic to prevent eccentric or isolated strokes from shifting off the canvas frame.

### 3. Bilinear Interpolation Operator
Translating discrete pixel grid by continuous shift $(dx, dy)$ maps source coordinates $(u, v) = (x - dx, y - dy)$. The intensity at $(x, y)$ is evaluated via bilinear weighting:
$$I_{\text{shifted}}(x, y) = (1 - s)(1 - t) I(u_0, v_0) + s(1 - t) I(u_1, v_0) + (1 - s) t I(u_0, v_1) + s t I(u_1, v_1)$$
where $u_0 = \lfloor u \rfloor, v_0 = \lfloor v \rfloor, u_1 = u_0 + 1, v_1 = v_0 + 1$, and fractional residuals $s = u - u_0, t = v - v_0$.

### 4. CPU Moment Benchmark: Vectorized SIMD vs Pure Python Loop `[EMPIRICAL_RESULT]`
On a standard x86-64 test environment (single-thread CPython), empirical timings for $28 \times 28$ grayscale moment calculations can be reproduced using `scripts/benchmark_lib501_moments.py`:
- **Pure Python Nested Loops**: `for y in range(28): for x in range(28)` iterating over array elements incurs interpreter bytecode loop dispatch and scalar boxing overhead, taking approximately **0.13ms to 0.46ms** per image.
- **NumPy SIMD Vectorization**: Utilizing precomputed coordinate grids $X, Y \in \mathbb{R}^{28 \times 28}$ and AVX2/AVX-512 SIMD instructions reduces latency to **0.007ms to 0.02ms** per image.
- **Empirical Speedup**: Yields a reproducible **10x to 25x** speedup over Python array loops. The test script `scripts/benchmark_lib501_moments.py` is included in the repository for on-site hardware verification.

### 5. GPU-Accelerated Preprocessing & Pointwise Kernel Fusion `[FACT]` `[DESIGN_DECISION]`
When executing real-time image augmentation on GPU (e.g., gain adjustments and clamping `torch.clamp(image * 1.2, 0, 255)`):
- **Eager Memory Thrashing**: Executing consecutive pointwise transformations without fusion forces multiple memory-bound kernel launches with extremely low arithmetic intensity (under FP32, $I \approx 0.1875\text{ FLOP/Byte}$), inducing sawtooth GPU utilization patterns.
- **Triton / Compiler Fusion**: Decorating preprocessing functions with `@torch.compile` allows TorchInductor to fuse transformations into a single Triton kernel, caching intermediate values in SM registers/L1 SRAM, halving theoretical DRAM memory traffic from $16N$ to $8N\text{ Bytes}$, and preventing preprocessing from bottlenecking neural inference.

### 6. Per-Image Zero-Mean Standardization Floor & Two-Stage Scale-Jittered Cropping `[DERIVATION]` `[SAFETY_BOUND]`
- **Adjusted Standard Deviation Floor (`per_image_standardization`)**: To eliminate per-frame exposure drift across natural images $I \in \mathbb{R}^{H \times W \times C}$ ($N = H \cdot W \cdot C$), per-image standardization normalizes each frame using a lower-bounded denominator:
  $$\hat{I} = \frac{I - \mu_I}{\sigma_{\text{adj}}}, \quad \sigma_{\text{adj}} = \max\left(\sigma_I, \; \frac{1}{\sqrt{N}}\right)$$
  The floor $\frac{1}{\sqrt{N}}$ `[SAFETY_BOUND]` prevents division-by-zero (`NaN`) on uniform or blank frames ($\sigma_I \to 0$) by capping maximum noise amplification to $\sqrt{N}$.
- **Two-Stage Oversampled Cropping (`Resize 247` $\to$ `RandomCrop 227`)**: Resizing input images to $247 \times 247$ prior to extracting random $227 \times 227$ crops during training (and `central_crop` at inference) yields $(247 - 227 + 1)^2 = 441$ translation-augmented views while retaining $\ge 84.5\%$ spatial field coverage.

### 7. Radiometric Calibration & Intensity Preservation

**Measurement model:** under a fixed spectral response, linear unsaturated operating range, the expected digital gray value is $\mu_D=b+K\eta\mu_p$. Here $b$ is the dark offset, $K$ system gain (DN/electron), $\eta$ effective quantum efficiency, and $\mu_p$ expected incident photon count during exposure. For steady monochromatic illumination, $\mu_p=AE t_{\rm exp}/(hc/\lambda)$ with pixel area $A$ and sensor-plane irradiance $E$. Spectral integration is needed for polychromatic light. Digital outputs additionally involve noise, quantization, clipping and potentially nonlinear ISP (auto-exposure, gamma, tone mapping). Check dark-field, exposure, gain and flat-field calibration at the relevant conditions; JPEG gray values are not automatically irradiance.

`[DERIVATION]` Under a Poisson photoelectron model and independent readout/quantization noise approximation, with $\mu_e=\eta\mu_p$, $\mathrm{SNR}=\mu_e/\sqrt{\mu_e+\sigma_d^2+\sigma_q^2/K^2}$. In the shot-noise-dominated unsaturated regime it approaches $\sqrt{\mu_e}$; increasing exposure is not unboundedly beneficial (motion, saturation and acquisition time constrain it). Source: [EMVA 1288 Release 4.0 Linear (2021), §§2.1,2.6–2.7](https://www.emva.org/wp-content/uploads/EMVA1288Linear_4.0Release.pdf), pp.7,11 page images checked 2026-12-15; nonlinear or unknown preprocessing requires assessment of the General model and actual calibration.

`[SAFETY_BOUND]` Classification preprocessing and physical measurement are distinct tasks. If the per-image standardization floor is inactive, $I'=aI+c$ for $a>0$ and $I$ have identical standardized outputs: absolute amplitude and offset information can be lost. Eight-bit clipping maps different inputs (e.g. 300 and 500) to 255, which cannot uniquely recover either input. Preserve raw data, exposure/gain, calibration version and saturation mask; evaluate raw and processed signals separately. Available originals may be re-read; discarded information is not recovered merely by claiming reconstruction. See LIB-101 on observation equivalence and LIB-102 on data processing. These are analytic counterexamples, not measurements of a particular camera.


---

## 3. Production PyTorch / OpenCV Preprocessing Implementation

```python
import numpy as np
import cv2
import torch

def preprocess_canvas_digit(raw_image: np.ndarray) -> torch.Tensor:
    """
    Standard LeCun-compliant Preprocessing Pipeline for Real-World MNIST.
    Input:  raw_image [H, W, 3] or [H, W] uint8 from web canvas
    Output: Tensor [1, 1, 28, 28] float32 normalized in [0, 1]
    """
    # 1. Grayscale & Thresholding
    if raw_image.ndim == 3:
        gray = cv2.cvtColor(raw_image, cv2.COLOR_BGR2GRAY)
    else:
        gray = raw_image.copy()
        
    # Invert if background is white and ink is black
    if np.mean(gray) > 127:
        gray = 255 - gray
        
    # Threshold background noise
    _, thresh = cv2.threshold(gray, 30, 255, cv2.THRESH_TOZERO)
    
    # 2. Tight Bounding Box Extraction
    pts = cv2.findNonZero(thresh)
    if pts is None:
        return torch.zeros(1, 1, 28, 28, dtype=torch.float32)
    x, y, w, h = cv2.boundingRect(pts)
    roi = thresh[y:y+h, x:x+w]
    
    # 3. Aspect-Preserving Scaling into 20x20 box
    if h > w:
        new_h = 20
        new_w = max(1, int(round(w * 20.0 / h)))
    else:
        new_w = 20
        new_h = max(1, int(round(h * 20.0 / w)))
    resized = cv2.resize(roi, (new_w, new_h), interpolation=cv2.INTER_AREA)
    
    # 4. Pad into 28x28 Canvas
    padded = np.zeros((28, 28), dtype=np.float32)
    pad_top = (28 - new_h) // 2
    pad_left = (28 - new_w) // 2
    padded[pad_top:pad_top+new_h, pad_left:pad_left+new_w] = resized
    
    # 5. Center of Mass Alignment
    M = cv2.moments(padded)
    if M["m00"] > 1e-4:
        cx = M["m10"] / M["m00"]
        cy = M["m01"] / M["m00"]
        dx = np.clip(13.5 - cx, -3.0, 3.0)
        dy = np.clip(13.5 - cy, -3.0, 3.0)
        
        # Affine translation matrix
        T = np.float32([[1, 0, dx], [0, 1, dy]])
        padded = cv2.warpAffine(padded, T, (28, 28), flags=cv2.INTER_LINEAR)
        
    # 6. Normalize to [0, 1] tensor
    tensor = torch.from_numpy(padded / 255.0).float().unsqueeze(0).unsqueeze(0)
    return tensor
```

---

## 4. Agent Invariants & Decision Protocols

### [RULE-501-01] Anti-Aliasing Resampling Invariant
- **Contract Level**: `CRITICAL_INVARIANT`
- **Specification**: When resizing raw high-resolution canvas inputs down to target dimensions ($28 \times 28$), downsampling ratios $s < 0.5$ MUST use anti-aliased resampling (Lanczos-3 or Area downsampling). Nearest-neighbor interpolation is STRICTLY PROHIBITED.
- **Violation Consequence**: Naive nearest-neighbor downsampling creates severe high-frequency aliasing and pixel dropouts that fracture continuous handwritten strokes.

### [RULE-501-02] Foreground Mask & Zero-Moment Filter
- **Contract Level**: `BOUNDARY_GUARD`
- **Specification**: The raw input image MUST be filtered to extract the zero-th spatial moment $M_{00} = \sum_{x,y} I(x, y)$. If total ink mass satisfies $M_{00} < 15.0$, the input MUST be rejected as an empty or noise-only canvas via an explicit `EmptyImageException`. The threshold $M_{00} \ge 15.0$ is a project-specific defensive engineering safety bound `[SAFETY_BOUND]` designed to prevent division-by-zero during centroid computation ($M_{10}/M_{00}$) and suppress sensor noise, rather than a canonical constant defined in LeCun et al. (1998). When applying per-image zero-mean standardization (`per_image_standardization`), the denominator MUST enforce the adjusted variance floor $\sigma_{\text{adj}} = \max(\sigma_I, 1/\sqrt{N})$ `[SAFETY_BOUND]`.
- **Violation Consequence**: Processing empty or sub-threshold noise frames produces numerical instability in center of mass division ($M_{10}/M_{00}$) and spurious high-confidence predictions.

### [RULE-501-03] Centroid Clamping & Canvas Boundary Invariant
- **Contract Level**: `CRITICAL_INVARIANT`
- **Specification**: Translating the ink center of mass $(\bar{x}, \bar{y})$ to the canonical target coordinate $(13.5, 13.5)$ MUST apply defensive displacement clamping: $\Delta x_{\text{clamped}} = \text{clip}(13.5 - \bar{x}, -3.0, 3.0)$ and $\Delta y_{\text{clamped}} = \text{clip}(13.5 - \bar{y}, -3.0, 3.0)$ `[SAFETY_BOUND]`. Note: While LeCun et al. (1998) introduced unconstrained center of mass translation on centered digits, this $\pm 3.0\text{ px}$ clamp is a defensive engineering safety bound to prevent eccentric strokes from being shifted out of frame boundaries.
- **Violation Consequence**: Unclamped shifts on highly eccentric inputs push peripheral strokes entirely outside canvas boundaries, destroying digit topology.

### [RULE-501-04] Bunch TTA Geometric Invariant
- **Contract Level**: `PERFORMANCE_CRITICAL`
- **Specification**: In production inference pipelines, critical predictions MAY deploy Test-Time Augmentation (TTA) across at least 3 geometric transformations (e.g., slight scaling $\pm 5\%$, small shifts), averaging output probability distributions $\bar{p} = \frac{1}{K} \sum_{k=1}^K p_k$.
- **Violation Consequence**: Single-pass inference on boundary-drawn digits suffers elevated false-negative rates under slight drawing jitter.

---

## 5. Canonical & Peer-Reviewed References

1. **LeCun, Y., Cortes, C., & Burges, C. J.** (1998). "The MNIST Database of Handwritten Digits." *Courant Institute & Bell Labs*.
2. **Shannon, C. E.** (1949). "Communication in the Presence of Noise." *Proceedings of the IRE*, 37(1), 10–21. DOI: [10.1109/JRPROC.1949.232969](https://doi.org/10.1109/JRPROC.1949.232969).
3. **Lanczos, C.** (1956). *Applied Analysis*. Prentice Hall.
4. **Hu, M. K.** (1962). "Visual pattern recognition by moment invariants." *IRE Transactions on Information Theory*, 8(2), 179–187. DOI: [10.1109/TIT.1962.1057692](https://doi.org/10.1109/TIT.1962.1057692).
5. **Jaderberg, M., Simonyan, K., Zisserman, A., & Kavukcuoglu, K.** (2015). "Spatial Transformer Networks." *Advances in Neural Information Processing Systems (NeurIPS 2015)*, 28, 2017–2025.
