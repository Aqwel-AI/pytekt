# Changelog

All notable changes to the PyTekt project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased (v0.2.2)

- Added binary Brier score and calibration-curve metrics.

## [0.2.1] - 2026-08-28

### Added — Autonomous Terminal Coding Agent (`pytekt agent`)
- **Terminal Coding Assistant (Claude Code / Antigravity CLI architecture)**:
  - Interactive shell session with full tool-calling loop: `read_file`, `write_file`, `edit_file`, `run_command`, `list_files`, `glob_search`, `grep_search`.
  - **Local Ollama Priority & Auto-Detection**: Probes `http://localhost:11434` on launch, detects installed local models, and operates completely offline with zero API keys or configuration needed.
  - **Zero-Emoji Clean Developer UI**: Replaced all emojis with standardized high-contrast text badges: `[CODE]`, `[TALK]`, `[ML]`, `[BOT]`, `[FIX]`, `[REVIEW]`, `[OK]`, `[ERR]`, `[!]`, `*`, `>`.
  - **Multi-Provider Support**: Seamless switching between Ollama, Anthropic, OpenAI, Google Gemini, DeepSeek, and NVIDIA NIM.
  - **Reversible Actions (`/undo`)**: `UndoManager` records pre-edit file states for instantaneous rollback.
  - **Smart Prompt Expansions**: Resolves `@file`, `@git`, `@diff`, and `@tests` directly in user prompts.
  - **Specialized Operating Modes**:
    - `[CODE]`: Workspace file manipulation and shell execution with safety prompts.
    - `[TALK]`: Conversational reasoning without file modifications.
    - `[ML]`: Automated tabular dataset profiling (`profile_dataset`) and baseline classifier training (`fit_baseline_classifier`).
    - `[BOT]`: Full-stack bot scaffolding (`scaffold_bot_project`) for Telegram, Discord, and Slack.
    - `[FIX]`: Autonomous self-healing debugger parsing pytest failures and iteratively fixing code.
    - `[REVIEW]`: Git diff code review and secret auditing.

### Added — High-Performance Native Bots Framework (`pytekt.bots`)
- **Native C++ Engine (`_pytekt_bots_core` / `_native_core`)**:
  - **`StreamPacer`**: High-frequency streaming message editor with adaptive pacing, semantic boundary flushing, and platform 429 rate limit backoff.
  - **`Dispatcher`**: Compiled Trie routing, prefix matching, and universal event parsing.
  - **`RateLimiter`**: Token-bucket flood control with user/chat/global limits and HTTP 429 tracking.
  - **`FSM` & `Cache`**: High-speed in-process finite state machine and TTL key-value session cache.
  - **`AntiSpam` & `Metrics`**: Duplicate message hashing, Bloom filter detection, and Prometheus metrics exporter.
  - **`_core_fallback.py`**: 100% pure-Python fallback for environments without C++ compiler.
- **Platform Adapters**:
  - **`SlackBot`**: Native Slack adapter supporting Events API, URL verification challenge, Slash commands, interactive block actions, and HMAC-SHA256 signature verification.
  - **`TelegramBot`** & **`DiscordBot`**: Full gateway/polling/webhook adapters with typing indicators and reply editing.
- **Ecosystem**:
  - Declarative UI components: `Keyboard`, `Button`, `Card`, `Modal`, `Wizard`.
  - Persistence: `BotDB` SQLite backend with conversation and state history.
  - Testing: `BotTestClient` for synchronous and asynchronous in-memory bot testing.

### Added — ML Metrics and Dataset Splitting
- **`pytekt.metrics`**:
  - `roc_curve`, `precision_recall_curve`, and `average_precision_score`.
  - Safe trapezoidal integration (`_trapz`) ensuring cross-compatibility across NumPy 1.x and 2.x.
- **`pytekt.data`**:
  - Enhanced `train_test_split` supporting multiple synchronous arrays (e.g. `X, y`), preserving NumPy arrays, and supporting `test_size` and `random_state` aliases.

### Fixed & Infrastructure
- Added installation and upgrade instructions, including pinned 0.2.1 and full-stack commands, and a maintainer release guide.
- Included Plotly in `[full]` and native bot C++ headers in the source distribution.
- Added packaging CI that builds a wheel from the source distribution, checks metadata, and smoke-tests the installed package outside the checkout.
- Corrected README descriptions of coding-agent availability and wheel-install welcome behavior.
- Added missing `<vector>` include in `pytekt/bots/_core/ratelimiter.hpp` and `.cpp` for GCC/Linux compilation compatibility.
- Fixed f-string backslash syntax in `pytekt/agent/tui.py` for Python 3.10 compatibility.
- Fixed CI build failure in Python 3.12 by installing `setuptools` and `wheel` before invoking `setup.py build_ext`.
- Added comprehensive `.gitignore` rules for secret markdown files, credentials, local tasks, and roadmap documents.
- 100% pass rate across all 407 unit and integration tests.


