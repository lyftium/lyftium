# Aircraft designer building applied AI systems

**Data scientist & AI engineer · Paris · French and English · Open to CDI**

[Portfolio](https://lyftium.github.io/) · [Reviewer paths](https://lyftium.github.io/#reviewers) · [One-page PDF](https://lyftium.github.io/lyftium.pdf) · [contact@lyftium.com](mailto:contact@lyftium.com)

Python · C++17 · PyTorch · ONNX Runtime · TensorRT · vLLM · FastAPI · Kubernetes

## About me

An assembly drawing can show two labels for a part that needs four copies. I build software that helps engineers catch mistakes like this. My work spans computer vision, tool-calling agents and the tests that tell me when a model is ready to use.

| Try it in your browser | What to look for | Source |
|---|---|---|
| [Inspect part 13](https://lyftium.github.io/vericad.html) | Two labels, four nuts. Check the drawing against the parts list. | [Python extractor](https://github.com/lyftium/VERICAD/blob/main/bench/nasa_trace.py) |
| [Inspect 1,322 solar cells](https://lyftium.github.io/#inspection) | Move the cutoff to see how many defects slip through and how many healthy cells get flagged. | [Training and evaluation](https://github.com/lyftium/industrial-vision-benchmark) |
| [Replay an approval request](https://lyftium.github.io/agent.html#approval-cfd) | A model proposes a simulation. The tool stops for approval. | [FastAPI services](https://github.com/lyftium/agent-gateway-stack/tree/main/src/agent_stack) |
| [Inspect five GPU passes](https://lyftium.github.io/#gpu-replay) | Why a faster median can hide slow frames on a Tesla T4. | [TensorRT replay](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/docs/gpu.md) |
| [Test a camera frame rate](https://lyftium.github.io/#frame-budget) | Check which detections fit a 16.67 ms budget on CPU. | [C++17 detector](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/cpp/detect.cpp) |
| [Compare 512 images](https://lyftium.github.io/#per-image) | Find the cases where faster inference missed more objects. | [Evaluation code](https://github.com/lyftium/yolo-onnx-edge-benchmark/tree/main/src/yolo_edge_bench) |

## Selected work

### 1. [VERICAD](https://github.com/lyftium/VERICAD) · Drawing review

I built the local workbench below. The orange box marks an estimated location. The reviewer can inspect the enlarged detail, reject an incorrect location and use that correction as a negative training example.

[![VERICAD shows the proposed region on an exploded mechanical drawing next to its magnified detail](assets/vericad-2d-showcase.png)](https://lyftium.github.io/vericad.html#interface)

The public repository includes my [dataset compiler](https://github.com/lyftium/VERICAD#open-source-compiler), tests and public fixtures. I keep the full workbench private. The [reproducible extraction](https://github.com/lyftium/VERICAD#reproduce-the-example) matched 14 part numbers on one sheet using fixed PDF regions. New layouts and scans need separate evaluation.

<details>
<summary>See the STEP inspection workspace</summary>

![VERICAD](assets/vericad-logo.svg)

![SolidCraft inside VERICAD inspecting a separate public STEP housing](assets/vericad-3d-showcase.png)

The housing and the drawing above are independent examples. [Inspect the 3D viewer and geometry](https://lyftium.github.io/vericad.html#model).

</details>

### 2. [Computer vision](https://github.com/lyftium/yolo-onnx-edge-benchmark) · What did speed cost?

I compared three YOLO11n exports on the same 512 COCO images. Keeping the detection head in FP32 reduced median CPU inference from **23.03 to 14.76 ms** compared with the FP32 model. The mixed model matched **175 fewer objects** at the same threshold.

[![Mixed INT8 matched fewer objects on 141 images, the same number on 348 and more on 23](assets/paired-vision.svg)](https://lyftium.github.io/#per-image)

In C++17, mixed INT8 finished within a 16.67 ms budget on 495 of 512 images, and FP32 on none. On a Tesla T4, allowing FP16 in TensorRT cut the median from 1.70 to 1.38 ms while p95 rose from 1.71 to 2.48 ms. A Rust Kalman tracker updated six targets with a median of 0.916 µs per frame and no ID switches.

[Explore individual cases](https://lyftium.github.io/#per-image) · [Read the paired evaluation and confidence intervals](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/docs/paired-coco.md) · [Native C++ replay](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/docs/native.md)

### 3. [Agent gateway](https://github.com/lyftium/agent-gateway-stack) · What can the model actually do?

I separated model access from tool execution. In [six recorded Qwen2.5 requests](https://lyftium.github.io/agent.html), three tool calls succeeded, two failed argument validation and one paused for approval. The approval endpoint records intent only. It cannot launch a job. On 300 SciFact queries, hybrid retrieval reached nDCG@10 0.6561.

[Replay incompatible units](https://lyftium.github.io/agent.html#convert-cross-qty) · [TypeScript client](https://github.com/lyftium/agent-gateway-stack/tree/main/ts-client) · [Retrieval evaluation](https://github.com/lyftium/agent-gateway-stack/blob/main/results/scifact-rag-eval.json)

### 4. [Drawing review API](https://github.com/lyftium/drawing-review-service) · Which checks does a release gate catch?

I built a FastAPI service with interchangeable detector and OCR backends and separate release gates. On 12 held-out synthetic drawings, a YOLOv8n detector trained from scratch reached precision 0.8551, recall 0.7613 and F1 0.8055. Recall missed the frozen 0.90 gate, and I kept that failure in the public report.

[Held-out YOLO receipt](https://github.com/lyftium/drawing-review-service/blob/main/results/eval-yolo-heldout.json) · [Benchmark notes](https://github.com/lyftium/drawing-review-service/blob/main/BENCHMARK.md)

### 5. [GPU serving](https://github.com/lyftium/vllm-serving-benchmark-t4) · When does quantization help?

I benchmarked Qwen2.5-1.5B-Instruct on two Tesla T4 GPUs. AWQ reached 1.61 times FP16 throughput at one sequence, but 0.50 times at 128 sequences. Three later repeats gave 1.45 to 1.52 times and 0.50 to 0.51 times.

[Raw results](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/results.json) · [Repeat measurements](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/repeats/kaggle-gpu-awq-headline/awq_headline_repeats.json)

### 6. [LoRA fine-tuning](https://github.com/lyftium/lora-finetune-recipe) · Did the adapter beat a prompted base model?

I scored the base model and the LoRA adapter on the same 100 synthetic held-out cases. With the same three examples in the prompt, exact match rose from 80% to 96%. With the schema alone, the base scored 3% and the adapter 4%.

[Prompt-matched results](https://github.com/lyftium/lora-finetune-recipe/blob/main/BENCHMARK.md)

## Other experiments

| Project | What I learned |
|---|---|
| [Off-policy evaluation](https://github.com/lyftium/off-policy-bandit-evaluation) | A narrow confidence interval still missed the independently logged click rate. |
| [Road damage detection](https://github.com/lyftium/road-damage-yolo-evaluation) | On 302 separate test images, cracks were harder to detect than manholes. The split was random by image. |
| [Solar cell inspection](https://github.com/lyftium/industrial-vision-benchmark) | At 224 pixels, a classifier caught 95.5% of defects on a new cell material but flagged 793 of 920 healthy cells. |

<details>
<summary>Earlier benchmark figures and protocols</summary>

![GPU serving under load and defect detection on synthetic drawings](assets/cyber-benchmarks.svg)

![Separate inference and tracking microbenchmarks](assets/edge-benchmark-chart.svg)

[Compare protocols and limitations](https://lyftium.github.io/#scores)

</details>

**En français** · Concepteur aéronautique formé à la data science chez Liora / Mines Paris - PSL, je recherche un CDI en ingénierie IA ou en vision par ordinateur à Paris.

[Contact](mailto:contact@lyftium.com) · [Kaggle](https://www.kaggle.com/lyftium) · [Portfolio](https://lyftium.github.io/)
