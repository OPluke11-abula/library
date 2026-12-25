---
call_number: LIB-602
status: source-verified
invariants_count: 3
title: Modern LLM Architecture & Scaling Laws (Agent Edition)
module: LLM-Core
category: Architecture-Core
audience:
  - Autonomous-Agent
  - Graduate-PhD
  - LLM-Engineer
math_foundations:
  - Chinchilla Compute-Optimal Frontier (Hoffmann et al.)
  - SwiGLU Gated Activation Mathematics
  - Grouped-Query Attention (GQA) Memory Budgeting
  - Weight Tying Dot-Product Space (W_out = W_emb^T)
hardware_target:
  - Tensor Parallelism & Pipeline Parallelism Clusters
created: 2026-09-17
author: Luke
tags:
  - llm
  - scaling-laws
  - chinchilla
  - swiglu
  - gqa
  - rmsnorm
prerequisites:
  - "[[LIB-102 Probability, Information Theory & Variational Inference (Agent EN)]]"
  - "[[LIB-104 Convex Optimization & Gradient Descent (Agent EN)]]"
  - "[[LIB-203 Computer Architecture & Hardware-Aware Deep Learning (Agent EN)]]"
  - "[[LIB-405 Attention Mechanism & Transformer Revolution (Agent EN)]]"
successors:
  - "[[LIB-506 LLM-Grounded 3D Scene QA, Hierarchical Scene Graphs & Embodied Navigation (Agent EN)]]"
  - "[[LIB-603 Dense Retrieval, RAG & Cache-Augmented Generation Architecture (Agent EN)]]"
  - "[[LIB-703 LLM Agent Cognitive Architecture & Protocols (Agent EN)]]"
  - "[[LIB-802 Quantization Mathematics & Low-Precision Inference (Agent EN)]]"
  - "[[LIB-906 LLM Conversational Epistemic Revision (Agent EN)]]"
aliases:
  - tokenization
  - logits
  - softmax
  - autoregressive generation
  - kv cache
  - decoding
last_verified: 2026-12-26
---

> 🌐 **Language / 語言**: [🇹🇼 繁體中文 (Traditional Chinese)](../../06_%E8%87%AA%E7%84%B6%E8%AA%9E%E8%A8%80%E8%99%95%E7%90%86%E8%88%87%E5%A4%A7%E8%AA%9E%E8%A8%80%E6%A8%A1%E5%9E%8B/LIB-602%20%E7%8F%BE%E4%BB%A3%E5%A4%A7%E8%AA%9E%E8%A8%80%E6%A8%A1%E5%9E%8B%E6%9E%B6%E6%A7%8B%E8%A7%A3%E5%89%96%E8%88%87%E7%B8%AE%E6%94%BE%E5%AE%9A%E5%BE%8B%20%28Modern%20LLM%20Architecture%20%26%20Scaling%20Laws%29.md) | 🇺🇸 **English (AI Agent & Research Edition)**

# Modern Large Language Model Architectures & Empirical Scaling Laws

## Conceptual Coordinates & Topological Navigation
- **Prerequisites**: [[LIB-102 Probability, Information Theory & Variational Inference (Agent EN)]], [[LIB-104 Convex Optimization & Gradient Descent (Agent EN)]], [[LIB-203 Computer Architecture & Hardware-Aware Deep Learning (Agent EN)]], [[LIB-405 Attention Mechanism & Transformer Revolution (Agent EN)]].
- **Successors**: [[LIB-506 LLM-Grounded 3D Scene QA, Hierarchical Scene Graphs & Embodied Navigation (Agent EN)]], [[LIB-603 Dense Retrieval, RAG & Cache-Augmented Generation Architecture (Agent EN)]], [[LIB-703 LLM Agent Cognitive Architecture & Protocols (Agent EN)]], [[LIB-802 Quantization Mathematics & Low-Precision Inference (Agent EN)]], [[LIB-906 LLM Conversational Epistemic Revision (Agent EN)]].

## 1. Conceptual Mental Model

Modern generative Large Language Models (such as LLaMA-3, Mistral, and Gemma) depart substantially from the original 2017 Vaswani Transformer. Standard Post-LN was abandoned due to vanishing gradient instabilities; absolute positional embeddings were supplanted by RoPE; ReLU was replaced by SwiGLU; standard Multi-Head Attention was replaced by Grouped-Query Attention (GQA) to tame the explosive memory footprint of the Key-Value (KV) cache; and Weight Tying (sharing input embedding and output projection matrices) has become a classic strategy for parameter efficiency. Understanding these architectural transitions is vital for optimizing agent inference throughput.

