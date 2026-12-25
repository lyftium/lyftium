# Aircraft designer building applied AI systems

**Data scientist & AI engineer · Paris · French and English · Open to CDI**

[Portfolio](https://lyftium.github.io/) · [One-page PDF](https://lyftium.github.io/lyftium.pdf) · [contact@lyftium.com](mailto:contact@lyftium.com)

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

## [VERICAD](https://github.com/lyftium/VERICAD) · Drawing review

I built the local workbench below. The orange box marks an estimated location. The reviewer can inspect the enlarged detail, reject an incorrect location and use that correction as a negative training example.

[![VERICAD shows the proposed region on an exploded mechanical drawing next to its magnified detail](assets/vericad-2d-showcase.png)](https://lyftium.github.io/vericad.html#interface)

The public repository includes my [dataset compiler](https://github.com/lyftium/VERICAD#open-source-compiler), tests and public fixtures. I keep the full workbench private. The [reproducible extraction](https://github.com/lyftium/VERICAD#reproduce-the-example) matched 14 part numbers on one sheet using fixed PDF regions. New layouts and scans need separate evaluation.

<details>
<summary>See the STEP inspection workspace</summary>

![VERICAD](assets/vericad-logo.svg)

![SolidCraft inside VERICAD inspecting a separate public STEP housing](assets/vericad-3d-showcase.png)

The housing and the drawing above are independent examples. [Inspect the 3D viewer and geometry](https://lyftium.github.io/vericad.html#model).

</details>

## [Computer vision](https://github.com/lyftium/yolo-onnx-edge-benchmark) · What did speed cost?

I compared three YOLO11n exports on the same 512 COCO images. Keeping the detection head in FP32 reduced median CPU inference from **23.03 to 14.76 ms** compared with the FP32 model. The mixed model matched **175 fewer objects** at the same threshold.

[![Mixed INT8 matched fewer objects on 141 images, the same number on 348 and more on 23](assets/paired-vision.svg)](https://lyftium.github.io/#per-image)

[Explore individual cases](https://lyftium.github.io/#per-image) · [Read the paired evaluation and confidence intervals](https://github.com/lyftium/yolo-onnx-edge-benchmark/blob/main/docs/paired-coco.md)

## [Agent gateway](https://github.com/lyftium/agent-gateway-stack) · What can the model actually do?

I separated model access from tool execution. In [six recorded Qwen2.5 requests](https://lyftium.github.io/agent.html), three tool calls succeeded, two failed argument validation and one paused for approval. The approval endpoint records intent only. It cannot launch a job.

[Replay incompatible units](https://lyftium.github.io/agent.html#convert-cross-qty) · [TypeScript client](https://github.com/lyftium/agent-gateway-stack/tree/main/ts-client) · [Retrieval evaluation](https://github.com/lyftium/agent-gateway-stack/blob/main/results/scifact-rag-eval.json)

## Other experiments

| Project | What I learned |
|---|---|
| [GPU serving](https://github.com/lyftium/vllm-serving-benchmark-t4) | On a T4, quantization helped at one sequence but halved throughput at 128 in the initial Qwen2.5-1.5B run. |
| [Drawing review API](https://github.com/lyftium/drawing-review-service) | On 12 synthetic drawings, noisy stubs passed detection and OCR checks while missing the defect recall target. |
| [LoRA fine-tuning](https://github.com/lyftium/lora-finetune-recipe) | On 100 synthetic cases with the same three examples in the prompt, exact match rose from 80% to 96%. |
| [Off-policy evaluation](https://github.com/lyftium/off-policy-bandit-evaluation) | A narrow confidence interval still missed the independently logged click rate. |
| [Road damage detection](https://github.com/lyftium/road-damage-yolo-evaluation) | On 302 separate test images, cracks were harder to detect than manholes. The split was random by image. |

<details>
<summary>Earlier benchmark figures and protocols</summary>

![GPU serving under load and defect detection on synthetic drawings](assets/cyber-benchmarks.svg)

![Separate inference and tracking microbenchmarks](assets/edge-benchmark-chart.svg)

[Compare protocols and limitations](https://lyftium.github.io/#scores)

</details>

**En français** · Concepteur aéronautique formé à la data science chez Liora / Mines Paris - PSL, je recherche un CDI en ingénierie IA ou en vision par ordinateur à Paris.

[Contact](mailto:contact@lyftium.com) · [Kaggle](https://www.kaggle.com/lyftium) · [Portfolio](https://lyftium.github.io/)
