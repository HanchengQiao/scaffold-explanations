# Scaffold Explanations

English | [简体中文](README.md)

[![Validate](https://github.com/HanchengQiao/scaffold-explanations/actions/workflows/validate.yml/badge.svg)](https://github.com/HanchengQiao/scaffold-explanations/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An explanation skill for ChatGPT and Codex. Before answering a professional, academic, technical, or abstract question, it reconstructs the knowledge context relevant to that question and makes sure every load-bearing concept is either established or grounded in simpler language first.

## Supported surfaces

- **Standalone skill:** ChatGPT desktop, Codex CLI, and the Codex IDE extension.
- **After plugin installation:** the bundled skill can be used in Chat and Work on ChatGPT web, desktop, and mobile, as well as Codex in the ChatGPT desktop app and Codex CLI.
- The Codex IDE extension does not currently support plugins; use the standalone skill there.

This repository currently provides the standalone skill and valid plugin-package source, but it is not listed in OpenAI's universal plugin directory.

Its central target is explanatory inversion: a learner is stuck on a relatively basic concept, but the answer tries to explain it with more advanced, equally unfamiliar, or undefined terminology.

> Do not make one unlearned concept a prerequisite for explaining another.

## What it does

Before drafting, the skill privately:

1. Locates the actual gap: a definition, causal link, derivation, assumption, proof step, or jump in an argument.
2. Reconstructs the relevant knowledge environment instead of assuming knowledge is a fixed tree.
3. Projects the smallest prerequisite map needed for the current question and marks what is established versus what still needs grounding.
4. Applies a dependency gate to every concept the explanation cannot work without.
5. States a rigorous conceptual kernel that remains correct without the example, then adds only the smallest useful calculation or operational bridge.
6. Answers naturally instead of exposing the workflow as a mandatory response template.

The private working map is not shown by default, and the skill does not ask the model to reveal hidden reasoning. When requested, it may provide a small, publicly checkable concept-dependency map.

## What it does not do

- It does not force a beginner tone when the user has demonstrated an advanced baseline.
- It does not impose a fixed definition-example-formula structure.
- It does not expand every answer into neighboring terminology, history, or downstream applications.
- It does not let a story or a numerical example replace a precise conceptual definition.
- It does not replace domain skills. Domain skills supply authoritative subject matter; this skill controls explanatory dependencies.

## When it triggers

The description intentionally favors recall for:

- “What is X?”, “Why?”, “How should I understand this?”, and “Where did this step come from?”
- professional, academic, technical, and abstract concepts
- mechanisms, causal links, proofs, derivations, assumptions, and arguments
- confusion, requests for basics, and logic gaps
- answers likely to depend on advanced, lateral, or undefined concepts

It normally excludes direct fact lookups, pure translation, rewriting, formatting, summaries without learning intent, and execution-only tasks that do not request an explanation.

## Install

### Recommended: Skill Installer

Invoke `$skill-installer` in Codex and ask it to:

```text
Install the scaffold-explanations skill from
https://github.com/HanchengQiao/scaffold-explanations/tree/main/skills/scaffold-explanations
```

Codex normally detects the new skill automatically. Restart Codex if it does not appear.

### Manual user-scoped install

```bash
git clone https://github.com/HanchengQiao/scaffold-explanations.git
mkdir -p ~/.agents/skills
ln -s /absolute/path/to/scaffold-explanations/skills/scaffold-explanations ~/.agents/skills/scaffold-explanations
```

Replace `/absolute/path/to` with the real absolute path to the clone. Before creating the link, make sure the destination does not already contain a skill with the same name. You can also copy `skills/scaffold-explanations` into `~/.agents/skills/`.

On Windows, copy that folder to `%USERPROFILE%\.agents\skills\scaffold-explanations`.

### Repository-scoped install

Copy or link `skills/scaffold-explanations` to this path inside the target repository:

```text
.agents/skills/scaffold-explanations
```

Codex scans `.agents/skills` from the current directory up to the repository root.

## Use

Explicit invocation:

```text
$scaffold-explanations What is a prior distribution?
```

```text
$scaffold-explanations Why is this proof step valid? Do not assume I know the intermediate terms.
```

In ChatGPT, use `@` to select a skill. In Codex CLI or the IDE extension, use `/skills` or type `$`. Because this skill allows implicit invocation, ChatGPT or Codex may also select it when the request matches its description.

## How it changes an answer

| User question | What the skill checks |
| --- | --- |
| “What is a prior distribution?” | The user may know “distribution” without understanding the time boundary and object of judgment hidden by “prior.” |
| “Explain free cash flow.” | State the precise conceptual kernel first. If a formula is added, ground operating cash and long-term investment through ordinary cash receipts and payments. |
| “What is Pareto optimality?” | Do not silently assume utility, preference, feasible allocation, or trade-off; select only the prerequisites the current explanation actually needs. |
| “Where did this step come from?” | Recover the omitted rule, assumption, or equivalence instead of restating the conclusion. |

These are not answer templates. The skill constrains which concepts may carry the explanation, not the order in which the response must be written.

## Skill and plugin packaging

The repository root is also a valid skills-only plugin package:

```text
.codex-plugin/plugin.json
skills/scaffold-explanations/
```

For GitHub installs, ordinary users should currently prefer the standalone skill methods above. The repository root follows the skills-only plugin package structure, but it contains no local marketplace entry and does not modify a user's marketplace configuration. Local plugin testing still requires wiring the clone into a configured local marketplace through the official workflow.

This package has not been submitted to or listed in OpenAI's universal plugin directory. A future submission must satisfy the publisher identity, listing, legal-link, asset, testing, and review requirements in effect at that time; public source code on GitHub does not complete those steps.

OpenAI's skill paths, invocation methods, and plugin distribution model continue to evolve. Refer to [Build skills](https://learn.chatgpt.com/docs/build-skills), [Plugins](https://learn.chatgpt.com/docs/plugins), [Package your plugin](https://developers.openai.com/plugins/build/plugins), and [Submit plugins](https://developers.openai.com/plugins/deploy/submission) for current official guidance.

## Update and remove

- Skill Installer install: the current installer does not overwrite an existing skill in place; it aborts when the destination already exists. Find the installed path in `/skills`, move the existing `scaffold-explanations` folder to a backup location, and repeat the original `$skill-installer` request. Verify the new version before disposing of the backup, and do not overwrite or remove other skills.
- Symlink install: run `git pull --ff-only` inside the cloned repository.
- Copy install: pull the new version, then replace only the installed `scaffold-explanations` folder.
- Remove: delete the installed `scaffold-explanations` folder or symlink without touching other skills.

## Validate and evaluate

```bash
python3 scripts/validate_repository.py
```

The validator checks the plugin manifest, skill metadata, runtime-folder boundary, public-repository privacy boundary, evaluation coverage, and whether the blind-test baseline matches the current `SKILL.md` hash. GitHub Actions runs the same check on every push and pull request.

`evals/cases.json` contains representative positive triggers, negative triggers, and behavior criteria. `evals/baseline-v1.0.0.json` records isolated blind-test raw outputs tied to the current skill hash. Public CI has no model credentials, so it verifies baseline integrity and freshness instead of pretending static checks can directly judge model answers. See [evals/README.md](evals/README.md) for the full protocol.

## Privacy and security

The runtime skill contains only instructions and interface metadata. It includes no executable scripts, network calls, telemetry, or data collection. The model still operates under the host product's permissions and data policies.

See [SECURITY.md](SECURITY.md) for reporting guidance.

## Contributing

Real failure cases, trigger-boundary improvements, and better prerequisite-control methods are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. See [CHANGELOG.md](CHANGELOG.md) for version history.

## License

[MIT License](LICENSE)

This is a community project and is not affiliated with or endorsed by OpenAI.
