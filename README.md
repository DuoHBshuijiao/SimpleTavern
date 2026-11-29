<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/hero-dark.avif">
  <img src="docs/images/hero-light.avif" alt="鼠尾草玻璃台座上的 SimpleTavern 桌面端，左侧列出角色和会话，右侧是邻居约做番茄牛腩面的聊天" width="100%">
</picture>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/titles/hero-title-dark.svg">
  <img src="docs/images/titles/hero-title-light.svg" alt="SimpleTavern" width="214" height="48">
</picture>

<p>一款运行在本地的 AI 角色扮演桌面应用。<br />单人私密使用，聊天记录、角色卡与世界书以纯 JSON 文件保存在本机，随时可备份、可迁移。</p>

<details>
  <summary><small>鼠尾草主题 · 查看无装饰原始界面截图</small></summary>
  <br />
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/screenshot-dark.avif">
    <img src="docs/images/screenshot-light.avif" alt="SimpleTavern 无装饰原始聊天界面截图" width="100%">
  </picture>
</details>

</div>

<br />

> [!NOTE]
> **当前版本**：`v1.0.0`（支持 Windows 桌面安装版 / 免安装版与源码部署）。版本变更见 [CHANGELOG.md](CHANGELOG.md)，完整文档入口见 [文档索引](docs/00-INDEX.md)，接口与界面规格见 [后端 API 规范](docs/specs/BACKEND-API.md) 与 [前端功能与可见控件](docs/specs/FRONTEND-FEATURES.md)。

## 常用入口