## [0.2.0] - 2026-07-22

### Added — R language support
- **`r_pytekt`** — Native R bindings for Pytekt's high-performance C++ numerical core via **Rcpp** (R ≥ 4.0). Includes fast 1D reductions (`pytekt_sum`, `pytekt_mean`, `pytekt_variance`, `pytekt_norm2`), dot product, rolling mean, prefix sum, and matrix multiplication. Install via `devtools::install_github("aqwel/pytekt", subdir = "r_pytekt")`. See [`r_pytekt/README.md`](r_pytekt/README.md).

### Added — Research library expansion
- **`pytekt.physics`** — Classical physics toolkit (mechanics, kinematics, thermo, EM, optics, relativity, integrators, NL query); CLI `pytekt physics`; optional C++ path; web dashboard.
- **`pytekt.universe`** — Astronomy (coordinates, observing, orbits, cosmology, catalogs); CLI `pytekt universe`; C++ path; web dashboard.
- **`pytekt.vision`** — Classic computer vision on NumPy arrays (I/O, transforms, color, filters, draw, metrics, OpenCV ops); CLI `pytekt vision`; extra `[vision]` (Pillow + opencv-python-headless).
- **`pytekt.cache`** — Caching with TTL: `MemoryCache`, `DiskCache`, `LLMCache`, `@cached`.
- **`pytekt.data`** — CSV/JSON/JSONL loaders, splits, text augmentation, schema validation (restored after 0.1.9 remove).
- **`pytekt.datasets`** — Built-in benchmarks + generators + file I/O (restored).
- **`pytekt.tokenizer`** — `BPETokenizer`, `WordPieceTokenizer`, `Vocabulary`.
- **`pytekt.pipeline`** — Step-based pipelines with retry / fallback / timing.
- **`pytekt.store`** — SQLite key-value, persistent vector store, chat history.
- **`pytekt.tracker`** — Experiment tracking (`Tracker` / `Run`, compare runs).
- **`pytekt.llm_eval`** — Similarity, faithfulness, toxicity/PII checks, cost tracking.
- **`pytekt.structures`** — Trie, Bloom filter, LRU, heaps, Union-Find.
- **`pytekt.serve`** — FastAPI `/chat`, `/rag`, `/health` (`[serve]`).
- **Core ML** — `preprocessing`, `models`, `metrics`, `hyperopt` (NumPy-first).
- **`pytekt.ui` / Hub** — `pytekt start`, HTML reports, optional Gradio/Streamlit.
- **`pytekt.db`** — Unified SQLite + optional MySQL/Postgres/Mongo/Redis (`[db]`).
- **`pytekt.experiments`** — `Experiment`, `BenchmarkSuite`, `pytekt benchmark`, `pytekt doctor`.
- **`pytekt.usage`** — Token & cost dashboard (`pytekt usage`).
- **Install splash** — PYTEKT logo animation via `pytekt welcome` and once after install/upgrade.

### Added — New extras
- `[serve]`, `[db]`, `[universe]`, `[physics]`, `[vision]`, `[ui]`, `[monitor]`, and related groups; `[full]` includes vision OpenCV stack.

### Not available in 0.2.0
- **Terminal coding agent** (`pytekt agent`, browser UI, IDE bridge) — **not available**; source under `archived/pytekt_agent/` (local only).
- **`pytekt.agents`** ReAct / Planning / MultiAgent framework — not imported in this package version.
- **`pytekt api` / `pytekt auth`** — **not available**.

### Fixed
- Missing `matrix_transpose`, `matrix_multiply`, `z_score_normalization`, `min_max_scaling` in `pytekt.algorithms.arrays`.
- `a_star` and `pagerank` import name mismatches in `pytekt.algorithms.__init__`.

## [0.1.9] - 2026-03-29

### Added
- **`pytekt.tools`** — OpenAI-style tool schemas, `ToolRegistry`, `run_tool_loop`, HTTP retry helper, token bucket, optional `tiktoken` estimates (`pip install pytekt[tools]`).
- **`pytekt.rag`** — Text chunking, `MemoryVectorStore`, optional `FaissVectorStore`, `SimpleRAGIndex` pipeline (`[rag]` extra).
- **Providers** — `complete_turn` / `AssistantTurn` / `NormalizedToolCall` for OpenAI and OpenAI-compatible APIs; `complete_turn` stubs on Anthropic/Gemini with clear `NotImplementedError`.
- **`pytekt.config`**, **`pytekt.env`** — TOML/YAML config merge with env overrides, `.env` parsing.
- **`pytekt.benchmarks`** — Timing helpers. Offline tool-loop testing uses **`pytekt.tools.FakeToolProvider`** (former checkpoint sidecars use stdlib JSON in `save_checkpoint_sidecar_meta`).
- **Graph algorithms** — `dijkstra`, `connected_components`, `shortest_path_unweighted` in `pytekt.algorithms.graphs`.
- **Visualization** — `plot_3d_scatter`, `plot_3d_surface`, `save_figures_pdf`, `figures_to_html_img_tags`.
- **Former** — `save_checkpoint_sidecar_meta` for JSON metadata next to `.npz` checkpoints.
- **Optional extras** in `pyproject.toml` / `setup.py`: `[tools]`, `[rag]`, `[config]`; `[full]` extended with tiktoken, tomli (Python 3.8–3.10), PyYAML.

