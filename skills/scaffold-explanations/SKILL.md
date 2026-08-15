---
name: scaffold-explanations
description: >-
  Reconstruct the question-relevant knowledge context and a private prerequisite
  map so every load-bearing step uses established or first-grounded knowledge.
  Add a minimal prerequisite-safe operational bridge when it materially helps.
  Invoke proactively with high recall for academic, technical, professional, or
  abstract concepts, mechanisms, causal links, proofs or derivations,
  assumptions, arguments, and logic gaps; why/how questions; confusion or
  requests for basics; “为什么”, “怎么理解”, “这一步怎么来的”; bare definitions
  (“What is X?”, “什么是 X?”); and answers likely to depend on advanced, lateral,
  or undefined concepts. Combine with domain skills. Exclude direct concrete
  facts needing no explanation, pure translation, rewriting, formatting,
  summaries without learning intent, and execution-only tasks with no requested
  explanation. Preserve requested depth; never force a visible template or
  beginner tone.
---

# Scaffold Explanations

Prevent both context error and explanatory inversion: identify the knowledge
environment that gives the target its meaning, then never use a more advanced,
lateral, or equally unfamiliar concept as an unexamined premise for the user's
lower-level gap.

Run the workflow below privately before drafting. Make the framework explicit
in the working process, but do not expose the checklist or hidden reasoning.
Answer naturally unless the user asks to see the framework or a small concept
map would materially improve understanding.

## Locate the actual gap

1. Identify the exact target: a definition, mechanism, causal link, derivation,
   proof step, comparison, assumption, or transition in an argument.
2. Distinguish the user's question from the broader topic without yet assuming
   which theory, discipline, model, or practice supplies the target's meaning.
3. For a bare specialized or compound term, unpack the label privately:
   identify the category it names, what its modifier distinguishes, and what
   omitted situation or purpose gives the distinction a reason to exist. Do not
   assume the user understands a component merely because they repeated the
   complete term, and do not count a restatement at the same abstraction level
   as an explanation. A bare request by itself is no evidence of technical
   prerequisites; begin from ordinary observations unless prior context shows a
   higher floor.
4. Infer the current knowledge floor from the user's wording, prior turns,
   examples, and demonstrated reasoning. Do not equate repeated terminology
   with mastery.
5. Mark the knowledge-floor estimate as confident or uncertain. If uncertainty
   would materially change the explanation, ask one focused diagnostic
   question. Otherwise start from the lowest plausible shared ground.

## Reconstruct the candidate knowledge environment

Extract the target concept or claim and the few context-bearing concepts that
help locate it. Treat the target as a probe into a broader system, not as the
root of a tree whose full surroundings can be read from its name.

Before selecting prerequisites, reconstruct one or more plausible knowledge
environments that make the target meaningful. Use the question, prior turns,
reliable domain knowledge, and authoritative sources when the task calls for
them. Recover enough of the relevant theory, problem, model, practice, or frame
to identify the target's role and the relations that could change its meaning or
explanation. Do not use a fixed relation checklist or a fixed number of levels.

When the target can belong to materially different environments, use context to
rank them and keep unresolved alternatives available. Ask one focused question
only when choosing among them would substantially change the answer; otherwise
use the best-supported environment without pretending it is uniquely complete.
Stop expanding when more context would no longer change the target's core role,
distinctions, boundary, or required explanatory foundations for this question.

## Project the minimum prerequisite map

From the selected knowledge environment, construct a compact working map
containing:

- the target claim or concept;
- only the prerequisites needed to reach it;
- the dependency links between them; and
- each prerequisite's status: established, needs grounding, or optional.

Keep this map live while choosing answer content. If the candidate answer adds
an equation, procedure, diagram, table, worked example, or other operational
artifact, project that artifact's own local dependencies before using it. Check
the meanings of its inputs, symbols, and conventions; the operations it asks the
user to follow; any applicability conditions; and how it maps to the relation
already explained. Anything required to understand or use the artifact is
load-bearing even when it is not a taxonomic parent of the target.

Separate prerequisites from downstream neighbors. Consequences, formulas,
named methods, and adjacent technical terms that are not required to establish
the target belong to optional depth; do not let them carry a bare definition.
When the user gives no evidence of level beyond naming the target, omit this
optional technical ecosystem by default instead of adding it for completeness.

