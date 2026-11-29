# SimpleTavern 文档索引

本目录收录 SimpleTavern `v1.0.0` 的正式产品、设计与接口文档。

## 按主题查找

| 主题 | 文档 |
| --- | --- |
| 安装与部署 | [README](../README.md)、[Windows 桌面版构建与发布](../desktop/README.md)、[并行沙箱指南](SANDBOX.md) |
| 本地语音 | [GLM-TTS 本地模型使用指南](guides/GLM_TTS_LOCAL_GUIDE.md) |
| 产品与视觉设计 | [产品说明](PRODUCT.md)、[设计系统](DESIGN.md)、[桌面亮色主题设计规范](specs/DESKTOP-LIGHT-THEME.md) |
| 接口与运行契约 | [后端 API 规范](specs/BACKEND-API.md)、[前端功能与可见控件](specs/FRONTEND-FEATURES.md)、[WebGPU Uniform 契约](specs/WEBGPU_UNIFORM_CONTRACT.md) |
| 版本记录 | [变更日志](../CHANGELOG.md) |

## 黑盒验证与沙箱

仓库采用黑盒验证方式，不引入 pytest、Vitest、Playwright 等测试框架或 `data-testid`：

- `tools/api-check/`：对照 [后端 API 规范](specs/BACKEND-API.md) 进行 HTTP/SSE 正向与负向接口校验。
- `tools/ui-check/`：对照 [前端功能与可见控件](specs/FRONTEND-FEATURES.md) 驱动真实界面与构建产物校验。
- `tools/desktop-check/`：桌面端服务回归与安装包/免安装版升级验证（见 [Windows 桌面版构建与发布](../desktop/README.md)）。
- `tools/sandbox.py`：在 `http://127.0.0.1:9181`（前端）/ `9191`（后端）与独立 `data-sandbox/` 上启动并行沙箱，不影响日常数据（见 [并行沙箱指南](SANDBOX.md)）。

修改对外接口或可见界面时，请同步更新 [后端 API 规范](specs/BACKEND-API.md) 或 [前端功能与可见控件](specs/FRONTEND-FEATURES.md)。