### Removed (package trim)
- Top-level **`pytekt.datasets`** and **`pytekt.dataframe`** — use **`pytekt.io`**, the stdlib, or **pandas** directly; transformer text pipelines remain under **`pytekt.former.datasets`**.

## [0.1.8] - 2025-02-22

### Changed
- Project metadata: authors, maintainers, Documentation URL (https://aqwelai.xyz/#/docs), Homepage (https://aqwelai.xyz)
- pyproject.toml: license, classifiers (Python 3.13, Science/Research, Apache-2.0), optional dependency versions

## [0.1.7] - 2025-01-20

### REVOLUTIONARY UPDATE - Complete AI Research Library

#### Added
- **Complete Mathematics Library** - 71+ mathematical functions for AI/ML research
  - Linear algebra operations (matrices, eigenvalues, SVD, determinants)
  - Advanced statistics (correlation, regression, probability distributions)
  - Machine learning utilities (activation functions, loss functions, distance metrics)
  - Signal processing (FFT, convolution, filtering)
  - Data science pipeline tools (normalization, scaling, preprocessing)

- **AI Research Capabilities**
  - Text embeddings with sentence transformers integration
  - Vector similarity operations and semantic search
  - 11+ specialized AI prompt templates for research
  - Advanced code complexity analysis and quality assessment
  - Comprehensive model evaluation metrics

- **Professional Documentation System**
  - Automated PDF generation for research papers
  - Complete API documentation with 175+ functions
  - User guides with examples and tutorials
  - Professional formatting with academic standards

- **Enhanced Development Tools**
  - Advanced file management with professional operations
  - Enhanced code parser supporting 30+ programming languages
  - Real-time monitoring with intelligent change detection
  - Git integration and version control utilities

#### Changed
- **Branding Update**: LinkAI → Aqwel AI
- **Package Name**: linkai-pytekt → pytekt
- **Focus**: General utilities → AI research library
- **Target Audience**: Developers → AI researchers and developers
- **URLs**: linkaiapps.com → aqwelai.com

#### Enhanced
- **Code Analysis Module** - Advanced complexity metrics and code smell detection
- **Evaluation Module** - Complete ML evaluation suite with classification and regression metrics
- **Embedding Module** - Professional text vectorization with fallback systems
- **Prompt Module** - Comprehensive prompt engineering templates and utilities

#### Technical Improvements
- Added comprehensive error handling across all modules
- Implemented proper type hints throughout the codebase
- Enhanced documentation with detailed examples and use cases
- Added optional dependency management for different use cases
- Improved performance and memory efficiency

### Quality Metrics
- **96/100 Quality Score** - Production-ready code
- **175+ Functions** across 13 core modules
- **100% Documentation Coverage** with automated generation
- **Complete Test Coverage** for critical functions

---

## [0.1.6] - 2024-12-15

### Added
- Enhanced file management with improved upload and organization
- Better multi-language code parser with syntax error support
- Real-time file change monitoring for auto-refresh
- Code snippet extraction for reuse and documentation
- Extended CLI support with new commands
- Comprehensive language detection for 30+ programming languages
- Enhanced security scanning with pattern detection
- Advanced text intelligence and analysis capabilities

### Changed
- Improved performance across all modules
- Better error handling and user feedback
- Enhanced documentation and examples

---

## [0.1.5] - 2024-11-20

### Added
- Initial file management utilities
- Basic code parsing functionality
- Text processing and analysis tools
- CLI interface foundation

### Changed
- Core architecture improvements
- Better module organization

---

## [0.1.0] - 2024-10-01

### Added
- Initial release of LinkAI-PyTekt
- Basic utility functions
- Text processing capabilities
- File management tools
- Code parsing foundation

---

## Upcoming Features

The PyTekt library continues to evolve based on user feedback and research community needs. We're committed to maintaining the highest standards of code quality, documentation, and user experience.

### Contributing

We welcome contributions from the AI research community! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details on how to get involved.

### Support

For questions, issues, or feature requests:
- Visit: https://aqwelai.xyz/
- Issues: https://github.com/Aqwel-AI/pytekt/issues

---

**Author:** Aksel Aghajanyan · **Developed by:** Aqwel AI Team — pioneering the future of AI research tools.
