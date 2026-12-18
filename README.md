<!-- Profile README. How it is built and how to change it: docs/STRUCTURE.md -->

<a href="https://sagarchry0777.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SAGARCHRY0777/SAGARCHRY0777/main/assets/banner-dark.svg" />
    <img src="https://raw.githubusercontent.com/SAGARCHRY0777/SAGARCHRY0777/main/assets/banner-light.svg" width="100%" alt="Sagar Chaudhary, AI engineer for industrial sensor data. A sensor reading stays inside its normal range but moves away from what the other sensors predict, and that gap raises an alarm." />
  </picture>
</a>

**AI engineer in Bengaluru, working on industrial sensor data.** At work I build live telemetry pipelines, sensor-fault detection and offline RAG assistants. That code is private. The projects below are my own, on public or simulated data, and each one shows how it was measured.

[Portfolio and resume](https://sagarchry0777.github.io) · [LinkedIn](https://www.linkedin.com/in/sagar-chaudhary777/) · [Email](mailto:sagar16ch07@gmail.com)

## Projects

### [Anomaly Detection Lab](https://github.com/SAGARCHRY0777/anomaly-detection-lab): finding sensor faults that fixed limits miss

The same Isolation Forest catches **0% of injected faults on raw sensors and 82% on model residuals**. Fourteen detector variants, written from scratch in NumPy and tested against reference libraries, on a simulated 6-sensor machine. The lessons explain why.

<a href="https://github.com/SAGARCHRY0777/anomaly-detection-lab">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SAGARCHRY0777/anomaly-detection-lab/main/docs/img/how-it-works-dark.png" />
    <img src="https://raw.githubusercontent.com/SAGARCHRY0777/anomaly-detection-lab/main/docs/img/how-it-works.png" width="100%" alt="A simulated temperature fault stays inside normal limits, but the residual score crosses its alarm threshold" />
  </picture>
</a>

`Python` `NumPy` `time series` `SPC` `pytest`

### [Inferno](https://github.com/SAGARCHRY0777/inferno): model serving with batching and backpressure

A FastAPI gateway, Redis Streams queue and batching workers, with results streamed back over WebSockets. Runs YOLOv8, Whisper, ResNet, DistilBERT and RAG search as plugins, and checks retrieval quality in CI. [Open the demo](https://sagarchry0777.github.io/demo/inferno/): it runs a placeholder model on a free server and takes about 30 seconds to wake.

<a href="https://github.com/SAGARCHRY0777/inferno">
  <img src="https://raw.githubusercontent.com/SAGARCHRY0777/inferno/main/docs/screenshots/01-dashboard.png" width="100%" alt="Inferno dashboard under a stress test, showing throughput, latency percentiles and batch sizes" />
</a>

`FastAPI` `Redis Streams` `WebSockets` `Docker` `React` `Prometheus`

### [LLM Fine-Tuning Lab](https://github.com/SAGARCHRY0777/llm-finetune-lab): QLoRA on one 8 GB laptop GPU, measured honestly

Perplexity fell from **188 to 22**, but meaning similarity did not move and one general question broke. Qwen2.5-3B, tuned on 364 question-answer pairs and scored on 49 held out from training, which also picked the stopping point. The repo shows all of it.

<a href="https://github.com/SAGARCHRY0777/llm-finetune-lab">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SAGARCHRY0777/llm-finetune-lab/main/eval/results-dark.png" />
    <img src="https://raw.githubusercontent.com/SAGARCHRY0777/llm-finetune-lab/main/eval/results.png" width="100%" alt="Base against tuned model on four measures: perplexity, ROUGE-L, embedding similarity and general questions" />
  </picture>
</a>

`PyTorch` `QLoRA` `Hugging Face` `evaluation`

### [RAG Visualizer](https://github.com/SAGARCHRY0777/rag-visualizer): see how retrieval works, on your own text

Four chunking strategies and four retrieval methods, recomputed live in the browser as you type. [Try it](https://sagarchry0777.github.io/rag-visualizer/), no sign-up and no server.

<a href="https://sagarchry0777.github.io/rag-visualizer/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SAGARCHRY0777/rag-visualizer/main/docs/screenshots/themes/midnight.png" />
    <img src="https://raw.githubusercontent.com/SAGARCHRY0777/rag-visualizer/main/docs/screenshots/themes/daylight.png" width="100%" alt="RAG Visualizer splitting a document where the similarity between sentences drops" />
  </picture>
</a>

`React` `BM25` `ColBERT-style MaxSim` `rank fusion`

## Notes I keep in public

| | |
|---|---|
| [System Design Lab](https://sagarchry0777.github.io/system-design-lab/) | 134 pages and 373 diagrams, with tested Python versions of the main patterns |
| [LLM Handbook](https://sagarchry0777.github.io/llm-handbook/) | Building, testing and running LLM systems |
| [System Design Handbook](https://sagarchry0777.github.io/system-design-handbook/) | The 45-minute interview round, with worked designs |
| [DSA Handbook](https://sagarchry0777.github.io/dsa-handbook/) | Problem-first interview practice |
| [Git Handbook](https://sagarchry0777.github.io/git-handbook/) | How Git thinks, and how to recover |

## Tools I use

- **In the projects above:** Python, NumPy, PyTorch, Hugging Face, FastAPI, WebSockets, Redis, Docker, GitHub Actions, Prometheus, React, TypeScript
- **At work, in private code:** XGBoost, LightGBM, OpenCV, LangGraph, LangChain, ChromaDB, Ollama, PostgreSQL, DuckDB, TCP/IP

<details>
<summary>GitHub activity</summary>
<br/>

<!-- self-hosted: .github/workflows/stats.yml writes to branch `metrics` -->
<img src="https://raw.githubusercontent.com/SAGARCHRY0777/SAGARCHRY0777/metrics/stats.svg" width="100%" alt="Contributions, streaks and repository counts" />
<img src="https://raw.githubusercontent.com/SAGARCHRY0777/SAGARCHRY0777/metrics/calendar.svg" width="100%" alt="Contribution calendar for the last 12 months" />

<!-- generated by .github/workflows/snake.yml, branch `output` -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SAGARCHRY0777/SAGARCHRY0777/output/snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/SAGARCHRY0777/SAGARCHRY0777/output/snake.svg" width="100%" alt="Contribution snake" />
</picture>
</details>
