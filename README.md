<p align="center">
  <img alt="Verification, Perception and Serving of Applied ML - lyftium arXiv cyberpunk CAD header" src="assets/cyber-arxiv-header.svg" width="100%" />
</p>

**Links:** [Portfolio](https://lyftium.github.io) · [VERICAD](https://github.com/lyftium/VERICAD) · [Interactive Tour](https://lyftium.github.io/vericad.html) · [Kaggle](https://www.kaggle.com/lyftium) · FR / EN

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-0D1117?style=for-the-badge&logo=python&logoColor=00F0FF" />
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-0D1117?style=for-the-badge&logo=typescript&logoColor=3178C6" />
  <img alt="C++17" src="https://img.shields.io/badge/C%2B%2B17-0D1117?style=for-the-badge&logo=cplusplus&logoColor=38BDF8" />
  <img alt="Rust" src="https://img.shields.io/badge/Rust-0D1117?style=for-the-badge&logo=rust&logoColor=DEA584" />
  <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-0D1117?style=for-the-badge&logo=pytorch&logoColor=EE4C2C" />
  <img alt="OpenCV / YOLO" src="https://img.shields.io/badge/OpenCV%20%2F%20YOLO-0D1117?style=for-the-badge&logo=opencv&logoColor=00F0FF" />
  <img alt="ONNX Runtime / INT8" src="https://img.shields.io/badge/ONNX%20Runtime%20%2F%20INT8-0D1117?style=for-the-badge&logo=onnx&logoColor=00FF9D" />
  <img alt="STEP AP242 / B-Rep" src="https://img.shields.io/badge/STEP%20AP242%20%2F%20B--Rep-0D1117?style=for-the-badge&logoColor=FFD21E" />
  <img alt="CATIA V5 / 3DXML" src="https://img.shields.io/badge/CATIA%20V5%20%2F%203DXML-0D1117?style=for-the-badge&logoColor=00F0FF" />
  <img alt="LoRA / PEFT" src="https://img.shields.io/badge/LoRA%20%2F%20PEFT-0D1117?style=for-the-badge&logo=huggingface&logoColor=FFD21E" />
  <img alt="vLLM" src="https://img.shields.io/badge/vLLM-0D1117?style=for-the-badge&logo=lightning&logoColor=00F0FF" />
  <img alt="MCP · 82 Tools" src="https://img.shields.io/badge/MCP%20%C2%B7%2082%20Tools-0D1117?style=for-the-badge&logoColor=00FF9D" />
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-0D1117?style=for-the-badge&logo=fastapi&logoColor=009688" />
  <img alt="Docker" src="https://img.shields.io/badge/Docker-0D1117?style=for-the-badge&logo=docker&logoColor=2496ED" />
  <img alt="Kubernetes / Helm / ArgoCD" src="https://img.shields.io/badge/K8s%20%2F%20Helm%20%2F%20ArgoCD-0D1117?style=for-the-badge&logo=kubernetes&logoColor=326CE5" />
  <img alt="MLflow" src="https://img.shields.io/badge/MLflow-0D1117?style=for-the-badge&logo=mlflow&logoColor=0194E2" />
  <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-0D1117?style=for-the-badge&logo=scikitlearn&logoColor=F7931E" />
</p>

## About me

**Applied AI & Computer Vision Engineer · Data Scientist** (Liora / Mines Paris - PSL). I ship end-to-end internal AI tools, classical + deep computer vision pipelines, live `CATIA V5` / PLM (`SmarTeam`) & API integrations, and containerized GPU inference & MLOps pipelines.

Open to **AI / GenAI Engineer**, **AI Automation Engineer**, **Computer Vision / Applied AI Engineer**, **MLOps Engineer**, and **Data Scientist** roles in **Aerospace, Defense, Robotics, Industrial Quality & CAD** (CDI or freelance, Europe / remote).

| Domain | Capabilities & Tooling |
|---|---|
| **Classical + Deep Computer Vision** | `PyTorch`, `Ultralytics YOLO` (`v27`, `YOLO11n`), `OpenCV` & vector geometry fusion, VHR overlapping tiled small-object detection (`+25 pp` recall on `1920²`), visual inspection & NDT/quality-control UIs, dataset curation, `hard_negatives.jsonl`, per-class AP diagnostics |
| **GenAI, AI Agents & PLM/APIs** | `Python` + strict `TypeScript` SDKs, technical-document & drawing search, `82` MCP tools, approval-gated LLM/agent gateways (`agent-gateway-stack`), `ENOVIA SmarTeam` PLM & `CATIA V5 R21` COM/API sync, HITL `TP/FP` loops |
| **Aerospace CAD, 3D B-Rep & Metrology** | `CATIA V5 R21` (`.CATScript` skeletons), `STEP AP242`, `.3dxml`, Rust `SolidCraft` B-Rep, `CadQuery`, `600+` `ASME Y14.5 / AS9102 Rev C` checks (Forms 1–3, Delta FAIR, redline PDF) |
| **MLOps, Registry & Quantization** | Model lifecycle registry (`sandbox_rejected` → `candidate_verified`, `config_sha256` CI drift gate, `MLflow` run export), `ONNX Runtime` (Mixed `INT8 QDQ` FP32 head, `CoreML` `233 FPS`), `C++17` / `Rust` Kalman tracker (`0.88–0.92 µs/frame`, `209×–218×` vs Python), `vLLM` (`AWQ` / `TP`), `Docker` / `K8s` / `Helm` / `Argo CD` |

| Repo | Focus | Key result | Links |
|---|---|---|---|
| [`VERICAD`](https://github.com/lyftium/VERICAD) | 2D/3D CAD, PLM & Metrology | `YOLO v27` real-PDF `mAP@50 ≈ 0.80` (`n=14`, below `0.82` gate); `600+` `ASME Y14.5 / AS9102 Rev C` rules; `CATIA V5 R21` + `SmarTeam` P/N-only BOM reconciliation; `82` MCP tools | [Code](https://github.com/lyftium/VERICAD) · [Arch](https://github.com/lyftium/VERICAD/blob/main/docs/CAD_AI_ARCHITECTURE.md) · [Tour](https://lyftium.github.io/vericad.html) |
| [`drawing-review-service`](https://github.com/lyftium/drawing-review-service) | FastAPI / K8s Serving | Deployed & checked on `Kind`; token recall `0.94` vs. defect check pass `0.83` (`< 0.95` target, synthetic stubs) | [Demo](https://github.com/lyftium/drawing-review-service/blob/main/docs/DEMO.md) · [Evidence](https://github.com/lyftium/drawing-review-service/blob/main/docs/evidence/README.md) |
| [`vllm-serving-benchmark-t4`](https://github.com/lyftium/vllm-serving-benchmark-t4) | LLM Inference (`2×T4`) | On `Qwen2.5-1.5B-Instruct`, `AWQ` hits `1.61×` `fp16` throughput at `bs=1` and drops to `0.50×` at `128` concurrent sequences | [Demo](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/docs/DEMO.md) · [Kaggle](https://www.kaggle.com/code/lyftium/vllm-serving-benchmark-t4) |
| [`yolo-onnx-edge-benchmark`](https://github.com/lyftium/yolo-onnx-edge-benchmark) | Edge CV / C++17 & Rust / MLOps | Mixed `INT8 QDQ` (FP32 head) recovered `5/5` boxes (`2.46×–3.11×` CPU) where full QDQ collapsed (`0/5`); `CoreML` `233 FPS`; `C++17` (`0.88 µs`) & `Rust` (`0.92 µs`, `forbid(unsafe_code)`) Kalman tracker (`209×–218×` vs Python, `0` ID switches); CI model registry | [Code](https://github.com/lyftium/yolo-onnx-edge-benchmark) · [Registry](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/results/model_registry.json) |
| [`agent-gateway-stack`](https://github.com/lyftium/agent-gateway-stack) | AI Automation / TS / Helm | Hardened K8s (`Kind` / `Helm` / `Argo CD`) gateway (`+1.65 ms` p50, SSE relay `+16.1→+7.78 ms` / `401 req/s`), `isa_atmosphere` tool, approval-gated MCP loop & strict zero-dep `TypeScript` SDK (`ts-client/`) | [Demo](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/DEMO.md) · [TS SDK](https://github.com/lyftium/agent-gateway-stack/tree/main/ts-client) · [Helm](https://github.com/lyftium/agent-gateway-stack/tree/main/deploy/charts/agent-gateway-stack) |

## 1. Research scope & methodology

In engineering drawing review, vision models (`YOLO`, `LoRA` VLMs, OCR) should not output final compliance decisions directly. Learned detectors locate candidate regions (`sheet · zone · crop`), while deterministic rules (`ASME Y14.5`, `AS9102 Rev C`, `STEP AP242` B-Rep checks) verify geometry or return `Insufficient proof` when evidence is incomplete.

On the data and evaluation side, multi-sheet documents are split strictly by `document_sha256` ($\text{docs}_{\text{train}} \cap \text{docs}_{\text{val}} = \emptyset$) to prevent sheet leakage. Human `Wrong zone` (`FP`) rejections feed directly into `hard_negatives.jsonl`, and negative or stopped runs (`CADSy` synthetic mix, `Donut R-ARX-4`, `LLaVA v6` below threshold) stay documented alongside promoted baselines.

## 2. Selected work

### 2.1 `VERICAD`: 2D/3D CAD verification & active learning ([repo](https://github.com/lyftium/VERICAD))

A neuro-symbolic workbench pairing `YOLO v27`, `PyMuPDF` vector extraction, classical OCR, and `STEP AP242` / `.3dxml` / Rust `SolidCraft` 3D B-Rep rendering with `600+` deterministic drafting checks and a pure-Python dataset compiler (`vericad-compile`). Production workflows cover live **`CATIA V5 R21` COM + `ENOVIA SmarTeam`** part-number-only BOM reconciliation (flattening internal CATIA Components), **Design Brief → `AS9102 Rev C` Forms 1–3 (`.xlsx`) / `Delta FAIR` / ballooned PDF / `.CATScript` & `SolidCraft` 3D skeletons**, multi-sheet **Drawing Set Search**, and a **SmartBox** Designer/Checker Accept/Reject & Redline PDF loop. On evaluated cohorts, `YOLO v27` reaches `mAP@50 = 0.686` on train peak and `≈ 0.80` on frozen real PDFs (`n = 14`, held below the `0.82` promotion threshold). Mixing synthetic `CADSy` renders hurt real `FCF` precision and was rejected, `LLaVA v6` (`LoRA r = 64`) scored `F1 = 0.5827` (`n = 181`, below `0.70`), and `Donut` (`R-ARX-4`) was stopped in favor of vector + OCR extraction.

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

<details>
<summary>Quick verify: compile the public NASA GSFC-X-673 sample into YOLO + ChatML SFT splits</summary>

```bash
git clone https://github.com/lyftium/VERICAD.git && cd VERICAD
pip install -e .
vericad-compile --input examples/nasa_gsfc_active_learning_sample.json --out /tmp/vericad_pack
```

</details>

### 2.2 `drawing-review-service`: decoupled serving & contract testing ([repo](https://github.com/lyftium/drawing-review-service))

FastAPI inference service with typed schemas, pluggable CV/OCR/VLM backends, and local Kubernetes (`Kind`) deployment checks. On the deterministic CPU test harness, extraction token recall hits `0.94` while downstream defect checks pass at `0.83` (below `0.95`), showing why OCR recall alone cannot validate rule correctness. Evaluated on synthetic stubs only ([demo](https://github.com/lyftium/drawing-review-service/blob/main/docs/DEMO.md), [evidence](https://github.com/lyftium/drawing-review-service/blob/main/docs/evidence/README.md)).

### 2.3 `vllm-serving-benchmark-t4`: AWQ concurrency inversion on `2×T4` ([repo](https://github.com/lyftium/vllm-serving-benchmark-t4))

Benchmarked `vLLM` (`AWQ` 4-bit vs. `fp16`, tensor parallelism, prefix caching) on `2×T4` GPUs. For `Qwen2.5-1.5B-Instruct`, `AWQ` reaches `1.61×` `fp16` throughput at `batch = 1` (memory-bandwidth bound) but drops to `0.50×` at `128` concurrent sequences as dequantization compute dominates (single run per cell; [demo](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/docs/DEMO.md), [Kaggle](https://www.kaggle.com/code/lyftium/vllm-serving-benchmark-t4)).

<p align="center">
  <img alt="Figure 3: Empirical regimes in vLLM quantization and proxy vs downstream defect evaluation" src="assets/cyber-benchmarks.svg" width="100%" />
  <br /><sub><b>Figure 3:</b> (A) AWQ throughput inversion under concurrency on <code>2×T4</code>; (B) extraction token recall vs. downstream rule check pass rate on the deterministic CPU harness.</sub>
</p>

### 2.4 `yolo-onnx-edge-benchmark`: Mixed-precision INT8 QDQ, Distillation, CoreML & Kalman tracking ([repo](https://github.com/lyftium/yolo-onnx-edge-benchmark))

Reproducible Detect + Track + Distillation edge benchmark for `YOLO11n` (`640×640` and `320×320`) across 6 runtimes plus a 6-state constant-velocity Kalman + IoU multi-target tracker (`results/edge_benchmark.json`). Full-graph MinMax Static `INT8 QDQ` cut CPU latency `3.13×` (`24.4 ms`) with `cosine_sim = 0.9984`, yet collapsed box/confidence decoding to **`0/5` detections** by quantizing the DFL head. Excluding the 84 `/model.23/` Detect/DFL head nodes in FP32 recovered **`5/5` detections** (`mean IoU = 0.9707` at `640²`, `0.9654` at `320²`) at **`2.46×–3.11×` CPU speedup** (`32.2` / `112.0 FPS`, `4.2 MB`). `CoreML` offload (`314/320` nodes) hits **`232.9 FPS`** at `320²` (`4.29 ms`), and the 6-state Kalman+IoU tracker runs in `191 µs/frame` in Python/NumPy, **`0.875 µs/frame`** (**`218×`**) in header-only **`C++17 -O3`** (`-Wall -Wextra -Werror`), and **`0.916 µs/frame`** (**`209×`**) in zero-dep memory-safe **`Rust`** (`#![forbid(unsafe_code)]`, `cargo clippy -D warnings` + `cargo test --release`), all with **`0` ID switches** across a 3-frame occlusion dropout. A controlled Teacher → Student KD ablation (`yolo-edge-distill`, `601K → 8.55K` params, **`70.3×`** compression, **`46.2×`** ORT CPU speedup at `35.5 µs`) documents a capacity-gap null result (`+0.17 pp` vs. scratch at `80.7%` teacher retention; [`results/distillation_benchmark.json`](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/results/distillation_benchmark.json)). An automated CI promotion gate (`yolo-edge-gate` → [`results/model_registry.json`](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/results/model_registry.json)) hashes code/hardware/config (`config_sha256`) and blocks full-graph QDQ in `sandbox_rejected` while promoting the 4 parity-verified variants to `candidate_verified`.

<p align="center">
  <img alt="Figure 4: YOLO11n Edge Latency and Mixed-Precision INT8 QDQ Detection Recovery" src="assets/edge-benchmark-chart.svg" width="100%" />
  <br /><sub><b>Figure 4:</b> (A) <code>YOLO11n</code> <code>320×320</code> p50 latency across CPU FP32, Dynamic/Mixed INT8 QDQ, and CoreML + Kalman tracker budget; (B) Why cosine similarity (<code>0.9984</code>) hides full-graph QDQ DFL collapse (<code>0/5</code>) and how FP32 Detect-head QDQ recovers <code>5/5</code> boxes.</sub>
</p>

### 2.5 `agent-gateway-stack`: approval-gated AI automation, TypeScript SDK & hardened K8s gateway ([repo](https://github.com/lyftium/agent-gateway-stack))

OpenAI-compatible FastAPI gateway + bounded MCP tool-calling agent (including aerospace `isa_atmosphere` and `tolerance_stackup` tools) packaged with a hardened **`Helm` chart** (`maxUnavailable: 0` zero-downtime rolling updates, `PDB`, `HPA`, default-deny `NetworkPolicy`, non-root/read-only rootfs/seccomp) and **`Argo CD` GitOps** `Application` manifest validated via `helm lint` + `kubeconform` in CI, alongside SHA-256 key-hash auth, per-replica quotas, failover, and an accept-once approval boundary. Paired with a zero-runtime-dependency strict `TypeScript` client SDK ([`ts-client/`](https://github.com/lyftium/agent-gateway-stack/tree/main/ts-client)) covering chunked SSE streaming, bounded retries, and `runWithApprovalHandler()` with Python-parity SHA-256 fingerprinting verified in Node 22 CI. Measured overhead on M1 Pro against an instant mock: **`+1.65 ms`** p50 at concurrency 1, and replacing JSON SSE re-serialization with zero-parse byte forwarding cut concurrency-8 streaming overhead from **`+16.1 ms` → `+7.78 ms`** while lifting throughput **`206 → 401 req/s`** ([demo](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/DEMO.md)).

## 3. Other repos

- **[`lora-finetune-recipe`](https://github.com/lyftium/lora-finetune-recipe)** : PyTorch + PEFT LoRA fine-tuning pipeline with checkpoint resume and artifact lineage; `0.80` EM few-shot vs. `0.97` EM adapter uses different prompt formatting and is flagged as unmatched ([demo](https://github.com/lyftium/lora-finetune-recipe/blob/main/docs/DEMO.md)).
- **[`road-damage-yolo-evaluation`](https://github.com/lyftium/road-damage-yolo-evaluation)** : `YOLO11n` detection probe (`mAP@50 = 0.526`, `n = 402` images) with per-class AP and error diagnostics; confidence thresholds were tuned on the evaluation split.
- **[`off-policy-bandit-evaluation`](https://github.com/lyftium/off-policy-bandit-evaluation)** : Compared `DM`, `IPW`/`SNIPW`, and `DR` estimators on `1.37M` Open Bandit logs with chronological holdouts and bootstrap CIs; offline counterfactual estimates only, not online A/B lift ([demo](https://github.com/lyftium/off-policy-bandit-evaluation/blob/main/docs/DEMO.md)).

## 4. Stack

| Layer | Tools |
|---|---|
| **CAD & 3D** | `STEP AP242`, `3DXML`, `CATIA V5 R21`, `ENOVIA SmarTeam`, `SolidCraft (Rust B-Rep)`, `CadQuery`, `PyMuPDF`, `ezdxf`, `ASME Y14.5 / AS9102 Rev C` |
| **Vision & ML** | `Python`, `C++17`, `Rust`, `PyTorch`, `Ultralytics YOLO`, `OpenCV`, `Kalman Tracking`, `LLaVA`, `PEFT (LoRA)`, `ChatML SFT`, `Active Learning` |
| **Serving & Infra** | `ONNX Runtime (FP32 / INT8 / CoreML)`, `vLLM (AWQ / TP)`, `TypeScript (strict SDK)`, `FastAPI`, `MLflow`, `Docker`, `Kubernetes / Helm / Argo CD`, `MCP (82 tools)`, `GitHub Actions CI` |
| **Evaluation** | `SHA-256 Group Splits`, `Hard-Negative Mining`, `Per-Class AP Diagnostics`, `CI Contract Gates`, `scikit-learn` |

All public repos and figures run on open fixtures (**NASA GSFC**, **NIST STEP AP242**, **Open Bandit Dataset**, synthetic harnesses).

---

[lyftium.github.io](https://lyftium.github.io/) · [Case study](https://lyftium.github.io/vericad.html) · [VERICAD](https://github.com/lyftium/VERICAD) · [Kaggle](https://www.kaggle.com/lyftium)
