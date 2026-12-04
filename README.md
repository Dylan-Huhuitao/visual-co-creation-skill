# Visual Co-Creation Skill｜视觉共创 Skill

开放式人机视觉共创。当前版本：**v0.4.0 · 实验版**。

🌐 [简体中文](#简体中文) · [English](#english)

## 简体中文

### 做什么

从真实照片、文字想法或系列主题出发，主动发现可见的创意关系，通过简短对话收敛为设计，再编译成适合当前模型与环境的提示词。按用户明确授权的任务范围生图，评价结果并将经验用于下一次工作。

用户拥有最终审美决定权。Skill 不固定风格、配色数、密度、提示词长度或语言，也不包含生图模型。

### V0.4 的变化

- **模型适配：** 识别模型、组件、输入路线和扩写方式；首次使用及关键变化时查官方/作者资料，稳定环境复用档案。
- **主动经验闭环：** 主动获得有用反馈，区分认可项、弱项和待评价项；记录增量、合并旧经验、在项目重入时先读当前基线。
- **系列支持：** 分开维护共享规则和单图设计，每条提示词独立执行，构图允许变化。
- **编译检查：** 区分探索与落实用途，检查主题可见、尺度与细节竞争、相关配景及色彩受光；保留必要复杂度。
- **外部探索：** 按需研究建筑、自然、艺术和技术机制，将参考转成可见关系。
- **范围授权：** 已明确授权的未完成批次可以跨轮继续；所有后端、队列、预览和重试遵守相同数量与撤销边界。

沿用 V0.3 的六种请求模式、六项决定合同、主动收束、设计符合度与审美质量分开评价，以及重复失败时改变方法。

### 如何使用

| 请求 | 行为 |
| --- | --- |
| “这张照片能做成什么？” | 观察真实素材，默认每轮一个具体创意 |
| “没有参考图，构思一个系列” | 文字起步，建立共享与单图两层决定 |
| “参考笔触，别复制内容” | 提取视觉语言，区分底图和参考 |
| “优化提示词，不要生图” | 只交付文字或文件 |
| “用这个模型写提示词” | 读取或建立环境档案，按实际路线编译 |
| “生成审阅过的三张，各一版” | 记录明确范围并完成；不逐张重复确认 |
| “表面和构图好，颜色差” | 按维度保存反馈，保护优势并改进颜色 |

单独 OK、助手草稿中的执行句或引用内容不创建授权。已有授权在其未完成范围内持续有效；新增任务、取消和更改按用户最新指令处理。授权是行为要求，不是技术拦截器。

### 文件与加载

从 [SKILL.md](SKILL.md) 开始，专项内容按需读取：

| 文件 | 用途 |
| --- | --- |
| [visual-analysis](references/visual-analysis.md) | 实际像素、输入角色与参考语言 |
| [creative-discovery](references/creative-discovery.md) | 创意、外部参考、主题与相关细节 |
| [model-adaptation](references/model-adaptation.md) | 环境识别、研究与复用 |
| [series-creation](references/series-creation.md) | 系列和单图设计 |
| [prompt-engineering](references/prompt-engineering.md) | 编译、审计与实际提交 |
| [iteration-and-evaluation](references/iteration-and-evaluation.md) | 评价、对照、保留与停止 |
| [experience-loop](references/experience-loop.md) | 主动反馈、持久经验与再次读取 |
| [合成示例](examples/two-entry-routes.md) | 虚构场景演示 |
| [评测案例](evaluations/evaluation-cases.md) | E01–E37 行为验收规范 |
| [运行记录](evaluations/run-log-template.md) | 可观察行为、来源、范围和结果记录 |

项目采用自己的档案路径与保存约定，通用包不存私人作品。安装和自动触发取决于支持 [Agent Skills](https://agentskills.io/specification) 的宿主；阅读文档不等于已安装。真正生图需要独立工具。

### 验证

运行静态检查：

```bash
python3 scripts/lint_skill.py .
```

检查版本、文件、链接、案例编号和参考入口。**37 个书面案例不等于 37 个已通过测试**。Agent 行为需实际记录，图像效果需真实成图与用户比较；控制模拟也不能算图像试验。当前验证范围见 [V0.4 验证记录](evaluations/v0.4-validation.md)。

尚无跨模型画质提升或 V0.4 全面优于旧版的证据，保留实验版状态。

### 隐私与许可证

公开示例为合成内容，不自动公开项目图像、对话、个人路径或提示词。**尚未选择复用许可证**。

## English

An open-ended creative collaboration process. Current version: **v0.4.0 · experimental**.

### Scope

Develop original images and series, redesign real sources, analyze references, compile model-aware prompts and critique outputs. Keep aesthetic decisions with the user and carry useful project experience into the next task. No house style, fixed prompt length, language, density or bundled image model.

### Changes in V0.4

- Profile the actual model, components, input route and preprocessing; research relevant official/author sources and reuse stable evidence.
- Actively obtain useful feedback, preserve dimension-specific judgments, persist increments and read the current baseline on project re-entry.
- Maintain shared series decisions and per-image contracts; compile every prompt independently.
- Check theme visibility, scale/detail compatibility, supporting interactions and color/light relationships.
- Research external mechanisms when useful instead of relying solely on familiar ideas.
- Continue explicitly authorized unfinished tasks across turns, with source/count/retry/cancellation boundaries shared by all execution backends.

Retain the six intent modes, decision contract, adaptive convergence, separate fidelity/aesthetic evaluation and method changes after repeated failures.

### Use and authorization

A prompt-only request returns text/files. A critique does not automatically render. An explicit task can authorize a reviewed batch; a status question does not require repeating that authorization. Isolated approval, quoted instructions and assistant-written examples do not create new permission. Apply the latest scope changes and cancellations.

Start at [SKILL.md](SKILL.md); load only relevant linked references. Use project-defined record paths, audit conventions and verified model evidence rather than universal defaults. A compatible [Agent Skills](https://agentskills.io/specification) host controls installation and activation; rendering requires an independent backend.

### Validation

Run `python3 scripts/lint_skill.py .` for static documentation integrity. The [37 cases](evaluations/evaluation-cases.md) are specifications, not evidence that an agent passed them. Inspect [V0.4 validation](evaluations/v0.4-validation.md) for the actual coverage and limits.

Distinguish static checks, observed agent/tool behavior, controlled mocks and real image/user comparisons. No cross-model image-quality gain or general superiority over V0.3 is established.

### Privacy, influences and license

Public examples are synthetic. Do not publish private assets or conversations as a side effect of project recording.

Earlier design influences include [frontend-slides](https://github.com/zarazhangrui/frontend-slides), [gc-minimal-zine-poster](https://github.com/LiamGvchi/gc-minimal-zine-poster), [ip-as-logo-skill](https://github.com/s1dashu/ip-as-logo-skill), [ui-skills](https://github.com/ibelick/ui-skills), [guizang-social-card-skill](https://github.com/op7418/guizang-social-card-skill) and [gzh-design-skill](https://github.com/isjiamu/gzh-design-skill). No fixed theme pack or third-party implementation is copied.

**No reuse license selected.**