---

## 2. Mathematical Formalization

### 1. The Chinchilla Scaling Law (Hoffmann et al., 2022)
Under a fixed computational budget of $C \approx 6 N D$ FLOPs (where $N$ is parameter count and $D$ is training token count), empirical risk models follow a power-law frontier:
$$L(N, D) = E + \frac{A}{N^\alpha} + \frac{B}{D^\beta}$$
where $E$ is irreducible loss.
The optimal compute allocation condition requires:
$$N_{\text{opt}} \propto C^a, \quad D_{\text{opt}} \propto C^b, \quad a = \frac{\beta}{\alpha + \beta} \approx 0.5, \quad b = \frac{\alpha}{\alpha + \beta} \approx 0.5$$
**Crucial Finding**: For compute-optimal performance, model parameters and token counts MUST scale equally in a **1:20 ratio** (~20 tokens per model parameter). Models like Chinchilla 70B trained on 1.4T tokens systematically outperform oversized under-trained models like Gopher 280B.

### 2. Modern Architectural Primitives
1. **RMSNorm & SFU Hardware Mapping** `[FACT]` `[DERIVATION]`:
   Dispenses with mean re-centering in LayerNorm, scaling purely by the root mean square of activations:
   $$\text{RMSNorm}(x) = x \odot \text{rsqrt}\left( \frac{1}{d} \sum_{i=1}^d x_i^2 + \epsilon \right) \odot \gamma$$
   - **SFU Hardware Instruction Pipeline**: Instead of dividing by the square root, production backends issue `torch.rsqrt`, emitting native NVIDIA SASS instruction `MUFU.RSQ` (PTX `rsqrt.approx.f32`) on Special Function Units (SFUs) and converting costly vector division into single-cycle Fused Multiply-Add (FMA) arithmetic.
   - **Pre-RMSNorm Identity Highway**: Positioned prior to attention and feed-forward sublayers (Pre-Norm), preserving an uninterrupted gradient residual highway $\frac{\partial x_L}{\partial x_0} = \mathbf{I} + \dots$ that stabilizes ultra-deep training dynamics in LLaMA, Mistral, and Qwen.
2. **Dynamic Tanh (DyT) & Normalization-Free Frontiers** `[LITERATURE_RESULT]` `[FACT]` `[DERIVATION]`:
   Zhu, He, LeCun, Liu et al. (Meta FAIR, CVPR 2025, arXiv:2503.01817) proved that explicit statistical normalization layers can be replaced entirely by an element-wise bounded non-linearity:
   $$\text{DyT}(x) = \gamma \odot \tanh(\alpha x) + \beta$$
   - **Zero Cross-Lane Reduction Overhead**: RMSNorm still mandates a reduction across the hidden dimension $d$ (requiring Warp Shuffle `__shfl_down_sync` instructions across the 32 threads in each warp). DyT operates purely element-wise with zero intra-warp synchronization.
   - **100% Kernel Fusion Epilogue**: Executed directly on GPU SFUs (`tanh.approx.f32`), DyT fuses entirely into preceding GEMM projection epilogues, bypassing DRAM/HBM roundtrips.
   - **Bounded Saturation Mechanism**: DyT restricts dynamic activation ranges to $[-1, 1]$, preventing gradient explosion in deep Transformers while matching or surpassing RMSNorm performance.
3. **SwiGLU Activation Function**:
   Gated linear unit with Swish activation $\text{Swish}(x) = x \cdot \sigma(\beta x)$:
   $$\text{SwiGLU}(x) = \left( \text{Swish}(x W_{\text{gate}}) \odot (x W_{\text{up}}) \right) W_{\text{down}}$$
   Expands intermediate MLP dimension to $d_{\text{ffn}} = \left\lfloor \frac{8}{3} d_{\text{model}} \right\rfloor$.
4. **Grouped-Query Attention (GQA)**:
   Standard MHA maintains $H$ query heads and $H$ key/value heads. In GQA, $H_Q$ query heads share $H_{KV}$ key/value heads (where $H_Q = G \times H_{KV}$):
   $$\text{KV Cache Memory Compression Factor} = \frac{H_Q}{H_{KV}}$$
   For LLaMA-3 70B ($H_Q = 64, H_{KV} = 8$), KV cache memory is reduced by **$8 \times$**, enabling $128\text{K}$ context window deployments.
