---
call_number: LIB-509
status: reviewed
invariants_count: 5
title: Egocentric Episodic Memory & Visual Query Localization (Agent EN)
module: Computer-Vision
category: Egocentric-Episodic-Memory-and-Visual-Query-Localization
audience:
  - Autonomous-Agent
  - Graduate-PhD
  - Senior-ML-Engineer
math_foundations:
  - Streaming Memory Write/Read Contracts & Last-Observed Semantics
  - Data Association under Identity Uncertainty (IoU Gating vs. Probabilistic Association)
  - Spatiotemporal IoU Metrics & Loose-Threshold Success Semantics
  - Oracle Ablation Decomposition (Detection vs. Tracking Bottleneck Attribution)
hardware_target:
  - Wearable Egocentric Streaming (UNVERIFIED device capability)
  - Edge–Cloud Memory/Query Split (design space, not measured)
created: 2026-12-26
author: Library Maintenance
tags:
  - computer-vision
  - egocentric-vision
  - episodic-memory
  - visual-query-localization
  - ego4d
  - esom
  - data-association
  - adaptive-memory
prerequisites:
  - "[[LIB-503 Modern Object Detection, Localization & Occlusion Reliability (Agent EN)]]"
  - "[[LIB-502 Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion (Agent EN)]]"
  - "[[LIB-603 Dense Retrieval, RAG & Cache-Augmented Generation Architecture (Agent EN)]]"
  - "[[LIB-801 Model Calibration & Uncertainty Estimation (Agent EN)]]"
  - "[[LIB-102 Probability, Information Theory & Variational Inference (Agent EN)]]"
successors:
  - "[[LIB-505 Open-Vocabulary 3D Gaussian Splatting & Semantic Retrieval (Agent EN)]]"
  - "[[LIB-506 LLM-Grounded 3D Scene QA, Hierarchical Scene Graphs & Embodied Navigation (Agent EN)]]"
  - "[[LIB-905 Frontier Vision & Multimodal Capstone Blueprints (Agent EN)]]"
aliases:
  - egocentric episodic memory
  - visual query localization
  - OVQ2D
  - online VQ2D
  - ESOM
  - Ego4D episodic memory
  - object retrieval
  - data association
  - adaptive visual memory
last_verified: 2026-12-26
sources:
  - "ESOM, WACV 2026 (Open Access PDF, full text verified 2026-12-26)"
  - "Ego4D Episodic Memory official benchmark documentation"
  - "EGO4D/episodic-memory repository (MIT code; dataset under license agreement)"
applicability:
  - egocentric-streaming
  - last-observed-location-semantics
  - oracle-results-are-upper-bounds-not-deployable
  - hardware-capability-unverified
---

> 🌐 **Language / 語言**: [🇹🇼 繁體中文 (Traditional Chinese)](../../05_%E8%A8%88%E7%AE%97%E6%A9%9F%E8%A6%96%E8%A6%BA%E8%88%87%E9%AB%98%E7%B6%AD%E6%84%9F%E6%B8%AC/LIB-509%20%E7%AC%AC%E4%B8%80%E4%BA%BA%E7%A8%B1%E6%83%85%E7%AF%80%E8%A8%98%E6%86%B6%E8%88%87%E8%A6%96%E8%A6%BA%E6%9F%A5%E8%A9%A2%E5%AE%9A%E4%BD%8D%20%28Egocentric%20Episodic%20Memory%20%26%20Visual%20Query%20Localization%29.md) | 🇺🇸 **English (AI Agent & Research Edition)**

# Egocentric Episodic Memory & Visual Query Localization

## Conceptual Coordinates & Topological Navigation
- **Prerequisites**: [[LIB-503 Modern Object Detection, Localization & Occlusion Reliability (Agent EN)]], [[LIB-502 Camera Projective Geometry, Epipolar Geometry & Structure-from-Motion (Agent EN)]], [[LIB-603 Dense Retrieval, RAG & Cache-Augmented Generation Architecture (Agent EN)]], [[LIB-801 Model Calibration & Uncertainty Estimation (Agent EN)]], [[LIB-102 Probability, Information Theory & Variational Inference (Agent EN)]].
- **Successors**: [[LIB-505 Open-Vocabulary 3D Gaussian Splatting & Semantic Retrieval (Agent EN)]], [[LIB-506 LLM-Grounded 3D Scene QA, Hierarchical Scene Graphs & Embodied Navigation (Agent EN)]], [[LIB-905 Frontier Vision & Multimodal Capstone Blueprints (Agent EN)]].
- **Core Scope**: No existing volume covers visual memory `[FACT]`. This volume formalizes streaming egocentric query localization — deciding what to remember before the query exists, answering only from memory afterwards — with Ego4D Episodic Memory as task authority and ESOM (WACV 2026) as the audited online-method sample. Verified facts, author-reported numbers, and UNVERIFIED items are kept strictly separate. No deployable object-retrieval performance is claimed `[SAFETY_BOUND]`.

