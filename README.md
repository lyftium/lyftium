<p align="center">
  <img alt="Verification, Perception and Serving of Applied ML — lyftium arXiv cyberpunk CAD header" src="assets/cyber-arxiv-header.svg" width="100%" />
</p>

**Links:** [Portfolio](https://lyftium.github.io) · [VERICAD](https://github.com/lyftium/VERICAD) · [Interactive Tour](https://lyftium.github.io/vericad.html) · [Kaggle](https://www.kaggle.com/lyftium) · FR / EN

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-0D1117?style=for-the-badge&logo=python&logoColor=00F0FF" />
  <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-0D1117?style=for-the-badge&logo=pytorch&logoColor=EE4C2C" />
  <img alt="OpenCV / YOLO" src="https://img.shields.io/badge/OpenCV%20%2F%20YOLO-0D1117?style=for-the-badge&logo=opencv&logoColor=00F0FF" />
  <img alt="STEP AP242 / B-Rep" src="https://img.shields.io/badge/STEP%20AP242%20%2F%20B--Rep-0D1117?style=for-the-badge&logoColor=FFD21E" />
  <img alt="LoRA / PEFT" src="https://img.shields.io/badge/LoRA%20%2F%20PEFT-0D1117?style=for-the-badge&logo=huggingface&logoColor=FFD21E" />
  <img alt="vLLM" src="https://img.shields.io/badge/vLLM-0D1117?style=for-the-badge&logo=lightning&logoColor=00F0FF" />
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-0D1117?style=for-the-badge&logo=fastapi&logoColor=009688" />
  <img alt="Docker" src="https://img.shields.io/badge/Docker-0D1117?style=for-the-badge&logo=docker&logoColor=2496ED" />
  <img alt="Kubernetes / Kind" src="https://img.shields.io/badge/Kubernetes%20%2F%20Kind-0D1117?style=for-the-badge&logo=kubernetes&logoColor=326CE5" />
  <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-0D1117?style=for-the-badge&logo=scikitlearn&logoColor=F7931E" />
</p>

## About me

I am an **Applied AI Engineer & Data Scientist** (Liora × Mines Paris – PSL) specializing in **2D/3D CAD computer vision, multimodal ML, GPU LLM inference, and statistical evaluation**. I design and ship reproducible, end-to-end systems—spanning `YOLO` symbol detection, `STEP AP242` B-Rep geometry, 600+ deterministic `ASME Y14.5 / AS9102` checks, `vLLM` quantization benchmarks, and Kubernetes-tested `FastAPI` services—backed by CI, explicit sample sizes, and documented limits.

**Focus & Roles:** Open to **Applied AI Engineer (CAD / Computer Vision / Industrial ML)**, **Data Scientist**, and **ML Systems Engineer** roles (CDI / Freelance · Europe / Remote).

<p align="center">
  <img alt="Empirical telemetry across CAD verification, LLM serving, and off-policy evaluation" src="assets/cyber-telemetry.svg" width="100%" />
</p>

**Table 1: Summary of systems, evaluated regimes, explicit limits, and verification links.**

| System / Benchmark | Domain | Primary Result (Measured) | Explicit Limit / Gate | Reproduce |
|---|---|---|---|---|
| [`VERICAD`](https://github.com/lyftium/VERICAD) | 2D/3D CAD & Metrology | `YOLO v27` real-PDF `mAP@50 ≈ 0.80` (`n=14`); `600+` `ASME Y14.5/AS9102` rules; `82` MCP tools; pure-Python `vericad-compile` (`CI` green) | Held below `0.82` gate (`KEEP_V27`); `CADSy` mix rejected; `LLaVA v6` `r=64` `F1=0.583 < 0.70`; `Donut` stopped | [Code](https://github.com/lyftium/VERICAD) · [Arch](https://github.com/lyftium/VERICAD/blob/main/docs/CAD_AI_ARCHITECTURE.md) · [Tour](https://lyftium.github.io/vericad.html) |
| [`drawing-review-service`](https://github.com/lyftium/drawing-review-service) | ML Serving (FastAPI / K8s) | `FastAPI` service deployed & verified on `Kind`; token recall `0.94` vs. business-defect pass `0.83` (`< 0.95` gate) | Deterministic CPU harness on synthetic stubs only | [Demo](https://github.com/lyftium/drawing-review-service/blob/main/docs/DEMO.md) · [Evidence](https://github.com/lyftium/drawing-review-service/blob/main/docs/evidence/README.md) |
| [`vllm-serving-benchmark-t4`](https://github.com/lyftium/vllm-serving-benchmark-t4) | LLM Inference (`2×T4`) | `Qwen2.5-1.5B` `AWQ` reaches `1.61×` `fp16` throughput at `bs=1`, inverting to `0.50×` at `128` concurrent sequences | Single run per cell; dequantization bottleneck under high concurrency | [Demo](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/docs/DEMO.md) · [Kaggle](https://www.kaggle.com/code/lyftium/vllm-serving-benchmark-t4) |
| [`off-policy-bandit-evaluation`](https://github.com/lyftium/off-policy-bandit-evaluation) | Causal / Bandit Eval | `DM` vs. `IPW`/`SNIPW`/`DR` on `1.37M` Open Bandit logs with bootstrap CIs; weighted estimators retain reference CTR coverage | Offline counterfactual estimates only, not online A/B lift | [Demo](https://github.com/lyftium/off-policy-bandit-evaluation/blob/main/docs/DEMO.md) |
| [`lora-finetune-recipe`](https://github.com/lyftium/lora-finetune-recipe) | PEFT / Reproducibility | Few-shot `0.80` EM vs. LoRA `0.97` EM with checkpoint resume and dataset/artifact lineage | Differing prompt template across modes (flagged unmatched comparison) | [Demo](https://github.com/lyftium/lora-finetune-recipe/blob/main/docs/DEMO.md) |
| [`agent-gateway-stack`](https://github.com/lyftium/agent-gateway-stack) | AI Platform / Security | Key-hash auth, per-replica quotas, approval-gated MCP execution tested on `Kind` | Verified against mock LLM backend | [Demo](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/DEMO.md) |

<p align="center">
  <img alt="" src="assets/cyber-divider.svg" width="100%" />
</p>

## 1. Research scope & methodology

Work follows three engineering and statistical principles:

1. **Neuro-symbolic CAD perception & metrology.** Decouple learned localization (`YOLO`, `LoRA` VLMs, OCR) from deterministic verification (`ASME Y14.5`, `AS9102`, `STEP AP242` B-Rep). Models propose spatially grounded candidates (`sheet · zone · crop`); deterministic rules verify compliance or abstain (`Insufficient proof`) rather than guessing on ambiguous geometry.
2. **Leak-free evaluation & negative-result reporting.** Partition multi-sheet engineering documents strictly by `document_sha256` ($\text{docs}_{\text{train}} \cap \text{docs}_{\text{val}} = \emptyset$), convert human `FP` (`Wrong zone`) rejections directly into `hard_negatives.jsonl`, and publish stopped or non-promoted baselines (`CADSy` synthetic mix, `Donut R-ARX-4`, `LLaVA v6` below threshold) alongside promoted models.
3. **Deployment-regime benchmarking & statistical coverage.** Measure how upstream proxies diverge under real operating regimes—quantization throughput inversion under concurrency (`AWQ` vs. `fp16` on `2×T4`), extraction recall vs. downstream rule contracts, and bootstrap CI coverage across counterfactual estimators (`DM`, `IPW`, `SNIPW`, `DR`).

*Training:* Data Scientist program — Liora, with Mines Paris – PSL.

<p align="center">
  <img alt="" src="assets/cyber-divider.svg" width="100%" />
</p>

## 2. Empirical results & systems

### 2.1 Evidence-grounded 2D/3D CAD verification ([`VERICAD`](https://github.com/lyftium/VERICAD))

Neuro-symbolic 2D engineering drawing and 3D CAD workbench combining `YOLO v27` localization, `PyMuPDF` vector parsing, classical OCR, `STEP AP242` / Rust `SolidCraft` B-Rep geometry, 600+ deterministic `ASME Y14.5 / AS9102` rules, and a pure-Python active-learning compiler (`vericad-compile`).

Empirical findings and release gates on evaluated cohorts:
- **Detector gating (`KEEP_V27`):** `YOLO v27` reaches train peak `mAP@50 = 0.686` and `≈ 0.80` on a frozen real-PDF cohort (`n = 14`), held below the `0.82` promotion threshold; mixing synthetic `CADSy` renders did not improve real-drawing `FCF` performance and was blocked from promotion.
- **VLM & end-to-end OCR baselines:** `LLaVA v6` (`LoRA`, `r = 64`) achieves aggregate `F1 = 0.5827` (`n = 181` images), held below the `0.70` pilot gate; end-to-end `Donut` (`R-ARX-4`) was stopped (`donut_go = false`) in favor of deterministic vector + OCR extraction.
- **Leak-free active learning (`vericad-compile`):** Checker verdicts (`TP` / `FP` zone clicks, keyboard triage `J`/`K`/`V`/`G`/`B`/`R`) compile into Ultralytics YOLO and `ChatML SFT` splits grouped by `document_sha256` with rejected `FP` boxes routed to `hard_negatives.jsonl`.

<p align="center">
  <img alt="VERICAD neuro-symbolic 2D/3D CAD architecture and active-learning feedback loop" src="assets/cyber-pipeline.svg" width="100%" />
</p>

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://lyftium.github.io/vericad.html">
        <img alt="VERICAD 2D NASA Annotated Drawing and Crop Inspector" src="assets/vericad-2d-showcase.png" />
      </a>
      <br /><sub><b>Figure 1:</b> Sheet localization and cropped evidence audit on public assembly <code>NASA GSFC-X-673</code> with inline <code>TP/FP</code> zone verification.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://lyftium.github.io/vericad.html">
        <img alt="VERICAD 2D-3D Comparison and SolidCraft B-Rep Studio" src="assets/vericad-3d-showcase.png" />
      </a>
      <br /><sub><b>Figure 2:</b> 2D ↔ 3D <code>STEP AP242</code> B-Rep topology and PMI cross-check rendered on public fixture <code>nist_ctc_02_asme1_ap242-e2.stp</code>.</sub>
    </td>
  </tr>
</table>

Artifacts: [`CAD_AI_ARCHITECTURE.md`](https://github.com/lyftium/VERICAD/blob/main/docs/CAD_AI_ARCHITECTURE.md) · [`examples/`](https://github.com/lyftium/VERICAD/tree/main/examples) · [`vericad_active_learning/`](https://github.com/lyftium/VERICAD/tree/main/src/vericad_active_learning)

<details>
<summary>Quick verify: run the leak-free YOLO + ChatML SFT compiler on the public NASA GSFC-X-673 record</summary>

```bash
git clone https://github.com/lyftium/VERICAD.git && cd VERICAD
pip install -e .
vericad-compile --input examples/nasa_gsfc_active_learning_sample.json --out /tmp/vericad_pack
```

</details>

### 2.2 Decoupled serving & contract testing ([`drawing-review-service`](https://github.com/lyftium/drawing-review-service))

- **Setup:** FastAPI inference microservice with typed contracts, pluggable CV/OCR/VLM backends, and local Kubernetes (`Kind`) deployment verification.
- **Measured result:** On the deterministic CPU harness, extraction token recall reaches `0.94` while downstream business-defect gates fail (`0.83 < 0.95`), demonstrating why character fidelity cannot substitute for rule-level verification.
- **Limit:** Evaluated on synthetic stubs only. · [Demo](https://github.com/lyftium/drawing-review-service/blob/main/docs/DEMO.md) · [Evidence](https://github.com/lyftium/drawing-review-service/blob/main/docs/evidence/README.md)

### 2.3 Quantization inversion under concurrency ([`vllm-serving-benchmark-t4`](https://github.com/lyftium/vllm-serving-benchmark-t4))

- **Setup:** `vLLM` throughput study on `2×T4` GPUs (`AWQ` 4-bit vs. `fp16`, tensor parallelism, prefix caching).
- **Measured result:** On `Qwen2.5-1.5B-Instruct`, `AWQ` achieves `1.61×` `fp16` throughput at `batch = 1` (memory-bandwidth bound) but inverts to `0.50×` at `128` concurrent sequences as compute/dequantization overhead dominates.
- **Limit:** Single run per cell (`2×T4`). · [Demo](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/docs/DEMO.md) · [Kaggle](https://www.kaggle.com/code/lyftium/vllm-serving-benchmark-t4)

<p align="center">
  <img alt="Figure 3: Empirical regimes in vLLM quantization and proxy vs downstream defect evaluation" src="assets/cyber-benchmarks.svg" width="100%" />
  <br /><sub><b>Figure 3:</b> (A) AWQ throughput inversion under concurrency on <code>2×T4</code>; (B) extraction token recall vs. downstream rule check pass rate on the deterministic CPU harness.</sub>
</p>

### 2.4 Off-policy estimator coverage ([`off-policy-bandit-evaluation`](https://github.com/lyftium/off-policy-bandit-evaluation))

- **Setup:** Comparison of Direct Method (`DM`), Inverse Propensity Weighting (`IPW`/`SNIPW`), and Doubly Robust (`DR`) estimators on `1.37M` Open Bandit Platform logs using chronological holdouts and bootstrap confidence intervals.
- **Measured result:** Narrow `DM` intervals miss the reference CTR under model misspecification, whereas weighted and doubly-robust estimators preserve coverage.
- **Limit:** Offline counterfactual estimates only, not online A/B lift. · [Demo](https://github.com/lyftium/off-policy-bandit-evaluation/blob/main/docs/DEMO.md)

<p align="center">
  <img alt="" src="assets/cyber-divider.svg" width="100%" />
</p>

## 3. Supporting probes & infrastructure

- **[`lora-finetune-recipe`](https://github.com/lyftium/lora-finetune-recipe)** — Reproducible PyTorch + PEFT LoRA pipeline with checkpoint resume and artifact lineage; few-shot baseline (`0.80` EM) vs. adapter (`0.97` EM) differs in prompt formatting and is explicitly flagged as an unmatched comparison. [Demo](https://github.com/lyftium/lora-finetune-recipe/blob/main/docs/DEMO.md)
- **[`road-damage-yolo-evaluation`](https://github.com/lyftium/road-damage-yolo-evaluation)** — `YOLO11n` detection probe (`mAP@50 = 0.526`, `n = 402` images) with per-class AP and threshold diagnostics; noted caveat that confidence thresholds were tuned on the evaluation split.
- **[`agent-gateway-stack`](https://github.com/lyftium/agent-gateway-stack)** — Tool-calling gateway on `Kind` with key-hash authentication, per-replica quotas, and approval-gated MCP execution (mock LLM backend). [Demo](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/DEMO.md)

<p align="center">
  <img alt="" src="assets/cyber-divider.svg" width="100%" />
</p>

## 4. Implementation & fixtures

| Layer | Core Stack & Tooling |
|---|---|
| **2D/3D CAD & Metrology** | `STEP AP242`, `SolidCraft (Rust B-Rep)`, `CadQuery`, `PyMuPDF`, `ezdxf`, `ASME Y14.5 / AS9102`, `CATIA V5` |
| **Computer Vision & Multimodal** | `PyTorch`, `Ultralytics YOLO`, `OpenCV`, `LLaVA`, `PEFT (LoRA)`, `ChatML SFT`, `Active Learning` |
| **Serving, Platform & MLOps** | `vLLM (AWQ / TP)`, `FastAPI`, `Docker`, `Kubernetes (Kind)`, `MCP (82 tools)`, `GitHub Actions CI` |
| **Statistics & Evaluation** | `scikit-learn`, `Off-Policy Eval (DM / IPW / DR)`, `Bootstrap CIs`, `SHA-256 Group Splits` |

All public repositories, benchmarks, and figures run on open fixtures (**NASA GSFC**, **NIST STEP AP242**, **Open Bandit Dataset**, and deterministic synthetic harnesses).

<p align="center">
  <img alt="" src="assets/cyber-divider.svg" width="100%" />
</p>

## 5. Availability

Open to **Applied AI Engineer (CAD / Computer Vision / Industrial ML)**, **Data Scientist**, and **ML Systems Engineer** roles — CDI / Freelance (Paris, France · Europe · Remote).  
Index: [lyftium.github.io](https://lyftium.github.io/) · Case study: [lyftium.github.io/vericad.html](https://lyftium.github.io/vericad.html) · CAD workbench: [github.com/lyftium/VERICAD](https://github.com/lyftium/VERICAD) · Notebooks: [kaggle.com/lyftium](https://www.kaggle.com/lyftium)

<details>
<summary>Cite / Profile BibTeX</summary>

```bibtex
@misc{lyftium2026appliedml,
  author = {lyftium},
  title  = {Verification, Perception, and Serving of Applied ML Systems},
  year   = {2026},
  url    = {https://github.com/lyftium},
  note   = {2D/3D CAD Computer Vision, GPU LLM Serving, Off-Policy Evaluation}
}
```

</details>
