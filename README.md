# Applied AI & computer vision for aerospace engineering

**Data scientist & AI engineer · Paris · FR/EN · Open to CDI**

[contact@lyftium.com](mailto:contact@lyftium.com) · [Portfolio](https://lyftium.github.io/) · [Interactive VERICAD demo](https://lyftium.github.io/vericad.html) · [Public Python code](https://github.com/lyftium/VERICAD) · [Kaggle](https://www.kaggle.com/lyftium)

## About me

I bring an aircraft designer’s perspective to machine learning. I build computer vision systems that help engineers check drawings, trace predictions back to evidence and turn corrections into training data. My training spans data science and applied AI at Liora / Mines Paris - PSL.

**En français** · Je conçois des outils de vision par ordinateur pour les bureaux d’études aéronautiques. Je recherche un CDI en data science ou en ingénierie IA à Paris.

## Where to start

| Area | Engineering question | Inspect |
|---|---|---|
| [Applied AI demo](https://lyftium.github.io/agent.html) | When should an agent stop for approval? | [FastAPI services and six tool cases](https://github.com/lyftium/agent-gateway-stack) |
| [Computer vision](https://lyftium.github.io/#vision) | How many objects does faster inference miss? | [512-image paired evaluation](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/docs/paired-coco.md) |
| [ML platforms](https://lyftium.github.io/#ml-platform) | How do reviewer corrections become training data? | [Dataset compiler](https://github.com/lyftium/VERICAD#open-source-compiler) · [GPU serving](https://github.com/lyftium/vllm-serving-benchmark-t4) |

## Featured project · [VERICAD](https://github.com/lyftium/VERICAD)

**Two callouts, four nuts.** On a NASA assembly drawing, counting the labels gives the wrong quantity. I built a local review workbench that connects drawing callouts to the parts list, shows the evidence and leaves the decision to the engineer.

[Explore all 14 parts](https://lyftium.github.io/vericad.html) · [Reproduce the PDF extraction](https://github.com/lyftium/VERICAD#reproduce-the-example) · [Inspect the training data compiler](https://github.com/lyftium/VERICAD/tree/main/src/vericad_active_learning)

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://lyftium.github.io/vericad.html">
        <img alt="VERICAD 2D annotated drawing and crop inspector" src="assets/vericad-2d-showcase.png" />
      </a>
      <br /><sub>Sheet localization and cropped evidence audit on an aerospace drawing.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://lyftium.github.io/vericad.html">
        <img alt="VERICAD 2D-3D Comparison and SolidCraft B-Rep Studio" src="assets/vericad-3d-showcase.png" />
      </a>
      <br /><sub>2D and 3D <code>STEP AP242</code> B-Rep topology and PMI cross-check on a mechanical CAD model.</sub>
    </td>
  </tr>
</table>

**My stack** · Python, PyTorch, OpenCV, YOLO, OCR, STEP AP242, CATIA V5, FastAPI and MLflow.

<details>
<summary>Research overview</summary>

![Research interests](assets/cyber-arxiv-header.svg)
![VERICAD](assets/vericad-logo.svg)

</details>

## 1. Selected work

| Repo | What I tested | Scope |
|---|---|---|
| [`VERICAD`](https://github.com/lyftium/VERICAD) | 14/14 part numbers matched on NASA Figure 34. | Fixed PDF regions, one text layer. |
| [`off-policy-bandit-evaluation`](https://github.com/lyftium/off-policy-bandit-evaluation) | On `1,374,327` uniform-random rounds, DM missed logged BTS CTR; IPW / SNIPW / DR covered it. SQL on the same logs: `random/all` CTR `0.0034693344`, `bts/all` CTR `0.0049532256` | Fashion logs; offline estimates, not A/B lift. SQL rates are descriptive log summaries |
| [`agent-gateway-stack`](https://github.com/lyftium/agent-gateway-stack) | Six-task real-model tool eval `6/6`; mock overhead `+1.65 ms` p50 (c=1); hybrid RAG `1.00` R@1 on 24 passages / 20 queries (lexical, tiny). SciFact n=300: `hybrid_rrf` R@1 `0.5267`, nDCG@10 `0.6561`. Review page at `http://localhost:8000/` is vanilla HTML/CSS/JS | Tool eval n=6, one 1.5B CPU run; not a production tool-calling score; mock overhead; lexical RAG. SciFact is ranking, not a production RAG score. Compose demo uses a keyword mock; approval records an intent and does not execute a job |
| [`lora-finetune-recipe`](https://github.com/lyftium/lora-finetune-recipe) | Prompt-matched three-shot base EM `0.8`, adapter `0.96`; unprompted `0.0` vs `0.97`; schema `0.03` vs `0.04` | Synthetic; adapter weights not published; QLoRA 7B not run |
| [`vllm-serving-benchmark-t4`](https://github.com/lyftium/vllm-serving-benchmark-t4) | Original 1.5B AWQ `1.61×` fp16 at 1 sequence and `0.50×` at 128; later Kaggle repeats `1.45×` to `1.52×` and `0.50×` to `0.51×` | Original cells one run; repeats are a separate campaign; not a cluster SLO |
| [`yolo-onnx-edge-benchmark`](https://github.com/lyftium/yolo-onnx-edge-benchmark) | Full-graph INT8 QDQ `0/5` detections at `640×640`; mixed INT8 QDQ (FP32 head) `5/5` matches plus two extra boxes at 640 (`2.46×-3.11×`); CoreML `232.88 FPS`; VHR tiled `+25 pp`; C++17 `0.88 µs` / Rust `0.92 µs`; MLflow 17-run export | Single-image calibration; KD `+0.17 pp` capacity gap |
| [`drawing-review-service`](https://github.com/lyftium/drawing-review-service) | Noisy stubs pass `0.9419` detection recall, fail `0.8333` defect recall (gate `0.95`). Held-out tool-calling check `12/12` on n=12, seed 22: retrieved each drawing and called `apply_published_rules`. Tesseract 5.3.4 OCR CER `0.2045`, business-defect recall `0.5`, release gate Fail | Stub CPU backends on 12 synthetic drawings. Generator region text, not YOLO, OCR, or a VLM; not a production agent score. Tesseract used stub localization, not YOLO |
| [`road-damage-yolo-evaluation`](https://github.com/lyftium/road-damage-yolo-evaluation) | `YOLO11n` `mAP@50` `0.526` on `402` held-out images; manhole `0.731` / pothole `0.476` / crack `0.371`. Independent test `mAP@50` `0.512` and `mAP@50-95` `0.219` on `302` images | Random 80/20 image split; same split tunes thresholds. Independent `70/15/15` split; thresholds chosen on val only |

### [`agent-gateway-stack`](https://github.com/lyftium/agent-gateway-stack): gateway, hybrid RAG eval, TS SDK & GitOps

Two FastAPI services: an OpenAI-compatible gateway and a bounded MCP tool-calling agent with an approval stop (`awaiting_approval`) and canonical-JSON SHA-256 idempotency. The live gateway README says to open [`http://localhost:8000/`](https://github.com/lyftium/agent-gateway-stack#reproduction) to review a run. The review UI is vanilla HTML/CSS/JS. The Compose demo uses a keyword mock. Approval records an intent and does not execute a job. A separate six-task check sent the same agent through the gateway to `Qwen2.5-1.5B-Instruct` Q4_K_M and passed `6/6` (3/3 typed tool successes, 1/1 approval stop, 2/2 refuses). That set is small, one run, temperature 0, and is not a production tool-calling score. Measured on one Apple M1 Pro against an instant mock: `+1.65 ms` p50 at concurrency 1 (non-stream), and zero-parse SSE byte forwarding cut concurrency-8 overhead `+16.1 ms` → `+7.78 ms` (`401 req/s`). Includes a read-only `search_engineering_docs` hybrid Okapi BM25 + word/char-ngram TF-IDF (RRF) retriever reaching `1.00` R@1/R@3, `1.00` MRR@5/nDCG@5, and `1.00` out-of-scope refusal (`0.00` false citations, `215.0 µs` p50) over 24 reference passages and 20 labeled queries (calibrated after initial defaults `2.0`/`0.14` missed incidental overlaps). That 24-passage check is lexical and tiny. A separate SciFact check is n=300: `hybrid_rrf` R@1 `0.5267` and nDCG@10 `0.6561`. Those SciFact figures are ranking metrics on a public claim-retrieval set, not the 24-passage product corpus, not LLM answer faithfulness, and not a production RAG score. Also a zero-dep strict `TypeScript` SDK (`ts-client/`), and a hardened `Helm` chart + `Argo CD` GitOps manifest validated with `kubeconform -strict` in CI. Limits: mock overhead is a separate measurement; the six-task eval is n=6, one 1.5B CPU run, and is not a production tool-calling score; no end-to-end LLM answer faithfulness; lexical rather than neural retrieval. ([Demo](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/DEMO.md) · [Review page](https://github.com/lyftium/agent-gateway-stack#reproduction) · [Tool eval](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/tool-eval.md) · [RAG Eval](https://github.com/lyftium/agent-gateway-stack/blob/main/results/rag-eval.json) · [SciFact](https://github.com/lyftium/agent-gateway-stack/blob/main/results/scifact-rag-eval.json) · [TS SDK](https://github.com/lyftium/agent-gateway-stack/tree/main/ts-client) · [Helm](https://github.com/lyftium/agent-gateway-stack/tree/main/deploy/charts/agent-gateway-stack))

### [`lora-finetune-recipe`](https://github.com/lyftium/lora-finetune-recipe): LoRA recipe with a prompted baseline

On one synthetic annotation-to-JSON task (100 held-out examples), base and adapter were scored under the same prompt modes, greedy decoding, and at most 48 new tokens. Under schema plus three-shot, `Qwen2.5-0.5B-Instruct` reached exact match `0.8` and the LoRA adapter reached `0.96`. Under the unprompted instruction, the base reached `0.0` and the adapter `0.97`. Under the schema-only prompt, the base reached `0.03` and the adapter `0.04`. These pairs share the test hash, the prompt mode, and the decoding cap. Synthetic task; adapter weights from this run are not published. ([Demo](https://github.com/lyftium/lora-finetune-recipe/blob/main/docs/DEMO.md) · [Prompted baseline](https://github.com/lyftium/lora-finetune-recipe/blob/main/docs/prompted-baseline.md))

### [`vllm-serving-benchmark-t4`](https://github.com/lyftium/vllm-serving-benchmark-t4): AWQ concurrency inversion on `2×T4`

Exploratory vLLM campaign on two Tesla T4 GPUs. For `Qwen2.5-1.5B-Instruct`, original AWQ throughput was `1.61×` fp16 at one sequence (`85.0` vs. `52.7` tok/s) and `0.50×` at 128 sequences (`1,237.3` vs. `2,485.1`). A separate 50-prompt exact-match check at 128 sequences scored `0.94` for AWQ and `0.98` for fp16. Original headline cells are one run each. A later Kaggle GPU repeat campaign remeasured the four 1.5B AWQ/fp16 cells three times and recorded `1.45×` to `1.52×` at one sequence and `0.50×` to `0.51×` at 128 sequences. Those repeats are a separate campaign and do not replace the original `1.61×` and `0.50×` figures. ([Demo](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/docs/DEMO.md) · [Kaggle](https://www.kaggle.com/code/lyftium/vllm-serving-benchmark-t4) · [Repeats](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/repeats/kaggle-gpu-awq-headline/awq_headline_repeats.json))

<p align="center">
  <img alt="Figure 1: Empirical regimes in vLLM quantization and proxy vs downstream defect evaluation" src="assets/cyber-benchmarks.svg" width="100%" />
  <br /><sub><b>Figure 1:</b> (A) AWQ throughput inversion under concurrency on <code>2×T4</code>; (B) extraction token recall vs. downstream rule check pass rate on the deterministic CPU harness.</sub>
</p>

### [`drawing-review-service`](https://github.com/lyftium/drawing-review-service): FastAPI service and evaluation gates

FastAPI service with pluggable inference backends, typed results, a reproducible evaluation harness, and container plus local Kubernetes (`Kind`) packaging. On 12 synthetic drawings with deterministic CPU stubs, noisy stubs still pass detection recall (`0.9419` ≥ `0.9`) and OCR CER (`0.0233` ≤ `0.05`), while failing business-defect recall (`0.8333`, threshold `0.95`) and the clean-drawing false-alarm gate (`0.75`, threshold `0.1`). Stub-backend harness results on synthetic pages, not real-model quality. A separate held-out check scored `Qwen2.5-1.5B-Instruct` Q4_K_M `12/12` on n=12 held-out synthetic drawings, seed 22: the model retrieved each drawing and called `apply_published_rules`, which returns the checker rule ids. Evidence was generator region text, not YOLO, OCR, or a VLM; that is not a production agent score. A Tesseract 5.3.4 run on the same 12 drawings used stub localization, not YOLO, and measured OCR CER `0.2045` and business-defect recall `0.5`; the release gate is Fail. That Tesseract run is not a YOLO or LLaVA score. ([Demo](https://github.com/lyftium/drawing-review-service/blob/main/docs/DEMO.md) · [Evidence](https://github.com/lyftium/drawing-review-service/blob/main/docs/evidence/README.md) · [Held-out eval](https://github.com/lyftium/drawing-review-service/blob/main/results/heldout-agent-eval-qwen25-1.5b-q4.json) · [Tesseract](https://github.com/lyftium/drawing-review-service/blob/main/reports/eval-tesseract.md))

## 2. Edge vision & MLOps

### 2.1 [`yolo-onnx-edge-benchmark`](https://github.com/lyftium/yolo-onnx-edge-benchmark): INT8 QDQ, VHR tiling, C++17/Rust tracking, KD & MLflow

On [512 labelled COCO images](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/docs/paired-coco.md), mixed INT8 cut median inference from 23.03 to 14.76 ms and missed 175 more objects than FP32 at the same confidence threshold. I used paired image resampling to quantify the F1 loss.

In a separate single-image check, full-graph MinMax Static INT8 QDQ scored `cosine_sim = 0.9984` at `640×640` while collapsing to `0/5` detections. Keeping the 84 Detect/DFL head nodes in FP32 recovered `5/5` reference detections with two additional boxes at 640 (`mean IoU = 0.9707`) at `2.46×` CPU speedup (`3.11×` at `320²`; CoreML `232.9 FPS`). Overlapping VHR `640×640` tiling (`20%` overlap, cross-tile NMS) lifted `1920²` small-object recall from `75%` to `100%` (`+25 pp`, FP32). A 6-state Kalman+IoU tracker runs in `191 µs/frame` (Python/NumPy), `0.875 µs/frame` (`218×`, `C++17 -O3`), and `0.916 µs/frame` (`209×`, `Rust` `forbid(unsafe_code)`) with `0` ID switches through a 3-frame occlusion. A Teacher→Student KD ablation (`601K → 8.55K`, `70.3×` compression, `46.2×` ORT speedup at `35.5 µs`) reports a capacity-gap null result (`+0.17 pp` vs. scratch at `80.7%` retention). CI verifies a `config_sha256` model registry and a 17-run `MLflow` export (`yolo-edge-mlflow`). ([Code](https://github.com/lyftium/yolo-onnx-edge-benchmark) · [MLflow](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/results/mlflow_runs_export.json) · [Registry](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/results/model_registry.json))

<p align="center">
  <img alt="Figure 4: YOLO11n Edge Latency and Mixed-Precision INT8 QDQ Detection Recovery" src="assets/edge-benchmark-chart.svg" width="100%" />
  <br /><sub><b>Figure 4:</b> <code>YOLO11n</code> latency across CPU FP32, mixed INT8 QDQ, CoreML, and Python/C++17/Rust Kalman tracking budgets.</sub>
</p>

## 3. Other experiments & limits

[`off-policy-bandit-evaluation`](https://github.com/lyftium/off-policy-bandit-evaluation): On `1,374,327` uniform-random rounds, DM produced a narrow 95% bootstrap interval that missed the independently logged BTS click-through rate, while IPW, SNIPW, and DR intervals covered that logged rate; these are offline estimates only, not observed A/B lift. SQL on the same logs records `random/all` CTR `0.0034693344` and `bts/all` CTR `0.0049532256`.

- **[`off-policy-bandit-evaluation`](https://github.com/lyftium/off-policy-bandit-evaluation):** On `1,374,327` uniform-random rounds, DM produced a narrow 95% bootstrap interval that missed the independently logged BTS click-through rate. IPW, SNIPW, and DR intervals covered that logged rate. Offline estimates only, not observed A/B lift. SQL on the same logs records `random/all` CTR `0.0034693344` and `bts/all` CTR `0.0049532256`. Those SQL rates are descriptive counts and do not replace the estimator campaign. ([Demo](https://github.com/lyftium/off-policy-bandit-evaluation/blob/main/docs/DEMO.md) · [SQL results](https://github.com/lyftium/off-policy-bandit-evaluation/blob/main/sql/RESULTS.md))
- **[`road-damage-yolo-evaluation`](https://github.com/lyftium/road-damage-yolo-evaluation):** `YOLO11n` `mAP@50` `0.526` on `402` held-out images. Random 80/20 image split; the same split tunes thresholds, so threshold results are optimistic. Independent test: `70/15/15` split, thresholds chosen on val only, test `mAP@50` `0.512` and `mAP@50-95` `0.219` on `302` images. ([Independent test summary](https://github.com/lyftium/road-damage-yolo-evaluation/blob/main/results/independent_test_summary.json))

[`road-damage-yolo-evaluation`](https://github.com/lyftium/road-damage-yolo-evaluation): `YOLO11n` `mAP@50` `0.526` on `402` held-out images; the 80/20 split is random by image and the same split tunes thresholds, so those threshold results are optimistic. Independent test ([`results/independent_test_summary.json`](https://github.com/lyftium/road-damage-yolo-evaluation/blob/main/results/independent_test_summary.json)): `70/15/15` split, thresholds chosen on val only, test `mAP@50` `0.512` and `mAP@50-95` `0.219` on `302` images.

---

[lyftium.github.io](https://lyftium.github.io/) · [Kaggle](https://www.kaggle.com/lyftium) · FR / EN
