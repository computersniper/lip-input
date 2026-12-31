<div align="center">

<img src="docs/assets/hero-banner.svg" width="100%" alt="Lip Input · 无声唇语输入 Hero Banner" />

<br/>

# Lip Input · 无声输入

**用电脑摄像头捕捉唇语，安静地和 AI 对话。**  
*Silent Mandarin lip-reading input for AI assistants, with context disambiguation and explicit confirmation.*

[![Stage](https://img.shields.io/badge/Stage-M0_Prototype-FF2E63?style=flat-square&labelColor=130B18)](#开发路线与里程碑)
[![Python](https://img.shields.io/badge/Python-3.11%2B-38BDF8?style=flat-square&labelColor=130B18)](#现在就试--python-311)
[![Zero_Audio](https://img.shields.io/badge/Audio-0_dB_No_Mic-34D399?style=flat-square&labelColor=130B18)](#免手确认与隐私边界)
[![License](https://img.shields.io/badge/License-MIT-F472B6?style=flat-square&labelColor=130B18)](LICENSE)

</div>

> [!IMPORTANT]
> **规划与原型阶段（M0）** · 目前仓库内可运行的是**候选重排回退、视线选择与点头确认状态机**的纯 Python 模拟演示。摄像头采集、真实中文唇读模型、眼动/头动跟踪及系统级输入正在按模块推进中。

---

## 嘘 —— 在不能出声的地方，依然流畅提问

<img align="right" width="310" src="docs/assets/shh-gesture.svg" alt="嘘 · 零分贝安静输入插画" />

在图书馆精读论文、在深夜安静的宿舍与工位、或是在多人会议旁听席上，你常常想问 AI 一句：**「这个公式怎么推的？」**

此时开麦语音输入会打破安静、暴露隐私；而切出阅读窗口敲字又容易打断思考流。**Lip Input** 尝试给出第三种交互方式：

- **无声唇语捕捉**：对着电脑摄像头无声说出中文短句，全程 **0 dB**，不开启麦克风。
- **同口型上下文消歧**：借助你当前选中的论文公式或代码片段，区分纯视觉难以分辨的近似口型。
- **免手显式确认**：屏幕列出最多 3 条候选句——**看向**正确的一句高亮预览，**点头**放进可编辑草稿；都不对就取消重说。

<br clear="right"/>

<p align="center">
  <img src="docs/assets/divider-lips.svg" width="100%" alt="Lip Wave Divider" />
</p>

## 从唇形识别到输入草稿

单纯依靠唇部画面做中文唇读时，像 **「公式」** 与 **「公司」**、**「推导」** 与 **「退掉」** 的口型轨迹极为接近。Lip Input 的核心设计是**让受控上下文参与重排，但绝不替用户凭空编造文本**：

<p align="center">
  <img src="docs/assets/recognition-pipeline.svg" width="100%" alt="唇形捕捉、上下文消歧与显式确认输入流程" />
</p>

1. **主动采集与嘴部对齐**：仅在用户主动触发会话时开启摄像头，定位并裁剪 `88×88` 嘴部单通道灰度帧序列（无音轨）。
2. **视觉解码与上下文重排**：唇读模型输出有序候选及原始分数；重排器结合**用户当前选中的论文/代码片段**以及可选的个人词汇调整候选次序。若重排超时或返回非法 ID，立即无损回退至原始视觉顺序。
3. **三级候选与草稿缓冲**：前端冻结最多 **3 条**候选，原始候选始终可查，模型也允许诚实返回空结果。只有显式确认后才写入草稿框，**发送动作另行决定**。

```mermaid
flowchart LR
  A[主动开启摄像头] --> B[定位嘴部与切分短句]
  B --> C[中文唇读模型]
  C --> D[候选重排]
  E[用户选中的代码或论文片段] --> D
  F[可选的对话和个人词汇] --> D
  D --> G[最多三条候选]
  G --> H[视线选中]
  H --> I[点头确认]
  I --> J[可编辑草稿]
  G --> K[都不对 / 重试]
  H --> K
```

<p align="center">
  <img src="docs/assets/divider-lips.svg" width="100%" alt="Lip Wave Divider" />
</p>

## 免手确认与隐私边界

无声输入最忌讳「多看一眼就误发出去」或「后台偷偷录像录音」。我们在核心协议（[`lipinput/contracts.py`](lipinput/contracts.py) 与 [`lipinput/review.py`](lipinput/review.py)）中固化了三条硬性约束：

<p align="center">
  <img src="docs/assets/gaze-nod-safety.svg" width="100%" alt="视线高亮、点头确认与零音轨隐私契约" />
</p>

| 模块边界 | 输入 → 输出 | 失败与安全降级策略 |
| :--- | :--- | :--- |
| **Capture / Vision** | 摄像头 → `Clip`（无音轨灰度帧） | 权限拒绝、画面多人、嘴部遮挡或片段过短时直接提示重试并释放设备 |
| **Recognizer** | `Clip` → 有序 `Candidate` 元组 | 权重缺失显式报错；识别置信不足或空结果时不生成伪造补全文本 |
| **Ranker** | 原始候选 + `Context` → 候选 ID 排列 | ID 缺失、重复、越界或推理超时，自动恢复纯视觉原始顺序 |
| **Review** | 最多 3 项 → 高亮选中 → 仅确认一次 | 无选中项不可确认；视线离开、失焦撤销高亮；取消即作废本轮 |
| **Draft** | 确认文本 → 本地可编辑缓冲区 | 窗口焦点变化时保留草稿，**绝不自动模拟回车发送** |

---

## 现在就试 · Python 3.11+

当前原型零第三方依赖，不访问摄像头、麦克风、网络或系统剪贴板，可直接体验候选冻结、重排回退与一次确认状态机：

```sh
# 运行命令行交互演示（模拟「公式 / 公司」同口型候选选择）
python -m lipinput

# 运行完整单元测试套件
python -m unittest discover -s tests -v
```

**交互方式**：终端展示 3 条模拟中文短句 → 输入 `1`–`3` 模拟视线注视高亮 → 输入 `y` 模拟点头写入草稿，或输入 `q` 取消本轮。

---

## 开发路线与里程碑

项目采用契约先行、模块解耦的并行开发方式，当前已完成 **M0** 基础协议与状态机验证：

- [x] **M0 核心契约与原型** · 共享数据类型、Top-3 冻结、重排异常回退、单次确认状态机与 CLI 演示
- [ ] **M1 离线唇读回放** · 本地视频/摄像头 `Clip` 统一采集 + [CNVSRC 2025](https://github.com/liu12366262626/CNVSRC2025) 中文唇读基线 + 评测管线
- [ ] **M2 桌面候选窗与上下文** · Windows 桌面候选浮窗 + 术语/本地语言模型上下文重排对比实验
- [ ] **M3 免手交互与个性化** · 视线高亮与点头确认接入 + 自愿采样的个人口型校准（支持一键清除与回滚）

### 文档与协作入口

- **[架构与数据流](docs/architecture.md)** · 会话时序图、接口契约、异常路径与本地内存数据范围
- **[任务拆分清单](docs/roadmap.md)** · `A`–`H` 八个独立可认领子任务、前置依赖、交付标准与集成顺序
- **[模型选择与评测](docs/models.md)** · [CNVSRC 2025 VSR](https://github.com/liu12366262626/CNVSRC2025/tree/main/VSR) 基线权重校验、[LipCN](https://github.com/BryceYuuu/LipCN) 个人校准对照与盲测指标
- **[Agent / 开发者交接指南](AGENTS.md)** · 分支命名、目录职责边界与 PR 验收检查项

---

## 致谢与许可

- 中文唇语输入交互与个人校准思路参考自 **[LipCN](https://github.com/BryceYuuu/LipCN)**。
- 首轮可复现中文视觉语音识别基线计划基于 **[CNVSRC 2025](https://github.com/liu12366262626/CNVSRC2025)** 构建，并以真实无声短句盲测结果决定默认模型。
- 本仓库原创代码、文档与插画采用 **[MIT License](LICENSE)** 许可；第三方代码、预训练权重与数据集遵循各自原始条款。本仓库不包含任何模型权重与个人面部视频。

<p align="center">
  <img src="docs/assets/footer-whisper.svg" width="100%" alt="唇动成文 · 静默入心" />
</p>
