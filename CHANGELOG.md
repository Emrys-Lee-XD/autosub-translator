# 更新记录

## 0.3.0 — 2026-12-20

- **切换为纯 API Key 架构**：移除 Google Cloud Speech、GCS 存储桶上传与 Vertex AI 支持（旧版完整冻结保留于 `legacy/gcp-v0.2` 分支及 `v0.2.0-beta.6` 标签，不再更新）。
- **新增 OpenAI 兼容服务商快捷预设**：GUI“翻译 API”页签新增“服务商预设”并置入“翻译模型”，内置 OpenAI、DeepSeek、通义千问（DashScope）、OpenRouter、Ollama（本地无认证）及自定义服务一键填充。
- **精简依赖与配置**：移除 `requirements-cloud.txt`、`tests/test_google_dependencies.py` 以及 `constraints-windows-py313.txt` 中的 Cloud/gRPC 锁定项；`config.json` 移除 GCP/Vertex 字段，并自动兼容忽略旧版残留空字段。
- **增强安全脱敏**：日志脱敏自动覆盖 `DEEPSEEK_API_KEY`、`DASHSCOPE_API_KEY`、`OPENROUTER_API_KEY` 与 `OPENAI_API_KEY` 等常用变量。
- **Turbo 全面可用**：取消云端识别限制，所有视频批处理任务均可直接启用本地 Whisper Turbo 流水线。

## 0.2.0-beta.6 — 2026-11-11

- 支持 SRT 的点号毫秒及更多字幕编码，编码有歧义时提示选择；GUI 和 CLI 均可显式指定编码，并保留原始字幕。
- 增加可编辑的翻译模型、Whisper 模型及计算精度建议，包括 `large-v3-turbo`；没有 CUDA 时自动选择 CPU 的 `float16` 回退为 `int8`。
- 增加界面手册入口，修复加载配置后模型建议未及时刷新的问题；更新 Gemini 推荐模型，保留自定义模型输入。
- Windows 锁定依赖更新到 CTranslate2 4.8.4、hf-xet 1.8.0 和 grpcio / grpcio-status 1.85.1，保留既有漏洞和 CA 证书修复。新增可手动运行的 Windows 公开模型下载与 CPU 识别检查。

## 0.2.0-beta.5 — 2026-11-02

- 修复 pyasn1 0.6.4 命中的四条 ASN.1 解码资源耗尽公告，核心依赖最低版本和 Windows 锁定版本更新到 0.6.5。
- 修正本月依赖更新的安装冲突：保留 Google GenAI 1.75.0 接受的 tenacity 9.1.4，暂缓该包普通次版本更新，保留补丁和安全更新资格。
- 整合其余 17 项依赖更新，包括 Google Cloud、gRPC、Pydantic、ONNX Runtime 和证书包；保留 Protobuf 6、PyAV 18 与现有 API 行为。

## 0.2.0-beta.4 — 2026-10-26

- 修复每周依赖扫描发现的三条 filelock 公告：CVE-2026-112940、CVE-2026-112913、CVE-2026-112907。
- Windows 锁定版本从 4.0.7 升至 4.2.4；本地识别入口要求 `filelock>=4.2.1,<5`，促使已有模型缓存依赖随安装更新。
- 补充升级说明，保留 beta.3 的 certifi、gRPC 与 pip 证书修复和现有安全检查。

## 0.2.0-beta.3 — 2026-10-23

- 修复 eMudhra 事件相关 CA 信任依赖：certifi 最低版本及 Windows 锁定版本更新到 2026.10.19；gRPC / grpcio-status 更新到 1.84.1，移除受影响根证书。
- 安装指南和 CI 引导使用 pip 26.2.2 或更新的 26.x，更新 pip 自带证书库及已有安全修复。
- CI 检查 certifi、gRPC、pip 实际安装包的根证书内容，阻止已知受影响根重新进入发布依赖；支持只读检查额外 PEM 证书包。
- 提交、PR 和每周定时检查完整锁定依赖的公开安全公告；安全检查纳入发布前的 Windows tests 工作流。
- 补充旧环境升级说明，以及系统/代理 CA 包独立于 Python 依赖的适用范围。

## 0.2.0-beta.2 — 2026-10-22

- 合入 Turbo：常驻 Whisper、单路音频预取和独立翻译队列，保留关闭入口及普通模式。
- 普通与 Turbo 共用任务阶段、翻译配置与提交校验；完整保留 Gemini、Vertex、自定义 API、独立 Key、响应格式和单次请求超时。
- 阶段落盘支持安全停止、识别与翻译续跑、进程重启上限、迟到结果过滤及音频提取成功证明。
- 统一翻译子进程的错误码与自定义 Key 脱敏；鉴权或配额错误暂停翻译，已准备识别可继续。
- GUI 增加预取参数和三阶段状态，保留 API 测试与服务模型切换；修复窗口销毁后的延迟回调。
- 本地 HTTP 测试服务使用 HTTP/1.1，避免 Windows 立即关闭响应造成连接重置；保持请求次数与重试断言。
- 新增 Turbo 与自定义 API 的真实子进程交叉测试。主分支 Windows 检查成功后自动发布源码 beta、ZIP 和 SHA-256。

## 0.2.0-beta.1 — 2026-10-22

- 新增自定义 OpenAI 兼容 Chat Completions 接口，支持 API 地址、模型、独立 Key、JSON 输出格式和单次请求超时配置。
- 翻译流程抽离为共享引擎，保留 Gemini AI Studio / Vertex 和旧 `gemini.py` 入口；GUI 增加服务切换与单次测试翻译。
- 缓存与检查点统一按服务协议、API 地址、模型和语言区分，切换服务复用原文，旧译文按备份规则重新生成。
- 拒绝端口为 0 的 API 地址，避免地址规范化时错误改用默认端口。
- 命令行及翻译子进程统一使用 UTF-8 输出，修复 Windows 非 UTF-8 终端中中文日志导致任务失败的问题。
- 共享翻译引擎兼容调用方的非 UTF-8 日志流，避免中文错误提示中断 API 重试；修复 Windows 测试读取 UTF-8 检查点时的编码问题。
- 普通依赖更新改为每月分组，每个生态最多一个更新 PR；主版本升级人工安排，保留安全提醒。
- CI 增加 Windows/Python 3.13 的完整锁定依赖安装、依赖检查和完整测试。
- 验证依赖更新时发现 proto-plus 1.28.4、googleapis-common-protos 1.75.4 与当前 protobuf 范围冲突，暂缓升级。
- 主分支维护流程要求 PR 与测试通过，禁止强制覆盖和删除。

## 0.1.0-beta.1

- 首个 Windows 源码测试版，中文 GUI 与命令行。
- 本地 Whisper、可选 Google Cloud Speech、Gemini Developer API/Vertex。
- 多语言、已有 SRT 翻译、双语或纯译文、文件夹批量处理。
- 个人 JSON 配置加载/保存，界面未保存的修改立即用于当前任务。
- 基于素材与配置身份的成品复用、失败后续跑和安全备份。
- 修复无文字重试、首次翻译失败后续跑、强制重做复用旧译文等问题。
- 修复 `--no_progress_log` 关闭恢复状态的问题。
- 最终译文在 Windows 默认可见，内部状态和工作文件可隐藏。
- 新增干净发布目录、公开示例、Windows CI 和源码发布包审查工具。
- 约束 PyAV 版本低于 19，避免 faster-whisper 1.2.1 的音频解码参数不兼容。
