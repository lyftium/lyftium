# Aerospace engineering and computer vision

**Open to a permanent role in computer vision · Flexible on location · English and French**

[Website](https://lyftium.github.io/) · [En français](https://lyftium.github.io/fr.html) · [One-page PDF](https://lyftium.github.io/lyftium.pdf) · [contact@lyftium.com](mailto:contact@lyftium.com)

## About me

I design aircraft structures in CATIA V5. When I review an assembly drawing, I often need to trace a tiny numbered callout back to a row in the parts list. I built [VERICAD](https://lyftium.github.io/vericad.html) to make that check easier.

My work as a data scientist follows the same principle. I want to know **which prediction failed and why**. I build perception tools in Python and C++, inspect individual errors, and benchmark the cost of running models on CPUs and GPUs.

- **Tracking** · [Step through 10 classification errors](https://lyftium.github.io/#flight) in an air show recording. Select **Errors** in the player.
- **Evaluation** · [Compare two trackers](https://lyftium.github.io/case-tracking.html#identity) on identical inputs. Adding appearance cues reduced identity switches from 23 to 6 across four synthetic scenes.
- **Inference** · [Set a frame budget](https://lyftium.github.io/experiments.html#frame-budget) and see which images finish on time.

## Selected work

### 1. [VERICAD](https://github.com/lyftium/VERICAD) · Drawing review

On a public assembly drawing, **item 13 appears twice, but the parts list calls for four nuts**. A label can refer to several identical parts. VERICAD shows both sources so the engineer can decide whether anything is missing.

[Inspect item 13](https://lyftium.github.io/vericad.html) · [Verification layers](https://lyftium.github.io/vericad.html#checks-explorer) · [Try a CAD check](https://lyftium.github.io/demos/vericad/index.html) · [Explore the 19 labels](https://github.com/lyftium/VERICAD#reproduce-the-example)

In the workbench below, the orange box marks an estimated location. The reviewer can inspect the enlarged detail, reject an incorrect location and use that correction as a negative training example.

[![VERICAD shows the proposed region on an exploded mechanical drawing next to its magnified detail](assets/vericad-2d-showcase.png)](https://lyftium.github.io/vericad.html#interface)

The public repository includes my [dataset compiler](https://github.com/lyftium/VERICAD#open-source-compiler), tests and public fixtures. I keep the full workbench private. The [reproducible extraction](https://github.com/lyftium/VERICAD#reproduce-the-example) matched 14 part numbers on one sheet using fixed PDF regions. New layouts and scans need separate evaluation.

<details>
<summary>See the STEP inspection workspace</summary>

![VERICAD](assets/vericad-logo.svg)

![SolidCraft inside VERICAD inspecting a separate public STEP housing](assets/vericad-3d-showcase.png)

Other checks cover geometric tolerances, 2D and STEP feature comparisons, and revision review. The housing and the drawing above are independent examples. [Inspect the 3D viewer and geometry](https://lyftium.github.io/vericad.html#model).

</details>

### 2. [Aircraft tracking](https://lyftium.github.io/#flight) · What the camera can measure

In ten seconds of air show footage, YOLO11n returned 1,200 airplane detections. The tracker kept four IDs. On 10 of 80 crops, CLIP ranked a propeller plane above a fighter jet. [Inspect the recorded predictions](https://lyftium.github.io/case-tracking.html#flight-study) and the limits of a moving camera.

For ground speed and altitude, I built a separate replay of two civil aircraft recorded on the same clock. The image links to the interactive view.

[![Boeing 787 and TBM 900 flight paths with recorded ground speed in knots and altitude in feet](assets/recorded-flights.png)](https://lyftium.github.io/#telemetry)

[Flight data and attribution](https://github.com/lyftium/lyftium.github.io/blob/main/FLIGHT.md#paired-flight-data) · [Tracking code](https://github.com/lyftium/edge-uav-tracker-rt) · [3D sensor fusion](https://lyftium.github.io/case-tracking.html#fusion)

### 3. [Computer vision](https://github.com/lyftium/yolo-onnx-edge-benchmark) · CPU latency and missed detections

I compared three YOLO11n exports on the same 512 COCO images. Keeping the detection head in FP32 reduced median CPU inference from **23.03 to 14.76 ms** compared with the FP32 model. The mixed model matched **175 fewer objects** at the same threshold.

[![Mixed INT8 matched fewer objects on 141 images, the same number on 348 and more on 23](assets/paired-vision.svg)](https://lyftium.github.io/experiments.html#per-image)

<details>
<summary>CPU and GPU timing, tracking, and visual odometry benchmarks</summary>

In C++17, mixed INT8 finished within a 16.67 ms budget on 495 of 512 images, and FP32 on none. On a Tesla T4, allowing FP16 in TensorRT cut the median from 1.70 to 1.38 ms while p95 rose from 1.71 to 2.48 ms. On 12,000 timed tracker frames (6 targets, 3-frame occlusion), native Kalman tracking ran at **0.875 µs** p50 in C++17 and **0.916 µs** p50 in Rust (`forbid(unsafe_code)`), both with **0 ID switches**, alongside a synthetic EO/IR [knowledge-distillation receipt](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/results/distillation_benchmark.json) (**70.3×** param compression, **46.2×** ORT speedup, `35.52 µs` p50, `+0.17 pp` acc / `−0.25 pp` macro-F1 vs scratch) and an [MLflow run export](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/results/mlflow_runs_export.json).

[Watch the 4-aircraft formation replay](https://lyftium.github.io/#flight) (300 frames @ 30 FPS, 1,200 YOLO11n detections, 4/4 persistent track IDs) · [Explore individual cases](https://lyftium.github.io/experiments.html#per-image) · [Paired evaluation](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/docs/paired-coco.md) · [Native C++ replay](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/docs/native.md)

[3D tracking and navigation demos](https://lyftium.github.io/demos/perception/index.html) · [Tracking study](https://lyftium.github.io/case-tracking.html) · On four synthetic sequences, appearance cues reduced identity switches from 23 to 6. A pure-Python [VIO front-end](https://github.com/lyftium/edge-uav-tracker-rt/blob/main/results/vio_frontend_receipt.json) (Brown-Conrady calibration, seeded RANSAC, optical obstruction detection) reached 2.5e-7 px undistortion RMSE, 0.9992/1.0 RANSAC precision/recall under 40% outliers, 40/40 obstruction accuracy (0 FN), and 0.669 ms p50 latency on synthetic inputs. The matching zero-crate Rust core ([`rust_vio_receipt.json`](https://github.com/lyftium/edge-uav-tracker-rt/blob/main/results/rust_vio_receipt.json), `#![forbid(unsafe_code)]`) reached 8e-8 px RMSE, 30/0/0/10 obstruction TP/FP/FN/TN, and **9.88 µs** p50 (p95 14.88 µs, p99 44.58 µs) on synthetic CPU microbenchmarks. A zero-allocation C++17 header ([`cpp/vio_ekf_core.hpp`](https://github.com/lyftium/edge-uav-tracker-rt/blob/main/cpp/vio_ekf_core.hpp), [`cpp_vio_ekf_receipt.json`](https://github.com/lyftium/edge-uav-tracker-rt/blob/main/results/cpp_vio_ekf_receipt.json), `-O3 -Werror`) pairs Newton-Raphson undistortion (8.76e-10 px RMSE), calibrated stereo triangulation (`B=0.12 m`, 95.0% in ±2σ), and a 6-state Joseph-form GNSS-spoof-gated EKF (200/200 45 m spoofs rejected, 9/400 clean false rejects, **0.217 m** vs 23.188 m ungated RMSE, **0.417 µs** p50 step latency on synthetic CPU; not flight hardware).

</details>

### 4. [GPU serving](https://github.com/lyftium/vllm-serving-benchmark-t4) · Throughput under load

I benchmarked Qwen2.5-1.5B-Instruct on two Tesla T4 GPUs. AWQ reached 1.61 times FP16 throughput at one sequence, but 0.50 times at 128 sequences. Three later repeats gave 1.45 to 1.52 times and 0.50 to 0.51 times.

[Raw results](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/results.json) · [Repeat measurements](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/repeats/kaggle-gpu-awq-headline/awq_headline_repeats.json)

## Applications and evaluation

### [Agent gateway](https://github.com/lyftium/agent-gateway-stack) · A human approval step for tool calls

I separated model access from tool execution. In [six recorded Qwen2.5 requests](https://lyftium.github.io/agent.html), three tool calls succeeded, two failed argument validation and one paused for approval. The approval endpoint records intent only. It cannot launch a job. On 300 SciFact queries, hybrid retrieval reached nDCG@10 0.6561.

[Replay incompatible units](https://lyftium.github.io/agent.html#convert-cross-qty) · [TypeScript client](https://github.com/lyftium/agent-gateway-stack/tree/main/ts-client) · [Retrieval evaluation](https://github.com/lyftium/agent-gateway-stack/blob/main/results/scifact-rag-eval.json)

[Compare retrievers in React](https://lyftium.github.io/agent.html#retrievers) · On 300 SciFact queries, hybrid fusion led on nDCG@10 (0.6561). TF-IDF led on recall@10 (0.8067). A deterministic [citation-grounding verifier](https://github.com/lyftium/agent-gateway-stack/blob/main/results/citation-grounding-eval.json) scored 24/24 (0.0 false-accept/false-reject, p50 **38.0 µs**, p95 75.0 µs) on synthetic cases over the 24-passage corpus. A [governance & drift module](https://github.com/lyftium/agent-gateway-stack/blob/main/results/governance_drift_receipt.json) adds RBAC (10/10), a SHA-256 hash-chained SQLite audit log (496.0 µs p50 write, tamper detected), FinOps cutoff enforcement, and PSI latency drift detection (normal 0.049 `ok` vs shifted 6.479 `alert`). [Source](https://github.com/lyftium/lyftium.github.io/blob/main/ui/retrieval.jsx)

<details>
<summary>Drawing review API and fine-tuning experiments</summary>

### [Drawing review API](https://github.com/lyftium/drawing-review-service) · Separate OCR and detection checks

I built a FastAPI service with interchangeable detector and OCR backends and separate release gates. On 12 held-out synthetic drawings, a YOLOv8n detector trained from scratch reached precision 0.8551, recall 0.7613 and F1 0.8055. Recall missed the frozen 0.90 gate, and I kept that failure in the public report.

[Held-out YOLO receipt](https://github.com/lyftium/drawing-review-service/blob/main/results/eval-yolo-heldout.json) · [Benchmark notes](https://github.com/lyftium/drawing-review-service/blob/main/BENCHMARK.md)

### [LoRA fine-tuning](https://github.com/lyftium/lora-finetune-recipe) · Prompt-matched evaluation

I scored the base model and the LoRA adapter on the same 100 synthetic held-out cases. With the same three examples in the prompt, exact match rose from 80% to 96%. With the schema alone, the base scored 3% and the adapter 4%.

[Prompt-matched results](https://github.com/lyftium/lora-finetune-recipe/blob/main/BENCHMARK.md)

</details>

## Other experiments

| Project | What I learned |
|---|---|
| [Aero NDT anomaly eval](https://github.com/lyftium/aero-ndt-anomaly-eval) | On synthetic surface-defect patches (90 defects per split), split-conformal risk control kept 0 false negatives in-distribution (1.76% abstention) and escalated 66.47% under combined OOD shift. |
| [Agentic CAD verifier](https://github.com/lyftium/agentic-cad-verifier) | Deterministic geometry/DFM verifier and bounded repair loop lifted 24 synthetic STEP tasks from 6/24 (reward 0.5812) to 24/24 (1.0); [frontier eval](https://github.com/lyftium/agentic-cad-verifier/blob/main/results/frontier_cad_agent_eval.json) adds 6 adversarial infeasible specs (6/6 abstained, 0 false accepts vs 6 for zero-shot). |
| [Off-policy evaluation](https://github.com/lyftium/off-policy-bandit-evaluation) | A narrow confidence interval still missed the independently logged click rate. |
| [Road damage detection](https://github.com/lyftium/road-damage-yolo-evaluation) | On 302 separate test images, cracks were harder to detect than manholes. The split was random by image. |
| [Solar cell inspection](https://github.com/lyftium/industrial-vision-benchmark) | At 224 pixels, a classifier caught 95.5% of defects on a new cell material but flagged 793 of 920 healthy cells. |

<details>
<summary>Earlier benchmark figures and protocols</summary>

![GPU serving under load and defect detection on synthetic drawings](assets/cyber-benchmarks.svg)

![Separate inference and tracking microbenchmarks](assets/edge-benchmark-chart.svg)

[Compare protocols and limitations](https://lyftium.github.io/experiments.html#scores)

</details>

**En français** · Ingénieur en conception de structures aéronautiques et data scientist, je cherche un CDI en vision par ordinateur. Je travaille notamment sur le suivi vidéo, la relecture de plans et les performances des modèles sur CPU et GPU.

[Contact](mailto:contact@lyftium.com) · [Kaggle](https://www.kaggle.com/lyftium) · [Website](https://lyftium.github.io/)
