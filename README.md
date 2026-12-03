# kongusen-skills

面向 Agent 的独立 Skill 集合。每个 Skill 都是一个可以单独安装、调用和维护的能力包，包含入口说明、参考资料、模板、示例和必要的校验脚本。

## 当前 Skill

### [domain-modeling](domain-modeling/)

用于把一个陌生领域、业务材料或已有模型整理成可验证、可修订的领域模型。它覆盖：

- 领域边界与建模目标
- 核心对象、身份、职责和生命周期
- 具有方向、基数和时序语义的关系
- 带前置条件、后置条件和失败行为的动作契约
- 状态与状态转换
- 规则与不变量
- 反例和异常场景
- 证据映射、验证状态和专家校准问题
- 模型修订与版本记录

入口文件是 [`domain-modeling/SKILL.md`](domain-modeling/SKILL.md)，包内还有 Markdown 模板、YAML 注册表、参考方法和示例。

## 使用方式

将需要的 Skill 目录复制到 Agent Skills 客户端使用的 skills 目录，然后在提示词中显式调用，例如：

```text
Use $domain-modeling to build a testable domain model with objects, relationships,
actions, states, counterexamples, and evidence gaps.
```

对于简单的概念解释，不需要运行完整流程。复杂领域分析可以按阶段加载 `references/` 下的对应方法，并使用 `templates/` 生成结构化产物。

## 仓库结构

```text
kongusen-skills/
└── domain-modeling/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    ├── templates/
    ├── examples/
    ├── scripts/
    └── README.md
```

## 校验

在 Skill 目录中运行：

```bash
python3 domain-modeling/scripts/validate_package.py domain-modeling
```

校验器会检查入口文件 frontmatter、YAML 文件、包内 Markdown 链接以及验证状态标签。

## License

当前 Skill 使用 MIT License，详见 [`domain-modeling/SKILL.md`](domain-modeling/SKILL.md) 的 metadata。
