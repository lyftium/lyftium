<h1><img src="assets/mark.svg" alt="" width="28" height="25" align="absmiddle">&nbsp; Aerospace AI, CAD verification &amp; computer vision</h1>

[Website](https://lyftium.github.io/) · [En français](https://lyftium.github.io/fr.html) · [One-page PDF](https://lyftium.github.io/lyftium.pdf) · [contact@lyftium.com](mailto:contact@lyftium.com)

## About me

**Aerospace engineer building applied AI, CAD agent evaluations, computer vision & local-first systems.**

I designed aircraft cabin interior components in CATIA V5, and now I build the evaluation harnesses, vision pipelines, and governed AI tools engineering teams can audit in code. Every repository runs locally with automated CI, zero-leakage grouped splits, exact confidence intervals, and raw JSON receipts.

- **Evals & post-training ([VERICAD](https://lyftium.github.io/vericad.html) · [agentic-cad-verifier](https://github.com/lyftium/agentic-cad-verifier) · [lora-finetune-recipe](https://github.com/lyftium/lora-finetune-recipe)):** PDF callout-to-BOM review, ASME Y14.5 GD&T, STEP AP242 PMI, QIF 3.0 XML, DXF `DimFake` audit, T4 TrOCR (`4.2% to 95.8%` EM), 144 zero-leakage SFT/RLVR/GRPO trajectories, 5-tool MCP, 6-model T4 LLM eval (`Phi-3.5`: `88.9%` at `520 tok/solved`, `Qwen2.5-7B`: `80.6%`), and 7B QLoRA CAD (`8.3% to 97.2%` turn-1, `p<1e-9`).
- **Vision, satellite imagery & edge ([yolo-onnx-edge-benchmark](https://github.com/lyftium/yolo-onnx-edge-benchmark) · [edge-uav-tracker-rt](https://github.com/lyftium/edge-uav-tracker-rt)):** Real VisDrone2019-DET aerial tiling (`+12.51` to `+13.28 pp` `<32x32 px` recall) and distillation, NWPU VHR-10 public satellite imagery (`RT-DETR-L 0.965` mAP@50, tiling `91.1% to 100%`), 6 real ETH Zurich EuRoC MAV flights (`100%` spoof rejection, `0.16 to 0.34 m` ATE on 4/6 flights), and C++17 spoof-gated EKF (`0.417 us` p50).
- **Applied AI & systems ([agent-gateway-stack](https://github.com/lyftium/agent-gateway-stack)):** FastAPI gateway with hybrid RAG (`0.6561` nDCG@10 on SciFact), `24/24` citation grounding, [live React 19 + strict TypeScript Studio](https://lyftium.github.io/demos/agent-studio/index.html), RBAC, SHA-256 hash-chained audit, PSI drift, PostgreSQL 16 HA schema, Prometheus/Grafana, and Helm v2 + Argo CD GitOps.
- **Measured limits kept public:** vLLM AWQ vs FP16 flipped `1.61x` (1 seq) to `0.50x` (128 seq) on T4; `DeepSeek-R1-Distill-Qwen-7B` hit `16.7%` on CAD (`27/36` hit 768-token `<think>` cap, `16.5x` tok/solved vs `Phi-3.5`); EuRoC MAV static gate showed `19 to 21%` clean FP on aggressive maneuvers.

**Stack:** Python, C++17, Rust, TypeScript, React 19, SQL, PyTorch, LoRA/QLoRA, ONNX Runtime, TensorRT, vLLM, FastAPI, Docker, Kubernetes (Helm, Argo CD), CATIA V5, Build123d, STEP/DXF/QIF.

[Launch React Agent Studio](https://lyftium.github.io/demos/agent-studio/index.html) · [Try VERICAD (5-workflow studio)](https://lyftium.github.io/demos/vericad/index.html) · [Watch the aircraft tracker](https://lyftium.github.io/#flight)

## VERICAD

[![VERICAD shows a geometric tolerance check beside a proposed CATIA V5 drafting macro](assets/vericad-aero-ml.png)](https://lyftium.github.io/vericad.html#aero-ml)

On this [assembly drawing](https://lyftium.github.io/vericad.html#assembly), item 13 appears twice, but the parts list calls for four nuts. A label can refer to more than one part. VERICAD shows both sources so the reviewer can check the count. It also compares drawing features with [3D STEP geometry](https://lyftium.github.io/vericad.html#model) and prepares CATIA V5 macros for review.

My [Python extractor](https://github.com/lyftium/VERICAD#reproduce-the-example) matched 14 part numbers on one sheet using fixed PDF regions. New layouts and scans need separate tests. On synthetic degraded multi-font skewed crops (Tesla T4), fine-tuned TrOCR lifted exact match from **4.2% to 95.8%** over Tesseract ([Stage-2.6 receipt](https://github.com/lyftium/VERICAD/blob/main/results/stage2_hard_ocr_t4.json)). The [dataset compiler](https://github.com/lyftium/VERICAD#open-source-compiler), 6 pure-Python `vericad_checks` modules (`gdt_fcf`, `ap242_pmi`, `qif_export`, `dxf_audit`, `delta_fai`, `stackup`), tests and public fixtures are open. The full workbench is private.

<details>
<summary>Inspect the 2D drawing and STEP workspaces</summary>

![VERICAD](assets/vericad-logo.svg)

[![VERICAD 2D drawing annotation and correction card review](assets/vericad-2d-showcase.png)](https://lyftium.github.io/vericad.html)

[![SolidCraft in VERICAD with a separate public STEP housing](assets/vericad-3d-showcase.png)](https://lyftium.github.io/vericad.html#model)

The housing and the drawings above are independent examples.

</details>

In a separate [layout experiment](https://lyftium.github.io/vericad.html#layout), my original parser missed all 286 parts-list rows on 80 synthetic PDFs. I switched to matching column headers and recovered all 286 on those same layouts. The test now checks for missing and duplicated callout IDs.

## Selected projects

| Project | Result to explore |
|---|---|
| [CAD agent evaluation](https://github.com/lyftium/agentic-cad-verifier) | [7-run T4 LLM explorer](https://lyftium.github.io/case-cad-repair.html#llm-frontier) (`Phi-3.5 88.9%`, `Qwen2.5-7B 80.6%`, `R1-7B 16.7%` at `16.5x` tok/solved), [Hard-Horizon v2](https://lyftium.github.io/case-cad-repair.html#hard-horizon) (`118 deg` blind-hole cone & 2D pitch, `24/24` vs `13/24` shortcut, `p=0.000977`), 144 SFT/GRPO trajectories & 5-tool MCP. |
| [Agent gateway](https://github.com/lyftium/agent-gateway-stack) | [Tool trace & approval UI](https://lyftium.github.io/agent.html), [React 19 + strict TS Studio](https://github.com/lyftium/agent-gateway-stack/tree/main/web), [RBAC, hash-chained audit, PSI drift](https://lyftium.github.io/agent.html#governance), Postgres 16 HA + Prometheus/Grafana, and Helm v2 / Argo CD GitOps. |
| [Visual tracking & VIO](https://github.com/lyftium/edge-uav-tracker-rt) | [6 real EuRoC MAV flights](https://lyftium.github.io/case-tracking.html#euroc-mav) (`100%` spoof rej., `19 to 21%` FP on aggressive maneuvers), [C++17 adaptive-Q EKF](https://lyftium.github.io/case-tracking.html#adaptive-ekf) (`83.6% to 0.9%` FP, `0.71 m` RMSE, `0.166 µs` p50), and TrackEval `138 to 69` IDSW. |
| [Edge detection, KD, aerial & satellite imagery](https://github.com/lyftium/yolo-onnx-edge-benchmark) | Real VisDrone2019-DET tiling (`+12.51` to `+13.28 pp` recall) & KD, NWPU VHR-10 public satellite imagery (`0.965` mAP@50, `91.1% to 100%` tiling), 512-COCO mixed INT8 (`-36%` latency), and `70.3x` EO/IR KD. |
| [vLLM serving](https://github.com/lyftium/vllm-serving-benchmark-t4) | [When quantization slowed inference](https://lyftium.github.io/experiments.html#ml-platform) on a Tesla T4. |
| [LoRA & 7B QLoRA](https://github.com/lyftium/lora-finetune-recipe) | 0.5B matched-prompt JSON (`80% to 96%`) & [7B QLoRA STEP AP214 CAD](https://github.com/lyftium/lora-finetune-recipe/blob/main/results/cad_qlora_7b_t4_receipt.json) (`8.3% to 97.2%` turn-1, `McNemar p<1e-9`). |

<details>
<summary>Methods, results and limitations</summary>

### 1. When should a CAD agent stop?

One test fixes a plate’s thickness at 1.2 mm and requires a minimum of 2 mm. Changing the thickness would violate the first instruction. I compared four deterministic strategies on synthetic STEP parts to see which would flag the conflict before editing. The program receives the constraints directly.

Only the conflicting tasks originally had a populated constraints field. I added [six matched controls](https://lyftium.github.io/case-cad-repair.html#controls) to see if the checker could distinguish them without that shortcut. On these twelve inputs, geometry checks got 12 decisions right. Field presence alone got six.

[Compare all four strategies](https://lyftium.github.io/case-cad-repair.html#evaluation) · [CAD verifier](https://github.com/lyftium/agentic-cad-verifier) · [Results](https://github.com/lyftium/agentic-cad-verifier/blob/main/results/frontier_cad_agent_eval.json) · [144 SFT/GRPO trajectories](https://github.com/lyftium/agentic-cad-verifier/blob/main/results/cad_rlvr_trajectories_receipt.json) · [LLM eval harness](https://github.com/lyftium/agentic-cad-verifier/blob/main/results/llm_eval_harness_receipt.json)

### 2. Which actions can a model take?

I built a [FastAPI gateway](https://github.com/lyftium/agent-gateway-stack) with a TypeScript client. In six recorded Qwen2.5 requests, three calls succeeded, two failed input checks and one paused for human approval. Approval records the decision without starting a job.

[Replay a units error](https://lyftium.github.io/agent.html#convert-cross-qty) · [Read the access rules](https://lyftium.github.io/agent.html#governance) · [Compare retrieval on 300 SciFact queries](https://lyftium.github.io/agent.html#retrievers)

### 3. What can the camera tell us?

In [ten seconds of air show footage](https://lyftium.github.io/#flight), the tracker kept four IDs across 1,200 detections. The classifier still ranked a propeller plane above a fighter jet on 10 of 80 crops. [Inspect the predictions](https://lyftium.github.io/case-tracking.html#flight-study).

For ground speed and altitude I use separate, recorded flight data. The image opens the replay.

[![Boeing 787 and TBM 900 with recorded speed in knots and altitude in feet](assets/recorded-flights.png)](https://lyftium.github.io/#telemetry)

[Flight data](https://github.com/lyftium/lyftium.github.io/blob/main/FLIGHT.md#paired-flight-data) · [C++17 and Rust tracking](https://github.com/lyftium/edge-uav-tracker-rt) · [Compare identity swaps](https://lyftium.github.io/case-tracking.html#identity) · [Visual odometry](https://lyftium.github.io/case-tracking.html#vio-frontend)

### 4. What does a faster model miss?

I benchmarked [YOLO11n](https://github.com/lyftium/yolo-onnx-edge-benchmark) on 512 COCO images. Mixed INT8 reduced median CPU inference time from **23.03 to 14.76 ms**. At the same threshold it matched **175 fewer objects** than FP32.

[![Mixed INT8 matched fewer objects on 141 images, the same number on 348 and more on 23](assets/paired-vision.svg)](https://lyftium.github.io/experiments.html#per-image)

[Set a frame budget](https://lyftium.github.io/experiments.html#frame-budget) · [Paired evaluation](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/docs/paired-coco.md) · [C++ replay](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/docs/native.md)

### Additional benchmarks

- [vLLM on Tesla T4](https://github.com/lyftium/vllm-serving-benchmark-t4) · AWQ throughput was 1.61 times FP16 at one sequence and 0.50 times at 128. [Repeated runs](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/repeats/kaggle-gpu-awq-headline/awq_headline_repeats.json) confirmed the reversal.
- [LoRA](https://github.com/lyftium/lora-finetune-recipe/blob/main/BENCHMARK.md) · With three prompt examples, exact match rose from 80% to 96% on 100 synthetic cases. With only the schema, it rose from 3% to 4%.
- [Drawing review API](https://github.com/lyftium/drawing-review-service/blob/main/BENCHMARK.md) · The detector missed my 90% recall threshold on 12 held-out synthetic drawings. I kept the failed check in the report.
- [Surface inspection](https://github.com/lyftium/aero-ndt-anomaly-eval) · A change in synthetic test conditions pushed the fraction of cases sent for review from 1.76% to 66.47%.
- [Off-policy & SQL analytics](https://github.com/lyftium/off-policy-bandit-evaluation) · DM, IPW, SNIPW and doubly robust estimators plus [SQL summaries](https://github.com/lyftium/off-policy-bandit-evaluation/blob/main/sql/RESULTS.md) over 1.37M Open Bandit logs.

![GPU serving under load and defect detection on synthetic drawings](assets/cyber-benchmarks.svg)

![Separate inference and tracking microbenchmarks](assets/edge-benchmark-chart.svg)

[Compare protocols and limitations](https://lyftium.github.io/experiments.html#scores)

</details>

**En français** · Ingénieur en conception aéronautique et data scientist, je développe des outils pour faciliter la relecture de plans et évaluer les agents de CAO (IA appliquée et vision par ordinateur). [Voir mon parcours](https://lyftium.github.io/fr.html#about).

[Contact](mailto:contact@lyftium.com) · [Kaggle](https://www.kaggle.com/lyftium) · [Website](https://lyftium.github.io/)
