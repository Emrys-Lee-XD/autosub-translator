# Autosub 多语言字幕工作台

将视频在本地用 Whisper 转写成字幕，再通过纯 API Key 接入 **Gemini** 或任意 **OpenAI 兼容 API**（内置 OpenAI、DeepSeek、通义千问 DashScope、OpenRouter、Ollama 快捷预设）完成翻译；也可以直接翻译已有 SRT。提供中文桌面界面、命令行、源/目标语言选择、双语或纯译文输出、断点恢复与 Turbo 批量流水线。

当前版本：**0.3.0**（纯 API 版，无需 Google Cloud 项目、Vertex AI 或 GCS 存储桶）。

> [!NOTE]
> - **旧版归档**：含 Google Cloud Speech / Vertex AI / GCS 的旧版本已冻结保留于 [`legacy/gcp-v0.2`](https://github.com/Emrys-Lee-XD/autosub-translator/tree/legacy/gcp-v0.2) 分支及 [`v0.2.0-beta.6`](https://github.com/Emrys-Lee-XD/autosub-translator/releases/tag/v0.2.0-beta.6) 标签，不再更新。
> - **Colab 云 GPU 版本**：若希望本机不装显卡/PyTorch，把识别与开源大模型（`Hy-MT3-7B`）翻译交给 Google Colab，可前往独立 CLI 项目 [Emrys-Lee-XD/autosub-colab-cli](https://github.com/Emrys-Lee-XD/autosub-colab-cli)。

## 安装与启动

推荐 Windows 10/11、64 位 Python 3.13（安装时启用 Tcl/Tk 与 Python Launcher）。CPU 可运行本地 Whisper，NVIDIA GPU 安装说明见 [安装指南](docs/INSTALLATION.md)。

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade "pip>=26.2.2,<27"
.\.venv\Scripts\python.exe -m pip install -r requirements-local.txt -c constraints-windows-py313.txt
Copy-Item config.json.example config.json
```

安装系统 FFmpeg 并确认 `ffmpeg -version`、`ffprobe -version` 可运行。双击 `start_gui.bat` 打开中文桌面界面：

1. 在 **01 选择素材** 选取单个视频、SRT 或文件夹。
2. 在 **02 基本设置** 选择翻译服务（`Gemini API Key` 或 `OpenAI 兼容 API`）、语言与输出格式；批量视频可勾选 **Turbo**（模型常驻 + 音频预取 + 并行翻译，详见 [Turbo 指南](docs/TURBO.md)）。
3. 在 **翻译 API** 页签填写 API Key 与模型；选择 OpenAI 兼容 API 时可直接使用**服务商预设**一键填入基础地址、推荐模型及环境变量名：
   - **OpenAI**：`https://api.openai.com/v1`（`OPENAI_API_KEY`）
   - **DeepSeek**：`https://api.deepseek.com/v1`（`DEEPSEEK_API_KEY`）
   - **通义千问 (DashScope)**：`https://dashscope.aliyuncs.com/compatible-mode/v1`（`DASHSCOPE_API_KEY`）
   - **OpenRouter**：`https://openrouter.ai/api/v1`（`OPENROUTER_API_KEY`）
   - **Ollama (本地无认证)**：`http://localhost:11434/v1`（Key 留空）
   - **自定义 OpenAI 兼容服务**：任意支持 `/chat/completions` 的服务地址。
4. 点击 **测试翻译** 发送一段固定公开句子验证连通性；**预演** 检查流程不产生费用；**开始生成** 执行任务。

### 不同任务需要什么依赖

| 任务 | 安装依赖 | 需要的配置 |
|---|---|---|
| Gemini API Key 翻译已有 SRT | `requirements-core.txt` | Gemini API Key（无需 FFmpeg / GCP） |
| OpenAI 兼容 API 翻译已有 SRT | `requirements-openai.txt` | API 基础地址、模型、对应 Key（Ollama 可留空） |
| 本地视频 Whisper 识别 + API 翻译 | `requirements-local.txt`（或 `requirements.txt`） | FFmpeg + 所选 API Key + Whisper 模型/设备 |

## 配置与迁移说明

- `config.json` 为本机明文配置，请勿提交或分享；CLI 默认读取它，可用 `--config other.json` 或 `--no_config` 覆盖。
- 旧版 `config.json` 中若残留空的 `project`/`bucket`/`credentials`/`location` 等字段会被自动忽略；若显式配置为 `stt_mode="cloud"` 或 `gemini_backend="vertex"`，程序会报错并提示切换至 `legacy/gcp-v0.2` 分支。
- 环境变量优先级：CLI 优先读取 `GEMINI_API_KEY` / `GOOGLE_API_KEY` 或 `custom_api_key_env`（默认 `AUTOSUB_API_KEY`）；GUI 当前填写的非空 Key 优先于继承变量。Gemini Key 与自定义服务 Key 严格隔离，日志自动对主流服务商 Key 进行 `[REDACTED]` 脱敏。
- 更多请求格式与缓存规则见 [自定义 API 指南](docs/CUSTOM_API.md)。

## 命令行示例

```powershell
# 预演 SRT 翻译（Gemini）
.\autosub.bat "examples\hello.en.srt" --source_language en --target_language zh-CN --dry_run

# 使用 DeepSeek / 任意 OpenAI 兼容 API 翻译 SRT
$env:DEEPSEEK_API_KEY="your-key"
.\autosub.bat "examples\hello.en.srt" --no_config `
  --translation_provider openai_compatible `
  --api_base_url https://api.deepseek.com/v1 `
  --custom_api_key_env DEEPSEEK_API_KEY `
  --model deepseek-chat --source_language en --target_language zh-CN

# 本地 Whisper + Turbo 批量处理视频文件夹
.\autosub.bat "D:\Videos" --source_language ja --target_language zh-CN --turbo --audio_prefetch 2
```

## 输出与恢复

- 原文：`sample.source.原语言.srt`；译文：`sample.目标语言.bilingual.srt` 或 `sample.目标语言.translated.srt`。
- 状态、日志和检查点保存在素材目录 `.autosub_state.json`、`.autosub_progress.jsonl`、`.autosub_checkpoints/`，中断重跑可自动续传。
- 支持 UTF-8、UTF-16（含 BOM / LE / BE）、GB18030 / GBK、Big5 编码 SRT 输入（可用 `--srt_encoding` 显式指定）。

## 开发与测试

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m compileall -q -x '[\\/]\.venv[\\/]' .
.\.venv\Scripts\python.exe scripts/check_ca_bundles.py
.\.venv\Scripts\python.exe scripts/release_audit.py
```

开源协议：[MIT](LICENSE) · 更新记录：[CHANGELOG](CHANGELOG.md) · 贡献指南：[CONTRIBUTING](CONTRIBUTING.md) · 安全说明：[SECURITY](SECURITY.md)
