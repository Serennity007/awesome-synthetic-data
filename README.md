# Awesome Synthetic Data

[English](README.md) | [简体中文](README.zh-CN.md)

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) ![License: MIT](https://img.shields.io/badge/license-MIT-green.svg) ![Validate](https://github.com/Serennity007/awesome-synthetic-data/actions/workflows/validate.yml/badge.svg)

> Generate, curate, label and evaluate synthetic datasets for LLMs and machine learning.

Synthetic data is how small teams get instruction sets, preference pairs, reasoning traces and tabular fixtures without a million human labelers. It is also how models inherit self-bias, leakage and reward hacking. This list covers both the generators and the curation layer that decides what survives.

Star counts are a 2026-12-26 snapshot. Entries are grouped by production stage. Always keep seeds, prompts, teacher model versions, filters and licenses so a dataset can be reproduced or removed.

**Snapshot 2026-12-26** · **31 entries** · **5 sections** · **24 GitHub repositories**

## Pick by constraint

| What you need | Start with |
| --- | --- |
| Build a reproducible LLM data-generation pipeline | [Distilabel](https://github.com/argilla-io/distilabel) |
| Clean, filter and deduplicate a massive corpus | [Data-Juicer](https://github.com/datajuicer/data-juicer) |
| Generate preference pairs for reward modeling | [UltraFeedback](https://github.com/OpenBMB/UltraFeedback) |
| Train reasoning models on open synthetic traces | [OpenThoughts-114k](https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k) |
| Create realistic synthetic tabular data | [SDV](https://github.com/sdv-dev/SDV) |
| Simulate synthetic patients for health IT | [Synthea](https://github.com/synthetichealth/synthea) |
| Label and review datasets with subject experts | [Argilla](https://github.com/argilla-io/argilla) |
| Pre-label text data with an LLM | [Autolabel](https://github.com/refuel-ai/autolabel) |

## The AI Builder series

This list is one of thirteen AI Builder collections, covering the layers of building AI systems from local runtimes, skills, harnesses and generative interfaces to creative production, memory, evaluation, time series and autonomous research:

| Collection | Focus |
| --- | --- |
| [Agent Memory](https://github.com/Serennity007/awesome-agent-memory) | Memory layers, temporal graphs, benchmarks and papers |
| [Agent Evals](https://github.com/Serennity007/awesome-agent-evals) | Agent benchmarks, evaluation frameworks and observability |
| [Local AI](https://github.com/Serennity007/awesome-local-ai) | Inference runtimes, desktop apps, on-device deployment and local tuning |
| [LLM Reasoning](https://github.com/Serennity007/awesome-llm-reasoning) | Open reasoning models, RLVR, inference-time compute and benchmarks |
| [AI Scientists](https://github.com/Serennity007/awesome-ai-scientists) | Autonomous research systems, deep research and scientific agents |
| [Synthetic Data](https://github.com/Serennity007/awesome-synthetic-data) | Generation, curation, open datasets and tabular/health simulation |
| [Agent Protocols](https://github.com/Serennity007/awesome-agent-protocols) | MCP, A2A, ACP, AG-UI, AP2 specifications, SDKs and frameworks |
| [Time Series Foundation Models](https://github.com/Serennity007/awesome-time-series-foundation-models) | Pretrained forecasters, probabilistic baselines, libraries and benchmarks |
| [Agent Skills](https://github.com/Serennity007/awesome-agent-skill-packs) | SKILL.md packs for engineering, design, research, security and knowledge work |
| [Agent Harnesses](https://github.com/Serennity007/awesome-agent-harnesses) | Coding-agent runtimes, fleets, remote control, guardrails and DeepSeek Harness ecosystem |
| [Context Engineering](https://github.com/Serennity007/awesome-context-engineering) | Token compression, persistent context, codebase graphs, retrieval and spec-driven workflows |
| [Generative UI](https://github.com/Serennity007/awesome-generative-ui) | Agent frontends, generative UI protocols, design-engineering components and AI design workspaces |
| [AI Creative Production](https://github.com/Serennity007/awesome-ai-creative-production) | Agentic video pipelines, code-driven film craft, generative video/audio models and creative runtimes |

## Contents

- [Synthetic data generation and orchestration](#synthetic-data-generation-and-orchestration)
- [Curation, filtering and quality control](#curation-filtering-and-quality-control)
- [Open synthetic datasets to study](#open-synthetic-datasets-to-study)
- [Tabular, relational and health data simulators](#tabular-relational-and-health-data-simulators)
- [Foundational papers](#foundational-papers)
- [Curation notes](#curation-notes)

## Synthetic data generation and orchestration

Frameworks and recipes that call teacher models, run generation pipelines and emit training-ready datasets.

| Project | What it gives you | Stars |
| --- | --- | ---: |
| [Distilabel](https://github.com/argilla-io/distilabel) | Framework for scalable synthetic-data and AI-feedback pipelines built from reusable generation, filtering and scoring steps. | 3.5k |
| [Bespoke Curator](https://github.com/bespokelabsai/curator) | Synthetic-data curation library aimed at post-training and structured data extraction with async model calls and caching. | 1.8k |
| [Synthetic Data Kit](https://github.com/meta-llama/synthetic-data-kit) | Meta's toolkit for generating, curating and formatting synthetic datasets for LLM fine-tuning. | 1.7k |
| [Self-Instruct](https://github.com/yizhongw/self-instruct) | Original self-generated instruction pipeline: bootstraps tasks and outputs from a seed set, then filters for quality. | 4.6k |
| [Stanford Alpaca](https://github.com/tatsu-lab/stanford_alpaca) | Code and data recipe showing how to generate instruction-following examples and fine-tune a model on them. | 30.2k |
| [Cosmopedia](https://github.com/huggingface/cosmopedia) | Code and generation recipes for a large synthetic textbook corpus used to pretrain small language models. | 581 |
| [SmolLM](https://github.com/huggingface/smollm) | Model family and data recipes including synthetic and web-curated corpora for small language models. | 4.0k |
| [Bonito](https://github.com/BatsResearch/bonito) | Lightweight library for turning task-specific text into instruction-tuning datasets from template-based synthetic tasks. | 830 |
| [Auto-CoT](https://github.com/amazon-science/auto-cot) | Official implementation of Automatic Chain-of-Thought Prompting, which samples diverse questions and generates reasoning chains automatically. | 2.1k |
| [NeMo Skills](https://github.com/NVIDIA-NeMo/Skills) | NVIDIA's pipelines and recipes for generating synthetic data and improving math, code and tool-use skills; archived reference release. | 1.1k |
| [OpenThoughts-Agent](https://github.com/open-thoughts/OpenThoughts-Agent) | Open data recipes and infrastructure for generating agent trajectories and training data for AI agents. | 321 |

## Curation, filtering and quality control

Processing layers that deduplicate, score, filter and review data before or after synthesis.

| Project | What it gives you | Stars |
| --- | --- | ---: |
| [Datatrove](https://github.com/huggingface/datatrove) | Platform-agnostic pipeline blocks for large-scale text data processing, filtering and deduplication from Hugging Face. | 3.5k |
| [NeMo Curator](https://github.com/NVIDIA-NeMo/Curator) | NVIDIA toolkit for scalable preprocessing and curation of LLM training data on GPU. | 1.9k |
| [Data-Juicer](https://github.com/datajuicer/data-juicer) | Large collection of composable data processing operators for LLM pretraining and post-training corpora. | 7.4k |
| [Argilla](https://github.com/argilla-io/argilla) | Collaboration platform where engineers and domain experts build, label and review high-quality datasets. | 5.3k |
| [Cleanlab](https://github.com/cleanlab/cleanlab) | Data-centric AI library for finding label errors, outliers and data quality issues in ML datasets. | 11.8k |
| [Snorkel](https://github.com/snorkel-team/snorkel) | Weak-supervision system for programmatically generating noisy training labels from labeling functions. | 6.0k |
| [Autolabel](https://github.com/refuel-ai/autolabel) | Use LLMs to label, clean and enrich text datasets with configurable tasks and confidence settings. | 2.3k |

## Open synthetic datasets to study

Published instruction, dialogue, preference and reasoning corpora with papers or cards that explain generation.

| Project | What it gives you | Stars |
| --- | --- | ---: |
| [UltraFeedback](https://github.com/OpenBMB/UltraFeedback) | Large fine-grained preference dataset with model-generated feedback and annotations for alignment research. | 374 |
| [UltraChat 200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k) | Multi-turn synthetic dialogue dataset with model-generated conversations for supervised fine-tuning. | — |
| [OpenThoughts-114k](https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k) | Open synthetic reasoning dataset with chain-of-thought traces and verifiable answers for reasoning-model training. | — |
| [TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories) | Synthetic short stories showing that small models can learn coherent English from constrained synthetic text. | — |

## Tabular, relational and health data simulators

Synthetic data tools outside LLM text: structured records, privacy-preserving generators and simulated populations.

| Project | What it gives you | Stars |
| --- | --- | ---: |
| [SDV](https://github.com/sdv-dev/SDV) | Synthetic Data Vault: models relational and tabular datasets and samples realistic synthetic database rows. | 3.6k |
| [MostlyAI](https://github.com/mostly-ai/mostlyai) | Synthetic data SDK for generating privacy-friendly tabular and sequential datasets. | 808 |
| [FG Data Synthetic](https://github.com/Data-Centric-AI-Community/fg-data-synthetic) | Synthetic generators for tabular and time-series data from the Data-Centric AI Community. | 1.7k |
| [Gretel Synthetics](https://github.com/gretelai/gretel-synthetics) | Synthetic data generators for structured and unstructured text, including differentially private options; archived repository. | 683 |
| [Synthea](https://github.com/synthetichealth/synthea) | Synthetic patient population simulator producing longitudinal health records for research and software testing. | 3.5k |

## Foundational papers

Classic recipes for self-generated instructions, explained traces and small-model synthetic corpora.

| Project | What it gives you | Stars |
| --- | --- | ---: |
| [Self-Instruct: Aligning Language Models with Self-Generated Instructions](https://arxiv.org/abs/2212.10560) | Introduces the seed-task expansion, generation and filtering loop behind many instruction datasets. | — |
| [Orca: Progressive Learning from Complex Explanation Traces of GPT-4](https://arxiv.org/abs/2306.02707) | Trains smaller models on rich GPT-4 explanation traces, reflecting on teacher reasoning rather than answers only. | — |
| [Distilling Step-by-Step! Outperforming Larger Language Models with Less Training Data and Smaller Model Sizes](https://arxiv.org/abs/2305.02301) | Extracts rationales from LLMs and uses them as multi-task supervision to train smaller task models. | — |
| [TinyStories: How Small Can Language Models Be and Still Speak Coherent English?](https://arxiv.org/abs/2305.07759) | Defines a synthetic story distribution and studies the emergence of coherence in tiny language models. | — |

## Curation notes

- Teacher outputs are not ground truth. Always keep a human-verified or programmatically checkable evaluation set.
- Record provenance: teacher model, prompt template, sampling parameters, generation date and license.
- Deduplicate against train and test benchmarks; synthetic data can leak evaluation answers.
- Prefer verifiable generation (unit tests, formal checks, execution) over self-reported quality when the task permits.
- Human feedback and weak supervision are part of synthetic data too; label them honestly.

## Contributing

One tool, dataset or paper per PR. Say what type of data it produces or curates, whether a teacher model is required, and what license or provenance metadata it includes.

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a PR, then run `python scripts/build.py --check` and `python -m unittest discover -s tests -v`.

## License

MIT — see [LICENSE](LICENSE).
