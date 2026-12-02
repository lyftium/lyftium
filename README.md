# Pierre

Data scientist & AI engineer · Paris · FR / EN  
Open to CDI / freelance in France — data science, applied ML, AI integration (services, evaluation, LLM serving).

[Portfolio](https://lyftium.github.io) · [Kaggle](https://www.kaggle.com/lyftium)

Formation: Data Scientist program — Liora, with Mines Paris – PSL

## Featured

**[drawing-review-service](https://github.com/lyftium/drawing-review-service)** — FastAPI drawing-review service with eval gates and a Kind-tested deploy.  
Finding: noisy stubs can fail business gates while extraction metrics still look fine. Synthetic stubs only — not real-model quality. [Demo](https://github.com/lyftium/drawing-review-service/blob/main/docs/DEMO.md) · [Evidence](https://github.com/lyftium/drawing-review-service/blob/main/docs/evidence/README.md)

**[vllm-serving-benchmark-t4](https://github.com/lyftium/vllm-serving-benchmark-t4)** — vLLM on 2×T4: batching, AWQ, tensor parallelism, prefix caching.  
Finding: for Qwen2.5-1.5B-Instruct, AWQ was 1.61× fp16 at one sequence and 0.50× at 128 (one run per cell). [Demo](https://github.com/lyftium/vllm-serving-benchmark-t4/blob/main/docs/DEMO.md) · [Kaggle](https://www.kaggle.com/code/lyftium/vllm-serving-benchmark-t4)

**[off-policy-bandit-evaluation](https://github.com/lyftium/off-policy-bandit-evaluation)** — Off-policy estimators on 1.37M Open Bandit logs.  
Finding: a narrow direct-method interval missed the reference CTR; weighted estimators covered it. Offline estimates, not A/B lift. [Demo](https://github.com/lyftium/off-policy-bandit-evaluation/blob/main/docs/DEMO.md)

## Other work

- **[lora-finetune-recipe](https://github.com/lyftium/lora-finetune-recipe)** — few-shot baseline reached 0.80 exact match; adapter 0.97 used a different prompt mode (not a matched gain). [Demo](https://github.com/lyftium/lora-finetune-recipe/blob/main/docs/DEMO.md)
- **[agent-gateway-stack](https://github.com/lyftium/agent-gateway-stack)** — key-hash auth, per-replica quotas, approval-gated tools on Kind (mock LLM). [Demo](https://github.com/lyftium/agent-gateway-stack/blob/main/docs/DEMO.md)
- **[road-damage-yolo-evaluation](https://github.com/lyftium/road-damage-yolo-evaluation)** — supporting CV probe; mAP@50 0.526 on 402 images (same split also tuned thresholds).

Stack shown in these repos: Python, scikit-learn, PyTorch, PEFT, FastAPI, Docker, Kubernetes (Kind), vLLM.