5. **Weight Tying (Token Embedding = LM Head)** `[FACT]` `[DESIGN_DECISION]` `[LITERATURE_RESULT]`:
   At the two boundaries of the language model exist massive matrices: the input embedding $W_{\text{emb}} \in \mathbb{R}^{V \times d}$ and the output pre-softmax projection $W_{\text{out}} \in \mathbb{R}^{d \times V}$.
   **Weight Tying** (Press & Wolf, 2017) enforces the structural constraint $W_{\text{out}} = W_{\text{emb}}^T$.
   - **Dot-Product Similarity Intuition**: Conceptually, it reframes the LM Head not as an independent classifier, but as a similarity space where the output hidden state $h$ is dot-producted against the initial input token representations to find the closest match.
   - **Parameter Compression**: By tying these weights, models save roughly $20\%$ of their total parameters (e.g., saving $\sim 38.5\text{M}$ parameters on GPT-2 Small where $V \approx 50,257$ and $d = 768$), making it a crucial technique for lightweight architectures (e.g., Gemma 2B).
   - **Expressivity Trade-off**: Enforcing the same representation space for semantic input meaning and output probability prediction can bound theoretical capacity. Consequently, ultra-large modern models (like LLaMA-3 70B) often **untie** these weights to maximize capacity and predictive accuracy.
6. **Sparse Mixture-of-Experts (MoE) Routing & Active Parameter Economics** `[FACT]` `[DERIVATION]` `[LITERATURE_RESULT]`:
   Instead of activating all $N_{\mathrm{total}}$ parameters per token, Sparse MoE layers (Fedus et al., JMLR 2022) partition the FFN into $E$ experts $\{\mathrm{FFN}_e\}_{e=1}^E$ and route each token $x$ to the Top-$k$ experts ($k \in \{1, 2\} \ll E$) via a learned router $W_g \in \mathbb{R}^{d \times E}$:
   $$y = \sum_{e \in \mathcal{T}_k(x)} G(x)_e \cdot \mathrm{FFN}_e(x), \quad G(x) = \mathrm{Softmax}\left(\mathrm{TopK}(x W_g, k)\right)$$
   - **Decoupling Capacity ($N_{\mathrm{total}}$) from Bandwidth Footprint ($N_{\mathrm{active}}$)**: While VRAM capacity must hold $N_{\mathrm{total}}$, per-token FLOPs and HBM weight-streaming bytes during autoregressive decoding (Batch Size $B=1$, Arithmetic Intensity $\mathcal{I} \approx 1\text{ OP/Byte}$, strictly Memory-Bandwidth Bound) scale only with $N_{\mathrm{active}} \approx N_{\mathrm{attn}} + \frac{k}{E} N_{\mathrm{FFN}}$, accelerating token generation by $\sim \frac{N_{\mathrm{total}}}{N_{\mathrm{active}}}$ over a dense model of equal total size `[DERIVATION]`.
   - **Hardware Spectrum Alignment (GPU HBM vs. Unified Memory vs. Deterministic SRAM LPU)**: Discrete GPUs (RTX 4090 24GB / RTX 5090 32GB / H100 80GB) deliver $1.0\text{--}3.35\text{ TB/s}$ HBM/GDDR bandwidth but face strict VRAM capacity ceilings; Unified Memory SoCs (Apple Silicon up to 512GB, AMD Ryzen AI Max+ 395 / NVIDIA DGX Spark 128GB LPDDR5x) eliminate PCIe offloading bottlenecks to host massive MoE models locally; deterministic SRAM architectures (Groq LPU, $\sim 80\text{ TB/s}$ on-chip SRAM) bypass external DRAM caches entirely for ultra-low-latency token streaming `[FACT]` `[DESIGN_DECISION]`.
