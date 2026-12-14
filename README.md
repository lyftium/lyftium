# Measuring, Serving, and Packaging Machine Learning Systems

**Pierre** · Paris, France · FR / EN · open to CDI / freelance  
Data scientist & AI engineer — [Portfolio](https://lyftium.github.io) · [Kaggle](https://www.kaggle.com/lyftium) · [GitHub](https://github.com/lyftium)

```text
◈  PARIS NODE  ·  measure → serve → ship
```

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-0D1117?style=for-the-badge&logo=python&logoColor=00F0FF" />
  <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-0D1117?style=for-the-badge&logo=pytorch&logoColor=EE4C2C" />
  <img alt="vLLM" src="https://img.shields.io/badge/vLLM-0D1117?style=for-the-badge&logo=lightning&logoColor=00F0FF" />
  <img alt="Docker" src="https://img.shields.io/badge/Docker-0D1117?style=for-the-badge&logo=docker&logoColor=2496ED" />
  <img alt="Kubernetes" src="https://img.shields.io/badge/Kubernetes%20%2F%20Kind-0D1117?style=for-the-badge&logo=kubernetes&logoColor=326CE5" />
  <img alt="LoRA / PEFT" src="https://img.shields.io/badge/LoRA%20%2F%20PEFT-0D1117?style=for-the-badge&logo=huggingface&logoColor=FFD21E" />
  <img alt="Evaluation" src="https://img.shields.io/badge/Evaluation-0D1117?style=for-the-badge&logo=scikitlearn&logoColor=F7931E" />
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-0D1117?style=for-the-badge&logo=fastapi&logoColor=009688" />
</p>

## Abstract

This portfolio studies two coupled questions: whether a model or decision policy improves on a stated baseline, and whether another engineer can run the service around it. The public artefacts combine experimental evaluation (prompted baselines, off-policy estimators, serving trade-offs, CAD/2D-3D verification) with packaged APIs, containers, and local Kubernetes checks. Reported numbers are taken from the linked repositories; limits are stated with each finding. The author seeks data science, applied AI engineer (including **AI applied to CAD / computer vision**), and AI integration roles in France.

**Keywords:** evaluation, CAD / 2D–3D AI, computer vision, active learning, LLM serving, LoRA / PEFT, MCP, FastAPI, Docker, Kubernetes (Kind), off-policy learning

## 1. Background

**Formation.** Data Scientist program — Liora, with Mines Paris – PSL.

**Positioning.** Work spans model and policy evaluation, measured inference, and testable service boundaries (typed APIs, gates, recorded Kind evidence). Public demos use synthetic drawings, public fashion-click logs, and single-run GPU campaigns where noted — not customer metrics.

## 2. Featured results

### 2.1 CAD AI & drawing-review systems (`VERICAD`)

**[VERICAD](https://github.com/lyftium/VERICAD)** — Neuro-symbolic **2D Engineering Drawing & 3D CAD Review Workbench** (`YOLO v27`, `PyMuPDF` vectors, `STEP AP242` / Rust `SolidCraft` B-Rep, 600+ deterministic `ASME Y14.5 / AS9102` rules, 82-tool MCP server suite, and a leak-free `SHA-256` active-learning compiler generating YOLO + ChatML SFT packs).

**Finding:** pairing local CV (`YOLO v27` real-PDF headline `mAP@50 ≈ 0.80`; `LLaVA v6` LoRA pilot `F1 = 0.583` — kept `FAIL_CLOSED` for autonomous decisions) with deterministic rules, bounding-box crop proof, and human `TP/FP` zone verdicts eliminates silent tolerance hallucinations while compiling cleaner fine-tuning data.

<table>
  <tr>
    <td width="50%">
      <a href="https://github.com/lyftium/VERICAD">
        <img alt="VERICAD 2D NASA Annotated Drawing & Crop Inspector" src="https://raw.githubusercontent.com/lyftium/VERICAD/main/docs/screenshots/02-annotated-drawing.png" />
      </a>
      <br /><sub><b>2D Evidence Grounding</b> — NASA GSFC-X-673 assembly bounding boxes & inline TP/FP verification</sub>
    </td>
    <td width="50%">
      <a href="https://github.com/lyftium/VERICAD">
        <img alt="VERICAD 2D-3D Comparison and SolidCraft B-Rep Studio" src="https://raw.githubusercontent.com/lyftium/VERICAD/main/docs/screenshots/04-engineering-3d-suite.png" />
      </a>
      <br /><sub><b>2D ↔ 3D STEP AP242 Studio</b> — SolidCraft B-Rep topology & PMI consistency on NIST AP242 CAD</sub>
    </td>
  </tr>
</table>

[Showcase](https://github.com/lyftium/VERICAD) · [CAD AI Architecture](https://github.com/lyftium/VERICAD/blob/main/docs/CAD_AI_ARCHITECTURE.md) · [NASA Active-Learning Samples](https://github.com/lyftium/VERICAD/tree/main/examples)

#### Public serving microservice demo

**[drawing-review-service](https://github.com/lyftium/drawing-review-service)** — FastAPI drawing-review service with eval gates and a Kind-tested deploy.

**Finding:** noisy stubs can fail business gates while extraction metrics still look fine. Synthetic stubs only — not real-model quality.

[Demo](https://github.com/lyftium/drawing-review-service/blob/main/docs/DEMO.md) · [Evidence](https://github.com/lyftium/drawing-review-service/blob/main/docs/evidence/README.md)

### 2.2 Measuring LLM serving trade-offs

**[vllm-serving-benchmark-t4](https://github.com/lyftium/vllm-serving-benchmark-t4)** — vLLM on 2×T4: batching, AWQ, tensor parallelism, prefix caching.

**Finding:** for Qwen2.5-1.5B-Instruct, AWQ was 1.61× fp16 at one sequence and 0.50× at 128 (one run per cell).

[Demo](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/docs/DEMO.md) · [Kaggle](https://www.kaggle.com/code/lyftium/vllm-serving-benchmark-t4)

### 2.3 Evaluating policies before an A/B test

**[off-policy-bandit-evaluation](https://github.com/lyftium/off-policy-bandit-evaluation)** — Off-policy estimators on 1.37M Open Bandit logs.

**Finding:** a narrow direct-method interval missed the reference CTR; weighted estimators covered it. Offline estimates, not A/B lift.

[Demo](https://github.com/lyftium/off-policy-bandit-evaluation/blob/main/docs/DEMO.md)

## 3. Additional experiments

- **[lora-finetune-recipe](https://github.com/lyftium/lora-finetune-recipe)** — few-shot baseline reached 0.80 exact match; adapter 0.97 used a different prompt mode (not a matched gain). [Demo](https://github.com/lyftium/lora-finetune-recipe/blob/main/docs/DEMO.md)
- **[agent-gateway-stack](https://github.com/lyftium/agent-gateway-stack)** — key-hash auth, per-replica quotas, approval-gated tools on Kind (mock LLM). [Demo](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/DEMO.md)
- **[road-damage-yolo-evaluation](https://github.com/lyftium/road-damage-yolo-evaluation)** — supporting CV probe; mAP@50 0.526 on 402 images (same split also tuned thresholds).

## 4. Methods stack

Python, scikit-learn, PyTorch, PEFT (LoRA), FastAPI, Docker, Kubernetes (Kind), vLLM — as exercised in the repositories above.

## 5. Availability

Source and demos: [github.com/lyftium](https://github.com/lyftium). Hiring index: [lyftium.github.io](https://lyftium.github.io/). GPU notebooks: [kaggle.com/lyftium](https://www.kaggle.com/lyftium).
