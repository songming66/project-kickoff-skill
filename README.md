# Project Kickoff · 项目启动与交付

一个中文 Codex Skill。输入项目想法，它会梳理首版范围、设计轻量架构、拆出可直接开工的任务，并把验收方法写清楚。适合从零立项，也能接手已有仓库。

[下载独立安装包](https://github.com/songming66/project-kickoff-skill/releases/latest/download/project-kickoff.zip) · [看一份完整案例](examples/csv-import.md) · [查看 Skill 规则](skills/project-kickoff/SKILL.md)

## 试一次

```text
$project-kickoff 我想从 CSV 批量导入本地待办。先写三份项目文档，
重点考虑导入失败时如何保护原有数据，给出第一张任务卡。暂时不用写业务代码。
```

在[案例](examples/csv-import.md)里，“保护原有数据”被写成了一个能亲手验证的步骤。

> 原清单只有“还书”。选择一份第三行标题为空的 CSV，页面应标出第 3 行并禁用确认。重启应用后，清单仍然只有“还书”。

| 产物 | 解决的问题 |
| --- | --- |
| [PRD.md](skills/project-kickoff/assets/PRD.md) | 用户要完成什么，哪些留到下版，什么结果算通过 |
| [ARCHITECTURE.md](skills/project-kickoff/assets/ARCHITECTURE.md) | 哪个模块能写入数据，技术风险怎么验证，如何运行项目检查 |
| [STATUS.md](skills/project-kickoff/assets/STATUS.md) | 从哪个版本开始，谁做哪一步，实际跑过哪些测试，出了问题如何恢复 |

## 安装到 Codex

把下面这句话发给 Codex 即可指定仓库和 Skill 路径。

```text
请用 $skill-installer 安装 https://github.com/songming66/project-kickoff-skill/tree/main/skills/project-kickoff
```

也可以下载 [project-kickoff.zip](https://github.com/songming66/project-kickoff-skill/releases/latest/download/project-kickoff.zip)，解压后将整个 `project-kickoff` 文件夹放进项目的 `.agents/skills/`。如果想在不同项目中共用，改放到个人的 `~/.agents/skills/`。选一个位置即可。详见 [Codex 的 Skill 加载说明](https://developers.openai.com/codex/skills/)。

## 也可以只用其中一步

- **讨论想法**　`$project-kickoff 帮我评估这个需求，给出最小验证实验。只在对话里回复。`
- **准备开工**　`$project-kickoff 检查当前仓库的 Git 基线和已有质量检查，列出真实可运行的命令，保留未提交改动。`
- **接手项目**　`$project-kickoff 对照现有实现和 PRD，给导出功能补齐验收条件，沿用已有文档。`
- **复验交付**　`$project-kickoff 按任务 T1 逐项验收，区分自测和复验，写清证据与未运行原因。不要改代码或发布。`

单人即可使用。多智能体协作时，任务卡可以直接交接给获准的执行方。Skill 不绑定具体模型、密钥或外部任务平台。

## 可选的模板工具

项目已有同类文档时，优先更新原文。新项目可以用以下脚本在 `docs/` 下生成三份空白模板。脚本只使用 Python 3.9+ 标准库。请在本仓库根目录运行，将示例路径换为真实的项目根目录。

```sh
# 查看会创建哪些文件
python skills/project-kickoff/scripts/init_docs.py "path/to/project"

# 生成缺少的文件，保留已有的同名文件
python skills/project-kickoff/scripts/init_docs.py "path/to/project" --write

# 运行模板工具的测试
python -m unittest discover -s tests -v
```

脚本只负责文件初始化。实际需求、技术选择和测试结果由 Skill 根据任务与项目情况整理。
