<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/profile-hero-mobile.svg">
    <img src="assets/profile-hero.svg" alt="0xfunboy, founder of AIRewardrop. From agents to silicon. Agent harnesses, inference and hardware." width="100%">
  </picture>
</p>

<p align="center">
  <a href="#user-content-selected-work">Selected work</a> ·
  <a href="#user-content-inference--hardware">Inference &amp; hardware</a> ·
  <a href="#user-content-agents--embodiment">Agents &amp; embodiment</a> ·
  <a href="#user-content-how-i-work">How I work</a> ·
  <a href="#user-content-github-in-numbers">GitHub activity</a>
</p>

I'm **funboy**, founder of **[AIRewardrop](https://airewardrop.xyz)** and an independent AI systems builder. I build tools for coding agents and run local models on AMD and NVIDIA hardware. I also build 3D interfaces where agents can speak, remember people and host a live broadcast.

I started with gaming, retrogaming and hands-on hardware. I went on to run IT and telecom businesses, managing networks, servers, security and customer operations. From on-chain automation to coding agents, one question keeps coming up. **If a connection drops halfway through an action, how do I know what happened?**

## Selected work

### [YED1Z Control Room](https://github.com/0xfunboy/yed1z)

In my **coding agent harness**, you choose the server that holds the files independently of the model that answers. You can switch from a cloud model to a local one mid-conversation and keep the workspace, approvals and tool results across the web app and VS Code.

The runner keeps a receipt for each operation. If the connection drops after dispatch, it can mark the outcome `uncertain` and block a duplicate action until someone checks what ran.

