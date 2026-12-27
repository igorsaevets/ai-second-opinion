# AI Second Opinion

[![selftest](https://github.com/igorsaevets/ai-second-opinion/actions/workflows/selftest.yml/badge.svg)](https://github.com/igorsaevets/ai-second-opinion/actions/workflows/selftest.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![no dependencies](https://img.shields.io/badge/dependencies-none-brightgreen.svg)](INSTALL.md)
[![English](https://img.shields.io/badge/README-English-lightgrey.svg)](README.md) [![Русский](https://img.shields.io/badge/README-%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-lightgrey.svg)](README.ru.md) [![简体中文](https://img.shields.io/badge/README-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-blue.svg)](README.zh-CN.md)

**每个 AI 模型知道的东西都不一样。同时问几个模型，你得到的不只是一次核查，还有任何单个模型都不会给你的建议——包括你没想到要问的。**

**AI Second Opinion（AI 第二意见）是一个开源工具：把一份文档、一段代码或一个方案同时发给多个 AI 模型——GPT、Gemini、Grok、Qwen（通义千问）、Kimi、DeepSeek、GLM 等——最后只交回一份报告。** 把文档发给你启用的通道背后的 AI 厂商，正是这个工具的用途；工具本身没有服务器，不收集任何数据，它自己唯一的联网动作是到 GitHub 检查有没有新版本，每天最多一次（[什么数据去了哪里](PRIVACY.md)，英文）。

**适合：** 代码评审 / 代码审查、方案和文档审查、事实与引用核查。相当于一个由多个大模型组成的评审团（类似“LLM 议会”，即 LLM Council）：多模型对比、多模型交叉验证，并检测大模型幻觉中可被脚本抓到的部分——失效或编造的链接。

本页是英文 [README.md](README.md) 的中文版，内容按 1.126.0 版整理；模型阵容和价格变化很快，以英文版和 `python routing.py` 的输出为准。

## 为什么要同时问多个模型

1. **知识不同。** 每个模型用自己的数据训练，运行在自己的环境里：厂商自己的 CLI 智能体或 API、自己的网页搜索、自己读网页的方式。所以当你问“这个该怎么设计”或“帮我审查这段代码”时，每个模型都会给出自己的建议，合在一起覆盖的面比任何一个都广。
2. **独立核查。** 模型之间看不到彼此的回答。它们一致时，这种一致才有说服力；它们不一致时，分歧更有价值。一个 AI 同意你的看法，什么也证明不了。

每份评审回答的末尾都有一节 **UNASKED（你没问的）**：模型在这里写下错误的前提、风险、更好的替代方案或下一步值得核实的事——只写它认为站得住脚的重要内容，没有就直说没有。最有价值的发现往往就来自这一节。

把同一份文档**同时发给多个相互独立的 AI 模型**：GPT、Gemini、Grok、Kimi、Qwen、DeepSeek、GLM、MiMo、Muse Ember、NVIDIA Nemotron，手动开启后还会加上 Claude。你会拿回：

- 每个模型发现了什么、建议怎么做；
- 它的 UNASKED 一节：你没问到、但重要的事；
- 模型之间在哪里互相矛盾；
- 对脚本能抓到的**大模型幻觉**（AI 幻觉）做机械检查：失效链接、模型引用却没打开过的链接，以及悄悄拒绝回答的情况。

**任何 AI 智能体都能安装它，不只是 Claude Code。** 只要能用终端就行，例如 Codex CLI、Cursor、Gemini CLI、opencode、Kimi Code 或 Qwen Code：它是纯 Python，没有任何依赖。把仓库链接交给你的智能体，让它来安装（[现成的提示词见“安装”一节](#安装)）。仓库里有 [AGENTS.md](AGENTS.md)，写给 AI 智能体看的安装和运行说明，之后智能体就能自己运行评审团。智能体执行的步骤——`install.ps1`、`doctor.py` 和免费的 `--dry-run`——已于 2026-10-05 在不带 Claude Code 的普通终端里验证过。

装了插件的 Claude Code 听到“second opinion”会自动调用它。对其他智能体，`install.ps1` / `install.sh` 会把这个技能装到所有已知位置（`~/.claude`、`~/.agents`、`~/.codex`、`~/.config/opencode`、`~/.gemini`），同样的说法在那里也能用；如果不行，在智能体的常驻指令里加一行：*"When I ask for a second opinion, run AI Second Opinion following `~/.claude/skills/model-orchestration/SKILL.md`"*。

纯 Python，零依赖，MIT 许可证。

[English](README.md) · [Русская версия](README.ru.md) · [技术细节（英文）](TECHNICAL.md) ·
[安装说明（英文）](INSTALL.md) · [出了问题（英文）](TROUBLESHOOTING.md) ·
[给 AI 智能体的说明（英文）](AGENTS.md)

---

## 一次真实运行发现了什么

2026-10-17，作者在自己的机器和账号上用 1.113.0 版跑了一次：七个 CLI 智能体，不是下文所列的默认评审团。问题是：这个工具应该提交到哪些目录和列表，哪些问题会导致不被收录；我们附上了自己整理的提交目标及其规则表。以下数据来自那次运行的 REPORT.md（该文件留在作者机器上）：

| 模型（运行方式） | 用时 | 引用链接数 | 可打开 | 失效 |
|---|---|---|---|---|
| GPT-6.1 Sol（Codex CLI） | 16 分钟 | 50 | 40 | 0 |
| Qwen 3.8 Max（Qwen Code CLI）† | 26 分钟 | 14 | 7 | 0 |
| Grok 4.7（Grok Build CLI） | 7 分钟 | 21 | 17 | 0 |
| Gemini 3.8 Flash（Antigravity CLI） | 5 分钟 | 29 | 21 | 0 |
| Muse Spark 1.3（opencode，Go 套餐）† | 1 分钟 | 22 | 16 | 2 |
| MiMo v2.6 Pro（mimo CLI）† | 8 分钟 | 1 | 1 | 0 |
| MiMo v2.6 Flash（opencode） | 12 分钟 | 0 | — | — |

† 默认配置不会走的路线。*可打开*：工具检查时链接能打开；*失效*：返回 404；其余的已迁移、拦截了检查或无法检查。链接能打开，并不说明模型读过它。

- **我们自己的表漏掉了一条规则。** 表里说我们符合 awesome-claude-code 列表的收录条件。七个模型中有五个（GPT-6.1 Sol、Qwen、Grok、Gemini、MiMo Pro）指出了[它的 CONTRIBUTING.md](https://github.com/hesreallyhim/awesome-claude-code/blob/main/CONTRIBUTING.md) 靠后的一条规则：需要注册或付费的项目，只能凭社区采用度来推荐。
- **分歧被保留下来。** 现在就做一个 MCP 服务器吗？唯一没有引用任何链接的 MiMo Flash 说：做，做成一个薄封装，现在就开始。其余六个：现在不做。
- **被引用的不等于被读过的。** Gemini 引用了 29 个链接，工具只看到它打开了其中 2 个。Muse Spark 的两个失效链接其实是同一个真实的 GitHub Docs 页面，被引用了两次，路径中间一段被替换成了“...”。

七个模型并行工作：合计约 74 分钟的模型用时，实际只花了 26 分 31 秒，只比最慢的那个多 15 秒。默认评审团在你的 OpenRouter 密钥上最多为两个席位付费；其余都走你的订阅或免费路线（见下文），`--dry-run` 会在花钱之前把计划打印出来。

## 快速开始：账号和密钥

**不需要一开始就全部备齐：** 工具会用你机器上已有的通道运行，并明确告诉你跳过了什么、为什么。英文版的建议是从一个 OpenRouter 密钥加几个免费工具开始；下表按用途列出每一项：

| 你准备的 | 它带来的 | 费用（以各厂商页面为准） |
|---|---|---|
| [OpenRouter](https://openrouter.ai) 密钥 `OPENROUTER_API_KEY`（[怎么设置](INSTALL.md#openrouter--openrouter_api_key)） | 付费席位：标准档里的 Kimi K3、GLM 5.3，以及没有 Qwen Code CLI 时的 Qwen 3.8 Max；没有免费路线时的付费备用路线；只在点名时运行的 DeepSeek V4 Pro、Grok 4.20 Reasoning 等 | 按 token 付费；充值时 OpenRouter 收 5.5% 手续费 |
| [opencode](https://opencode.ai/docs) CLI：`npm install -g @opencode/cli` | 免费席位 MiMo v2.6 Flash（小米）和 GLM 5.3 Flash（Z.ai / 智谱），共用一份每日免费额度；有 [OpenCode Go](https://opencode.ai/docs/go) 套餐时，这两个再加上 Muse Ember 1.1、DeepSeek V4.1 Flash 和 Hy4（腾讯混元）都优先走套餐（DeepSeek 需要先在 OpenCode 控制台改一项设置，见英文 README） | 免费模型免费；Go 套餐每月 $10 |
| NVIDIA 密钥 `NVIDIA_NIM_API_KEY`（[怎么设置](INSTALL.md#nvidia--nvidia_nim_api_key)） | NVIDIA 官方接口上的免费席位：Nemotron 3.5 Super（自 1.133.0 起替代 Nemotron 3 Ultra）和 GLM 5.3 Flash；DeepSeek V4.1 Flash 已于 2026-11-16 被 NVIDIA 下线（HTTP 410） | 免费（约每分钟 40 次请求） |
| Antigravity CLI（`agy`），用 Google 账号登录，并**运行一次** `patch_agy_permissions.py`，否则回答是空的（[说明](INSTALL.md#antigravity-cli-gemini)） | Gemini 4 Neon（标准档的 Gemini 声音；1.129.0–1.130.1 期间经济档也用它；Google 已于 2026-11-30 从 Antigravity 下架 Gemini 3.8 Flash）；Gemini 4 Hydrogen、Gemini 4 Carbon 和 Gemini Helium 按名运行 | Gemini 4 需要 Google AI Pro 或 Ultra 订阅；你的账号不提供该模型时，这个声音不会启动，计划会写明 |
| Grok Build CLI，运行 `grok login`（[说明](INSTALL.md#grok-build-cli)） | 带实时网页搜索的 Grok 4.6 | xAI 账号或套餐 |
| Codex CLI，用 ChatGPT 账号登录（[说明](INSTALL.md#codex-cli)） | 标准档里的 GPT-6.1 Sol | ChatGPT 套餐 |
| [Qwen Code](https://github.com/QwenLM/qwen-code) CLI，设置里指定 `qwen3.8-max` | 标准档里的 Qwen 3.8 Max，走你自己的 Qwen 登录 | 你的 Qwen 套餐或 API 密钥 |
| 可选：带订阅的 Claude Code（[说明](INSTALL.md#claude-code-cli-claude-opus--off-by-default)） | 点名时运行 Claude Opus 4.7（“only opus 4.7”） | Claude 付费套餐 |
| 可选：Meta 密钥 `MODEL_API_KEY`（[说明](INSTALL.md#ember--model_api_key)） | 直接从 Meta 调用 Muse Ember 1.1 | 每 100 万 token：输入 $0.07 / 输出 $0.35（Standard 档） |

想知道自己机器上有什么：运行 `python doctor.py`。它列出找到的密钥和程序，但从不打印密钥本身：只显示有 / 没有以及长度。

🔴 **不要把密钥粘贴到和 AI 助手的对话里。** 自己在终端里设置；原因见[“安装”](#安装)。

## 怎么提问

在装了插件的 Claude Code 里（以及你按上文加了那一行指令的任何智能体里），用自然语言说就行。路由能识别的说法只有英文和俄文；用中文提问时，可以直接让助手使用下表右侧的参数。

| 你说 | 会运行什么 |
|---|---|
| **"second opinion"**（例如 "give me a second opinion on this file"） | **经济档评审团**（cheap，默认）：7 个模型（1.130.1 之后 Gemini 4 Neon 回到标准档） |
| "second opinion, CLI only" | 只运行经济档里的 CLI 智能体 |
| "standard panel" 或 "all models"（参数 `--panel standard`） | **标准档评审团**：12 个模型 = 经济档 + Gemini 4 Neon、GPT-6.1 Sol、Kimi K3、Qwen 3.8 Max、GLM 5.3 |
| "only codex"、"only qwen"、"only gpt 6.1 sol"（参数 `--only codex`） | 只运行点名的那一个 |
| "only codex 6.2 sol"、"only gpt 6.2 astra"、"only codex 6.3 astra max" | 用你的 Codex CLI 运行 GPT-6.2 Sol、GPT-6.2 Astra 或 GPT-6.3 Astra（OpenAI 最新模型，2026-12-11 发布；effort 从 low 到 max，不含 Ultra 和 Persistent，它们是模式而不是推理深度），和每次 Codex 调用一样使用 Standard 服务等级，计划里会写明。从 1.128.0 起，单独的 "astra" 不再指代任何模型（GPT-6、GPT-6.2 和 GPT-6.3 都有 Astra）：请写 "6.3 astra"、"6.2 astra" 或 "gpt-6 astra"。GPT-5.6 Sol 已于 2026-12-23 从 Codex 下架：点它的名字仍会排进计划并附说明；如果 Codex 在启动时拒绝它，这个声音改用你的默认 Codex 模型 |
| "only gemini 4 carbon"、"only opus 4.7"、"add deepseek v4 pro" | 只在点名时才运行的模型：单独运行（only）或加入经济档（add） |
| "don't use openrouter"（参数 `--skip openrouter`） | 除 OpenRouter 通道外的所有通道 |

在终端里用参数做同样的事：`--panel cheap`（默认）、`--panel standard`、`--only codex`、`--skip openrouter`。花钱之前可以先免费看计划：`python routing.py` 或 `--dry-run`。

## 评审团阵容（1.126.0）

每个席位就是一个模型。*运行于*：模型在哪个程序里工作——**CLI 智能体**指厂商提供、由你装在自己电脑上的智能体（opencode、Antigravity CLI、Grok Build、Codex CLI、Qwen Code、Muse Code、Claude Code），走你的订阅或免费额度，自己搜索网页、打开页面；**API 调用**是本工具用你的密钥调用厂商 API（OpenRouter、NVIDIA、Meta），页面由本工具打开，所以报告知道哪些页面真的被读过。路线不可用或失败时，有备用路线的席位会换下一条路线；付费的一步会在计划里标成 PAID。每个模型都以该路线接受的最高推理强度运行。

### 经济档（cheap，默认）：7 个模型

| 模型 | 运行于 | 付费方式 |
|---|---|---|
| Muse Ember 1.1（Meta） | opencode（Go 套餐） | Go 套餐；Meta 密钥；否则 OpenRouter（付费）。opencode 的免费副本（`ocember11free`）默认关闭，只在点名时运行 |
| MiMo v2.6 Flash（小米） | opencode | Go 套餐或免费；没有 opencode 时 OpenRouter（付费） |
| DeepSeek V4.1 Flash（深度求索） | opencode（Go 套餐） | Go 套餐；否则 OpenRouter（付费）；NVIDIA 免费副本自 1.133.0 起关闭（NVIDIA 已下线该模型） |
| GLM 5.3 Flash（Z.ai / 智谱） | opencode | Go 套餐或免费；NVIDIA 免费；否则 OpenRouter（付费） |
| Nemotron 3.5 Super（NVIDIA，自 1.133.0 起） | NVIDIA API；失败时 OpenRouter 免费副本 | 免费 |
| Hy4（腾讯混元） | opencode（Go 套餐） | Go 套餐；没有套餐时不运行 |
| Grok 4.6（xAI） | Grok Build CLI | xAI 账号或套餐 |

### 标准档（standard）：12 个模型 = 经济档 + 5 个

| 模型 | 运行于 | 付费方式 |
|---|---|---|
| GPT-6.1 Sol（OpenAI） | Codex CLI | ChatGPT 套餐，不额外付费 |
| Gemini 4 Neon（Google） | Antigravity CLI | Google AI Pro 或 Ultra 订阅 |
| Qwen 3.8 Max（阿里巴巴 / 通义千问） | Qwen Code CLI | 你的 Qwen 套餐；没有 CLI 时 OpenRouter（付费，每次约 $0.59） |
| Kimi K3（月之暗面） | OpenRouter | 付费，每次约 $1.38 |
| GLM 5.3（Z.ai / 智谱） | OpenRouter | 付费，每次约 $0.19 |

**只在点名时运行**（任何评审团都不会自动带上它们）：Grok 4.20 Reasoning、Muse Wonder、DeepSeek V4 Pro（装有 Qwen Code 且其设置声明了该模型时走 Alibaba Cloud Token Plan，否则走 OpenRouter，付费）、GLM 5.4（只走 Qwen Code 的 Token Plan）、GLM 5.3 FlashX Legal、Gemini 4 Hydrogen、Gemini 4 Carbon、Gemini Helium（2026-12-18 进入 Antigravity）、Claude Opus 4.7（走 Claude Code 的 claude.ai 订阅）以及 Gemini 3.8 Flash 的 OpenRouter 副本。默认关闭：MiMo v2.6 Pro、Claude Opus 4.6、Step 5 Preview。Google 于 2026-11-30 从 Antigravity 下架了 Gemini 4 Argon、Gemini 3.8 Flash、3.6 Flash 和 3.1 Pro，自 1.129.0 起它们的 agy 通道已删除。

价格、限额、备用路线和每个通道的细节都在英文 [README.md](README.md) 的“Panels”一节里。🔴 **不要从文档里数通道：** 数字由 `channels.json` 决定，几乎每周都在变；`python routing.py` 打印的才是当前清单，而且不花钱。

## 它解决什么问题

你让一个 AI 审查你的战略备忘录。它说这份备忘录很扎实，补充了三条支持它的观点，还引用了四个来源。

这个回答几乎毫无价值，原因有三，而大多数人从不检查：

1. **它天生倾向于同意你。** 备忘录是你写的，问题是你问的，模型会给出一个“看起来有帮助”的回答。让同一个模型去攻击这份备忘录，它会找出它刚才说并不存在的问题。
2. **一个模型只知道它知道的。** 它的上限由训练数据和所处环境的工具决定。昨天它不擅长的，今天依然不擅长，而回答里没有任何迹象告诉你哪部分不可靠。另一个用不同方式训练的模型，会提出第一个模型从没想到的东西。
3. **来源可能根本不存在。** 模型会生成“看起来对”的引用——真实的域名、合理的路径、像模像样的文件编号——指向从没打开过、有时根本不存在的页面。在本工具的一次实测运行中，一个模型给出了 11 个来源链接，**其中 3 个已失效**，而它的结论仍然是对的。这种组合最危险，因为随便读一遍发现不了。

## 它怎么做

- **不同的知识，不同的建议。** 不同厂商的模型用不同的数据训练、运行在不同的环境里。问“这个该怎么做”或“这段代码哪里有问题”，每个模型都会给出自己的答案，你得到的是几种方案，而不是同一个答案重复三遍。
- **一组相互独立的模型，同一份文档，同时运行。** 它们看不到彼此的回答，所以一致才有分量，分歧更有价值。
- **它把分歧摆在你面前。** 这才是这个产品的核心价值。两个模型说某个论断没问题、一个说它是致命的——这可能是你一周里能读到的最有用的东西。
- **它核对“证据”。** 每个模型引用的每个来源链接都会被打开，并报告为可打开 / 已迁移 / 失效。在支持的通道上，工具还会检查模型是否*真的打开过*它引用的页面，还是仅仅列了出来。
- **它能抓到悄悄拒答的模型。** 拒绝任务的模型依然会把回复格式写得很整齐，能通过所有“任务完成了吗”这类简单检查。这个工具能抓到它。
- **工具从不发送密码或密钥。** 含有密钥的说明文件或附件会被直接拒绝发送，没有任何绕过开关。CLI 智能体会自己打开你磁盘上的文件，它能读什么由它自己的规则决定（[SECURITY.md](SECURITY.md)，英文）。个人数据——证件号、社保号、邮箱、电话、出生日期——会被**发现、计数、用一行报告出来，然后照常发送**；`--warn-pii` 按类型和行号逐条列出，`--strict-pii` 把它变成硬性拦截。**姓名和街道地址在任何设置下都不会被检测。** 理由和实测数据见 `PRIVACY.md`。

## 适合谁

| 你是 | 你用它来 |
|---|---|
| **创始人 / CEO** | 在任何外部的人看到之前，给战略备忘录、董事会材料、投资人更新或定价决策做压力测试。 |
| **产品经理** | 审查需求文档（PRD）的漏洞，核实即将发布的竞品对比说法，检验上线计划的假设。 |
| **高管 / 运营** | 核实供应商方案或顾问报告里的说法；确认你依赖的法规依然有效、并且确实是别人告诉你的那样。 |
| **法务 / 合规** | 核实研究备忘录里的每条引用都指向真实存在、确实如此表述的文件。见下方的说明。 |
| **AI / 机器学习工程师** | 在同一个提示词上比较不同厂商模型的表现：谁的回答有真实来源，谁在编造引用。上线前先评估。 |
| **任何要写重要文档的人** | 在反对意见公开出现之前，先私下拿到它们。 |

### 给法务团队的说明

这是一个**研究核查**工具，不是提供建议的工具，这一区别是写进软件里的，而不只是写在说明上。它带有一个模式（`--system legal-research`），把任务还原成它本来的样子：为一份将由持证专业人士审阅的文件核查来源。输出中的任何内容都不是法律意见，模型被明确要求不对任何具名个人的情况发表意见。

正是这种表述让它*能用*：让模型“审查这份申请策略”，它们会以政策为由拒绝；让它们“对照引用的来源核实六条论断”，同样的模型会给出全部六条的正确引用。

## 一次运行是什么样子

把问题写进一个纯文本文件，运行一条命令。下面是 2026-10-05 一次运行的真实输出（已截短；那时 NVIDIA 还没有下线 Kimi K3，opencode 也还提供免费的 Muse Spark，所以当时的经济档是六个模型）。这次运行核查了关于 OpenRouter 和 NVIDIA 的五条论断，其中一条是我们故意写错的。

```
[agy38flash] OK  275.2s  model=Gemini 3.8 Flash [gemini-3.8-flash]
[grokbuild] OK  251.0s  model=Grok 4.7 [grok-4.7]
[nvkimik3] OK  666.6s  model=Kimi K3 (via Kimi Code CLI + NVIDIA free endpoint) [nvidia/moonshotai/kimi-k3]
[ocmimo26flashfree] PROBLEM  0.8s  model=MiMo v2.6 Flash Free (via opencode) [opencode/mimo-v2.6-flash-free]
    FAIL: EXIT 1: {"type":"error", ... "error":{"type":"provider.quota", ...
[ocspark13free] PROBLEM  1.1s  model=Muse Spark 1.3 Contributor Free (via opencode) [opencode/muse-spark-1.3-contributor-free]
    FAIL: EXIT 1: {"type":"error", ... "error":{"type":"provider.quota", ...
[ormimopro] OK  185.0s  model=MiMo v2.6 Pro (OpenRouter) [xiaomi/mimo-v2.6-pro]
4/6 channels returned a verified review.
cost reported BY THE VENDORS for this round: $0.0697 across 1 channel(s) (ormimopro $0.0697)
Citation existence check (no vendor cost; fetches the cited pages directly):
  [agy38flash] 6 cited, 6 probed  LIVE=6
  [grokbuild] 12 cited, 12 probed  LIVE=10  MOVED=1  UNKNOWN=1
  [nvkimik3] 9 cited, 9 probed  LIVE=6  MOVED=3
```

每一行写的是**模型**，而不只是通道名：“通道回答了”不是你能据以行动的事实，“Kimi K3 通过 NVIDIA 的免费服务器回答了”才是。免费的 opencode 模型这次碰到了免费服务的额度上限（`provider.quota`），运行结果如实说明了这一点，没有把空回答冒充成评审。工具会亲自打开每个被引用的页面来核对链接：已迁移的标为 MOVED，打不开的标为 UNKNOWN。

此外，每个模型都有一份完整报告文件，另有一份应当先读的 `HANDOFF.md` 摘要，出问题时还有一个诊断文件。`REPORT.md` 里有一张 **“Tokens per model”** 表：我们给每个模型发了多少、它写回了多少，旁边是厂商自己的计量。

## 最值得学的一个习惯

**在每一份送去评审的文档里，故意放一个你知道是错的论断。**

这不花任何成本。一个“确认”了你埋下的错误论断的模型，等于告诉了你它的其他确认值多少。在设计出这个测试的那次三通道评审中，三个模型都抓住了两条埋下的错误论断——这正是相信它们*确认过*的内容的唯一理由。后来更大的评审团也一直在驳回埋下的论断（1.46.0 的评审中 4 中 4，1.44.0 背后的十三通道评审中可读的 12 份回答 12 中 12，见 CHANGELOG.md），但一个数字只对产生它的那次运行有效。

## 费用

按我们 2026 年 9–10 月的运行：

- **经济档**——在订阅、套餐和免费路线上不会动用你 OpenRouter 密钥上的钱；只有这些路线在你机器上跑不了（例如没有 opencode 和 Meta 密钥时的 Muse Ember），或付费副本作为备用路线回答时，密钥上才花钱（我们实测单次调用费用从 $0.0003 到约 $0.013）；
- **标准档**——只用 OpenRouter 时每次约 $2.5（其中 Kimi K3 约 $1.38），另加订阅；
- **只用 CLI**——密钥上 $0，只用订阅。

每次运行结束时，工具都会打印这次的准确金额；`--dry-run` 在花钱之前打印计划。**不需要全都准备，也不该一开始就全都准备。** 缺一个密钥或一个 CLI 是正常情况，不是错误。

**有些通道便宜，是因为它们的数据条款。** 免费档（Nemotron、MiMo Flash 等的免费副本）上，厂商可能把提示词和回答用于训练或改进模型。Muse Ember 1.1 是 Standard 档，Meta 不会将其用于训练。这是一笔明码标价的交换，[PRIVACY.md](PRIVACY.md) 逐个点名了厂商，工具也会在花钱**之前**在计划里打印每个通道的数据政策——以打印出来的那一行为准。不希望某份文档被用于训练时，在那次运行中用 `--skip` 去掉这些通道（英文 README 的”What it costs, honestly”一节有完整清单）。

**不要在团队里共用一个 API 密钥。** 费用记在密钥主人名下，无法追溯是谁用的，吊销它会让所有人同时断线。一人一个密钥——这正是为什么它是你克隆到本地的仓库，而不是你要登录的服务。

## 安装

### 最快的方式：把仓库交给你的 AI 助手

把下面这段粘贴到 Claude Code（或任何能用终端的编程助手）里：

```
帮我安装这个工具：https://github.com/igorsaevets/ai-second-opinion
阅读它的 INSTALL.md 并照做。API 密钥我自己设置——
不要让我把密钥粘贴到这个对话里，也不要替我运行设置密钥的命令。
完成后运行 doctor.py，把输出给我看。
```

最后两句不是客气话，而是安全模型本身。替你设置密钥的助手必须先*拿到*密钥，而对话会被写入磁盘、在之后的上下文里重放，并且常常被存档。**出现在聊天记录里的密钥就是已泄露的密钥，必须轮换，删除记录没有用。** 工具就是围绕这一点构建的：它从不打印密钥，`doctor.py` 只报告有没有和长度，`orchestrate.py` 拒绝发送任何看起来像密钥的内容，即使你要求它发送。

### 或者自己动手

三种方式，详见 **[INSTALL.md](INSTALL.md)**（英文）。

**1 — 插件（最简单）。** 在 Claude Code 中：

```
/plugin marketplace add igorsaevets/ai-second-opinion
/plugin install model-orchestration@review-channels
```

**从 Codex 或 Antigravity 安装。** Codex 会把本仓库当作插件目录读取；Antigravity（其应用、IDE 和 `agy`
命令行共用同一个插件文件夹）可以按 URL 安装插件文件夹：

```
codex plugin marketplace add igorsaevets/ai-second-opinion
codex plugin add model-orchestration@review-channels
```

```
agy plugin install https://github.com/igorsaevets/ai-second-opinion/tree/main/plugins/model-orchestration
```

两种方式都会安装 `main` 上的当前版本；各自把文件放在哪里，见 [INSTALL.md](INSTALL.md)。

**2 — 安装脚本。** 下载仓库，然后：

```powershell
.\install.ps1        # Windows
./install.sh         # macOS / Linux
```

**3 — 直接复制文件。** 不需要 git、插件系统或安装程序。把这个文件夹：

```
plugins/model-orchestration/skills/model-orchestration/
```

复制到

```
Windows:        %USERPROFILE%\.claude\skills\model-orchestration\
macOS / Linux:  ~/.claude/skills/model-orchestration/
```

这就是全部安装。它是纯 Python，没有要装的依赖——不编译，不在后台运行，在你要求更新之前不会下载任何东西。

### 已经装过？更新只需一条命令

```
python ~/.claude/skills/model-orchestration/update_check.py --apply
```

在你已有的那份安装里运行它：它会在 GitHub 上找到最新版本，下载并校验，备份旧文件夹，迁移你的设置，打印两个版本之间的变化并运行检查（`--dry-run` 只显示这些而不做任何改动）。以插件方式安装的，也通过同一条命令经由 Claude Code 更新。你也不必记住它：工具每天检查一次新版本——在会话开始时和一次真实运行之后——有新版本时就打印这条命令。

**你自己的设置放在技能文件夹之外**，在 `~/.claude/model-orchestration.local.json`，正是为了让任何更新都碰不到它。每次运行都会打印这个文件的路径以及这个文件改动的每个值。

**然后，每台机器运行一次：**

```
python ~/.claude/skills/model-orchestration/doctor.py
```

它检查一切，用通俗的语言报告缺什么，并打印已经填好真实路径的运行命令。

## 出了问题

每次运行都会在输出目录里生成两个文件：

- **`run.log`**——发生的一切，边发生边写，所以即使崩溃也还在；
- **`diagnostics.json`**——结构化报告：装了什么、每个模型做了什么、哪里失败，以及每个问题的通俗原因和建议的修复办法。

**两者都会自动去掉密钥、令牌和形似个人数据的内容，你的主目录写成 `~`**，所以可以直接粘贴到和 AI 助手的对话里，让它修复问题。贴到公开的 bug 报告之前，看一眼你传入的文件路径（说明文件、`--out`、附件）：它们会被保留，因为修复需要它们。详见 **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)**（英文）。

## 添加模型

这个工具支持的每个模型都在一个 `channels.json` 注册表里：添加通道只需编辑这个文件，不用写新代码；你自己的添加放在上面说的本地设置文件里，任何更新都碰不到。最近的变化见 [CHANGELOG.md](CHANGELOG.md)；当前的通道清单是 `python routing.py`。

## 它不是什么

- **不是 ChatGPT，不是 Perplexity，不是单模型工具。** 它们给你的是单个模型的单个答案——快而有用，但有你看不见的盲区。这个工具给你几个互相看不到对方的模型的回答，外加对它们工作的机械审计。
- **不是事实数据库。** 它通过模型自己的搜索工具读取实时网页。它会出错，这正是它给你几个答案而不是一个的原因。
- **不能代替专家。** 它非常擅长找出专家应该看的地方。
- **不是“深度研究”模式。** 那是几家厂商单独计费的产品，普通订阅用不了。这里每个模型都以最大深度运行，并要求它们遵守来源纪律——形式相似，但有多个独立回答，还审计每一条引用。
- **不是基准测试或评测框架。** 基准测试拿已知答案衡量模型；而这里让模型处理*你的*问题，没有标准答案——它们之间的分歧会告诉你基准测试永远说不出的东西。
- **不是自动的。** 你仍然要读分歧、做决定。工具的工作是确保你做决定时，反对意见就摆在眼前。

## 常见问题

**为什么不直接问 ChatGPT / Claude / Gemini？**<br>
单个模型只有一套盲区，回答里也没有任何信号告诉你哪部分弱。一组相互独立的模型——每个都看不到其他模型的回答——会暴露出单个模型永远不会给你看的分歧。

**和 Perplexity 这类 AI 搜索有什么不同？**<br>
Perplexity 给你一个带来源的综合答案。这里给你几个独立的答案，指出它们在哪里互相矛盾，然后机械地检查每个模型引用的来源是否真的存在，以及（在通道能报告的地方）是否真的被打开过。

**能在 Cursor、Codex CLI、Gemini CLI、opencode 等工具里用吗？**<br>
能。它是没有依赖的纯 Python，任何能用终端的工具都能运行它；在 Claude Code 里还可以用一条命令把它装成插件，见[“安装”](#安装)。

**支持哪些国产大模型？**<br>
按 1.126.0 的阵容：经济档里有 MiMo v2.6 Flash（小米）、DeepSeek V4.1 Flash、GLM 5.3 Flash（Z.ai / 智谱）和 Hy4（腾讯混元）；标准档再加 Qwen 3.8 Max（通义千问，优先走 Qwen Code CLI）、Kimi K3（月之暗面）和 GLM 5.3；DeepSeek V4 Pro 在点名时运行。当前清单以 `python routing.py` 为准。

**一定要 OpenRouter 密钥吗？**<br>
不一定。CLI 智能体走你自己的订阅或免费额度，“CLI only”加上 `--no-fallback` 时，密钥上连一次付费请求都不会有。OpenRouter 用于付费席位和备用路线；没有它，工具会跳过这些席位并说明原因。

**贵吗？**<br>
不贵。经济档大多走订阅和免费路线；标准档只用 OpenRouter 时每次约 $2.5（我们 2026 年 9–10 月运行的中位数）。工具会在每次运行结束时打印准确金额，见[“费用”](#费用)。

**我的文档会被拿去训练吗？**<br>
取决于你启用的通道：免费档上，厂商可能用它训练模型（Muse Ember 1.1 是 Standard 档，不用于训练）。工具会在花钱之前，把每个通道的数据政策打印在计划里；不希望被训练的文档，用 `--skip` 去掉这些通道即可。工具本身没有服务器，不收集任何东西。

## 发现 bug？想要新功能？想合作？

| 你想做的事 | 去哪里 |
|---|---|
| **报告 bug** | [提交 issue](https://github.com/igorsaevets/ai-second-opinion/issues) 并附上 `diagnostics.json`——密钥、令牌和你的主目录已按设计清除；发布前看一眼你传入的文件路径 |
| **提功能需求或改进建议** | [提交 issue](https://github.com/igorsaevets/ai-second-opinion/issues) |
| **提问，或展示你用它做了什么** | [Discussions](https://github.com/igorsaevets/ai-second-opinion/discussions) |
| **报告安全问题** | [私下报告漏洞](https://github.com/igorsaevets/ai-second-opinion/security/advisories/new)——请*不要*先开公开 issue，见 [SECURITY.md](SECURITY.md) |
| **合作、咨询或任何商业事宜** | [LinkedIn](https://www.linkedin.com/in/igorsaevets/) · [Facebook](https://facebook.com/igorsaevets) · [GitHub](https://github.com/igorsaevets) |

维护者：**Igor Saevets**（[@igorsaevets](https://github.com/igorsaevets)），Los Angeles。

这个仓库里刻意**没有联系邮箱。** 公开仓库里的公开地址几天内就会被采集，而本仓库提交记录里的地址是 GitHub 的 no-reply 中转地址，背后根本没有邮件服务器——发到那里的邮件会悄无声息地消失。悄悄吞掉 bug 报告的渠道比没有渠道更糟，所以上面的链接才是真正的渠道。

## 许可证

MIT——见 [LICENSE](LICENSE)。可以商用、可以 fork、可以放进你自己的产品里。

---

*这个工具里的每一条规则，都源于某次真实运行中出过的问题。上文引用的数字都来自实际运行，而不是估算。细节和日期见 [TECHNICAL.md](TECHNICAL.md)（英文）。*
