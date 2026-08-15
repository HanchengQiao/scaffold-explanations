# Scaffold Explanations

[English](README.en.md) | 简体中文

[![Validate](https://github.com/HanchengQiao/scaffold-explanations/actions/workflows/validate.yml/badge.svg)](https://github.com/HanchengQiao/scaffold-explanations/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

一个用于 ChatGPT 和 Codex 的解释型 Skill：回答专业、学术或抽象问题时，先重建与问题相关的知识背景，再确保解释中的每个关键概念都已经被用户掌握，或先用更基础的语言落地。

## 支持范围

- **独立 Skill**：可用于 ChatGPT 桌面应用、Codex CLI 和 Codex IDE 扩展。
- **安装为插件后**：插件中的 Skill 可用于 ChatGPT 网页、桌面和移动端的 Chat 与 Work，也可用于 ChatGPT 桌面应用中的 Codex 和 Codex CLI。
- Codex IDE 扩展目前不支持插件；在 IDE 中请使用独立 Skill 安装方式。

本仓库目前提供独立 Skill 和有效的插件包源码，但尚未进入 OpenAI 通用插件目录。

它要避免的核心问题是“解释倒置”：用户卡在一个较基础的概念上，回答却继续调用更高级、同级但陌生，或者未经解释的术语。

> 不让一个尚未理解的概念，成为解释另一个尚未理解概念的前提。

## 它会做什么

Skill 会在回答前私下完成几个判断：

1. 找出用户真正卡住的是定义、因果关系、推导步骤、假设，还是论证中的跳跃。
2. 重建使目标概念成立的相关知识环境，而不是把知识机械地假定为一棵固定的树。
3. 投影出当前问题所需的最小前置知识图，并标记哪些已经建立、哪些仍需落地。
4. 检查解释中每个不可缺少的概念；未经建立的概念必须先解释、替换，或在确实无法判断时追问。
5. 给出一个独立于例子仍然成立的严谨概念核心；必要时再加入最小的计算、操作或应用桥梁。
6. 用自然语言回答，不把内部工作流强行变成固定标题或模板。

这个内部框架不会默认展示，也不会要求模型暴露隐藏推理。用户明确要求时，可以给出简短、可公开核验的概念依赖图。

## 它不会做什么

- 不会自动把所有回答改成“初学者语气”。用户已经表现出的知识基础会被保留。
- 不会强制使用“定义—例子—公式”之类的固定结构。
- 不会为了完整而扩展一整套邻近术语、历史背景或下游应用。
- 不会用一个故事或数字例子替代严谨的概念定义。
- 不会替代金融、数学、法律、医学等领域 Skill；它负责控制解释依赖，领域 Skill 负责提供可靠知识。

## 什么时候触发

它采用偏高召回的触发策略，适用于：

- “什么是 X？”、“为什么？”、“怎么理解？”、“这一步怎么来的？”
- 专业、学术、技术或抽象概念
- 机制、因果关系、证明、推导、假设和论证
- 用户表示困惑、要求从基础解释，或指出逻辑断点
- 回答很可能依赖未定义的高级概念或相邻概念

通常不用于：直接事实查询、纯翻译、改写、格式整理、没有学习意图的摘要，以及只要求执行而没有要求解释的任务。

## 安装

### 推荐：使用 Skill Installer

在 Codex 中调用 `$skill-installer`，并告诉它：

```text
Install the scaffold-explanations skill from
https://github.com/HanchengQiao/scaffold-explanations/tree/main/skills/scaffold-explanations
```

安装完成后 Codex 通常会自动发现它；如果没有出现，请重启 Codex。

### 手动安装到个人范围

```bash
git clone https://github.com/HanchengQiao/scaffold-explanations.git
mkdir -p ~/.agents/skills
ln -s /absolute/path/to/scaffold-explanations/skills/scaffold-explanations ~/.agents/skills/scaffold-explanations
```

把示例中的 `/absolute/path/to` 换成仓库所在的真实绝对路径。创建链接前，请先确认目标位置不存在同名 Skill。也可以直接复制 `skills/scaffold-explanations` 文件夹到 `~/.agents/skills/`。

Windows 用户可把该文件夹复制到 `%USERPROFILE%\.agents\skills\scaffold-explanations`。

### 仅在某个仓库中使用

把 `skills/scaffold-explanations` 复制或链接到目标仓库的：

```text
.agents/skills/scaffold-explanations
```

Codex 会从当前目录向仓库根目录扫描 `.agents/skills`。

## 使用

显式调用：

```text
$scaffold-explanations 什么是先验分布？
```

```text
$scaffold-explanations 为什么这个证明步骤成立？请不要假定我理解中间术语。
```

在 ChatGPT 中可以通过 `@` 选择 Skill；在 Codex CLI 或 IDE 扩展中可以使用 `/skills` 或输入 `$` 选择。由于本 Skill 开启了隐式调用，当问题符合触发描述时，ChatGPT 或 Codex 也可以主动使用它。

## 它如何改变回答

| 用户的问题 | Skill 重点检查的内容 |
| --- | --- |
| “什么是先验分布？” | 用户可能理解“分布”，但不一定理解“先验”所省略的时间边界和判断对象。 |
| “解释自由现金流。” | 先给出准确概念核心；若加入公式，必须把经营现金和长期投入用更基础的现金收付场景落地。 |
| “什么是帕累托最优？” | 不能默认效用、偏好、可行配置或权衡已经被理解；只选择当前解释真正需要的前提。 |
| “这一步怎么推出来的？” | 找出推导中被省略的规则、假设或等价变换，而不是重复结论。 |

这些不是固定答案模板。Skill 约束的是“哪些概念可以承担解释”，而不是规定回答必须按什么顺序写。

## Skill 与插件

仓库根目录同时是一个有效的纯 Skill 插件包：

```text
.codex-plugin/plugin.json
skills/scaffold-explanations/
```

目前从 GitHub 安装时，普通用户优先使用上面的独立 Skill 安装方式。仓库根目录符合纯 Skill 插件包的结构要求，但不包含本地 marketplace 条目，也不会修改用户的 marketplace 配置。若要以插件方式进行本地测试，仍需按照官方流程把克隆目录接入一个已配置的本地 marketplace。

这个插件包尚未提交或上架 OpenAI 通用插件目录。未来若要提交，还需要满足届时有效的发布者身份、商店资料、法律链接、素材、测试和审核要求；GitHub 公开本身不代表完成这些步骤。

OpenAI Docs 对 Skill 的调用、加载路径和插件分发方式有持续更新；请以 [Build skills](https://learn.chatgpt.com/docs/build-skills)、[Plugins](https://learn.chatgpt.com/docs/plugins)、[Package your plugin](https://developers.openai.com/plugins/build/plugins) 和 [Submit plugins](https://developers.openai.com/plugins/deploy/submission) 为准。

## 更新与移除

- 使用 Skill Installer 安装：当前 installer 不会原地覆盖同名 Skill；目标目录已存在时会中止。先在 `/skills` 中确认当前安装路径，把现有的 `scaffold-explanations` 文件夹移动到备份位置，再重复原来的 `$skill-installer` 安装请求。验证新版本后再处理备份，不要覆盖或删除其他 Skill。
- 使用符号链接安装：在克隆的仓库中运行 `git pull --ff-only` 即可更新。
- 使用复制方式安装：拉取新版本后，再替换个人或仓库范围内的 Skill 文件夹。
- 移除：删除你安装位置中的 `scaffold-explanations` 文件夹或符号链接；不要删除其他 Skill。

## 验证与评测

```bash
python3 scripts/validate_repository.py
```

该检查会验证插件清单、Skill 元数据、运行时目录边界、公开仓库隐私边界、评测覆盖面，以及盲测基线是否与当前 `SKILL.md` 哈希一致。GitHub Actions 会在每次 push 和 pull request 时运行同一检查。

`evals/cases.json` 收录了应该触发、通常不应触发，以及回答行为应满足的代表性用例。`evals/baseline-v1.0.0.json` 保存与当前 Skill 哈希绑定的隔离盲测原始输出。公开 CI 不携带模型凭证，因此只验证基线完整性和新鲜度，不假装静态检查能够直接评判模型回答；完整流程见 [evals/README.md](evals/README.md)。

## 隐私与安全

运行时 Skill 只包含说明文本和界面元数据，没有脚本、网络请求、遥测或数据收集。模型仍会按照宿主产品本身的权限与数据政策运行。

安全问题请参阅 [SECURITY.md](SECURITY.md)。

## 参与贡献

欢迎提交真实失败案例、触发边界改进和更好的前置知识控制方法。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。版本变化记录在 [CHANGELOG.md](CHANGELOG.md)。

## 许可证

[MIT License](LICENSE)

这是一个社区项目，与 OpenAI 没有隶属或官方背书关系。