> **Evidence tags**: `[FACT]` = checked against primary sources; `[LITERATURE_RESULT]` = author-reported, not reproduced here; `UNVERIFIED` = not stated in sources or not yet audited. Performance/efficiency numbers are author-reported unless noted.

---

## 1. Task Definitions: VQ2D, OVQ2D, and Location Semantics

- **Offline VQ2D** `[FACT]`: input = egocentric clip + query object crop; output = **response track**, per-frame 2D boxes over the object's last appearance. The method may re-scan the whole clip, including frames after the query moment: retrospective retrieval.
- **Online OVQ2D** (ESOM, WACV 2026) `[FACT]`: frames stream past **exactly once**; at query time only the accumulated compact memory may be used to return the last-appearance response track. Author-positioned as application-driven. Three structural difficulties: (1) decide what to store before the query is known; (2) maintain multiple appearances and which is "last" online; (3) bind retrievable representations at write time — no re-encoding from raw video at query time.
- **Location semantics contract** `[SAFETY_BOUND]`: every answer must distinguish **Last Observed Location** (strongest statement memory supports), **Inferred Location** (model/prior guess; must be labeled with uncertainty), and **Unknown/Stale State** (insufficient or expired information; correct behavior is abstention or explicit staleness). High model confidence never converts an unobserved object's current position into known fact `[FACT]`.

## 2. Ego4D Episodic Memory Benchmark `[FACT]`