7. **Three-Stage Training Pipeline, `<think>` Test-Time Compute Scaling & Knowledge Compression Limits** `[FACT]` `[DERIVATION]` `[LITERATURE_RESULT]`:
   - **Pre-training $\to$ SFT $\to$ Post-training RL Alignment**: Modern frontier LLMs optimize three sequential objectives: (1) **Pre-training** on web-scale corpora via next-token cross-entropy $\mathcal{L}_{\mathrm{PT}}(\theta) = -\sum_t \log P_\theta(x_t \mid x_{<t})$ to build the Base Model; (2) **Supervised Fine-Tuning (SFT)** on curated instruction trajectories; and (3) **Post-training RL** (e.g., RLHF/RLVR via GRPO, Guo et al., 2025, arXiv:2501.12948) maximizing $\mathbb{E}_{o \sim \pi_\theta}[R(q, o) - \beta \mathbb{D}_{\mathrm{KL}}(\pi_\theta \parallel \pi_{\mathrm{ref}})]$ `[FACT]`.
   - **Structured `<think>...</think>` Test-Time Compute & Domain Reasoning Distillation**: Reasoning models marginalize over an explicit $M$-token internal Chain-of-Thought scratchpad $z_{1:M}$ enclosed within `<think>` and `</think>` tags before emitting final response $y$:
     $$P_\theta(y \mid x) = \sum_{z_{1:M}} P_\theta(y \mid x, z_{1:M}) P_\theta(z_{1:M} \mid x)$$
     This scales inference compute dynamically as $O((M + |y|) \cdot N_{\mathrm{active}})$ `[DERIVATION]`. Furthermore, while general-purpose reasoning models (e.g., DeepSeek-R1) learn broad open-domain search, narrow single-domain tasks can distill specialized `<think>` schemas to achieve higher accuracy at lower token latency $M$ `[DESIGN_DECISION]`.
   - **Karpathy's Knowledge Compression Barrier vs. Sparse RL Credit Assignment**: Pre-training forces parameter matrices to entangle rote factual memorization with generalizable cognitive circuits across noisy internet text; meanwhile, outcome-driven RL over thousand-token rollouts $z_{1:M}$ suffers from severe **credit assignment sparsity**—broadcasting a single terminal scalar reward $R \in \{0, 1\}$ across thousands of intermediate tokens risks reinforcing spurious reasoning steps `[FACT]` `[HYPOTHESIS]`.


### 3. The Generation Pipeline: Tokenization to Autoregressive Decoding `[FACT]`

1. **Tokenization**: text is split into subword **tokens** and mapped to vocabulary indices. Tokens are neither characters nor words; all model input/output is token-level, so "next-character prediction" is a misnomer — it is **next-token prediction**.
2. **Embedding + backbone**: indices are embedded, position information is added, and stacked attention/FFN layers (LIB-405) build contextual representations under a causal mask (past only) and a padding mask (real positions only).
3. **Logits**: the final position's hidden vector $h$ is projected by the LM head to $z = hW_{\text{out}} \in \mathbb{R}^V$ — one unnormalized score per candidate token, not a single number. Logits may be negative and need not sum to 1.
4. **Softmax + decoding policy**: Softmax yields a distribution; the **decoding policy** makes the choice — greedy (argmax, deterministic), sampling (draw from the distribution), temperature $T$ (divide logits by $T$; $T<1$ sharper, $T>1$ flatter), top-$k$ (keep $k$ best), top-$p$/nucleus (keep the smallest set with cumulative mass $\ge p$). Same weights and prompt with different decoding give different outputs; report decoding settings with any evaluation.
5. **Autoregressive loop**: the chosen token is appended and becomes the next input, $P_\theta(x_{1:T})=\prod_t P_\theta(x_t\mid x_{<t})$, until an end token or length limit. Training computes all positions in parallel under the causal mask; generation is inherently serial — the root cause of inference latency.
6. **KV cache** stores past keys/values (intermediate activations) so each step computes only the new token's Q/K/V. It is an inference-time compute optimization: it updates no parameters, persists no knowledge beyond the session, and must not be confused with learning. Likewise, retrieved text entering the context (RAG, LIB-603) conditions generation without updating weights; learning happens only when training updates parameters by gradient descent.

---

## 3. Production KV Cache Budgeting & Modern Layer Implementation

### 1. KV Cache Budgeting Formula
$$\text{KV Cache Memory (Bytes)} = 2 \times B \times S \times L \times H_{KV} \times d_k \times \text{BytesPerElement}$$
For a sequence length $S = 32,768$, batch size $B = 4$, $L = 32$, $H_{KV} = 8$, $d_k = 128$, with FP16 ($\text{BytesPerElement} = 2$):
$$\text{Memory} = 2 \times 4 \times 32768 \times 32 \times 8 \times 128 \times 2 = 17,179,869,184 \text{ Bytes} \approx 16.0 \text{ GB}$$

### 2. PyTorch Normalization & DyT Reference Implementations
```python
import torch
import torch.nn as nn

class RMSNorm(nn.Module):
    def __init__(self, dim: int, eps: float = 1e-6):
        super().__init__()
        self.eps = eps
        self.weight = nn.Parameter(torch.ones(dim))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        rms = torch.rsqrt(x.pow(2).mean(-1, keepdim=True) + self.eps)
        return x * rms * self.weight

class DynamicTanh(nn.Module):
    """
    DyT (Zhu et al., CVPR 2025) - Element-wise bounded normalization alternative.
    """
    def __init__(self, dim: int, alpha_init: float = 0.5):
        super().__init__()
        self.alpha = nn.Parameter(torch.tensor(alpha_init))
        self.gamma = nn.Parameter(torch.ones(dim))
        self.beta = nn.Parameter(torch.zeros(dim))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.gamma * torch.tanh(self.alpha * x) + self.beta
```

