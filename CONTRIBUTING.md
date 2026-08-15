# Contributing / 参与贡献

Thank you for improving Scaffold Explanations. 感谢你帮助改进这个 Skill。

## Good contributions / 适合的贡献

- A real prompt where an answer relied on a more advanced or equally unfamiliar concept.
- A false-positive or false-negative trigger case.
- A change that improves prerequisite grounding without imposing a visible template.
- A correction that preserves conceptual rigor while making the explanation easier to enter.

欢迎提交真实解释失败案例、误触发或漏触发案例，以及在不强制固定回答结构的前提下改进前置知识控制的方法。

## Before a pull request / 提交前

1. Keep runtime files limited to `skills/scaffold-explanations/SKILL.md` and its `agents/openai.yaml` metadata unless a new runtime dependency is genuinely necessary.
2. Add or update a representative case in `evals/cases.json` when behavior changes.
3. Run:

   ```bash
   python3 scripts/validate_repository.py
   ```

4. Explain the user-visible failure, the proposed invariant, and the trade-off introduced by the change.

请描述修改前用户会在哪里无法理解、修改后守住了什么原则，以及可能带来的触发范围或回答长度变化。

## Design invariants / 设计底线

- Do not let ungrounded terminology carry a load-bearing step.
- Do not confuse a private prerequisite map with a mandatory teaching sequence.
- Do not replace a precise conceptual kernel with an example.
- Do not expand a bare definition into an unrequested technical ecosystem.
- Do not expose hidden reasoning; provide only a concise public concept map when useful or requested.

By contributing, you agree that your contribution is licensed under the repository's MIT License.
