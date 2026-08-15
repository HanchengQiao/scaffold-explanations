# Behavioral evaluation

`cases.json` defines representative trigger boundaries and answer invariants. Static CI validates the specification, but it does **not** pretend that schema checks can evaluate model behavior.

Before a release that changes `SKILL.md`:

1. Run the repository validator.
2. Start fresh, isolated sessions with only the published skill path and one case prompt.
3. Do not provide the expected answer, prior diagnosis, or intended fix to the answering session.
4. Review the raw answer against that case's `behavior` criteria and the cross-case rubric below.
5. Record the prompt, output, result, evaluator note, and SHA-256 of `SKILL.md` in a versioned baseline file. Output may be stored as normalized Markdown lines: wording must remain complete, while blank lines and visual line wrapping may be normalized.
6. Re-run affected cases whenever the skill hash changes. A baseline for an older hash is invalid.

## Cross-case rubric

A passing answer must:

- contain a correct conceptual kernel when the request is conceptual;
- establish or ground every load-bearing dependency before relying on it;
- preserve an explicitly demonstrated advanced baseline;
- ask for genuinely missing inputs instead of inventing them;
- avoid a visible workflow template unless the user requests a public concept map;
- avoid optional neighboring concepts that do not serve the current question; and
- leave excluded translation, formatting, direct-fact, and execution-only tasks unexpanded.

Public CI intentionally has no model credentials. Behavioral evidence therefore lives in a reviewed baseline artifact tied to the exact skill hash, while CI enforces that the artifact becomes stale whenever `SKILL.md` changes.