---

## 4. Agent Invariants & Decision Protocols

### [RULE-602-01] Chinchilla Optimal Compute Budget Allocation Invariant
- **Contract Level**: `CRITICAL_INVARIANT`
- **Specification**: In autoregressive language model pretraining under compute budget $C \approx 6 N D$, model parameter count $N$ and training token count $D$ MUST be scaled in equal proportion ($N \propto \sqrt{C}, D \propto \sqrt{C}$), maintaining $D \ge 20 N$.
- **Violation Consequence**: Training parameter-heavy models on insufficient token counts wastes compute and yields undertrained, suboptimal downstream models.

### [RULE-602-02] KV Cache Memory Allocation Invariant
- **Contract Level**: `RESOURCE_CONSTRAINT`
- **Specification**: Production LLM serving engines MUST deploy Grouped-Query Attention (GQA, $H_{KV} \le H_Q / 4$) or Multi-Query Attention (MQA) when serving contexts exceeding $16\text{K}$ tokens. KV cache allocations MUST be pre-calculated using PagedAttention: $\text{Mem}_{\text{KV}} = 2 \times 2 \times n_{\text{layers}} \times n_{\text{heads, kv}} \times d_{\text{head}} \times B \times L_{\text{seq}}$ bytes, guaranteeing $\ge 96\%$ effective memory utilization without fragmentation.
- **Violation Consequence**: Uncompressed multi-head attention KV caching consumes over $80\%$ of GPU memory, bottlenecking serving concurrency.

### [RULE-602-03] RMSNorm Numerical Stability & Epsilon Guardrail
- **Contract Level**: `BOUNDARY_GUARD`
- **Specification**: Root Mean Square Normalization (RMSNorm) MUST configure variance epsilon $\epsilon \ge 10^{-6}$ and enforce FP32 accumulation when computing $\text{mean}(x^2)$ under FP16 mixed-precision before invoking `rsqrt` and casting back to FP16.
- **Violation Consequence**: Squaring activations directly in FP16 risks exceeding the FP16 maximum representable value ($65504$), causing `Inf`/`NaN` overflow and catastrophic gradient collapse in deep Transformer blocks.

---

## 5. Canonical & Peer-Reviewed References

1. **Compute-Optimal LLMs (NeurIPS Oral)**
   - *Paper*: Hoffmann, J., et al. (2022). "Training Compute-Optimal Large Language Models." *NeurIPS 2022*, 35, 30016-30030.
2. **Empirical Scaling Laws**
   - *Paper*: Kaplan, J., et al. (2020). "Scaling Laws for Neural Language Models." *arXiv:2001.08361*.
3. **RMSNorm Foundations**
   - *Paper*: Zhang, B., & Sennrich, R. (2019). "Root Mean Square Layer Normalization." *NeurIPS 2019*.
4. **Transformers without Normalization (CVPR)**
   - *Paper*: Zhu, J., He, K., LeCun, Y., Liu, Z., et al. (2025). "Transformers without Normalization." *CVPR 2025*. arXiv: [2503.01817](https://arxiv.org/abs/2503.01817).
   - *Core Contribution*: Proved that element-wise Dynamic Tanh (DyT) can eliminate LayerNorm/RMSNorm while eliminating warp reduction bottlenecks.
5. **PagedAttention & vLLM (SOSP)**
   - *Paper*: Kwon, W., et al. (2023). "Efficient Memory Management for Large Language Model Serving with PagedAttention." *SOSP 2023*, pp. 611-626.
6. **Grouped-Query Attention (EMNLP)**
   - *Paper*: Ainslie, J., et al. (2023). "GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints." *EMNLP 2023*.
7. **Weight Tying**
   - *Paper*: Press, O., & Wolf, L. (2017). "Using the Output Embedding to Improve Language Models." *EACL 2017*.
   - *Core Contribution*: Demonstrated that tying the input embedding and output projection matrices significantly reduces parameter count while enhancing language model performance.
8. **Switch Transformers & Sparse MoE Scaling (JMLR)**
   - *Paper*: Fedus, W., Zoph, B., & Shazeer, N. (2022). "Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity." *Journal of Machine Learning Research (JMLR)*, 23(120), 1–39. arXiv: [2101.03961](https://arxiv.org/abs/2101.03961).
9. **DeepSeek-R1 & Reinforcement Learning for Reasoning (arXiv 2025)**
   - *Paper*: DeepSeek-AI, Guo, D., et al. (2025). "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning." *arXiv:2501.12948*.

