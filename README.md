# Aerospace engineer & data scientist

**Open to permanent roles in applied AI and computer vision** · French and English · Flexible on location

[Website](https://lyftium.github.io/) · [En français](https://lyftium.github.io/fr.html) · [One-page PDF](https://lyftium.github.io/lyftium.pdf) · [contact@lyftium.com](mailto:contact@lyftium.com)

## About me

I design aircraft structures in CATIA V5. Here’s a question I built [VERICAD](https://lyftium.github.io/vericad.html) to help answer. **If a drawing shows two labels for four nuts, are two nuts missing?**

One label can refer to several parts. I want the engineer to see the drawing detail and the parts list together before deciding. That same question about evidence drives my work on AI. I write tests for when a CAD agent should stop, and I look at the frames where a tracker confuses two objects.

| Selected work | What you can check |
|---|---|
| [VERICAD](https://github.com/lyftium/VERICAD) | [Inspect item 13](https://lyftium.github.io/vericad.html) on a public assembly drawing. |
| [CAD agent evaluation](https://github.com/lyftium/agentic-cad-verifier) | [See how six impossible requests](https://lyftium.github.io/case-cad-repair.html#evaluation) break a tie between two repair methods. |
| [Agent gateway](https://github.com/lyftium/agent-gateway-stack) | [Replay six tool calls](https://lyftium.github.io/agent.html), including one that needs approval. |
| [Aircraft tracking](https://github.com/lyftium/edge-uav-tracker-rt) | [Inspect ten classification errors](https://lyftium.github.io/#flight) in an air show replay. Select **Errors**. |
| [vLLM serving](https://github.com/lyftium/vllm-serving-benchmark-t4) | [Find out why concurrency matters](https://lyftium.github.io/experiments.html#ml-platform) when choosing a model format. |
| [LoRA fine-tuning](https://github.com/lyftium/lora-finetune-recipe) | [Compare the same prompts](https://github.com/lyftium/lora-finetune-recipe/blob/main/BENCHMARK.md) before and after training. |

## Inside VERICAD

VERICAD is a local aerospace CAD & drawing studio that links drawing callouts to parts lists, checks ASME Y14.5 GD&T and 2D↔3D STEP tolerances, audits CATIA V5 drawings into `.CATScript` macros, and exports AS9102 Form 3 packages, with zero cloud uploads.

[![Unified Aero ML GD&T review and CATIA V5 Drafter Assistant in VERICAD Dark Precision Mode](assets/vericad-aero-ml.png)](https://lyftium.github.io/vericad.html#aero-ml)

[Launch live browser CAD studio](https://lyftium.github.io/demos/vericad/index.html) · [Explore VERICAD](https://lyftium.github.io/vericad.html) · [GD&T & CATIA view](https://lyftium.github.io/vericad.html#aero-ml) · [3D B-Rep view](https://lyftium.github.io/vericad.html#model)

My [Python extractor](https://github.com/lyftium/VERICAD#reproduce-the-example) matched 14 part numbers on one sheet using fixed PDF regions. New layouts and scans need separate tests. The [dataset compiler](https://github.com/lyftium/VERICAD#open-source-compiler), tests and public fixtures are open. The full workbench is private.

<details>
<summary>Inspect the 2D drawing and STEP workspaces</summary>

![VERICAD](assets/vericad-logo.svg)

[![VERICAD 2D drawing annotation and correction card review](assets/vericad-2d-showcase.png)](https://lyftium.github.io/vericad.html)

[![SolidCraft in VERICAD with a separate public STEP housing](assets/vericad-3d-showcase.png)](https://lyftium.github.io/vericad.html#model)

The housing and the drawings above are independent examples.

</details>

## Four experiments that changed a decision

### 1. When should a CAD agent stop?

I tested four deterministic strategies on synthetic STEP parts. Two solved **24 of 24** feasible tasks. I then added six contradictory requests, including a plate locked at 1.2 mm with a 2 mm minimum thickness. Only the method with a feasibility check stopped on **all six**. The program receives the constraints directly.

[Compare all four strategies](https://lyftium.github.io/case-cad-repair.html#evaluation) · [Benchmark code](https://github.com/lyftium/agentic-cad-verifier/blob/main/src/agentic_cad/frontier_eval.py) · [Results](https://github.com/lyftium/agentic-cad-verifier/blob/main/results/frontier_cad_agent_eval.json)

### 2. Which actions can a model take?

I built a FastAPI gateway with a TypeScript client. In six recorded Qwen2.5 requests, three calls succeeded, two failed input checks and one paused for human approval. Approval records the decision without starting a job.

[Replay a units error](https://lyftium.github.io/agent.html#convert-cross-qty) · [Read the access rules](https://lyftium.github.io/agent.html#governance) · [Compare retrieval on 300 SciFact queries](https://lyftium.github.io/agent.html#retrievers)

### 3. What can the camera tell us?

In [ten seconds of air show footage](https://lyftium.github.io/#flight), the tracker kept four IDs across 1,200 detections. The classifier still ranked a propeller plane above a fighter jet on 10 of 80 crops. [Inspect the predictions](https://lyftium.github.io/case-tracking.html#flight-study).

For ground speed and altitude I use separate, recorded flight data. The image opens the replay.

[![Boeing 787 and TBM 900 with recorded speed in knots and altitude in feet](assets/recorded-flights.png)](https://lyftium.github.io/#telemetry)

[Flight data](https://github.com/lyftium/lyftium.github.io/blob/main/FLIGHT.md#paired-flight-data) · [C++17 and Rust tracking](https://github.com/lyftium/edge-uav-tracker-rt) · [Compare identity swaps](https://lyftium.github.io/case-tracking.html#identity) · [Visual odometry](https://lyftium.github.io/case-tracking.html#vio-frontend)

### 4. What does a faster model miss?

On 512 COCO images, mixed INT8 reduced median YOLO11n CPU inference time from **23.03 to 14.76 ms**. At the same threshold it matched **175 fewer objects** than FP32.

[![Mixed INT8 matched fewer objects on 141 images, the same number on 348 and more on 23](assets/paired-vision.svg)](https://lyftium.github.io/experiments.html#per-image)

[Set a frame budget](https://lyftium.github.io/experiments.html#frame-budget) · [Paired evaluation](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/docs/paired-coco.md) · [C++ replay](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/docs/native.md)

<details>
<summary>GPU serving, fine-tuning and inspection benchmarks</summary>

- [vLLM on Tesla T4](https://github.com/lyftium/vllm-serving-benchmark-t4) · AWQ throughput was 1.61 times FP16 at one sequence and 0.50 times at 128. [Repeated runs](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/repeats/kaggle-gpu-awq-headline/awq_headline_repeats.json) confirmed the reversal.
- [LoRA](https://github.com/lyftium/lora-finetune-recipe/blob/main/BENCHMARK.md) · With three prompt examples, exact match rose from 80% to 96% on 100 synthetic cases. With only the schema, it rose from 3% to 4%.
- [Drawing review API](https://github.com/lyftium/drawing-review-service/blob/main/BENCHMARK.md) · The detector missed my 90% recall threshold on 12 held-out synthetic drawings. I kept the failed check in the report.
- [Surface inspection](https://github.com/lyftium/aero-ndt-anomaly-eval) · A change in synthetic test conditions pushed the fraction of cases sent for review from 1.76% to 66.47%.

![GPU serving under load and defect detection on synthetic drawings](assets/cyber-benchmarks.svg)

![Separate inference and tracking microbenchmarks](assets/edge-benchmark-chart.svg)

[Compare protocols and limitations](https://lyftium.github.io/experiments.html#scores)

</details>

**En français** · Je conçois des structures d’avion sous CATIA V5. J’ai créé VERICAD pour faciliter la relecture des plans. Je cherche un CDI en IA appliquée ou en vision par ordinateur, avec un intérêt particulier pour l’évaluation des agents et le suivi vidéo.

[Contact](mailto:contact@lyftium.com) · [Kaggle](https://www.kaggle.com/lyftium) · [Website](https://lyftium.github.io/)
