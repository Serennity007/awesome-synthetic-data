# Awesome Synthetic Data

[English](README.md) | [简体中文](README.zh-CN.md)

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) ![License: MIT](https://img.shields.io/badge/license-MIT-green.svg) ![Validate](https://github.com/Serennity007/awesome-synthetic-data/actions/workflows/validate.yml/badge.svg)

> 为 LLM 与机器学习生成、筛选、标注和评估合成数据集。

合成数据让小团队也能得到指令集、偏好对、推理轨迹和表格夹具，而不必雇百万标注员；它也会让模型继承自偏差、数据泄漏和 reward hacking。本清单同时覆盖生成器与决定数据去留的筛选层。

Star 数是 2026-12-26 快照，按生产阶段分组。请保存随机种子、提示词、教师模型版本、过滤规则和许可证，让数据集可复现、可撤回。

**快照日期 2026-12-26** · **31 个条目** · **5 个分节** · **24 个 GitHub 仓库**

## 按约束选型

| 你需要什么 | 从这里开始 |
| --- | --- |
| 搭建可复现的 LLM 数据生成流水线 | [Distilabel](https://github.com/argilla-io/distilabel) |
| 清洗、过滤并去重大规模语料 | [Data-Juicer](https://github.com/datajuicer/data-juicer) |
| 生成偏好对用于奖励模型 | [UltraFeedback](https://github.com/OpenBMB/UltraFeedback) |
| 用开源合成推理轨迹训练模型 | [OpenThoughts-114k](https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k) |
| 生成逼真的合成表格数据 | [SDV](https://github.com/sdv-dev/SDV) |
| 为医疗信息化模拟合成患者 | [Synthea](https://github.com/synthetichealth/synthea) |
| 让领域专家标注与复核数据 | [Argilla](https://github.com/argilla-io/argilla) |
| 用 LLM 预标注文本数据 | [Autolabel](https://github.com/refuel-ai/autolabel) |

## AI Builder 系列

本清单是 AI Builder 十三个合集之一，从本地运行、协议、技能、Harness 与生成式界面，到创作生产、推理、记忆、上下文、评测、合成数据、时间序列与自主科研，覆盖构建 AI 系统的主要层：

| 合集 | 关注点 |
| --- | --- |
| [Agent 记忆](https://github.com/Serennity007/awesome-agent-memory) | 记忆层、时序图谱、基准与论文 |
| [Agent 评测](https://github.com/Serennity007/awesome-agent-evals) | Agent 基准、评测框架与可观测性工具 |
| [本地 AI](https://github.com/Serennity007/awesome-local-ai) | 推理运行时、桌面应用、端侧部署与本地微调 |
| [LLM 推理](https://github.com/Serennity007/awesome-llm-reasoning) | 开源推理模型、RLVR 后训练、推理时计算与基准 |
| [AI 科学家](https://github.com/Serennity007/awesome-ai-scientists) | 自主科研系统、深度研究与科研 Agent |
| [合成数据](https://github.com/Serennity007/awesome-synthetic-data) | 数据生成、治理、开放数据集与表格/医疗模拟 |
| [Agent 协议](https://github.com/Serennity007/awesome-agent-protocols) | MCP、A2A、ACP、AG-UI、AP2 规范、SDK 与框架 |
| [时间序列基础模型](https://github.com/Serennity007/awesome-time-series-foundation-models) | 预训练预测模型、概率基线、工具库与基准 |
| [Agent Skills](https://github.com/Serennity007/awesome-agent-skill-packs) | 工程、设计、科研、安全与知识工作的 SKILL.md 技能包 |
| [Agent Harness](https://github.com/Serennity007/awesome-agent-harnesses) | 编码 Agent 运行时、集群、远程控制、护栏与 DeepSeek Harness 生态 |
| [上下文工程](https://github.com/Serennity007/awesome-context-engineering) | token 压缩、持久上下文、代码库图谱、检索与规格驱动工作流 |
| [生成式 UI](https://github.com/Serennity007/awesome-generative-ui) | Agent 前端、生成式 UI 协议、设计工程组件与 AI 设计工作台 |
| [AI 创作生产](https://github.com/Serennity007/awesome-ai-creative-production) | Agent 视频流水线、代码驱动影视工艺、生成式视频/音频模型与创作运行时 |

## 目录

- [合成数据生成与编排](#合成数据生成与编排)
- [数据治理、过滤与质量控制](#数据治理过滤与质量控制)
- [可研究的开源合成数据集](#可研究的开源合成数据集)
- [表格、关系型与医疗数据模拟](#表格关系型与医疗数据模拟)
- [基础论文](#基础论文)
- [收录原则](#收录原则)

## 合成数据生成与编排

调用教师模型、编排生成流程并产出可训练数据集的框架与配方。

| 项目 | 它解决什么 | Stars |
| --- | --- | ---: |
| [Distilabel](https://github.com/argilla-io/distilabel) | 可扩展的合成数据与 AI 反馈流水线框架，由可复用的生成、过滤和打分步骤组成。 | 3.5k |
| [Bespoke Curator](https://github.com/bespokelabsai/curator) | 面向后训练与结构化抽取的合成数据治理库，支持异步模型调用与缓存。 | 1.8k |
| [Synthetic Data Kit](https://github.com/meta-llama/synthetic-data-kit) | Meta 的合成数据工具，用于生成、整理和格式化 LLM 微调数据集。 | 1.7k |
| [Self-Instruct](https://github.com/yizhongw/self-instruct) | 原始自生成指令流水线：从种子集合扩展任务与输出，再过滤质量。 | 4.6k |
| [Stanford Alpaca](https://github.com/tatsu-lab/stanford_alpaca) | 代码与数据配方，展示如何生成指令遵循样本并用于模型微调。 | 30.2k |
| [Cosmopedia](https://github.com/huggingface/cosmopedia) | 大型合成教材语料的代码与生成配方，用于预训练小语言模型。 | 581 |
| [SmolLM](https://github.com/huggingface/smollm) | 小语言模型系列及数据配方，包含面向小模型的合成与网页整理语料。 | 4.0k |
| [Bonito](https://github.com/BatsResearch/bonito) | 把任务文本转成指令微调数据的轻量库，通过模板化合成任务生成训练样本。 | 830 |
| [Auto-CoT](https://github.com/amazon-science/auto-cot) | Automatic Chain-of-Thought Prompting 官方实现：采样多样问题并自动生成推理链。 | 2.1k |
| [NeMo Skills](https://github.com/NVIDIA-NeMo/Skills) | NVIDIA 的合成数据生成与数学、代码、工具使用技能增强流水线；已归档参考发布。 | 1.1k |
| [OpenThoughts-Agent](https://github.com/open-thoughts/OpenThoughts-Agent) | 为 AI Agent 生成轨迹与训练数据的开放数据配方和基础设施。 | 321 |

## 数据治理、过滤与质量控制

在合成前后进行去重、打分、过滤与复核的数据处理层。

| 项目 | 它解决什么 | Stars |
| --- | --- | ---: |
| [Datatrove](https://github.com/huggingface/datatrove) | Hugging Face 的跨平台文本数据处理流水线组件，面向大规模过滤与去重。 | 3.5k |
| [NeMo Curator](https://github.com/NVIDIA-NeMo/Curator) | NVIDIA 的 GPU 可扩展数据预处理与治理工具，用于 LLM 训练数据。 | 1.9k |
| [Data-Juicer](https://github.com/datajuicer/data-juicer) | 面向 LLM 预训练与后训练语料的大量可组合数据处理算子。 | 7.4k |
| [Argilla](https://github.com/argilla-io/argilla) | 工程师与领域专家协作构建、标注和复核高质量数据集的平台。 | 5.3k |
| [Cleanlab](https://github.com/cleanlab/cleanlab) | 数据中心 AI 库，用于发现机器学习数据集中的标签错误、离群点和质量问题。 | 11.8k |
| [Snorkel](https://github.com/snorkel-team/snorkel) | 弱监督系统，通过标注函数程序化生成带噪声的训练标签。 | 6.0k |
| [Autolabel](https://github.com/refuel-ai/autolabel) | 用 LLM 标注、清洗和丰富文本数据集，支持可配置任务与置信度。 | 2.3k |

## 可研究的开源合成数据集

公开的指令、对话、偏好与推理语料，附带说明生成过程的论文或数据卡。

| 项目 | 它解决什么 | Stars |
| --- | --- | ---: |
| [UltraFeedback](https://github.com/OpenBMB/UltraFeedback) | 大规模细粒度偏好数据集，含模型生成的反馈与标注，用于对齐研究。 | 374 |
| [UltraChat 200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k) | 多轮合成对话数据集，用模型生成的对话做监督微调。 | — |
| [OpenThoughts-114k](https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k) | 开源合成推理数据集，含思维链与可验证答案，用于推理模型训练。 | — |
| [TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories) | 合成短篇故事集，表明小模型可从受限合成文本学会连贯英语。 | — |

## 表格、关系型与医疗数据模拟

LLM 文本之外的合成数据工具：结构化记录、隐私保护生成器与模拟人群。

| 项目 | 它解决什么 | Stars |
| --- | --- | ---: |
| [SDV](https://github.com/sdv-dev/SDV) | Synthetic Data Vault：对关系型与表格数据建模，并采样逼真的合成记录。 | 3.6k |
| [MostlyAI](https://github.com/mostly-ai/mostlyai) | 合成数据 SDK，用于生成隐私友好的表格与序列数据集。 | 808 |
| [FG Data Synthetic](https://github.com/Data-Centric-AI-Community/fg-data-synthetic) | Data-Centric AI 社区的表格与时序合成数据生成器。 | 1.7k |
| [Gretel Synthetics](https://github.com/gretelai/gretel-synthetics) | 面向结构化与非结构化文本的合成数据生成器，含差分隐私选项；仓库已归档。 | 683 |
| [Synthea](https://github.com/synthetichealth/synthea) | 合成患者人群模拟器，生成纵向健康记录用于研究与软件测试。 | 3.5k |

## 基础论文

自生成指令、解释轨迹和小模型合成语料的经典配方。

| 项目 | 它解决什么 | Stars |
| --- | --- | ---: |
| [Self-Instruct: Aligning Language Models with Self-Generated Instructions](https://arxiv.org/abs/2212.10560) | 提出种子任务扩展、生成与过滤循环，是许多指令数据集的源头。 | — |
| [Orca: Progressive Learning from Complex Explanation Traces of GPT-4](https://arxiv.org/abs/2306.02707) | 用 GPT-4 的复杂解释轨迹训练小模型，学习教师推理过程而非只学答案。 | — |
| [Distilling Step-by-Step! Outperforming Larger Language Models with Less Training Data and Smaller Model Sizes](https://arxiv.org/abs/2305.02301) | 从 LLM 抽取推理依据，作为多任务监督训练更小的任务模型。 | — |
| [TinyStories: How Small Can Language Models Be and Still Speak Coherent English?](https://arxiv.org/abs/2305.07759) | 定义合成故事分布，研究极小的语言模型中连贯性的涌现。 | — |

## 收录原则

- 教师模型输出不是 ground truth。始终保留人工核验或程序可检查的评测集。
- 记录数据来源：教师模型、提示模板、采样参数、生成日期与许可证。
- 对训练集与评测基准做去重；合成数据同样可能泄漏评测答案。
- 任务允许时优先用可验证生成（单测、形式化检查、执行结果），而不是模型自报质量。
- 人工反馈与弱监督也是合成数据的一部分，要如实标注来源。

## 参与贡献

每个 PR 只加一个工具、数据集或论文。说明它生成或治理哪类数据、是否需要教师模型，以及附带哪些许可证或来源元数据。

提交前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)，并运行 `python scripts/build.py --check` 与 `python -m unittest discover -s tests -v`。

## License

MIT — see [LICENSE](LICENSE).
