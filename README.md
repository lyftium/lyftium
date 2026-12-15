# Verification, Perception, and Serving of Applied ML Systems

**Author:** `lyftium` (Paris, France · FR / EN)  
**Subjects:** Computer Vision (`cs.CV`) · Machine Learning (`cs.LG`) · Software Engineering (`cs.SE`) · CAD / Metrology  
**Links:** [lyftium.github.io](https://lyftium.github.io) · [VERICAD](https://github.com/lyftium/VERICAD) · [Case study](https://lyftium.github.io/vericad.html) · [Kaggle](https://www.kaggle.com/lyftium)

## Abstract

Upstream proxy metrics—validation `mAP`, token-level recall, batch-1 quantization speedups, and narrow direct-method confidence intervals—routinely diverge from or invert under downstream operational constraints. The repositories indexed here study how those gaps manifest in three settings: neuro-symbolic verification of 2D/3D CAD artefacts, batched LLM inference under memory-bandwidth limits, and off-policy policy evaluation on logged bandits. Reported numbers come from the linked codebases alongside sample sizes, experimental controls, null results, and failure modes.

---

## 1. Research scope & methodology

Work focuses on two design constraints:

1. **Decoupling perception from verification.** In safety-critical CAD metrology, learned detectors (`YOLO`, `LoRA`-adapted VLMs) do not adjudicate compliance directly; they propose localized regions or structured candidates that deterministic rules (`ASME Y14.5`, `AS9102`, B-Rep checks) verify or reject fail-closed (`Insufficient proof`) when evidence is incomplete.
2. **Leak-free evaluation & negative-result reporting.** Multi-sheet drawings are partitioned strictly by `document_sha256`, false-positive human verdicts are routed to hard-negative sets rather than discarded, and stopped or inconclusive runs (`CADSy` synthetic mix, `Donut R-ARX-4`, low-sample VLM pilots) are recorded alongside positive baselines.

*Training:* Data Scientist program — Liora, with Mines Paris – PSL.

---

## 2. Empirical results & systems

### 2.1 Evidence-grounded 2D/3D CAD verification ([`VERICAD`](https://github.com/lyftium/VERICAD))

Neuro-symbolic 2D engineering drawing and 3D CAD workbench combining `YOLO v27` localization, `PyMuPDF` vector parsing, classical OCR, `STEP AP242` / Rust `SolidCraft` B-Rep geometry, 600+ deterministic `ASME Y14.5 / AS9102` rules, and a pure-Python active-learning compiler (`vericad-compile`).

Empirical findings and release gates on evaluated cohorts:
- **Detector gating (`KEEP_V27`):** `YOLO v27` reaches train peak `mAP@50 = 0.686` and `≈ 0.80` on a frozen real-PDF cohort (`n = 14`), held below the `0.82` promotion threshold; mixing synthetic `CADSy` renders did not improve real-drawing `FCF` performance and was blocked from promotion.
- **VLM & end-to-end OCR baselines:** `LLaVA v6` (`LoRA`, `r = 64`) achieves aggregate `F1 = 0.5827` (`n = 181` images), held below the `0.70` pilot gate; end-to-end `Donut` (`R-ARX-4`) was stopped (`donut_go = false`) in favor of deterministic vector + OCR extraction.
- **Leak-free active learning (`vericad-compile`):** Checker verdicts (`TP` / `FP` zone clicks, keyboard triage `J`/`K`/`V`/`G`/`B`/`R`) compile into Ultralytics YOLO and `ChatML SFT` splits grouped by `document_sha256` with rejected `FP` boxes routed to `hard_negatives.jsonl`.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://lyftium.github.io/vericad.html">
        <img alt="VERICAD 2D NASA Annotated Drawing and Crop Inspector" src="https://raw.githubusercontent.com/lyftium/VERICAD/main/docs/screenshots/02-annotated-drawing.png" />
      </a>
      <br /><sub><b>Figure 1:</b> Sheet localization and cropped evidence audit on public assembly <code>NASA GSFC-X-673</code> with inline <code>TP/FP</code> zone verification.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://lyftium.github.io/vericad.html">
        <img alt="VERICAD 2D-3D Comparison and SolidCraft B-Rep Studio" src="https://raw.githubusercontent.com/lyftium/VERICAD/main/docs/screenshots/04-engineering-3d-suite.png" />
      </a>
      <br /><sub><b>Figure 2:</b> 2D ↔ 3D <code>STEP AP242</code> B-Rep topology and PMI cross-check rendered on public fixture <code>nist_ctc_02_asme1_ap242-e2.stp</code>.</sub>
    </td>
  </tr>
</table>

Artifacts: [`CAD_AI_ARCHITECTURE.md`](https://github.com/lyftium/VERICAD/blob/main/docs/CAD_AI_ARCHITECTURE.md) · [`examples/`](https://github.com/lyftium/VERICAD/tree/main/examples) · [`vericad_active_learning/`](https://github.com/lyftium/VERICAD/tree/main/src/vericad_active_learning)

### 2.2 Metric decoupling & fail-closed serving ([`drawing-review-service`](https://github.com/lyftium/drawing-review-service))

FastAPI inference service with typed request/response contracts, pluggable CV/OCR/VLM backends, and local Kubernetes (`Kind`) deployment checks.  
**Result:** On a deterministic CPU harness, extraction token recall reaches `0.94` while downstream business-defect gates fail (`0.83 < 0.95`), illustrating that character-level fidelity does not imply rule-level reliability. Evaluated on synthetic stubs only. · [Demo](https://github.com/lyftium/drawing-review-service/blob/main/docs/DEMO.md) · [Evidence](https://github.com/lyftium/drawing-review-service/blob/main/docs/evidence/README.md)

### 2.3 Quantization inversion under concurrency ([`vllm-serving-benchmark-t4`](https://github.com/lyftium/vllm-serving-benchmark-t4))

Throughput study of `vLLM` on `2×T4` GPUs (`AWQ` 4-bit vs. `fp16`, tensor parallelism, prefix caching).  
**Result:** On `Qwen2.5-1.5B-Instruct`, `AWQ` reaches `1.61×` `fp16` throughput at `batch = 1` (memory-bandwidth bound) but inverts to `0.50×` at `128` concurrent sequences as compute/dequantization overhead dominates (single run per cell). · [Demo](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/docs/DEMO.md) · [Kaggle](https://www.kaggle.com/code/lyftium/vllm-serving-benchmark-t4)

### 2.4 Off-policy estimator coverage ([`off-policy-bandit-evaluation`](https://github.com/lyftium/off-policy-bandit-evaluation))

Comparison of Direct Method (`DM`), Inverse Propensity Weighting (`IPW`/`SNIPW`), and Doubly Robust (`DR`) estimators on `1.37M` Open Bandit Platform logs using chronological holdouts and bootstrap confidence intervals.  
**Result:** Narrow `DM` confidence intervals fail to cover the reference CTR under model misspecification, whereas weighted and doubly-robust estimators preserve coverage. Offline evaluation only, not online A/B lift. · [Demo](https://github.com/lyftium/off-policy-bandit-evaluation/blob/main/docs/DEMO.md)

---

## 3. Supporting probes & infrastructure

- **[`lora-finetune-recipe`](https://github.com/lyftium/lora-finetune-recipe)** — Reproducible PyTorch + PEFT LoRA pipeline with checkpoint resume and artifact lineage; few-shot baseline (`0.80` EM) vs. adapter (`0.97` EM) differs in prompt formatting and is explicitly flagged as an unmatched comparison. [Demo](https://github.com/lyftium/lora-finetune-recipe/blob/main/docs/DEMO.md)
- **[`road-damage-yolo-evaluation`](https://github.com/lyftium/road-damage-yolo-evaluation)** — `YOLO11n` detection probe (`mAP@50 = 0.526`, `n = 402` images) with per-class AP and threshold diagnostics; noted caveat that confidence thresholds were tuned on the evaluation split.
- **[`agent-gateway-stack`](https://github.com/lyftium/agent-gateway-stack)** — Tool-calling gateway on `Kind` with key-hash authentication, per-replica quotas, and approval-gated MCP execution (mock LLM backend). [Demo](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/DEMO.md)

---

## 4. Implementation & boundaries

Implementations use `Python`, `PyTorch`, `Ultralytics`, `PEFT (LoRA)`, `vLLM`, `PyMuPDF`, `CadQuery`, `STEP AP242`, `ezdxf`, `FastAPI`, `Docker`, `Kubernetes (Kind)`, and `scikit-learn`.

To protect proprietary aerospace rulebooks and partner drawings, the production codebase remains private; public repositories ship only non-proprietary code alongside **NASA**, **NIST AP242**, **Open Bandit**, and synthetic fixtures.

---

## 5. Availability

Open to applied AI engineering, CAD/geometry ML, and data science roles (France, Europe, or remote).  
Index: [lyftium.github.io](https://lyftium.github.io/) · CAD workbench: [github.com/lyftium/VERICAD](https://github.com/lyftium/VERICAD) · Notebooks: [kaggle.com/lyftium](https://www.kaggle.com/lyftium)
