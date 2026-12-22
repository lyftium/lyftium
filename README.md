<p align="center">
  <img alt="Verification, Perception and Serving of Applied ML - lyftium arXiv cyberpunk CAD header" src="assets/cyber-arxiv-header.svg" width="100%" />
</p>

**Data scientist & AI engineer · Paris · FR/EN · open to CDI**

Data scientist et ingénieur IA · Paris · FR/EN · ouvert à un CDI.

**Links:** [Portfolio](https://lyftium.github.io) · [`agent-gateway-stack`](https://github.com/lyftium/agent-gateway-stack) · [`lora-finetune-recipe`](https://github.com/lyftium/lora-finetune-recipe) · [`vllm-serving-benchmark-t4`](https://github.com/lyftium/vllm-serving-benchmark-t4) · [`drawing-review-service`](https://github.com/lyftium/drawing-review-service) · [Kaggle](https://www.kaggle.com/lyftium) · FR / EN

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-0D1117?style=for-the-badge&logo=python&logoColor=00F0FF" />
  <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-0D1117?style=for-the-badge&logo=pytorch&logoColor=EE4C2C" />
  <img alt="LoRA / PEFT" src="https://img.shields.io/badge/LoRA%20%2F%20PEFT-0D1117?style=for-the-badge&logo=huggingface&logoColor=FFD21E" />
  <img alt="vLLM" src="https://img.shields.io/badge/vLLM-0D1117?style=for-the-badge&logo=lightning&logoColor=00F0FF" />
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-0D1117?style=for-the-badge&logo=fastapi&logoColor=009688" />
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-0D1117?style=for-the-badge&logo=typescript&logoColor=3178C6" />
  <img alt="Docker" src="https://img.shields.io/badge/Docker-0D1117?style=for-the-badge&logo=docker&logoColor=2496ED" />
  <img alt="Kubernetes / Helm / ArgoCD" src="https://img.shields.io/badge/K8s%20%2F%20Helm%20%2F%20ArgoCD-0D1117?style=for-the-badge&logo=kubernetes&logoColor=326CE5" />
  <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-0D1117?style=for-the-badge&logo=scikitlearn&logoColor=F7931E" />
  <img alt="OpenCV / YOLO" src="https://img.shields.io/badge/OpenCV%20%2F%20YOLO-0D1117?style=for-the-badge&logo=opencv&logoColor=00F0FF" />
</p>

## About me

I work as a **data scientist and AI engineer** in Paris. Public notes cover tool-calling gateways, LoRA fine-tuning against a prompted baseline, vLLM serving on `2×T4`, and a FastAPI drawing-review service with release gates. Each finding below is copied from the live repository README, with the limit already published there. Open to **CDI**. Portfolio: [lyftium.github.io](https://lyftium.github.io).

**Abstract.** Serving a model, scoring a fine-tune, and handing over a drawing-review workflow each need a measured result and a stated limit. This profile note puts four public repositories first: an OpenAI-compatible gateway with an allowlisted tool loop and an approval stop; a LoRA recipe whose few-shot and adapter scores use different prompts; a one-run vLLM campaign on two Tesla T4 GPUs; and a FastAPI service whose noisy CPU stubs fail a business-defect gate. CAD verification, edge vision, and offline policy evaluation follow as a catalogue.

**Keywords:** data science, AI engineering, tool calling, LoRA, vLLM, FastAPI, evaluation gates, Kubernetes

## 1. Selected work

| Repo | Finding already on the live README | Limit already on the live README |
|---|---|---|
| [`agent-gateway-stack`](https://github.com/lyftium/agent-gateway-stack) | At concurrency 1 the gateway added `1.65 ms` p50 (non-stream) over an instant mock | Mock LLM; no real-model tool-calling accuracy |
| [`lora-finetune-recipe`](https://github.com/lyftium/lora-finetune-recipe) | Few-shot base exact match `0.80`; LoRA adapter exact match `0.97` | Scores do not share a prompt; not a controlled adapter gain |
| [`vllm-serving-benchmark-t4`](https://github.com/lyftium/vllm-serving-benchmark-t4) | `Qwen2.5-1.5B-Instruct` AWQ `1.61×` fp16 at 1 sequence and `0.50×` at 128 | One run per cell; not a cluster SLO |
| [`drawing-review-service`](https://github.com/lyftium/drawing-review-service) | Noisy stubs fail business-defect recall `0.8333` (threshold `0.95`) | Stub CPU backends on 12 synthetic drawings |

### 1.1 [`agent-gateway-stack`](https://github.com/lyftium/agent-gateway-stack): gateway, allowlisted tools, approval stop

Two FastAPI services: an OpenAI-compatible gateway and an agent limited to typed, allowlisted tools. The agent stops on an approval-required call. Latency was measured on one Apple M1 Pro against an instant mock. At concurrency 1 the gateway added `1.65 ms` (non-stream; direct p50 `1.03 ms`, gateway p50 `2.67 ms`). These figures are overhead over an instant backend. They are not inference latency, cluster capacity, or tool-calling accuracy of a real model. The recorded cluster check is local Kind with that mock. ([Demo](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/DEMO.md) · [Evidence](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/evidence/README.md))

### 1.2 [`lora-finetune-recipe`](https://github.com/lyftium/lora-finetune-recipe): LoRA recipe with a prompted baseline

On one synthetic annotation-to-JSON task (100 held-out examples), few-shot prompting of `Qwen2.5-0.5B-Instruct` reached exact match `0.80`. A LoRA adapter reached exact match `0.97` and JSON validity `1.00`, but that adapter was scored unprompted, where the base model scored exact match `0.00`. The two scores share a test hash and greedy decoding; they do not share a prompt. They do not establish a controlled adapter gain. ([Demo](https://github.com/lyftium/lora-finetune-recipe/blob/main/docs/DEMO.md) · [Prompted baseline](https://github.com/lyftium/lora-finetune-recipe/blob/main/docs/prompted-baseline.md))

### 1.3 [`vllm-serving-benchmark-t4`](https://github.com/lyftium/vllm-serving-benchmark-t4): AWQ concurrency inversion on `2×T4`

One exploratory vLLM campaign on two Tesla T4 GPUs. For `Qwen2.5-1.5B-Instruct`, AWQ throughput was `1.61×` fp16 at one sequence (`85.0` versus `52.7` generated tokens/s) and `0.50×` fp16 at 128 sequences (`1,237.3` versus `2,485.1`). A separate 50-prompt exact-match check at 128 sequences scored `0.94` for AWQ and `0.98` for fp16. Each configuration was run once. ([Demo](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/docs/DEMO.md) · [Kaggle](https://www.kaggle.com/code/lyftium/vllm-serving-benchmark-t4))

<p align="center">
  <img alt="Figure 1: Empirical regimes in vLLM quantization and proxy vs downstream defect evaluation" src="assets/cyber-benchmarks.svg" width="100%" />
  <br /><sub><b>Figure 1:</b> (A) AWQ throughput inversion under concurrency on <code>2×T4</code>; (B) extraction token recall vs. downstream rule check pass rate on the deterministic CPU harness.</sub>
</p>

### 1.4 [`drawing-review-service`](https://github.com/lyftium/drawing-review-service): FastAPI service and evaluation gates

FastAPI service with pluggable inference backends, typed results, a reproducible evaluation harness, and container plus local Kubernetes packaging. The public evaluation uses 12 synthetic drawings and deterministic CPU stubs. Clean stubs pass every recorded release gate. Noisy stubs still pass detection recall (`0.9419` ≥ `0.9`) and OCR character error rate (`0.0233` ≤ `0.05`), and fail business-defect recall (`0.8333`, threshold `0.95`) and the clean-drawing false-alarm gate (`0.75`, threshold `0.1`). These figures test the harness. They are stub-backend results on synthetic pages. Service FastAPI de revue de plans (stubs CPU + Kind local), pas une mesure de qualité modèle réelle. ([Demo](https://github.com/lyftium/drawing-review-service/blob/main/docs/DEMO.md) · [Evidence](https://github.com/lyftium/drawing-review-service/blob/main/docs/evidence/README.md))

## 2. CAD and vision catalogue

### 2.1 [`VERICAD`](https://github.com/lyftium/VERICAD): 2D/3D CAD verification

Neuro-symbolic workbench pairing `YOLO v27`, vector extraction, classical OCR, and `STEP AP242` / `.3dxml` / Rust `SolidCraft` B-Rep rendering with `600+` deterministic drafting checks and a pure-Python dataset compiler (`vericad-compile`). On evaluated cohorts, `YOLO v27` reaches train peak `mAP@50 ≈ 0.686` and `≈ 0.80` on a frozen real-PDF cohort (`n = 14`), held below the `0.82` promotion threshold. `LLaVA v6` (`LoRA`, `r = 64`) scored aggregate `F1 = 0.5827` (`n = 181`), held below the `0.70` pilot gate. `Donut` (`R-ARX-4`) was stopped in favor of vector + OCR extraction. ([Arch](https://github.com/lyftium/VERICAD/blob/main/docs/CAD_AI_ARCHITECTURE.md) · [Tour](https://lyftium.github.io/vericad.html))

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://lyftium.github.io/vericad.html">
        <img alt="VERICAD 2D NASA Annotated Drawing and Crop Inspector" src="assets/vericad-2d-showcase.png" />
      </a>
      <br /><sub><b>Figure 2:</b> Sheet localization and cropped evidence audit on public assembly <code>NASA GSFC-X-673</code>.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://lyftium.github.io/vericad.html">
        <img alt="VERICAD 2D-3D Comparison and SolidCraft B-Rep Studio" src="assets/vericad-3d-showcase.png" />
      </a>
      <br /><sub><b>Figure 3:</b> 2D and 3D <code>STEP AP242</code> B-Rep topology and PMI cross-check on public fixture <code>nist_ctc_02_asme1_ap242-e2.stp</code>.</sub>
    </td>
  </tr>
</table>

### 2.2 [`yolo-onnx-edge-benchmark`](https://github.com/lyftium/yolo-onnx-edge-benchmark): mixed-precision INT8 QDQ

Full-graph MinMax Static INT8 QDQ scored `cosine_sim = 0.9984` at `640×640` while collapsing box decoding to `0/5` detections. Keeping the Detect/DFL head in FP32 recovered `5/5` detections (`mean IoU = 0.9707` at `640²`) at `2.46×` speedup over PyTorch CPU. Calibration uses augmentations of a single image; a production INT8 release needs a larger calibration set. ([Code](https://github.com/lyftium/yolo-onnx-edge-benchmark) · [Registry](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/results/model_registry.json))

<p align="center">
  <img alt="Figure 4: YOLO11n Edge Latency and Mixed-Precision INT8 QDQ Detection Recovery" src="assets/edge-benchmark-chart.svg" width="100%" />
  <br /><sub><b>Figure 4:</b> <code>YOLO11n</code> latency across CPU FP32, mixed INT8 QDQ, and CoreML, and why cosine similarity hides full-graph QDQ collapse.</sub>
</p>

## 3. Other repos

- **[`off-policy-bandit-evaluation`](https://github.com/lyftium/off-policy-bandit-evaluation):** On `1,374,327` uniform-random rounds, DM produced a narrow 95% bootstrap interval that missed the independently logged BTS click-through rate. IPW, SNIPW, and DR intervals covered that logged rate. Offline estimates only, not observed A/B lift. ([Demo](https://github.com/lyftium/off-policy-bandit-evaluation/blob/main/docs/DEMO.md))
- **[`road-damage-yolo-evaluation`](https://github.com/lyftium/road-damage-yolo-evaluation):** `YOLO11n` `mAP@50` `0.526` on `402` held-out images. The split is random by image; the same held-out split is used for threshold tuning, so those threshold results are optimistic.

## 4. Limits

Public fixtures only: synthetic harnesses, NASA GSFC, NIST STEP AP242, Open Bandit fashion logs, and public road-damage images. No public retrieval eval, no published adapter weights from the `0.97` LoRA run, and no real-model tool-calling accuracy on the gateway. Kind transcripts are local integration evidence.

---

[lyftium.github.io](https://lyftium.github.io/) · [Kaggle](https://www.kaggle.com/lyftium) · FR / EN
