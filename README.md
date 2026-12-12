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

This portfolio studies two coupled questions: whether a model or decision policy improves on a stated baseline, and whether another engineer can run the service around it. The public artefacts combine experimental evaluation (prompted baselines, off-policy estimators, serving trade-offs) with packaged APIs, containers, and local Kubernetes checks. Reported numbers are taken from the linked repositories; limits are stated with each finding. The author seeks data science, applied ML, and AI integration roles in France.

**Keywords:** evaluation, LLM serving, LoRA / PEFT, FastAPI, Docker, Kubernetes (Kind), off-policy learning, AI integration

## 1. Background

**Formation.** Data Scientist program — Liora, with Mines Paris – PSL.

**Positioning.** Work spans model and policy evaluation, measured inference, and testable service boundaries (typed APIs, gates, recorded Kind evidence). Public demos use synthetic drawings, public fashion-click logs, and single-run GPU campaigns where noted — not customer metrics.

## 2. Featured results

### 2.1 Packaging a drawing-review pipeline

#### Drawing Checker Agent

I built and evaluated a local computer vision system that helps engineers review 2D technical drawings. It combines a fine-tuned YOLO detector, OCR, and engineering rules to locate annotations and link findings to the evidence on the sheet. I evaluated detection, reading, and rule checks separately to identify where the system should defer to an engineer.

#### Public engineering demo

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