[Architecture](https://github.com/0xfunboy/yed1z/blob/main/docs/ARCHITETTURA.md) · [Action tests](https://github.com/0xfunboy/yed1z/blob/main/tests/action-kernel.test.ts) · [SQLite journal](https://github.com/0xfunboy/yed1z/blob/main/src/execution/runner-journal.ts) · [Release evidence](https://github.com/0xfunboy/yed1z/blob/main/release/README.md)

**[AXENRA](https://github.com/0xfunboy/AXENRA) · Go & WebAssembly**<br>
A workbench for ChatGPT, isolated browser tasks and authorized local or SSH workspaces. In this evaluation build, [restart tests](https://github.com/0xfunboy/AXENRA/blob/main/internal/taskboard/store_test.go) check that an interrupted browser action stays unconfirmed instead of running twice.

**[Local LLM Autopilot](https://github.com/0xfunboy/llama.cpp-model-select) · C++ & llama.cpp**<br>
My fork checks whether a GGUF model fits, benchmarks CUDA and Vulkan workers, then tests task quality. A preset needs [measured evidence](https://github.com/0xfunboy/llama.cpp-model-select/blob/master/docs/local-llm-autopilot.md) before the system can apply it automatically.

**[KernAid](https://github.com/0xfunboy/KernAid) · Rust & Linux**<br>
Desktop, bootable rescue and fleet diagnostics. The [stable preview](https://github.com/0xfunboy/KernAid/blob/main/docs/CURRENT_STATUS.md) collects read-only snapshots, runs offline rules and exports auditable reports. Repair experiments use disposable fixtures.

**[AIR3 Live](https://github.com/0xfunboy/air3live) · WebGL & FFmpeg**<br>
A virtual broadcast studio with a 3D presenter, lip sync, live market graphics and agent-controlled cameras. Before a stream starts, the [encoder selector](https://github.com/0xfunboy/air3live/blob/main/studio-broadcast/src/encoder.mjs) tries an actual H.264 encode.

**[VEIL](https://github.com/0xfunboy/veil) · TypeScript & WebSockets**<br>
A multiplayer mystery in the browser. I brought AIR³ avatars and [social memory from GoonersBot](https://github.com/0xfunboy/veil/blob/main/docs/CORTEX_EXTRACTION.md) into a game where each character remembers each player separately. The alpha runs with or without a model server.

## Inference & hardware

### Dual Strix Halo

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/inference-lab-mobile.svg">
    <img src="assets/inference-lab.svg" alt="Dual Strix Halo lab: two GMKtec EVO-X3 systems, each with Ryzen AI Max+ 395, Radeon 8060S and 128 GB unified memory, connected over USB4. 256 GB installed across two separate nodes." width="100%">
  </picture>
</p>

**[HaloClu](https://github.com/0xfunboy/StrixHaloClusterGLM)** was my starting point for local chat and Pi coding workspaces. Its Go gateway brought together protected edits, independent verification, model downloads and telemetry. I now work on the agent harness in **[YED1Z](https://github.com/0xfunboy/yed1z)**. HaloClu remains my [GLM reference deployment](https://github.com/0xfunboy/StrixHaloClusterGLM/blob/main/docs/REFERENCE_DEPLOYMENT.md) for hybrid W4, two-way tensor parallelism, RCCL Socket over USB4 and DFlash2 speculative decoding. [Qualification record](https://github.com/0xfunboy/StrixHaloClusterGLM/blob/main/QUALIFICATION.md)

### aireward-llm · dual RTX 3090

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/aireward-llm-mobile.svg">
    <img src="assets/aireward-llm.svg" alt="aireward-llm workstation: two NVIDIA GeForce RTX 3090 GPUs with 24 GB GDDR6X each, Intel Core i5-13500, 128 GB system RAM and 2 TB NVMe storage. The research goal is a hybrid cluster with both Strix Halo nodes." width="100%">
  </picture>
</p>

I built **aireward-llm** with two [24 GB RTX 3090s](https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3090-3090ti/). One runs on a PCIe x16 link, the other on x4. In [my fork of antirez's ds4](https://github.com/0xfunboy/ds4-multicuda), the first GPU runs the main graph while the second handles routed experts. The [hybrid path](https://github.com/0xfunboy/ds4-multicuda/blob/main/docs/cuda-multigpu.md) also lets me split expert work between CUDA and an AVX2 CPU.

**One model, two deployments.** For DeepSeek V4.1 Flash I integrated [KireiStudios' HIP runtime on two Strix Halo nodes](https://github.com/0xfunboy/StrixHaloClusterDS41Kirei) and [Strata on a single RTX 3090](https://github.com/0xfunboy/KireiStrataDS41-CUDA3090). On AMD I work on coordination between nodes. On NVIDIA I work on moving experts from host memory over PCIe.

<details>
<summary><b>Lab notes</b> · When speculative decoding slowed things down</summary>

On one RTX 3090, I compared two runs of Qwen3.8 Flash Next (UD-IQ3_XXS) with `n_cpu_moe=30`. The prose reasoning workload had 125 input tokens and 512 output tokens in both runs.

| Run | Prefill | Decode | Wall time |
| --- | ---: | ---: | ---: |
| 03 · Baseline | 72.2 tok/s | 32.8 tok/s | 16.85 s |
| 04 · N-gram drafting | 74.4 tok/s | 29.3 tok/s | 18.69 s |

Prefill improved, but the full response took **1.84 seconds longer**. I keep both runs so I can check the trade-off again when the workload changes.

[Raw measurements and settings](https://github.com/0xfunboy/Cuda38flash39/blob/64088d241e75ca422ddd283edf5da5deec1b3efd/benchmarks/benchmark_history.json#L57-L101) · [DS41 experiments](https://github.com/0xfunboy/StrixHaloClusterDS41) · [DS41 model profile](https://github.com/0xfunboy/StrixHaloClusterDS41/blob/main/model-profile.json) · [MiMo quality evaluation](https://github.com/0xfunboy/StrixHaloMimo26/blob/mimo26/main/docs/mimo26/quality-holdout-002/REPORT.md)

</details>

### Toward a hybrid NVIDIA + AMD cluster

My next question is when to route a request to an independent worker and when to split a model across machines. I'm exploring both approaches, including [ggml RPC and replicas](https://github.com/0xfunboy/llama.cpp-model-select/blob/master/docs/strix-halo-cluster.md), for the two AMD nodes and the NVIDIA workstation. The mixed cluster is still a research goal.

## Agents & embodiment

I build **AIR³** at AIRewardrop for people who follow markets and trade on-chain. In [airifica-web](https://github.com/0xfunboy/airifica-web), people speak to a real-time VRM avatar through a wallet-authenticated session. The [ElizaOS bridge](https://github.com/0xfunboy/client-airifica) connects the conversation to market data, trading workflows and [Telegram](https://github.com/0xfunboy/client-telegram-airifica).

- **Voice and motion.** [Eliza2Face](https://github.com/0xfunboy/Eliza2Face) turns local speech synthesis into avatar-ready audio. My [Unreal Engine SDK fork](https://github.com/0xfunboy/AIR3-ElizaOS-UnrealE55-SDK) explores perception and in-world actions.
- **Memory.** [GoonersBot](https://github.com/0xfunboy/GoonersBot) remembers group conversations with links back to their sources. It combines voice, vision and research tools. In [VEIL's Cortex](https://github.com/0xfunboy/veil/blob/main/packages/cortex/src/index.mjs), a character's lasting relationship with a player is separate from the mood of the last exchange.
- **Physical signals.** [Somatic / SomaBridge](https://github.com/0xfunboy/Somatic) is a research prototype. I stream Linux telemetry to a browser and explore [projecting sensor readings into model embeddings](https://github.com/0xfunboy/Somatic/blob/main/src/llm_bridge.cpp) with LibTorch.

<details>
<summary><b>More integrations</b> · Developer tools, platforms and on-chain data</summary>

- **Developer tools.** My [VSPiLink](https://github.com/0xfunboy/VSPiLink) extensions add a VS Code dashboard, guided MCP and OAuth setup, hosting controls and supervised Pi agents to [PiLink](https://github.com/0xfunboy/VSPiLink/blob/master/docs/UPSTREAM_LINEAGE.md). [Svolo](https://github.com/0xfunboy/svolo) lets a person and an agent take turns in the same browser.
- **Model routing.** [GemRouter](https://github.com/0xfunboy/GemRouterFE) manages app permissions, quota tracking and fallback across permitted routes. It supports Gemini, NVIDIA NIM, Codex and Ollama, including local embeddings and vision, with a dashboard and selected OpenAI-compatible endpoints.
- **Publishing.** I build ElizaOS clients for [Twitch](https://github.com/0xfunboy/client-twitch), [Reddit](https://github.com/0xfunboy/client-reddit) and [Farcaster](https://github.com/0xfunboy/client-farcaster). [AIR3 Social Studio](https://github.com/0xfunboy/air3-social-studio) gives editors a review step before publication.
- **Market data.** [AIRapiserv](https://github.com/0xfunboy/AIRapiserv) normalizes market data from multiple providers. [AIRTrack](https://github.com/0xfunboy/AIRTrack) tracks positions and profit or loss in real time. [RIP2ETF](https://github.com/0xfunboy/RIP2ETF) builds structured ETF comparisons, [BINHACK](https://github.com/0xfunboy/binhack) tracks on-chain flows with integer accounting and [ZordBOT](https://github.com/0xfunboy/ZordBOT) coordinates Zcash Ordinal minting.

</details>

## How I work

I like tests that force a system to show how it makes a decision. In VEIL, for example, I give every sentence the same embedding. Even when all the memories look equally relevant, the character should only recall what the right player shared in the right room.

**[Read the engineering notes](ENGINEERING.md)** · Four failure cases from YED1Z, AXENRA, AIR3 Live and VEIL.

| Area | Tools I use |
| :--- | :--- |
| Agents & developer workflows | TypeScript · Node.js · Pi · MCP · ElizaOS · VS Code · Playwright |
| Inference & systems | Go · Python · C/C++ · Rust · PyTorch / LibTorch · ROCm · CUDA · GGUF |
| Products & interfaces | Vue · React · WebAssembly · Three.js · WebGL · Telegram · Unreal Engine · TTS / STT · FFmpeg |
| Infrastructure & data | Linux · systemd · networking · USB4 · Cloudflare · SQLite · MongoDB · PostgreSQL |

<p align="center">
  <img src="assets/stack.svg" alt="Technology stack: TypeScript, Go, Rust, Python, C++, Node.js, Vue, React, PyTorch, Linux, Bash, Git, MongoDB, PostgreSQL, Unreal Engine and Cloudflare" width="640">
</p>

## GitHub in numbers

The repository and language cards cover public, non-fork projects. GitHub counts code in bytes. The [daily workflow](.github/workflows/snake.yml) also refreshes my [public activity charts](scripts/README.md).

<p align="center">
  <img src="https://raw.githubusercontent.com/0xfunboy/0xfunboy/output/stats.svg" alt="GitHub statistics for my public repositories, refreshed daily" width="400">
  <img src="https://raw.githubusercontent.com/0xfunboy/0xfunboy/output/toplangs.svg" alt="Language composition by code bytes across my public repositories, excluding forks" width="400">
</p>

## Consistency & activity

<p align="center">
  <img src="https://raw.githubusercontent.com/0xfunboy/0xfunboy/output/streak.svg" alt="Contribution streaks and total contributions from my public GitHub profile calendar" width="700">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/0xfunboy/0xfunboy/output/activity.svg" alt="Daily GitHub contributions over the last 90 days" width="100%">
</p>

## Contribution snake

A nod to my retrogaming roots, tracing the contribution calendar one square at a time.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/0xfunboy/0xfunboy/output/github-snake-dark.svg">
    <img src="https://raw.githubusercontent.com/0xfunboy/0xfunboy/output/github-snake.svg" alt="Snake animation tracing my GitHub contribution graph" width="100%">
  </picture>
</p>

---

<p align="center">
  <b>Building useful intelligence, from the interface to the machine.</b><br>
  Interested in local AI, agent tooling, inference infrastructure or embodied interfaces?<br>
  <a href="https://airewardrop.xyz">AIRewardrop</a> ·
  <a href="https://x.com/funB0Tnft">X / @funB0Tnft</a> ·
  <a href="https://t.me/funboynft">Telegram</a> ·
  <a href="https://github.com/0xfunboy?tab=repositories">Explore all repositories</a>
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=0xfunboy&amp;style=flat-square&amp;color=fb923c&amp;label=PROFILE+VIEWS" alt="GitHub profile view counter">
</p>

<p align="center"><sub>Original profile content · <a href="LICENSE.md">0xfunboy Non-Commercial License</a> · <a href="LICENSING.md">Scope and attribution</a></sub></p>
