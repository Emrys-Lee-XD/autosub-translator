# 安装指南

## Windows 基础环境

1. 安装 64 位 Python 3.13，并保留 Tcl/Tk、Python Launcher。可用 `py -3.13 -m tkinter` 验证界面组件。
2. 下载源码 ZIP 或克隆仓库，解压到可写目录，打开 PowerShell。
3. 执行 `py -3.13 -m venv .venv`。本文直接使用虚拟环境解释器，无需改变 PowerShell 执行策略。
4. 根据任务安装 `requirements-core.txt`、`requirements-openai.txt` 或 `requirements-local.txt`（默认推荐），例如：

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade "pip>=26.2.2,<27"
.\.venv\Scripts\python.exe -m pip install -r requirements-local.txt -c constraints-windows-py313.txt
```

5. 安装系统 FFmpeg，将包含 `ffmpeg.exe`、`ffprobe.exe` 的目录加入 PATH。重新打开终端，检查 `ffmpeg -version`、`ffprobe -version`。仅翻译 SRT 不需要它们。
6. 首次使用复制 `config.json.example` 为 `config.json`；填写 Key，双击 `start_gui.bat`。启动器优先使用本项目 `.venv`，然后使用 Python Launcher 或 PATH 中的 Python。

FFmpeg 来源与安装说明：[FFmpeg 官方下载页](https://ffmpeg.org/download.html)。

仅通过自定义 OpenAI 兼容 API 翻译 SRT 时可安装 `requirements-openai.txt`，无需 Google SDK 或 FFmpeg；完整视频流程仍使用 `requirements-local.txt`。GUI 与 CLI 的服务地址、独立 Key 和模型配置见 [自定义 API 指南](CUSTOM_API.md)。

## 更新已有虚拟环境

先下载新版源码并保留个人配置。在新版项目目录使用已有的 `.venv`，或按上方步骤新建 `.venv`，然后运行：

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade "pip>=26.2.2,<27"
.\.venv\Scripts\python.exe -m pip install --upgrade -r requirements-local.txt -c constraints-windows-py313.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe scripts\check_ca_bundles.py
```

仅翻译 SRT 时将依赖文件换成 `requirements-core.txt`（Gemini API Key）或 `requirements-openai.txt`（仅 OpenAI 兼容 API）。0.3.0 已移除 Google Cloud Speech / Vertex AI 及其依赖；如需旧版云端识别请切换至 `legacy/gcp-v0.2` 分支。

此版核心依赖要求 pyasn1 0.6.5 或更新的 0.6.x，以修复四条 ASN.1 解码资源耗尽公告；仅使用自定义 API 的最小 `requirements-openai.txt` 环境不依赖它。继续保留兼容 Google SDK 的 tenacity 9.1.4。

本地识别要求 `filelock>=4.3.2,<5`。翻译依赖要求 `httpx>=0.29.0,<1` 和 `certifi>=2026.11.20`。具体的 Windows／Python 3.13 版本见 [`constraints-windows-py313.txt`](../constraints-windows-py313.txt)。升级时使用新版约束文件并重新运行上述安装命令，才能更新已有虚拟环境。

`check_ca_bundles.py` 按 SHA-256 指纹拒绝受 eMudhra 事件影响的 `emSign ECC Root CA - G3`，保留未受影响的 emSign 根。它检查已安装的包内 CA 文件，不修改任何证书。代理或环境变量（如 `SSL_CERT_FILE`、`SSL_CERT_DIR`、`REQUESTS_CA_BUNDLE`、`PIP_CERT`、`GRPC_DEFAULT_SSL_ROOTS_FILE_PATH`）指定的信任来源，以及 Windows 系统证书库，需要由对应环境管理者另行更新；仅升级 certifi 不能覆盖它们。可用 `python scripts/check_ca_bundles.py --bundle PATH` 只读检查额外 PEM 文件。保持 TLS 验证开启，不使用 `verify=False` 或 `--trusted-host` 绕过证书问题。

## CPU 与 NVIDIA GPU

先使用 CPU 验证流程：`device=cpu`、`compute_type=int8`；短样例可用 `whisper_model=tiny`。选择 CPU，或设备设为自动且没有 CUDA 时，`float16` 会回退为 `int8`。

faster-whisper 的推理后端是 CTranslate2。GPU 所需 NVIDIA 运行库和版本兼容性按 [faster-whisper 官方说明](https://github.com/SYSTRAN/faster-whisper#gpu)安装，目前其说明列出 CUDA 12 的 cuBLAS 和 cuDNN 9。不同 CTranslate2 版本的要求可能不同，不能用安装 torch 代替这一步。GPU 初始化失败时先切回 CPU，核对驱动、运行库与 PATH。

首次识别会从模型服务下载所选模型；下载、网络和磁盘空间不足会导致首次任务失败。模型缓存通常位于 Hugging Face 缓存目录，不会放进发布包。`tiny` 适合验收流程，正式识别质量请根据素材选择更合适模型。

本地识别要求 `av>=18.1.1,<19`，安装依赖时会自动处理。PyAV 19 移除了 faster-whisper 1.2.1 正在使用的 `metadata_errors` 参数；请使用本项目依赖文件，避免单独升级到不兼容版本。[上游记录](https://github.com/PyAV-Org/PyAV/blob/main/CHANGELOG.rst)

## Gemini API Key

在 [Google AI Studio](https://aistudio.google.com/) 创建自己的 Key。Key 可以保存在本机 `config.json` 的 `api_key`，也可以在当前终端设置 `GEMINI_API_KEY`（或 `GOOGLE_API_KEY`）。不要把真实 Key 放进 Issues 或截图。

默认模型可在“翻译 API”的 `model` 字段修改。认证、配额、地区和模型权限报错时检查账户与具体错误；预演不会验证 Key。服务内容规则也可能导致模型拒绝翻译某些素材。

## 旧版 Cloud Speech 与 Vertex AI

0.3.0 起不再包含 Google Cloud Speech、GCS 或 Vertex AI 集成，项目完全采用纯 API Key + 本地 Whisper 架构。仍需旧版功能的用户请检出 `legacy/gcp-v0.2` 分支或下载 `v0.2.0-beta.6` 源码包（不再维护）。

## 常见问题

- 启动失败：在终端运行 `.\.venv\Scripts\python.exe gui.py` 查看错误；确认 Python 包与 Tcl/Tk 安装完整。
- FFmpeg 未找到：确认 PATH 后重新打开终端；SRT 翻译可独立测试。
- 字幕来源未知：程序会保留文件。确认可重建后用“备份后重做”；原文 SRT 也可以直接作为输入翻译。
- Key 报错：先核对所选后端、Key、模型权限和配额；不用把 Key 发给维护者。
- 长任务：设置适当翻译超时；失败后保持素材、配置和检查点不变，再次运行。