- Four tasks, ~74K queries / 800h total: **VQ2D** (visual query 2D; the professor's visual-memory/object-retrieval direction maps here), **VQ3D**, **NLQ** (natural language queries), **MQ** (moments queries). Inputs/outputs/metrics differ; **never compare numbers across tasks** `[SAFETY_BOUND]`.
- VQ2D output is a per-frame response track scored by spatiotemporal overlap. Official validation baselines: SiamRCNN success **43.244**, Improved **47.903** `[FACT]`; 43.244 cross-checks against ESOM Table 2 `[FACT]`. Offline two-stage baseline cost ≈ 8-GPU 24h + 1–2h tracking (reported) — an offline resource regime, not directly comparable to online efficiency.
- Splits `vq_train`/`val`/`test_unannotated` (EvalAI). **Licensing**: signed Ego4D License Agreement required, ~48h approval, 14-day AWS credentials; code is MIT but **data is not a free download** `[FACT]`. Sizes: full >5TB, Full Primary ~7.1TB, benchmark clips ~1TB; VQ2D minimum is in principle VQ clips + annotations, but the official flow downloads full_scale first (80-core, 12–24h); **actual minimum download UNVERIFIED**. Never state total Ego4D size as the VQ2D requirement `[SAFETY_BOUND]`.

## 3. ESOM Method: Object Memory, OMP, QRL `[FACT]`

Structure audited from the full paper; numbers in §4 are author-reported.

- **Object Memory**: instance records `[t, bbox, RGB frame, relevance]`. On write discontinuity the previous continuous segment is **deleted** — only the most recent appearance is kept; earlier episodes are actively discarded. Direct implementation of Last-Observed semantics: "second-to-last location" is structurally unanswerable `[FACT]`. Storing RGB frames carries privacy/capacity cost.
- **OMP (write path)**: OT maintains existing IDs (confidence > λ_ot); OD discovers new objects (confidence > λ_od and IoU ≤ λ_iou dedup gate). Association is **IoU geometry gating**, not probabilistic identity inference. **No cross-disappearance re-identification**: a reappearing object becomes a new ID; identity continuity is recovered only via QRL representation matching at query time. Binary **relevance filtering** at write time; ablation (author-reported): disabling it drops Succ 4.02% → 2.68% and raises query time 3.1s → 24.8s `[LITERATURE_RESULT]` — memory-content selection is a first-class design variable.
- **QRL (query path)**: query features vs c=1 memory patches, averaged per object; max similarity > λ_ret declares a hit and returns the response track. Siam-RCNN beats DINOv2 under dual-oracle (81.92% vs 76.00%, author-reported) `[LITERATURE_RESULT]`; oracle-condition comparisons need not preserve ordering in real configurations.
- **Metrics** `[FACT]`: %tAP25, %stAP25, **%Succ** (spatiotemporal IoU ≥ **0.05** — a loose threshold that must be stated with every Succ number `[SAFETY_BOUND]`), Size, Time. Data: Ego4D VQ2D 433h / 54 scenarios / 22K queries (author-reported); **split UNVERIFIED**; Size denominator and Time hardware **UNVERIFIED**.

## 4. Results: Real vs Oracle, Erratum, Incomparable Baselines

Author-reported, Succ threshold IoU ≥ 0.05 `[LITERATURE_RESULT]`:

| Configuration | Succ | Note |
|---|---|---|
| YOLO + EgoSTARK (best real) | **4.02%** | 1.7GB memory, 3.1s query (denominators UNVERIFIED) |
| GDINO configs (real) | ≤0.72% | Open-vocabulary detection fares worse in this pipeline |
| OD Oracle + EgoSTARK (perfect detection) | 31.91% | Upper bound, not deployable |
| YOLO + OT Oracle (perfect tracking/association) | 40.55% | Upper bound, not deployable |
| Dual Oracle | 81.92% | Still not 100% |

- **Order-of-magnitude real/oracle gap** (4.02% vs 31.91–81.92%): the bottleneck is perception/association quality, not the query interface. 4.02% at IoU ≥ 0.05 is a benchmark number, **not deployable retrieval performance** `[SAFETY_BOUND]`.
- **Association is the tighter bottleneck**: perfect tracking (40.55%) > perfect detection (31.91%). Correct reading of the oracle decomposition; the single most decision-relevant evidence in this volume `[FACT]` (correspondence audited; see erratum).
- **Dual-oracle residual**: ~18% failure remains with perfect detection+tracking; residual error lives in QRL retrieval and memory representation — an independent error source.
- **Abstract erratum** `[FACT]`: the abstract writes "perfect object tracking (31.91%), discovery (40.55%)", but Table 1 rows 7–9, §1, and §6.1 consistently give OD Oracle = 31.91%, OT Oracle = 40.55% (Tables 3/5 agree). Abstract labels are swapped. Cite Table 1/§6.1 and note the swap; citing the abstract inverts the bottleneck attribution `[SAFETY_BOUND]`.
- **Offline numbers are not comparable** `[FACT]`: PRVQL (offline) 57.93%, 12.1GB (5-min clip assumption), 41s–8.3min; ESOM claims 7× less memory, 13× faster (author-reported) at an order-of-magnitude accuracy cost, under fundamentally different information availability. State both sides; never juxtapose 57.93% / 43.244 / 47.903 with OVQ2D numbers without the offline/online caveat `[SAFETY_BOUND]`.
- **Module-metric trap** `[LITERATURE_RESULT]`: OD-YOLO AP 13.6 / Recall 30.7. MASA has the best HOTA (50.1) yet downstream Succ 9.38 vs EgoSTARK 31.91 (same OD-Oracle condition); authors attribute this to OVQ2D needing association quality (AssA) far more than detection quality (DetA), which HOTA's composition masks. Isolated module metrics do not predict downstream memory performance; select and ablate on downstream response-track quality `[SAFETY_BOUND]`.

## 5. Failure Modes and Gaps `[FACT]`

1. **Irreversible write-time misses**: undetected objects never enter memory; OD Recall 30.7 (author-reported) means most instances are lost at write time.
2. **Association error cascade**: IoU gating errors fragment identities, duplicate records, inflate memory; no re-id, so identity continuity has no write-side guarantee.
3. **No uncertainty or calibration**: fixed λ thresholds, λ_ret calibration unreported (UNVERIFIED), no confidence output, no abstention — "not in memory" is indistinguishable from "in memory but match failed".
4. **Unbounded memory growth**: grows with stream length, worse with duplicate objects in real configs; no forgetting/compression/capacity budget — the adaptive-memory problem is unsolved in this sample.
5. **Last-segment-only semantics**: earlier episodes discarded by design; must be disclosed when citing.
6. **RGB-frame privacy cost**: raw egocentric frames stored; unaddressed in the paper.
7. **Evaluation scope**: single benchmark, split UNVERIFIED, author-adapted baselines; ESOM code/weights availability UNVERIFIED.
8. **Hardware UNVERIFIED**: OMP real-time behavior, power, and on-device feasibility unreported; wearable is motivation, not a validated deployment form. Professor's device model/access likewise UNVERIFIED — claim no specific glasses/phone/GPU configuration from this volume `[SAFETY_BOUND]`.

## 6. Gap Map vs the Professor's Direction

Professor's 2026-12-24 direction, four lines: "AI visual memory and object retrieval", ESOM (WACV 2026), Ego4D Episodic Memory, "egocentric video object retrieval based on uncertainty-aware object association and adaptive visual memory" `[FACT]`. Gap localization only; no added requirements, no contribution claims (research decisions belong to D-project Research authority).

| Direction element | ESOM status (audited) | Gap |
|---|---|---|
| Uncertainty-aware association | Hard IoU gating, no identity probability, no re-id; oracle decomposition shows association is the tightest bottleneck | **Core**: representing/propagating association uncertainty; merge/split/multi-hypothesis decisions |
| Adaptive visual memory | Binary relevance helps (ablation), but unbounded growth, no forgetting/compression/budget | **Core**: write selection and forgetting under finite budget vs query coverage |
| Answer trustworthiness | No uncertainty output, calibration, or abstention; Last-Observed vs current position not separated at the interface | **Core**: §1 semantics contract + abstention mechanism |
| Egocentric retrieval task | OVQ2D definition and benchmark interface established; real Succ 4.02% at loose threshold | Framework usable; performance orders of magnitude from usable; offline numbers not borrowable |

The three core gaps couple: association uncertainty determines write quality, memory budget determines how many hypotheses survive, answer calibration determines when the system admits ignorance. Any single-point improvement not evaluated on downstream response track + abstention quality risks the §4 module-metric trap `[SAFETY_BOUND]`.

## 7. AI Agent Inference Contracts & System Invariants

### [RULE-509-01] Oracle Citation & Erratum Guard
- **Level**: `CRITICAL_INVARIANT`
- **Precondition**: Citing ESOM or similar oracle decompositions.
- **Boundary**: Use Table 1/§6.1 correspondence (perfect detection 31.91%, perfect tracking 40.55%, dual 81.92%); disclose the abstract label swap; never attribute bottlenecks from the abstract `[FACT]`. Oracle numbers are upper bounds, never deployable or expected performance `[SAFETY_BOUND]`.
- **Guarantee**: Prevents inverted bottleneck attribution and bound-as-result claims.

### [RULE-509-02] Loose-Threshold & Cross-Setting Comparison Guard
- **Level**: `CRITICAL_INVARIANT`
- **Precondition**: Citing any VQ2D/OVQ2D Succ/AP/latency number.
- **Boundary**: ESOM Succ always with "spatiotemporal IoU ≥ 0.05" `[FACT]`. Never directly compare offline (VQ2D/PRVQL/official baselines) with online (OVQ2D); juxtaposition requires the information-availability caveat `[SAFETY_BOUND]`. Never compare across the four Episodic Memory tasks.
- **Guarantee**: Prevents systematic overestimation from loose thresholds and setting differences.

### [RULE-509-03] Last-Observed Semantics Contract
- **Level**: `SAFETY_CRITICAL`
- **Precondition**: Designing or evaluating any visual-memory retrieval answer interface.
- **Boundary**: Distinguish Last Observed / Inferred / Unknown-Stale (§1); label inference with uncertainty; abstain or disclose staleness when insufficient/expired. Never claim an unobserved object's current position is known from model confidence `[SAFETY_BOUND]`.
- **Guarantee**: Prevents memory statements masquerading as current fact.

### [RULE-509-04] Module-Metric Selection Guard
- **Level**: `QUALITY_BOUND`
- **Precondition**: Selecting detectors/trackers for a memory system or reporting ablations.
- **Boundary**: Never select or claim improvement from HOTA/AP alone; report downstream response-track metrics (Succ with threshold). Evidence: best-HOTA tracker had worst downstream Succ (9.38 vs 31.91, author-reported) `[LITERATURE_RESULT]`. Report association (AssA-type) and detection (DetA-type) quality separately.
- **Guarantee**: Prevents isolated evaluation from misleading system design.

### [RULE-509-05] Unverified-Scope Disclosure
- **Level**: `BOUNDARY_GUARD`
- **Precondition**: Citing deployment, hardware, data-access, or efficiency statements from this volume.
- **Boundary**: Mark UNVERIFIED, never fill in: ESOM split, Size denominator, Time hardware, OMP real-time/power/on-device feasibility, λ values and calibration, VQ2D minimum download, ESOM code/weights availability, professor's device model/access. Ego4D data citations must state the license gate (signed agreement, ~48h approval, 14-day credentials); never "free download" `[FACT]`.
- **Guarantee**: Prevents motivation and assumptions from being written as fact.

## 8. Peer-Reviewed References & Literature

1. **ESOM (WACV 2026)** — "Online Episodic Memory Visual Query Localization with Egocentric Streaming Object Memory", *WACV 2026*. [Open Access PDF](https://openaccess.thecvf.com/content/WACV2026/papers/Manigrasso_Online_Episodic_Memory_Visual_Query_Localization_with_Egocentric_Streaming_Object_WACV_2026_paper.pdf). Audited in full (Tables 1/2/3/5, §1, §3, §6.1); abstract oracle-label swap in §4. Code/weights availability UNVERIFIED.
2. **Ego4D Episodic Memory** — [official benchmark docs](https://ego4d-data.org/docs/benchmarks/episodic-memory/) (four tasks, response track, splits, baselines); code [`EGO4D/episodic-memory`](https://github.com/EGO4D/episodic-memory) (MIT; data under Ego4D License Agreement).
3. **Library audit record** — Batch 2 ESOM/Ego4D primary-source audit (2026-12-26): basis for all `[FACT]`/UNVERIFIED grading here; performance numbers author-reported, not reproduced.
