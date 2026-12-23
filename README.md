<p align="center">
  <img alt="Verification, Perception and Serving of Applied ML - lyftium arXiv cyberpunk CAD header" src="assets/cyber-arxiv-header.svg" width="100%" />
</p>

**Data scientist & AI engineer · Paris · FR/EN · open to CDI**

Data scientist et ingénieur IA · Paris · FR/EN · ouvert à un CDI.

**Links:** [Portfolio](https://lyftium.github.io) · [`agent-gateway-stack`](https://github.com/lyftium/agent-gateway-stack) · [`lora-finetune-recipe`](https://github.com/lyftium/lora-finetune-recipe) · [`vllm-serving-benchmark-t4`](https://github.com/lyftium/vllm-serving-benchmark-t4) · [`drawing-review-service`](https://github.com/lyftium/drawing-review-service) · [Kaggle](https://www.kaggle.com/lyftium) · FR / EN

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

**Data Scientist & Applied AI Engineer** (Liora / Mines Paris - PSL). On 12 synthetic drawings, noisy CPU stubs in [`drawing-review-service`](https://github.com/lyftium/drawing-review-service) fail business-defect recall at `0.8333` versus the `0.95` gate. Stub-backend harness results on synthetic pages, not real-model quality. Open to **CDI** in Paris. Portfolio: [lyftium.github.io](https://lyftium.github.io).

**Abstract.** Checking engineering drawings, scoring a detector, evaluating a logged policy, serving a model, scoring a fine-tune, and retrieving grounded context each need a measured result and a stated limit. This profile puts one drawing-review gate fail first: noisy CPU stubs on 12 synthetic drawings fail business-defect recall at `0.8333` versus `0.95`. Stub-backend harness results on synthetic pages, not real-model quality. The table and later sections keep the remaining published figures and limits.

**Keywords:** data science, applied AI, computer vision, object detection, drawing review, off-policy evaluation, LLM gateway, RAG evaluation, tool calling, LoRA, vLLM, FastAPI, MLflow, ONNX INT8, Kubernetes, Helm, Argo CD

Public notes also record LLM/RAG/agentic gateways, LoRA fine-tuning against a prompted baseline, vLLM serving on `2×T4`, a FastAPI drawing-review service with release gates, edge quantization/MLOps, classical + deep computer vision, and aerospace CAD/PLM tooling.

[`road-damage-yolo-evaluation`](https://github.com/lyftium/road-damage-yolo-evaluation): `YOLO11n` `mAP@50` `0.526` on `402` held-out images; the 80/20 split is random by image and the same split tunes thresholds, so those threshold results are optimistic. Independent test ([`results/independent_test_summary.json`](https://github.com/lyftium/road-damage-yolo-evaluation/blob/main/results/independent_test_summary.json)): `70/15/15` split, thresholds chosen on val only, test `mAP@50` `0.512` and `mAP@50-95` `0.219` on `302` images.

[`off-policy-bandit-evaluation`](https://github.com/lyftium/off-policy-bandit-evaluation): On `1,374,327` uniform-random rounds, DM produced a narrow 95% bootstrap interval that missed the independently logged BTS click-through rate, while IPW, SNIPW, and DR intervals covered that logged rate; these are offline estimates only, not observed A/B lift. SQL on the same logs records `random/all` CTR `0.0034693344` and `bts/all` CTR `0.0049532256`.

A held-out tool-calling check in [`drawing-review-service`](https://github.com/lyftium/drawing-review-service) scored `12/12` on n=12 held-out synthetic drawings, seed 22: the model retrieved each drawing and called `apply_published_rules`, which returns the checker rule ids. Evidence was generator region text, not YOLO, OCR, or a VLM; that is not a production agent score. A Tesseract 5.3.4 run on the same 12 drawings used stub localization, not YOLO, and measured OCR CER `0.2045` and business-defect recall `0.5`; the release gate is Fail. Prompt-matched LoRA three-shot exact match is base `0.8` versus adapter `0.96`. The gateway six-task real-model tool eval scored `6/6`; that is not a production tool-calling score. A SciFact check is n=300: `hybrid_rrf` R@1 `0.5267` and nDCG@10 `0.6561`; the 24-passage lexical `1.00` is tiny. [`VERICAD`](https://github.com/lyftium/VERICAD) NASA page-92 agent loop is n=1, pass `0/1`. A merged rerun on the same `Qwen2-VL-2B-Instruct` Q4_K_M, CPU, page 92 is n=1, pass `0/1` and does not rewrite the first `0/1`.

## 1. Selected work

| Repo | Finding already on the live README | Limit already on the live README |
|---|---|---|
| [`drawing-review-service`](https://github.com/lyftium/drawing-review-service) | Noisy stubs pass `0.9419` detection recall, fail `0.8333` defect recall (gate `0.95`). Held-out tool-calling check `12/12` on n=12, seed 22: retrieved each drawing and called `apply_published_rules`. Tesseract 5.3.4 OCR CER `0.2045`, business-defect recall `0.5`, release gate Fail | Stub CPU backends on 12 synthetic drawings. Generator region text, not YOLO, OCR, or a VLM; not a production agent score. Tesseract used stub localization, not YOLO |
| [`road-damage-yolo-evaluation`](https://github.com/lyftium/road-damage-yolo-evaluation) | `YOLO11n` `mAP@50` `0.526` on `402` held-out images; manhole `0.731` / pothole `0.476` / crack `0.371`. Independent test `mAP@50` `0.512` and `mAP@50-95` `0.219` on `302` images | Random 80/20 image split; same split tunes thresholds. Independent `70/15/15` split; thresholds chosen on val only |
| [`off-policy-bandit-evaluation`](https://github.com/lyftium/off-policy-bandit-evaluation) | On `1,374,327` uniform-random rounds, DM missed logged BTS CTR; IPW / SNIPW / DR covered it. SQL on the same logs: `random/all` CTR `0.0034693344`, `bts/all` CTR `0.0049532256` | Fashion logs; offline estimates, not A/B lift. SQL rates are descriptive log summaries |
| [`agent-gateway-stack`](https://github.com/lyftium/agent-gateway-stack) | Six-task real-model tool eval `6/6`; mock overhead `+1.65 ms` p50 (c=1); hybrid RAG `1.00` R@1 on 24 passages / 20 queries (lexical, tiny). SciFact n=300: `hybrid_rrf` R@1 `0.5267`, nDCG@10 `0.6561`. Review page at `http://localhost:8000/` is vanilla HTML/CSS/JS | Tool eval n=6, one 1.5B CPU run; not a production tool-calling score; mock overhead; lexical RAG. SciFact is ranking, not a production RAG score. Compose demo uses a keyword mock; approval records an intent and does not execute a job |
| [`lora-finetune-recipe`](https://github.com/lyftium/lora-finetune-recipe) | Prompt-matched three-shot base EM `0.8`, adapter `0.96`; unprompted `0.0` vs `0.97`; schema `0.03` vs `0.04` | Synthetic; adapter weights not published; QLoRA 7B not run |
| [`vllm-serving-benchmark-t4`](https://github.com/lyftium/vllm-serving-benchmark-t4) | Original 1.5B AWQ `1.61×` fp16 at 1 sequence and `0.50×` at 128; later Kaggle repeats `1.45×` to `1.52×` and `0.50×` to `0.51×` | Original cells one run; repeats are a separate campaign; not a cluster SLO |
| [`yolo-onnx-edge-benchmark`](https://github.com/lyftium/yolo-onnx-edge-benchmark) | Mixed INT8 QDQ (FP32 head) `5/5` boxes (`2.46×-3.11×`); CoreML `233 FPS`; VHR tiled `+25 pp`; C++17 `0.88 µs` / Rust `0.92 µs`; MLflow 17-run export | Single-image calibration; KD `+0.17 pp` capacity gap |
| [`VERICAD`](https://github.com/lyftium/VERICAD) | `CATIA V5 R21` + `SmarTeam` P/N-only BOM; `STEP AP242`; `600+` `ASME Y14.5 / AS9102` checks; `YOLO v27` real-PDF `mAP@50 ≈ 0.80`. NASA page-92 agent loop n=1, pass `0/1`. Merged rerun n=1, pass `0/1`: turn 1 copied `{"bbox":[0.10,0.20,0.40,0.55]}`; parser accepted that box; turn 2 returned item numbers `1`-`14`, not the 14 gold part numbers | Held below `0.82` promotion gate (`n=14`); `LLaVA v6` `F1=0.5827`. NASA loop is not a YOLO / LLaVA score and not a production CAD-agent score. Rerun is not a YOLO / LLaVA / NIST STEP / production CAD-agent score and does not rewrite the first `0/1` |

### 1.1 [`agent-gateway-stack`](https://github.com/lyftium/agent-gateway-stack): gateway, hybrid RAG eval, TS SDK & GitOps

Two FastAPI services: an OpenAI-compatible gateway and a bounded MCP tool-calling agent with an approval stop (`awaiting_approval`) and canonical-JSON SHA-256 idempotency. The live gateway README says to open [`http://localhost:8000/`](https://github.com/lyftium/agent-gateway-stack#reproduction) to review a run. The review UI is vanilla HTML/CSS/JS. The Compose demo uses a keyword mock. Approval records an intent and does not execute a job. A separate six-task check sent the same agent through the gateway to `Qwen2.5-1.5B-Instruct` Q4_K_M and passed `6/6` (3/3 typed tool successes, 1/1 approval stop, 2/2 refuses). That set is small, one run, temperature 0, and is not a production tool-calling score. Measured on one Apple M1 Pro against an instant mock: `+1.65 ms` p50 at concurrency 1 (non-stream), and zero-parse SSE byte forwarding cut concurrency-8 overhead `+16.1 ms` → `+7.78 ms` (`401 req/s`). Includes a read-only `search_engineering_docs` hybrid Okapi BM25 + word/char-ngram TF-IDF (RRF) retriever reaching `1.00` R@1/R@3, `1.00` MRR@5/nDCG@5, and `1.00` out-of-scope refusal (`0.00` false citations, `215.0 µs` p50) over 24 reference passages and 20 labeled queries (calibrated after initial defaults `2.0`/`0.14` missed incidental overlaps). That 24-passage check is lexical and tiny. A separate SciFact check is n=300: `hybrid_rrf` R@1 `0.5267` and nDCG@10 `0.6561`. Those SciFact figures are ranking metrics on a public claim-retrieval set, not the 24-passage product corpus, not LLM answer faithfulness, and not a production RAG score. Also a zero-dep strict `TypeScript` SDK (`ts-client/`), and a hardened `Helm` chart + `Argo CD` GitOps manifest validated with `kubeconform -strict` in CI. Limits: mock overhead is a separate measurement; the six-task eval is n=6, one 1.5B CPU run, and is not a production tool-calling score; no end-to-end LLM answer faithfulness; lexical rather than neural retrieval. ([Demo](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/DEMO.md) · [Review page](https://github.com/lyftium/agent-gateway-stack#reproduction) · [Tool eval](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/tool-eval.md) · [RAG Eval](https://github.com/lyftium/agent-gateway-stack/blob/main/results/rag-eval.json) · [SciFact](https://github.com/lyftium/agent-gateway-stack/blob/main/results/scifact-rag-eval.json) · [TS SDK](https://github.com/lyftium/agent-gateway-stack/tree/main/ts-client) · [Helm](https://github.com/lyftium/agent-gateway-stack/tree/main/deploy/charts/agent-gateway-stack))

### 1.2 [`lora-finetune-recipe`](https://github.com/lyftium/lora-finetune-recipe): LoRA recipe with a prompted baseline

On one synthetic annotation-to-JSON task (100 held-out examples), base and adapter were scored under the same prompt modes, greedy decoding, and at most 48 new tokens. Under schema plus three-shot, `Qwen2.5-0.5B-Instruct` reached exact match `0.8` and the LoRA adapter reached `0.96`. Under the unprompted instruction, the base reached `0.0` and the adapter `0.97`. Under the schema-only prompt, the base reached `0.03` and the adapter `0.04`. These pairs share the test hash, the prompt mode, and the decoding cap. Synthetic task; adapter weights from this run are not published. ([Demo](https://github.com/lyftium/lora-finetune-recipe/blob/main/docs/DEMO.md) · [Prompted baseline](https://github.com/lyftium/lora-finetune-recipe/blob/main/docs/prompted-baseline.md))

### 1.3 [`vllm-serving-benchmark-t4`](https://github.com/lyftium/vllm-serving-benchmark-t4): AWQ concurrency inversion on `2×T4`

Exploratory vLLM campaign on two Tesla T4 GPUs. For `Qwen2.5-1.5B-Instruct`, original AWQ throughput was `1.61×` fp16 at one sequence (`85.0` vs. `52.7` tok/s) and `0.50×` at 128 sequences (`1,237.3` vs. `2,485.1`). A separate 50-prompt exact-match check at 128 sequences scored `0.94` for AWQ and `0.98` for fp16. Original headline cells are one run each. A later Kaggle GPU repeat campaign remeasured the four 1.5B AWQ/fp16 cells three times and recorded `1.45×` to `1.52×` at one sequence and `0.50×` to `0.51×` at 128 sequences. Those repeats are a separate campaign and do not replace the original `1.61×` and `0.50×` figures. ([Demo](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/docs/DEMO.md) · [Kaggle](https://www.kaggle.com/code/lyftium/vllm-serving-benchmark-t4) · [Repeats](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/repeats/kaggle-gpu-awq-headline/awq_headline_repeats.json))

<p align="center">
  <img alt="Figure 1: Empirical regimes in vLLM quantization and proxy vs downstream defect evaluation" src="assets/cyber-benchmarks.svg" width="100%" />
  <br /><sub><b>Figure 1:</b> (A) AWQ throughput inversion under concurrency on <code>2×T4</code>; (B) extraction token recall vs. downstream rule check pass rate on the deterministic CPU harness.</sub>
</p>

### 1.4 [`drawing-review-service`](https://github.com/lyftium/drawing-review-service): FastAPI service and evaluation gates

FastAPI service with pluggable inference backends, typed results, a reproducible evaluation harness, and container plus local Kubernetes (`Kind`) packaging. On 12 synthetic drawings with deterministic CPU stubs, noisy stubs still pass detection recall (`0.9419` ≥ `0.9`) and OCR CER (`0.0233` ≤ `0.05`), while failing business-defect recall (`0.8333`, threshold `0.95`) and the clean-drawing false-alarm gate (`0.75`, threshold `0.1`). Stub-backend harness results on synthetic pages, not real-model quality. A separate held-out check scored `Qwen2.5-1.5B-Instruct` Q4_K_M `12/12` on n=12 held-out synthetic drawings, seed 22: the model retrieved each drawing and called `apply_published_rules`, which returns the checker rule ids. Evidence was generator region text, not YOLO, OCR, or a VLM; that is not a production agent score. A Tesseract 5.3.4 run on the same 12 drawings used stub localization, not YOLO, and measured OCR CER `0.2045` and business-defect recall `0.5`; the release gate is Fail. That Tesseract run is not a YOLO or LLaVA score. ([Demo](https://github.com/lyftium/drawing-review-service/blob/main/docs/DEMO.md) · [Evidence](https://github.com/lyftium/drawing-review-service/blob/main/docs/evidence/README.md) · [Held-out eval](https://github.com/lyftium/drawing-review-service/blob/main/results/heldout-agent-eval-qwen25-1.5b-q4.json) · [Tesseract](https://github.com/lyftium/drawing-review-service/blob/main/reports/eval-tesseract.md))

## 2. Edge vision, MLOps & CAD catalogue

### 2.1 [`yolo-onnx-edge-benchmark`](https://github.com/lyftium/yolo-onnx-edge-benchmark): INT8 QDQ, VHR tiling, C++17/Rust tracking, KD & MLflow

Full-graph MinMax Static INT8 QDQ scored `cosine_sim = 0.9984` at `640×640` while collapsing to `0/5` detections. Keeping the 84 Detect/DFL head nodes in FP32 recovered `5/5` detections (`mean IoU = 0.9707`) at `2.46×` CPU speedup (`3.11×` at `320²`; CoreML `232.9 FPS`). Overlapping VHR `640×640` tiling (`20%` overlap, cross-tile NMS) lifted `1920²` small-object recall from `75%` to `100%` (`+25 pp`, FP32). A 6-state Kalman+IoU tracker runs in `191 µs/frame` (Python/NumPy), `0.875 µs/frame` (`218×`, `C++17 -O3`), and `0.916 µs/frame` (`209×`, `Rust` `forbid(unsafe_code)`) with `0` ID switches through a 3-frame occlusion. A Teacher→Student KD ablation (`601K → 8.55K`, `70.3×` compression, `46.2×` ORT speedup at `35.5 µs`) reports a capacity-gap null result (`+0.17 pp` vs. scratch at `80.7%` retention). CI verifies a `config_sha256` model registry and a 17-run `MLflow` export (`yolo-edge-mlflow`). ([Code](https://github.com/lyftium/yolo-onnx-edge-benchmark) · [MLflow](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/results/mlflow_runs_export.json) · [Registry](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/results/model_registry.json))

<p align="center">
  <img alt="Figure 4: YOLO11n Edge Latency and Mixed-Precision INT8 QDQ Detection Recovery" src="assets/edge-benchmark-chart.svg" width="100%" />
  <br /><sub><b>Figure 4:</b> <code>YOLO11n</code> latency across CPU FP32, mixed INT8 QDQ, CoreML, and Python/C++17/Rust Kalman tracking budgets.</sub>
</p>

### 2.2 [`VERICAD`](https://github.com/lyftium/VERICAD): 2D/3D CAD, PLM & metrology verification

Neuro-symbolic workbench pairing `YOLO v27`, vector extraction, classical OCR, and `STEP AP242` / `.3dxml` / Rust `SolidCraft` B-Rep rendering with `600+` `ASME Y14.5 / AS9102 Rev C` checks, live `CATIA V5 R21` COM + `ENOVIA SmarTeam` part-number-only BOM reconciliation, and a pure-Python dataset compiler (`vericad-compile`). On evaluated cohorts, `YOLO v27` reaches train peak `mAP@50 ≈ 0.686` and `≈ 0.80` on frozen real PDFs (`n = 14`, held below the `0.82` gate). `LLaVA v6` (`LoRA r = 64`) scored `F1 = 0.5827` (`n = 181`, below `0.70`). `Donut` (`R-ARX-4`) was stopped in favor of vector + OCR extraction. A NASA page-92 agent loop on `Qwen2-VL-2B-Instruct` Q4_K_M, CPU, page 92 of `NASA_GSFC-X-673-64-1F.pdf`, is n=1, pass `0/1`. Turn-1 box `[454, 234, 545, 319]` failed the frozen `[0, 1]` parser, so part-number turn 2 never ran. Not a YOLO / LLaVA score, not a NIST STEP score, not a production CAD-agent score. A merged rerun used the same `Qwen2-VL-2B-Instruct` Q4_K_M, CPU, page 92, a new frozen rule, and a prompt that asked for normalized `[0, 1]` boxes. The parser was unchanged. That rerun is n=1, pass `0/1`. Turn 1 copied `{"bbox":[0.10,0.20,0.40,0.55]}`. The parser accepted that box. Turn 2 returned item numbers `1`-`14`, not the 14 gold part numbers. Not a YOLO / LLaVA score, not a NIST STEP score, not a production CAD-agent score. The rerun does not rewrite the first `0/1`. ([Arch](https://github.com/lyftium/VERICAD/blob/main/docs/CAD_AI_ARCHITECTURE.md) · [Tour](https://lyftium.github.io/vericad.html) · [NASA page-92](https://github.com/lyftium/VERICAD/blob/main/results/nasa-p092-qwen2vl-2b-q4.json) · [NASA page-92 rerun](https://github.com/lyftium/VERICAD/blob/main/results/nasa-p092-qwen2vl-2b-q4-rerun.json))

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

## 3. Other experiments & limits

- **[`off-policy-bandit-evaluation`](https://github.com/lyftium/off-policy-bandit-evaluation):** On `1,374,327` uniform-random rounds, DM produced a narrow 95% bootstrap interval that missed the independently logged BTS click-through rate. IPW, SNIPW, and DR intervals covered that logged rate. Offline estimates only, not observed A/B lift. SQL on the same logs records `random/all` CTR `0.0034693344` and `bts/all` CTR `0.0049532256`. Those SQL rates are descriptive counts and do not replace the estimator campaign. ([Demo](https://github.com/lyftium/off-policy-bandit-evaluation/blob/main/docs/DEMO.md) · [SQL results](https://github.com/lyftium/off-policy-bandit-evaluation/blob/main/sql/RESULTS.md))
- **[`road-damage-yolo-evaluation`](https://github.com/lyftium/road-damage-yolo-evaluation):** `YOLO11n` `mAP@50` `0.526` on `402` held-out images. Random 80/20 image split; the same split tunes thresholds, so threshold results are optimistic. Independent test: `70/15/15` split, thresholds chosen on val only, test `mAP@50` `0.512` and `mAP@50-95` `0.219` on `302` images. ([Independent test summary](https://github.com/lyftium/road-damage-yolo-evaluation/blob/main/results/independent_test_summary.json))

Public fixtures only: synthetic harnesses, NASA GSFC, NIST STEP AP242, Open Bandit logs, and public road-damage images. No published adapter weights from the matched LoRA run, the six-task gateway tool eval is not a production tool-calling score, the held-out drawing-agent check is not a production agent score, Tesseract OCR on stub-localized crops is not a YOLO score, the NASA page-92 agent loop is n=1 pass `0/1`, the merged NASA page-92 rerun is n=1 pass `0/1` and does not rewrite the first `0/1`, the 24-passage lexical `1.00` is tiny, SciFact ranking is not a production RAG score, SQL log CTRs are descriptive summaries, and local Kind transcripts rather than a production cluster.

---

[lyftium.github.io](https://lyftium.github.io/) · [Kaggle](https://www.kaggle.com/lyftium) · FR / EN
