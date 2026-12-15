---
call_number: LIB-408
status: source-verified
invariants_count: 3
title: Context-Aware Object Generation, Illumination Estimation & Image Compositing (Agent EN)
module: Deep-Learning-Architectures
category: Generative-Diffusion-Compositing
audience:
  - Autonomous-Agent
  - Graduate-PhD
math_foundations:
  - Perspective Geometry & Vanishing Point Depth Estimation
  - Spherical Harmonics Lighting Optimization
  - Contact Shadow Attenuation Modeling
hardware_target:
  - GPU Real-Time Inpainting & Diffusion Backbone
  - Tensor Core GEMM (ControlNet & IP-Adapter)
created: 2026-09-24
author: Luke
tags:
  - deep-learning
  - diffusion-models
  - image-compositing
  - illumination
  - controlnet
  - depth-anything
prerequisites:
  - "[[LIB-406 Generative Frontiers - SDE Diffusion to Flow Matching (Agent EN)]]"
  - "[[LIB-407 Fine-Grained Instruction Image Editing & Cross-Attention Preservation (Agent EN)]]"
  - "[[LIB-501 CV Preprocessing & Center of Mass Alignment (Agent EN)]]"
  - "[[LIB-502 Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion (Agent EN)]]"
successors:
  - "[[LIB-905 Frontier Vision & Multimodal Capstone Blueprints (Agent EN)]]"
---

> Language / 語言: [🇹🇼 繁體中文](../../04_%E6%B7%B1%E5%BA%A6%E5%AD%B8%E7%BF%92%E6%9E%B6%E6%A7%8B%E8%88%87%E7%A5%9E%E7%B6%93%E6%A9%9F%E5%88%B6/LIB-408%20%E6%83%85%E5%A2%83%E6%84%9F%E7%9F%A5%E6%93%B4%E6%95%A3%E7%89%A9%E4%BB%B6%E7%94%9F%E6%88%90%E3%80%81%E5%B9%BE%E4%BD%95%E5%85%89%E7%85%A7%E5%88%86%E6%9E%90%E8%88%87%E7%84%A1%E7%B8%AB%E5%BD%B1%E5%83%8F%E8%9E%8D%E5%90%88%20%28Context-Aware%20Object%20Generation,%20Illumination%20Estimation%20&%20Image%20Compositing%29.md) | 🇺🇸 **English**

# Context-Aware Object Generation, Illumination Estimation & Image Compositing

## Conceptual Coordinates & Topological Navigation
- **Prerequisites**: [[LIB-406 Generative Frontiers - SDE Diffusion to Flow Matching (Agent EN)]], [[LIB-407 Fine-Grained Instruction Image Editing & Cross-Attention Preservation (Agent EN)]], [[LIB-501 CV Preprocessing & Center of Mass Alignment (Agent EN)]], [[LIB-502 Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion (Agent EN)]].
- **Successors**: [[LIB-905 Frontier Vision & Multimodal Capstone Blueprints (Agent EN)]].

## 1. Physical Formulation of Realistic Object Insertion

Seamless object insertion into background scenes requires satisfying geometric and illumination consistency simultaneously.

### Perspective Bounding Box Formulation
Given estimated metric depth $Z_{\text{target}}$ and camera focal length $f_y$, the 2D pixel height $h_{\text{px}}$ of an inserted object with physical height $H_{\text{real}}$ is:
$$h_{\text{px}} = \frac{f_y \cdot H_{\text{real}}}{Z_{\text{target}}}$$

### Spherical Harmonics Lighting & Shadow Synthesis
Environmental irradiance is expanded via 2nd-order Spherical Harmonics:
$$E(\mathbf{n}) = \sum_{l=0}^2 \sum_{m=-l}^l c_{lm} Y_{lm}(\mathbf{n})$$
yielding dominant light vector $\mathbf{L}_{\text{main}}$.

Contact shadow attenuation $S(\mathbf{x})$ on the estimated floor plane $\Pi_{\text{floor}}$ follows an exponential decay relative to contact points:
$$S(\mathbf{x}) = 1 - \exp(-\kappa \cdot \|\mathbf{x} - \mathbf{x}_{\text{contact}}\|_2)$$