| 目标 | 入口 |
| --- | --- |
| 安装 Windows 桌面版或使用免安装版 | [快速开始](#快速开始) |
| 用源码部署到 Windows | 双击 [deploy.bat](deploy.bat)，或运行 [`python deploy.py`](deploy.py) |
| 用源码部署到 Linux / macOS | 运行 [`bash deploy.sh`](deploy.sh) 或 [`python3 deploy.py`](deploy.py) |
| 启动并行沙箱 | 运行 `python tools/sandbox.py`，详见 [沙箱指南](docs/SANDBOX.md) |
| 查阅配置指南、设计规范与审计记录 | [文档索引](docs/00-INDEX.md) |

---

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/themes-dark.avif">
    <img src="docs/images/themes-light.avif" alt="SimpleTavern 七套内置主题：雾玫瑰、琥珀色、落日紫、鼠尾草、青碧色、天青蓝、雾紫色" width="100%">
  </picture>
  <br />
  <small>内置七套亮暗双模式主题 · 界面配色随系统自动切换</small>
</p>

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/titles/section-01-quick-start-dark.svg">
  <img src="docs/images/titles/section-01-quick-start-light.svg" alt="01 Quick start" width="113" height="24">
</picture>

## 快速开始

### 1. 获取 Windows 桌面版

在 [Releases](https://github.com/DuoHBshuijiao/SimpleTavern/releases) 的 Assets 中下载 Windows x64 版本：

- **安装版**：双击 `SimpleTavern-win-x64-Setup.exe`，可自定义安装目录。选择 `D:\` 等盘符根目录时，安装器会自动创建该盘符下的 `SimpleTavern` 文件夹。缺少 WebView2 时，安装版会自动补齐运行时。
- **免安装版**：将 `SimpleTavern-win-x64-Portable.zip` 完整解压到当前账户可写的文件夹，再双击根目录的 `SimpleTavern.exe`。若系统缺少 WebView2，可先安装 [Microsoft WebView2 Evergreen Runtime](https://developer.microsoft.com/microsoft-edge/webview2/)。

### 2. 启动与日常管理

首次运行时选择「开始使用」；若要承接旧仓库的数据，先关闭旧服务再选择「导入旧版数据」，指向旧仓库的 `data` 文件夹即可复制到新的空数据目录。服务就绪后，默认浏览器会自动打开聊天界面；再次启动应用会唤回服务管理器。

- **托盘与退出**：管理器展示聊天地址、语音网关、运行日志与当前版本。关闭窗口后服务常驻系统托盘，需要彻底结束时选择「退出并停止服务」。
- **应用更新**：有新版本时，管理器底部及浏览器的「全局设置 → 应用与更新」会出现提示。选择「退出时更新」可继续聊天并在正常退出时安装；选择「立即重启更新」会等待当前生成与写入完成后重启，浏览器标签页可留在原处。
- **数据位置**：安装版数据位于 `%LOCALAPPDATA%\SimpleTavern.User\data`；免安装版数据位于解压目录的 `data`。移动免安装版前请先退出管理器，再复制整个目录。
- **其他平台与源码运行**：Linux、macOS 及源码开发环境见下方「进阶运行方式」与 `python3 deploy.py`；Windows 源码开发入口为 `deploy.bat`。桌面版构建、发布资产与升级流程见 [桌面版构建说明](desktop/README.md)。

### 3. 从 JanitorAI 迁移聊天记录（可选）

如需将你在 JanitorAI 上的聊天记录迁到本地，可在浏览器中加载随桌面版提供的桥接扩展：

1. 在 Chrome 或 Edge 地址栏输入 `chrome://extensions` 并回车，打开扩展管理页面。
2. 开启右上角的「开发者模式」开关。
3. 将程序目录中的 `current/extensions/simpletavern-janitor-bridge/` 复制到固定位置，点击「加载已解压的扩展程序」并选中该文件夹（源码版扩展位于仓库的 `extensions/` 下）。
4. 确认 SimpleTavern 正在运行，随后正常访问 JanitorAI 网站，扩展会自动抓取聊天数据并通过本地 API 导入。

> [!TIP]
> 导入前请确认 SimpleTavern 后端已启动，且扩展图标已出现在浏览器工具栏中。

### 4. 常见启动问题

| 现象 | 处理方式 |
| --- | --- |
| 管理器提示端口被占用 | 在管理器中填写可用的聊天与 API 端口，点击「保存并启动」。若同时使用 Janitor 扩展，同步更新扩展内的 API 地址。 |
| 浏览器未自动打开，或找不到原聊天标签 | 在管理器中选择「打开聊天」，或直接复制窗口中显示的聊天地址。 |
| 关闭窗口后需要再次管理服务 | 点击系统托盘中的 SimpleTavern 图标，或重新双击启动器。 |
| 免安装版提示无法写入 | 先退出管理器，再将整个解压目录移至当前账户可写的位置。 |

#### 源码部署脚本排查

| 现象 | 原因与处理方式 |
| --- | --- |
| 输入 `python` 无响应或提示找不到命令 | 未安装 Python，或安装时未勾选「Add Python to PATH」。重新安装并勾选后**重启终端**再试；部分 Windows 环境可用 `py` 替代 `python`。 |
| 双击脚本后窗口立即关闭 | 通常因直接双击 `deploy.py` 或未从项目根目录执行。请改用双击 `deploy.bat`（末尾带 `pause`），或在项目根目录右键打开终端后运行 `python deploy.py`。 |
| 脚本提示 `npm` 不是命令 | 未安装 Node.js 或安装后未重启终端。请从 [nodejs.org](https://nodejs.org) 安装 LTS 版本后重试。 |
| 端口 `9091` 或 `9081` 被占用 | 调整启动端口参数：后端使用 `--port 9092`，前端在 `vite.config.ts` 中修改 `server`/`preview` 端口，或运行 `npm run preview -- --port 9082`。 |
| 浏览器未自动打开 | 手动访问 `http://localhost:9081`。 |
| PowerShell 提示无法加载文件 | 运行 `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` 后重试，或改用 `cmd`。 |

---

<p align="center">
  <img src="docs/images/divider-green.avif" alt="鼠尾草主题材质分割线" width="100%" />
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/titles/section-02-getting-started-dark.svg">
  <img src="docs/images/titles/section-02-getting-started-light.svg" alt="02 Getting started" width="141" height="24">
</picture>

## 使用入门

### 配置模型与 API Key

1. 启动后打开「设置」页面。
2. 填写你的 **Base URL**（OpenAI 兼容接口地址）、**API Key** 与默认模型；也可以直接从供应商下拉菜单选择（按国内 / 国际 / 托管平台 / 网关分组），自动带出推荐地址、协议与鉴权方式。Azure、Cloudflare、Bedrock 等平台提供占位符表单填写资源名或区域，无需手改完整 URL。
3. **协议**：支持「自动（按模型选择原生协议）」——Claude 走 Anthropic Messages，Gemini 走 generateContent，GPT / o 系列在官方与 Azure 上走 Responses；显式指定协议后保持锁定。实际选用的协议、思考深度与缓存策略均可在预设预览和生成元数据中查看。
4. **缓存策略**：可按厂商规则配置显式、隐式、尽力或关闭模式。设置页内置「缓存原理」说明，消息气泡会直接标出缓存命中与写入状态。
5. **对话内切换**：聊天输入栏的「模型控制面板」支持即时切换模型、调节思考深度（设为 `none` 可在各协议上真正关闭思考）以及开启 Fast 模式（约 2× 计费）。
6. 保存设置后，配置写入 `data/settings.json`。

> [!CAUTION]
> API Key 以明文形式保存在本机 `data/settings.json` 中。请仅在你信任的设备上使用，并妥善保管本地文件与备份。

### 创建角色与开始对话

- 在「角色」页面新建或编辑角色卡，填写角色设定、开场白与示例对话。
- 进入「聊天」页面选择角色即可开始对话，支持 SSE 流式逐字输出。
- 群聊支持为每位成员单独指定模型、温度与系统提示词，让不同角色保持各自鲜明的说话风格。

### 从 SillyTavern（酒馆）导入角色卡

应用支持导入 SillyTavern 生态中常见的角色卡格式（与上文的 Janitor 聊天记录迁移相互独立）：

- **PNG 角色卡**：内嵌 `ccv3` 或 `chara` 元数据的标准酒馆 PNG 卡片。
- **JSON 角色卡**：包含 `spec`、`first_mes`、`character_book` 等字段的 SillyTavern 角色数据文件。

在「导入」入口选择「SillyTavern 专用」流程即可导入上述 PNG 或 JSON（该入口仅用于角色卡，不用于导入聊天记录）。卡片内附带的世界书（`character_book`）会自动转换为 SimpleTavern 的本地世界书并关联到角色；结构差异较大的自定义卡片可在导入后按需微调。

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/titles/section-03-advanced-setup-dark.svg">
  <img src="docs/images/titles/section-03-advanced-setup-light.svg" alt="03 Advanced setup" width="147" height="24">
</picture>

## 进阶运行方式

### 本地开发（前后端分离调试）

| 模块 | 目录 | 启动方式 |
| --- | --- | --- |
| 后端 | `backend` | 激活虚拟环境后运行 `python -m uvicorn app.main:app --reload --port 9091`（如需局域网访问，设置 `SIMPLETAVERN_BIND=0.0.0.0`、附加 `--host 0.0.0.0` 并配置 `SIMPLETAVERN_CORS_ORIGINS`） |
| 前端 | `frontend` | 先 `npm install`，再运行 `npm run dev`（默认监听 `9081`，Vite 将 `/api` 代理至 `http://127.0.0.1:9091`，见 `vite.config.ts`） |

构建生产静态资源可先执行 `npm run build`，再运行 `npm run preview -- --port 9081 --host 127.0.0.1`，与一键部署脚本保持一致。

### 并行沙箱

需要在不打扰日常角色与会话的前提下核对界面或测试改动时，在仓库根目录运行 `python tools/sandbox.py`，随后访问 `http://127.0.0.1:9181`。沙箱使用独立的 `data-sandbox/` 目录与 `9181` / `9191` 端口，完整说明见 [沙箱指南](docs/SANDBOX.md)。

### 手动部署

在项目根目录创建并激活虚拟环境，安装前后端依赖并构建前端：

```bash
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/macOS: source venv/bin/activate
cd backend
pip install -r requirements.txt
cd ../frontend
npm install
npm run build
```

先在 `backend` 目录启动 Uvicorn，再在 `frontend` 目录执行 `npm run preview -- --port 9081`。若 PowerShell 限制脚本执行，可对当前用户运行 `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`，或改用 `venv\Scripts\activate.bat`。

### 安卓 Termux

在 Termux 中源码部署时，请将仓库放在 Termux 私有目录（如 `$HOME`）下——不要放在 `/sdcard` 共享存储中，以避免挂载权限限制导致 `python -m venv` 等步骤失败。补齐 `pkg`、`pip`、`npm` 所需依赖与编译工具后，在项目根目录执行 `python deploy.py`，流程与桌面端一致。

---

<p align="center">
  <img src="docs/images/divider-all.avif" alt="七套主题色带分割线" width="100%" />
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/titles/section-04-features-dark.svg">
  <img src="docs/images/titles/section-04-features-light.svg" alt="04 Features" width="100" height="24">
</picture>

## 核心特性

- **七套亮暗双模式主题与统一界面语言**：内置雾玫瑰、琥珀色、落日紫、鼠尾草、青碧色、天青蓝、雾紫色七套主题，按钮、表单、弹窗、抽屉、聊天气泡与设置面板遵循同一套色彩、焦点与动效规范，支持系统 `prefers-reduced-motion` 偏好。
- **WebGPU 动态背景（可选）**：聊天页与全屏场景支持基于 WGSL 的 WebGPU 着色器背景与预设管理，默认保持安静简洁，可按需开启。
- **内置聊天助手**：集成可调用工具的 Agent 流程，支持长对话记忆摘要、角色卡草稿辅助生成与附件解析。
- **群聊独立配置**：支持单聊一键转为群聊，每位成员可独立设置模型、温度与系统提示词。
- **MVU 状态变量与知识图谱**：支持由后台 Agent 或正文正则维护角色与场景状态表，并在会话侧栏查看、编辑及注入知识图谱。
- **无损正文正则后处理**：支持 `remove`、`replace`、`extract` 与 `extract_and_replace` 规则。磁盘始终保留原始生成正文，显示文本由前端渲染时即时处理，后端管线专用于状态提取。
- **会话分叉与数据自检**：可从任意历史消息创建分支并追溯分叉脉络；内置数据完整性扫描与修复接口，便于长期维护本地 JSON 数据。
- **云端与本机语音（TTS，可选）**：应用内可直接接入云端 TTS；需要本机推理时，在设置中填入独立部署的本地语音网关地址即可。本机语音网关有意与主程序分进程解耦，不随主仓库捆绑安装，按需选用：
  - [GLM TTS FastAPI 网关](https://github.com/DuoHBshuijiao/GLM-TTS-FastAPI_Gateway) · [Qwen3 TTS 流式 FastAPI 网关](https://github.com/DuoHBshuijiao/Qwen3-TTS-streaming-FastAPI_Gateway) · [OmniVoice FastAPI 网关](https://github.com/DuoHBshuijiao/OmniVoice-FastAPI_Gateway)
- **纯 JSON 持久化与多格式迁移**：不依赖外部数据库，所有角色、会话与设置以明文 JSON 存于 `data/` 目录。支持 SillyTavern PNG/JSON 角色卡导入、本应用全量备份导出，以及通过扩展从 JanitorAI 迁入聊天记录。

---

<p align="center">
  <img src="docs/images/divider-blue.avif" alt="天青蓝控件静物分割线" width="100%" />
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/titles/section-05-technical-reference-dark.svg">
  <img src="docs/images/titles/section-05-technical-reference-light.svg" alt="05 Technical reference" width="167" height="24">
</picture>

## 技术参考

> [!NOTE]
> 以下内容面向二次开发与问题排查，日常使用可跳过。

### 技术栈

| 层级 | 技术 |
| --- | --- |
| 前端 UI | Vue 3、Pinia、Vue Router |
| 前端构建 | Vite 7、TypeScript、`vue-tsc` |
| 样式 | Tailwind CSS 4（`@tailwindcss/vite`）、PostCSS、自定义 `variables.css` |
| 后端 | FastAPI、Uvicorn（REST + SSE；路由统一挂在 `/api` 下，开发期由 Vite 代理） |
| 持久化 | `data/` 目录下的 JSON 文件，由后端 `storage` 模块管理，关键写路径采用 `portalocker` 文件锁 |
| 依赖版本 | 后端见 `backend/requirements.txt`（如 `fastapi>=0.110`、`pydantic>=2.6`）；前端见 `frontend/package.json` |

### 后端 API 摘要

完整接口与数据模型见 [BACKEND-API.md](docs/specs/BACKEND-API.md)，前端可见控件清单见 [FRONTEND-FEATURES.md](docs/specs/FRONTEND-FEATURES.md)。以下路径均以 `/api` 为前缀（节选）：

| 类别 | 路径 / 方法（节选） | 说明 |
| --- | --- | --- |
| 健康检查 | `GET /api/health` | 服务存活检查（`main.py`） |
| 应用设置 | `GET` / `PUT /api/settings` | 全局设置读写 |
| 角色 | `GET` / `POST /api/characters`；`GET` / `PUT` / `DELETE /api/characters/{character_id}` | 角色卡 CRUD |
| 聊天 | `GET` / `POST /api/chats`；`GET /api/chats/groups`；`POST /api/chats/{source_chat_id}/promote-to-group`；`POST /api/chats/{source_chat_id}/fork`；`GET /api/chats/{chat_id}/fork-lineage`；`GET` / `PUT` / `DELETE /api/chats/{chat_id}`；`GET /api/chats/{chat_id}/search`；`POST /api/chats/{chat_id}/messages`；`PUT` / `DELETE /api/chats/{chat_id}/messages/{message_id}`；`POST /api/chats/{chat_id}/images`；`GET /api/chats/{chat_id}/images/{image_id}`；`POST` / `DELETE /api/chats/{chat_id}/members/{member_id}` | 列表、建群、单聊转群、分叉与溯源、搜索、消息与图片、群成员管理（`routes/chats.py`） |
| 世界书 | `GET` / `POST /api/worldbooks`；`GET` / `PUT` / `DELETE /api/worldbooks/{worldbook_id}` | 世界书 CRUD（`routes/worldbooks.py`） |
| 对话生成 | `POST /api/generate/stream`；`POST /api/generate/draft-help`；`POST /api/generate/group`；`POST /api/generate/interject` | 主聊天流式、草稿辅助、群聊、插话（`routes/generate.py`） |
| LLM 辅助 | `GET /api/llm/models`；`POST /api/llm/test-models` | 模型列表与连通性测试（`routes/llm.py`） |
| MVU 与知识图谱 | `GET /api/mvu/{chat_id}/stream`；`GET` / `PUT /api/mvu/{chat_id}/state`；`GET /api/mvu/{chat_id}/knowledge-graph`；实体与关系 CRUD 端点 | MVU 工作日志 SSE、状态变量读写、知识图谱维护（`routes/mvu.py`） |
| 网络搜索状态 | `GET /api/web-search/status` | 查询 Tavily / Bocha 等搜索服务的本地配置与余额状态（`routes/web_search.py`） |
| 头像 | `POST /api/avatars`；`GET` / `DELETE /api/avatars/{filename}` | 头像上传、读取与删除（`routes/avatars.py`） |
| 字体 | `GET /api/fonts`；`GET /api/fonts/{filename}`；`POST /api/fonts` | 字体列表、文件与上传（`routes/font.py`） |
| 页面背景 | `GET /api/page-backgrounds/{filename}`；`POST /api/page-backgrounds`；`DELETE /api/page-backgrounds/{filename}` | 聊天页背景图管理（`routes/page_backgrounds.py`） |
| Shader 预设 | `GET /api/shader-presets/{filename}`；`POST` / `PUT` / `DELETE /api/shader-presets[/{filename}]` | WebGPU 背景预设读写与删除（`routes/shader_presets.py`） |
| 导入与导出 | `POST /api/import`；`GET /api/chats/{chat_id}/export`；`GET /api/characters/{character_id}/export`；`GET /api/settings/backup`；`POST` / `GET /api/import/janitor/pending[/{id}]`；`POST /api/import/janitor/confirm`；`POST /api/import/janitor/character-json`；`POST /api/import/janitor/character-html` | 多格式导入（含 SillyTavern PNG/JSON）、备份导出、Janitor 桥接确认（`routes/import_export.py`） |
| 聊天助手 | `GET` / `PUT /api/assistant/settings`；`GET` / `POST /api/assistant/chat[/messages]`；`PUT` / `DELETE /api/assistant/chat/messages/{message_id}`；`POST /api/assistant/reset`；`POST /api/assistant/stream`；`GET` / `PUT /api/assistant/workspace/character-card`；`POST /api/assistant/attachments/ingest`；`GET /api/assistant/attachments/{attachment_id}`；`POST /api/assistant/workspace/session/cleanup`；`POST /api/assistant/workspace/chat/delete` | 助手设置、多作用域会话与 SSE 流、角色草稿与附件（`routes/assistant.py`） |
| 分词 | `POST /api/tokenizer/count`；`GET /api/tokenizer/chat-count` | 文本与会话分词统计（`routes/tokenizer.py`） |
| 应用更新 | `GET /api/update/version`；`GET /api/update/check`；`GET /api/update/startup-check`；`PUT` / `DELETE /api/update/ignored-tag`；`POST /api/update/download`；`POST /api/update/run` | 版本查询、拉取与安装更新（`routes/update.py`） |
| 语音（TTS） | 前缀 `/api/tts/`：`GET /cache/stats`；`DELETE /cache/clear`；`POST /synthesize`；`POST /bind-message`；`GET /audio/{asset_id}`；`POST /voices`；`POST /test-voices`；本地引擎健康与启动端点（`glm-local` / `qwen3-local` / `omnivoice-local`）；`POST /preprocess`；`POST /design`；`POST /clone` | 语音合成、缓存、音色测试与本地网关控制（`routes/tts.py`） |
| 数据完整性 | `GET /api/data-integrity/issues`；`POST /api/data-integrity/repair` | 数据问题扫描与修复（`routes/data_integrity.py`） |
| HTTP 调试日志 | `GET /api/http-log`；`GET /api/http-log/{record_id}`；`DELETE /api/http-log` | 开发排障用请求日志（`routes/http_log.py`） |
| 剪贴板 | `POST /api/clipboard/resolve-rich-paste` | 富文本粘贴解析（`routes/clipboard.py`）；服务端仅允许读取系统临时目录下的路径 |

### 数据目录结构

`data/` 目录下的核心文件与子目录：

- `settings.json`：应用全局设置（含 API Key 等配置）
- `characters/`：角色卡定义
- `chats/`：会话与消息记录

所有数据均为纯文本 JSON，便于直接审阅、手动编辑与版本备份。

### 设计边界与实现说明

| 主题 | 说明 |
| --- | --- |
| **本地单用户边界** | 本项目有意仅面向本机单用户设计：后端不提供登录认证与多用户隔离，默认仅绑定 `127.0.0.1`，CORS 默认仅放行本机 Origin（`9081` / `9181` 等）且 `allow_credentials=False`。可通过 `SIMPLETAVERN_BIND` 和 `SIMPLETAVERN_CORS_ORIGINS`（逗号分隔）开放局域网访问，但同一网络内的设备均可读写本地数据与密钥；请勿暴露至公网。 |
| **备份中的凭据边界** | 设置备份中的 API Key 为明文，需自行妥善保管。OAuth 令牌与 Vertex 服务账号 JSON 私钥有意不写入备份文件，恢复后需重新导入。 |
| **订阅额度查询** | ChatGPT 官方订阅与 Grok 目前不提供可供第三方查询的额度接口，界面直接显示“不支持”并提供官方用量管理入口，不展示估算数字。 |
| **存储并发与检索** | 虽然面向单用户，前端并发请求仍可能触发瞬时写入冲突，关键写路径已通过 `portalocker` 文件锁防止文件撕裂。按 `chatId` 查找会话需要扫描角色目录，在数据量极大时会带来额外 I/O。 |
| **剪贴板路径限制** | QQ 等桌面应用复制的富文本可能包含 `file://` 本地图片路径，浏览器无法直接读取。后端剪贴板接口按安全边界仅允许解析**系统临时目录**下的文件，拒绝访问其他路径。 |
| **SSE 渲染节流** | 前端约每 20 个流式事件主动让出一次主线程，避免高频流式输出时阻塞界面交互。 |
| **Tailwind v4 与 `group-hover`** | `group-hover:opacity-*` 等变体位于 CSS Layer 中，请勿在 `utilities.css` 等自定义文件中重复定义 `opacity-*` 工具类，以免覆盖悬停状态。 |
| **玻璃拟态与构建产物** | 旧的 `.glass-panel-floating` 类已弃用，毛玻璃模糊需使用 Tailwind 的 `backdrop-*` 工具类。手写成对的 `backdrop-filter` 与 `-webkit-backdrop-filter` 在构建期经 Lightning CSS 处理后仅保留带前缀项，Chromium 不会识别；验证模糊效果需以构建产物为准。 |
| **MessageList 虚拟滚动** | 原生滚动条目前与顶栏存在轻微重叠，后续计划改为独立自绘滚动条。 |
| **Windows 部署脚本** | 对命令行引号做了专门转义处理，避免嵌套 `cmd` 引号解析错误。 |

### 扩展与资源

| 路径 | 说明 |
| --- | --- |
| `extensions/simpletavern-janitor-bridge/` | JanitorAI 浏览器桥接扩展源码，需在 `chrome://extensions` 中手动加载（见「快速开始」）。 |

---

## 许可证

MIT License.
