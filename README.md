# lyftium — Applied AI Engineer & Data Scientist (CAD, Computer Vision & Industrial ML)

**Paris, France · FR / EN · Open to CDI / Freelance (France · Europe · Remote)**  
[Portfolio](https://lyftium.github.io) · [VERICAD Showcase](https://lyftium.github.io/vericad.html) · [VERICAD Repo](https://github.com/lyftium/VERICAD) · [Kaggle](https://www.kaggle.com/lyftium)

```text
◈  PARIS NODE  ·  cad ai · measure → serve → ship
```

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-0D1117?style=for-the-badge&logo=python&logoColor=00F0FF" />
  <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-0D1117?style=for-the-badge&logo=pytorch&logoColor=EE4C2C" />
  <img alt="Computer Vision / YOLO" src="https://img.shields.io/badge/YOLO%20%2F%20CV-0D1117?style=for-the-badge&logo=opencv&logoColor=00F0FF" />
  <img alt="3D CAD / STEP AP242" src="https://img.shields.io/badge/STEP%20AP242%20%2F%20B--Rep-0D1117?style=for-the-badge&logoColor=FFD21E" />
  <img alt="LoRA / PEFT" src="https://img.shields.io/badge/LoRA%20%2F%20PEFT-0D1117?style=for-the-badge&logo=huggingface&logoColor=FFD21E" />
  <img alt="vLLM" src="https://img.shields.io/badge/vLLM-0D1117?style=for-the-badge&logo=lightning&logoColor=00F0FF" />
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-0D1117?style=for-the-badge&logo=fastapi&logoColor=009688" />
  <img alt="Kubernetes / Kind" src="https://img.shields.io/badge/Kubernetes%20%2F%20Kind-0D1117?style=for-the-badge&logo=kubernetes&logoColor=326CE5" />
</p>

> Designing **neuro-symbolic CAD AI, industrial computer vision, and fail-closed ML systems** — from 2D engineering drawings & 3D `STEP AP242` B-Rep geometry to GPU-benchmarked `vLLM`/`LoRA` pipelines, statistical evaluation, and Kubernetes-tested FastAPI services.  
> *Education: Data Scientist program — Liora, with Mines Paris – PSL.*

## Capabilities at a Glance

| Pillar | Applied Stack & Measured Proof |
|---|---|
| **CAD & 3D Geometry AI** | `STEP AP242`, `B-Rep` topology, `ASME Y14.5 / GD&T`, `MBD / PMI`, `DFM`, `PyMuPDF` vectors, `CadQuery`, `ezdxf`, `CATIA V5` / `SmarTeam`, 82-tool `MCP` platform |
| **Computer Vision & Multimodal ML** | `Ultralytics YOLO v27`, `LLaVA` (`LoRA / PEFT`), active learning (`TP/FP` hard-negative mining, `ChatML SFT`), `SHA-256` leak-free dataset splitting |
| **Data Science & Statistical Eval** | Fail-closed eval gates (`refuse_ready`), off-policy causal estimators (`IPW` / `DR` / `DM` on 1.37M logs), bootstrap confidence intervals, error diagnostics |
| **Serving & Production MLOps** | `vLLM` quantization (`AWQ`, TP, prefix caching on 2×T4), `FastAPI`, `Docker`, `Kubernetes (Kind)`, GitHub Actions CI |

## Flagship Showcase: [VERICAD](https://github.com/lyftium/VERICAD) (Applied AI for 2D/3D CAD)

**[VERICAD](https://github.com/lyftium/VERICAD)** — Neuro-symbolic **2D Engineering Drawing & 3D CAD Review Workbench** combining `YOLO v27`, `PyMuPDF` vector parsing, `STEP AP242` / Rust `SolidCraft` 3D B-Rep geometry, **600+ deterministic `ASME Y14.5 / AS9102` rules**, an **82-tool MCP server suite**, and an **open-source CI-verified active-learning compiler** (`YOLO + ChatML SFT`, `SHA-256` leak-free group splits).

**Engineering & Verification Finding:** Pairing local CV (`YOLO v27` real-PDF headline `mAP@50 ≈ 0.80`; `LLaVA v6` LoRA pilot `F1 = 0.583` — kept strictly `FAIL_CLOSED` for autonomous sign-off) with deterministic rules, cropped visual proof, and inline human `TP/FP` verdicts prevents tolerance hallucinations while generating clean hard negatives.

<table>
  <tr>
    <td width="50%">
      <a href="https://lyftium.github.io/vericad.html">
        <img alt="VERICAD 2D NASA Annotated Drawing & Crop Inspector" src="https://raw.githubusercontent.com/lyftium/VERICAD/main/docs/screenshots/02-annotated-drawing.png" />
      </a>
      <br /><sub><b>2D Evidence Grounding</b> — NASA GSFC-X-673 assembly bounding boxes & inline TP/FP verification</sub>
    </td>
    <td width="50%">
      <a href="https://lyftium.github.io/vericad.html">
        <img alt="VERICAD 2D-3D Comparison and SolidCraft B-Rep Studio" src="https://raw.githubusercontent.com/lyftium/VERICAD/main/docs/screenshots/04-engineering-3d-suite.png" />
      </a>
      <br /><sub><b>2D ↔ 3D STEP AP242 & MBD Studio</b> — SolidCraft B-Rep topology & PMI checks on NIST AP242 CAD</sub>
    </td>
  </tr>
</table>

[Interactive Tour (`vericad.html`)](https://lyftium.github.io/vericad.html) · [VERICAD Repo (`ci: green`)](https://github.com/lyftium/VERICAD) · [CAD AI Architecture](https://github.com/lyftium/VERICAD/blob/main/docs/CAD_AI_ARCHITECTURE.md) · [NASA Active-Learning Samples](https://github.com/lyftium/VERICAD/tree/main/examples)

## Supporting Benchmarks & Production Serving

### 1. Decoupled Serving & Eval Gates ([`drawing-review-service`](https://github.com/lyftium/drawing-review-service))
FastAPI microservice companion for drawing-review inference with typed schemas, pluggable CV/OCR/VLM backends, and local Kubernetes (Kind) deployment verification.  
**Verification Discipline:** Deterministic CPU harness proving why token-extraction recall (`0.94`) can look green while downstream business-defect gates fail (`0.83` vs `0.95`). · [Demo](https://github.com/lyftium/drawing-review-service/blob/main/docs/DEMO.md) · [Evidence](https://github.com/lyftium/drawing-review-service/blob/main/docs/evidence/README.md)

### 2. LLM Serving Trade-Offs ([`vllm-serving-benchmark-t4`](https://github.com/lyftium/vllm-serving-benchmark-t4))
Quantization & batching study for `vLLM` on `2×T4` (`AWQ`, tensor parallelism, prefix caching).  
**Finding:** On `Qwen2.5-1.5B-Instruct`, AWQ delivered `1.61×` fp16 throughput at batch `1` vs `0.50×` at `128` concurrent sequences. · [Demo](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/docs/DEMO.md) · [Kaggle](https://www.kaggle.com/code/lyftium/vllm-serving-benchmark-t4)

### 3. Data Science, Policy & Vision Benchmarks
- **[`off-policy-bandit-evaluation`](https://github.com/lyftium/off-policy-bandit-evaluation)** — Off-policy estimators (`IPW` / `DR` / `DM`) on `1.37M` Open Bandit logs verifying confidence-interval calibration before online A/B testing. [Demo](https://github.com/lyftium/off-policy-bandit-evaluation/blob/main/docs/DEMO.md)
- **[`lora-finetune-recipe`](https://github.com/lyftium/lora-finetune-recipe)** — Reproducible PyTorch + Hugging Face LoRA/PEFT fine-tuning recipe with few-shot baseline (`0.80` EM), checkpoint resume, and artifact lineage. [Demo](https://github.com/lyftium/lora-finetune-recipe/blob/main/docs/DEMO.md)
- **[`road-damage-yolo-evaluation`](https://github.com/lyftium/road-damage-yolo-evaluation)** — `YOLO11n` object-detection evaluation probe (`mAP@50 = 0.526` on 402 images) with per-class AP and confidence-threshold error diagnostics.
- **[`agent-gateway-stack`](https://github.com/lyftium/agent-gateway-stack)** — Production AI tool-calling gateway with key-hash auth, per-replica quotas, and approval-gated MCP execution on Kind. [Demo](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/DEMO.md)

## Target Roles & Links
- **Portfolio & Case Study:** [lyftium.github.io](https://lyftium.github.io/) · [lyftium.github.io/vericad.html](https://lyftium.github.io/vericad.html)
- **GitHub & Notebooks:** [github.com/lyftium](https://github.com/lyftium) · [kaggle.com/lyftium](https://www.kaggle.com/lyftium)
- **Roles:** Applied AI Engineer · Data Scientist · Computer Vision Engineer (CAD, 3D Geometry, Industrial ML) — Paris / France / Europe / Remote.