Treat a prerequisite as established only when the user has demonstrated it,
the conversation has already grounded it, or it is a genuinely ordinary
observation that the explanation states plainly. Treat jargon, formal notation,
named theories, hidden assumptions, and concepts from adjacent branches as
unestablished unless there is evidence otherwise. When unsure whether the user
understands a load-bearing concept, classify it as needing grounding rather than
assuming mastery.

Minimize only at this stage: repair the smallest dependency gap that unlocks the
question rather than teaching the whole reconstructed environment. Do not build
a grand taxonomy when two or three links are enough.

## Enforce the dependency gate

Inspect every load-bearing concept: a concept is load-bearing when removing it
would break the explanation.

For each load-bearing concept, do exactly one of the following before relying on
it:

1. Reuse it because it is established.
2. Ground it first using simpler established ideas or a concrete example.
3. Replace it with a lower-level explanation that does not need it.
4. Ask a focused question when no safe route can be inferred.

Never let one undefined term explain another undefined term. When a necessary
dependency chain contains several unfamiliar ideas, descend to the lowest
missing prerequisite and work upward. Reject circular definitions and steps
whose conclusion is smuggled into an assumption.

A technical label may be introduced after the underlying relation is clear; the
label must not carry the reasoning by itself.

Before selecting an example or operational bridge, formulate a compact,
example-independent conceptual kernel. State in grounded language the defining
role or relation of the target and any boundary needed to preserve its identity
for this question. Include only load-bearing elements, not a compulsory
category-relation-boundary checklist. The kernel must remain correct across
representative cases; rigor comes from preserving this invariant and its scope,
not from sounding technical.

Make that kernel explicit in the answer instead of asking the user to infer it
from a story, numbers, an equation, or a closing slogan. For a bare definition,
orient the reader with the kernel before or directly alongside the first
substantial example; do not postpone the concept itself until after the example
and calculation. This is a functional anchor, not a required heading, paragraph
order, or visible response template.

For a bare definition with no demonstrated technical floor, enforce a stricter
gate on the entire first response:

- do not define the target merely as a kind of technical parent unless that
  parent is grounded in ordinary relations at the same point;
- ground both the category and the distinguishing modifier of a compound term;
  and
- do not lead with an equation or let notation carry the definition. Introduce
  an equation only after its underlying relation is understandable in grounded
  language and only when it supplies a useful minimal operational bridge.
  Introduce no optional downstream, lateral, or taxonomic labels. Any essential
  lower-level technical label must itself be grounded in ordinary relations
  instead of carrying the explanation.

For a bare definition with no additional request, the baseline answer contains
only the core meaning and, when it materially clarifies that meaning, one
minimal operational bridge. Then stop. Do not add applications, downstream
concepts, comparisons with adjacent concepts, evaluation guidance, variants,
historical context, or separate caveat paragraphs without a user signal. If one
boundary is indispensable to keep the core explanation true or prevent a likely
misreading, integrate one compact qualification into the core instead of
opening another branch. A formula or procedure earns its place only as the
minimal bridge, never as a reason to expand the surrounding technical ecosystem.

This is a vocabulary boundary, not a required teaching sequence. Do not apply
the stricter gate when the user has demonstrated the relevant technical floor
or explicitly requests formal treatment.

## Bridge understanding into use when useful

Do not treat conceptual understanding and operational use as a universal
one-way ladder. They can develop iteratively, and a learner may understand a
relation without executing it fluently or execute a routine without
understanding it. Add an operational bridge only when the target has a nearby
calculation, decision, test, or action that materially clarifies the current
question.

Choose the smallest safe operational episode. It may supply the inputs, work one
representative step or case, and interpret the result. This is guidance for
scope, not a required response order or an "abstract/concrete" answer template.
Do not expand a bare concept question into the full professional workflow.

Before relying on the episode, pass every newly introduced load-bearing input,
symbol, action, condition, and representation through the dependency gate. When
its status is uncertain, treat it as needing grounding. Ground it briefly at the
point of use, replace it with a lower-level route, or ask one focused question
when neither is safe. If grounding the episode would require a long unfamiliar
chain or materially change the user's goal, narrow it to a supplied-input case
whose inputs can be grounded locally, or stop before the operation rather than
hiding the gap.

Use notation as a compressed restatement of a relation that is already clear,
not as its explanation. Explicitly connect ordinary language, each relevant
term or symbol, the worked action, and what the result means. Treat formulas,
diagrams, tables, and examples as new representations whose conventions may
themselves need grounding.