Composite loss combines geometric perspective, lighting orientation, and photometric color harmonization:
$$\mathcal{L} = \lambda_{\text{light}} \mathcal{L}_{\text{light}} + \lambda_{\text{geom}} \mathcal{L}_{\text{geom}} + \lambda_{\text{scale}} \mathcal{L}_{\text{scale}} + \lambda_{\text{harmon}} \mathcal{L}_{\text{harmon}}$$

### BRDF & Physical Reflectance Measurement

`[FACT]` For nonemitting, nontransmitting local surface reflection, outgoing radiance is $L_o(x,\omega_o)=\int_{\Omega^+} f_r(x,\omega_i,\omega_o)L_i(x,\omega_i)(n\cdot\omega_i)_+\,d\omega_i$, where $f_r$ is the bidirectional reflectance distribution function (BRDF, sr^-1) and $(s)_+=\max(0,s)$. Incident radiance may include direct and indirect light; an additional visibility term must apply only to its corresponding direct paths to avoid double counting. Ideal Lambertian diffuse reflection has $f_r=\rho/\pi$, $0\le\rho\le1$; it is not a universal model of metallic highlights, subsurface scattering or general materials. Sources: Pharr, Jakob & Humphreys, [Physically Based Rendering, 4e §4.3.1](https://pbr-book.org/4ed/Radiometry%2C_Spectra%2C_and_Color/Surface_Reflection) and [§9.2](https://www.pbr-book.org/4ed/Reflection_Models/Diffuse_Reflection), original online text checked 2026-12-15. See LIB-501 for radiometric calibration.

### Photometric Stereo & Complementary Lighting

`[DERIVATION]` Fix camera and object, assume known distant directional illumination directions and intensities, linear radiometric calibration, Lambertian reflection, unsaturated measurements without shadow or unmodeled indirect light. Let $g=\rho n$, with known illumination intensities and scale factors included in the rows of $L$, giving per-pixel $y=Lg+\epsilon$. If $L$ has full column rank (3) and $g\ne0$, least squares gives $\hat g=L^\dagger y$, $\hat\rho=\|\hat g\|$ and $\hat n=\hat g/\|\hat g\|$; check estimated reflectance feasibility and error. Full rank does not guarantee good conditioning; singular values govern noise amplification. Under one normalized light, $(\rho,n_z)=(0.4,1)$ and $(0.5,0.8)$ both yield 0.4; repeated identical lighting retains rank 1. Three independent directions can separate reflectance and normal under these assumptions. Source: Woodham (1980), [Photometric method for determining surface orientation from multiple images, §§I–III](https://www.cs.ubc.ca/~woodham/papers/Woodham80c.pdf), pp.139,141 page images checked; matrix and counterexample are direct derivations.

`[SAFETY_BOUND]` Shadows, highlights and occlusion can invalidate the linear model. Recheck rank and conditioning per pixel after masking; do not interpret zero brightness as a valid zero dot product. Unknown illumination, intensity drift, object motion and non-Lambertian reflection require different models. Normals are not absolute depth; integration additionally needs integrability and boundary/scale references. The preceding shadow synthesis attenuation and angular threshold are compositing heuristics, not calibrated inverse laws; distinguish attenuation from transmittance and separately audit consistency of the existing code and specification. Do not infer physical truth from them. Compare re-reading archived images, controlled lighting acquisition and extra hardware acquisition/calibration costs, then validate against an independent task reference; intensity variation alone does not prove added identifiable information (LIB-101, LIB-502). Scattering, indirect-light inversion and fuller co-design remain separate increments.


---

## 2. Production Implementation: Context-Aware Placement & Shadow Engine

```python
import numpy as np

class ContextAwarePlacementEngine:
    """
    Context-aware projective bounding box and contact shadow synthesis engine.
    Aligns with RULE-408-01 ~ RULE-408-03.
    """
    def __init__(self, focal_length_px: float = 800.0, principal_point: tuple = (256.0, 256.0)):
        self.fy = focal_length_px
        self.cx, self.cy = principal_point

    def compute_bounding_box(
        self,
        footprint_pixel: tuple,
        depth_val: float,
        real_height_m: float,
        aspect_ratio: float = 0.35
    ) -> tuple:
        assert depth_val > 0.2, f"Invalid depth: {depth_val}m"
        u, v = footprint_pixel
        height_px = (self.fy * real_height_m) / depth_val
        width_px = height_px * aspect_ratio
        ymin, ymax = int(v - height_px), int(v)
        xmin, xmax = int(u - width_px / 2), int(u + width_px / 2)
        return (max(0, ymin), max(0, xmin), ymax, xmax)

    @staticmethod
    def generate_shadow_mask(
        object_mask: np.ndarray,
        light_direction: tuple,
        shadow_length_factor: float = 0.6
    ) -> np.ndarray:
        dx, dy = light_direction
        H, W = object_mask.shape
        shadow = np.zeros((H, W), dtype=np.float32)
        y_indices, x_indices = np.where(object_mask > 0)
        if len(y_indices) == 0:
            return shadow
        base_y = np.max(y_indices)
        contact_points = [(y, x) for y, x in zip(y_indices, x_indices) if y > base_y - 15]
        for cy, cx in contact_points:
            for step in range(1, int(30 * shadow_length_factor)):
                sy, sx = int(cy - dy * step), int(cx - dx * step)
                if 0 <= sy < H and 0 <= sx < W:
                    decay = np.exp(-step / (10 * shadow_length_factor))
                    shadow[sy, sx] = max(shadow[sy, sx], decay * 0.7)
        return np.clip(shadow, 0.0, 1.0)
```

---

## 3. Invariants & Implementation Specifications

### [RULE-408-01] Perspective Scale & Vanishing Point Tolerance
- **Contract Level**: `CRITICAL_INVARIANT`
- **Specification**: Synthesized object bounding boxes MUST NOT deviate by more than $\pm 10\%$ ($h_{\text{px}} / h_{\text{theory}} \in [0.90, 1.10]$) from pinhole projective geometry calculated from estimated scene vanishing points and metric depth maps [SAFETY_BOUND].
- **Violation Consequence**: Scale-inconsistent composite objects violate fundamental perspective laws, immediately revealing synthetic visual manipulation.

### [RULE-408-02] Contact Shadow Angular Alignment Guardrail
- **Contract Level**: `HIGH_INVARIANT`
- **Specification**: Synthesized object contact shadows MUST align within an angular tolerance of $15^\circ$ with dominant scene lighting vectors estimated from background ambient illumination, and contact seam attenuation MUST satisfy $S \ge 0.70$ [HEURISTIC].
- **Violation Consequence**: Inconsistent shadow casting breaks physical plausibility and triggers high human perceptual dissonance.

### [RULE-408-03] Color Harmonization Earth Mover's Distance SLA
- **Contract Level**: `QUALITY_BOUND`
- **Specification**: Composited object color distributions MUST be harmonized such that color histogram Earth Mover's Distance (EMD) against the surrounding $50\text{px}$ ambient background neighborhood satisfies $\text{EMD} \le 0.08$ [TARGET].
- **Violation Consequence**: Unharmonized composite foregrounds display conspicuous color cast and illumination boundary discontinuities.

## 4. Canonical References

1. **Zhang, L., et al.** (2023). *Adding Conditional Control to Text-to-Image Diffusion Models*. **ICCV 2023**.
2. **Yang, L., et al.** (2024). *Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data*. **CVPR 2024**.
3. **Chen, X., et al.** (2024). *AnyDoor: Zero-shot Object-level Image Customization*. **CVPR 2024**.
4. **Sheng, L., et al.** (2023). *ShadowDiffusion: When Degradation Prior Meets Diffusion Model for Shadow Removal and Synthesis*. **CVPR 2023**.
5. **Ke, Z., et al.** (2022). *Harmonizer: Unified Image Harmonization with High-Pass and Low-Pass Filtering*. **IEEE TPAMI 2022**.