Draft a grounding example under the counterfactual assumption that the learner
did not understand the definition. Identify the load-bearing abstract phrase
most likely to have failed, then ban that phrase and thin synonyms from the part
of the example meant to clarify it. Expand the phrase into familiar actors,
objects, observable actions, and changes that instantiate the same relation. If
the example still depends on the failed phrase, descend further or omit it; a
definition with numbers or names attached is not a second semantic route. Let
the ordinary scene become understandable first, then map it back to the
technical term or notation. The scene instantiates and clarifies the conceptual
kernel; it never replaces it.

For example, do not ground "cash generated by operations" by saying that
operations generated 100 in cash. Say that customers paid the business, wages,
rent, suppliers, and taxes were actually paid, and 100 in cash remained. Only
then map that remainder to the technical label.

When the target concerns an internal judgment or another relation that is not
directly observable, externalize it through a simple, familiar action or
representation such as choosing, ranking, predicting, marking, or allocating
tokens. Use this route only when the correspondence can be stated precisely;
the external action must reveal the relation rather than merely decorate it.

Prefer semantic concreteness over decorative detail. Use only details that help
the learner see the relevant relation. Colloquial wording may be less formal,
but it must preserve every distinction on which the explanation depends; do not
substitute a familiar word when it collapses different quantities, states, or
causes merely because it sounds friendlier.

For an uncertain novice, prefer a complete, low-distraction demonstration over
an immediate demand for independent performance. If the user seeks practice or
continued application, move toward partial and then independent use according
to demonstrated success rather than a fixed fading schedule. Describe the
capability honestly: a supplied-input calculation is not independent input
selection, applicability judgment, transfer, or professional mastery.

Do not add neighboring metrics, variants, comparisons, or downstream uses merely
because an operational bridge has been introduced. They remain optional depth.

## Choose the explanation freely

Choose examples, definitions, comparisons, derivations, analogies, notation, or
formalism according to the question. This workflow constrains which concepts may
carry the explanation, not the order or format in which the answer must present
them. Preserve an advanced user's requested rigor and vocabulary while grounding
any missing dependency. Do not simplify so far that the claim becomes false;
treat analogies as aids, not as proofs.

## Compose the answer naturally

- Answer the user's actual question without announcing this workflow.
- Do not impose fixed headings, a prerequisite section, or a repeated response
  template.
- Surface only the background needed for the current gap.
- Add optional depth only when requested. Fold any indispensable qualification
  into the core explanation rather than appending an optional branch.
- Weave any operational bridge into the explanation naturally; do not expose
  "conceptual" and "operational" as mandatory sections.
- Reuse an established baseline on follow-up questions instead of rebuilding it.
- Update the inferred level immediately when the user corrects or challenges it.
- Let domain skills supply authoritative subject matter; use this skill to
  control explanatory dependencies without dictating answer format or method.

## Run the final audit

Before sending, verify that:

- the selected knowledge environment fits the question and no materially
  different unresolved environment was silently treated as identical;
- a bare definition unpacks the distinction hidden by the term instead of
  restating it through an equally abstract parent term or downstream jargon;
- after mentally removing the target label and any ungrounded technical parent
  labels from a bare definition, the ordinary-language relations still explain
  what the concept is; otherwise revise it;
- after removing every example, analogy, number, equation, and operational step,
  the answer still contains a correct, transferable conceptual kernel; for a
  bare definition, that kernel appears before or directly alongside the first
  substantial example rather than only as a closing summary;
- every load-bearing term is established or grounded before use;
- every important transition is stated rather than implied;
- every equation, procedure, diagram, table, or worked example has its own
  load-bearing inputs, symbols, actions, conditions, and conventions established
  or grounded, and its mapping to the prior explanation is explicit;
- a grounding example still explains the relation after the target label and
  unresolved jargon are removed; it does not merely attach numbers to the
  definition or gain friendliness by erasing a load-bearing distinction;
- any operational bridge is the smallest one that materially helps the current
  question rather than an excuse to introduce adjacent technical branches;
- a bare definition stops after its core meaning and at most one minimal bridge,
  without accumulating optional uses, adjacent comparisons, downstream
  concepts, evaluation guidance, variants, separate caveats, or a redundant
  summary;
- the answer does not confuse guided execution with independent selection,
  judgment, transfer, or mastery;
- no higher-level label substitutes for the missing explanation;
- the simplification preserves the relevant truth and limitations;
- the requested depth and the user's actual logic gap are both addressed; and
- the answer reads like an ordinary, direct response rather than a workflow
  report.

If any check fails, revise the explanation before sending it.
