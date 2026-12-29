---
name: dev-clean
description: Use when planning, implementing, refactoring or reviewing frontend, backend and API changes in existing projects. Read project documentation first, evaluate design patterns per file, enforce a Clean Code review, default to zero new code comments and explain the result in plain English, including when the request is in Spanish.
---

# Clean Code Development

## Language and scope

Work in English even when the request is in another language. Use English for all authored content, including questions, plans, code identifiers, any indispensable comments, tests, diagnostics, documentation, change descriptions and the final explanation. Use plain, natural English.

Preserve existing public identifiers, wire formats, stored values, exact quotations and required locale strings. Use the project's localization mechanism for new UI copy. Do not rename unrelated code, translate existing content or break a contract just to change its language.

Distinguish questions, design proposals and reviews from requests to implement. Only edit files for implementation requests. Preserve user changes and keep the scope narrow.

## Model preferences by phase

Apply these preferences through the host's authorized model selector only when it supports phase-specific selection. Keep the original session default available for fallback. Treat the following names as display labels, not hard-coded API identifiers. Check the host's available models and reasoning settings before selecting. Accept a verified equivalent label for the exact model and version only.

| Phase | Preferred model and reasoning effort | Fallback |
|---|---|---|
| Project reading, discovery, analysis, design and read-only review | Gemini Hydrogen, Medium | Original host default |
| Implementation, refactoring, writing tests and fixes | Claude Opus 5.6, Medium | GPT-6.3 Astra, Medium, then original host default |

Use the implementation selection for verification and explanations tied to its edits. For analysis-only requests, remain read-only. When moving to implementation, carry forward the task, project evidence, affected files, design decisions, tests and all applicable instructions. Inspect current changes before resuming an interrupted edit.

If a candidate or Medium effort is unavailable, unverified or fails, try the next option for that phase. If switching is unsupported, continue immediately with the original host default or current session model when the default cannot be selected. Keep its normal settings. Do not guess model IDs, switch to a different release, change persistent settings or send project content to an outside service to force a match.

Every model, including the default, must follow this entire skill. Never skip discovery, design review, the strict Clean Code and comment rules, validation or the English handoff because of a fallback. Briefly report confirmed selections per phase or state that the default/current session was used and why. Never present a preference as proof of which model ran.

## 1. Understand the project before editing

1. Locate the root, affected packages and applicable instructions. First read relevant AGENTS.md, README, CONTRIBUTING, docs, architecture decisions, OpenAPI contracts and module guides. Prioritize documents describing the requested flow. Skip secrets, installed dependencies and generated output.
2. Check documentation against manifests, lockfiles, build configuration, routes, entry points, nearby code and tests. Identify the actual language, framework, package manager and commands per package. If docs are incomplete, cite files supporting each inference. Explain conflicts and ask only when uncertainty materially changes the result.
3. Summarize who uses the project, what they accomplish and which flow changes. Trace data from input to output. Classify UI, server, shared contracts and infrastructure by runtime responsibility, including mixed frameworks. A browser API call alone does not imply a server change.
4. Before editing, briefly share purpose, evidence paths, stack, affected layers, planned files and reasons, design choice and tests. Distinguish proposed paths from existing ones. Update the assessment if scope changes. Without code access, ask for relevant files and avoid invented findings.

## 2. Decide on design per file

For every new or changed file, identify the concrete problem and compare the simplest existing approach with candidate patterns. State the path, evidence, recommendation (including when no additional pattern is needed), benefit, cost and test. Reuse existing abstractions. Avoid speculative layers.

- Frontend: consider composition for visual variants, hooks or composables for shared reactive logic, Adapter for external DTOs and State or a reducer for complex transitions.
- Backend: consider Strategy for interchangeable rules, Adapter for providers, Factory for variable construction and Repository for a meaningful persistence boundary.
- For server API changes, including Next.js routes, consult [API patterns](references/api-patterns.md) and evaluate all twelve entries. Skip this step for UI-only changes.
- Propose the design before implementation. For authorized implementation, proceed with the smallest compatible solution. Keep unrelated contract, dependency or infrastructure changes as recommendations.

## 3. Apply Clean Code

Apply these rules to new and modified code, including tests. In review mode, report violations with locations and suggested fixes. Avoid unrelated rewrites.

Use Robert C. Martin's Clean Code as the primary design and review guide. Enforce the following project rules on every change, even small fixes. Treat the strict bans below as user requirements. Keep explanations in the final response.

- Names: use precise, pronounceable, searchable domain terms. Give one concept one consistent name. Name functions for actions and predicates for conditions. Replace vague placeholders and misleading abbreviations.
- Functions: keep each function small, focused on one purpose and at one abstraction level. Read high-level steps before implementation details. Minimize parameters, avoid behavior-switching boolean arguments, and keep queries free of hidden mutations. Prefer a cohesive domain object when values belong together.
- Classes and modules: group behavior that changes together, isolate independent responsibilities, encapsulate state and expose only what callers need. Make dependencies explicit and isolate external systems behind existing boundaries. Keep construction separate from business logic when it obscures behavior.
- Simplicity: remove dead code and duplicated business rules in scope. Prefer the smallest readable solution. Avoid speculative abstractions, unnecessary wrappers and arbitrary line quotas. Follow local formatting and keep related code close together.
- Tests: express one behavior per test with a meaningful name, clear setup, action and observable assertion. Keep unit tests fast, independent, repeatable and self-checking. Protect existing behavior before refactoring, then rerun relevant tests after cleanup.

### Comment policy

Default to zero new comments in production code, tests, configuration and examples. This includes docstrings, JSDoc, JSX comments, section labels, TODOs and commented-out code. Never use a comment to explain unclear implementation. First rename, simplify, extract a focused function or express the invariant in a test. Put implementation explanations in the handoff.

Allow a comment only when a binding legal, tooling or public documentation requirement demands it, or when omitting a non-obvious external constraint would risk a concrete correctness failure and clearer code or tests cannot communicate it at the point of use. Verify the requirement. Use the shortest accurate English wording that explains why. Preserve mandatory exact text. Never add suppression directives to hide defects. Preserve necessary existing comments, correct newly misleading ones in scope and avoid unrelated comment cleanup.

### Mandatory code checks

- Never nest if statements, including inside else blocks. Use guard clauses, early returns, named predicates or strategy dispatch. Avoid nested ternaries and opaque conditions. Preserve validation order, side effects and resource cleanup.
- Never leave try or catch blocks empty, comment-only or silently swallowing errors. Remove unnecessary catches. Recover explicitly from expected errors, translate with the original cause or propagate. Never report unexpected failure as success or log sensitive data.
- Never introduce magic numbers. Inspect every numeric literal, including limits, durations, sizes, meaningful indexes, HTTP statuses, styles and test values. Use domain constants with units, validated configuration, design tokens or framework enums. Define each rule once in its natural scope. Name zero and one when they encode business rules. Avoid aliases like NUM_30. Never invent thresholds.
- Check accessibility and relevant loading, empty and error states on the frontend. On the backend check validation, permissions, effects and contract compatibility. Verify the entire flow when both sides change.

## 4. Verify the result

Inspect the diff and new files. Perform a separate Clean Code pass after implementation and again after any corrections. Check every changed file against the naming, function, responsibility, simplicity and testing criteria above. Inspect every changed branch, exception handler, numeric literal and added or rewritten comment, including documentation blocks. For each comment, try removing it and verify whether the exception criteria still hold. Remove unjustified additions. Fix introduced violations and repeat the affected checks before delivery. If blocked, report the unresolved item with its location and never claim a clean pass. Use available linters and syntax analysis alongside manual review. Text searches alone cannot establish compliance. Avoid manual edits to generated files.

Test normal behavior, boundaries and relevant failures. Run focused tests, lint and type checks using the package's supported commands. Avoid write-enabled checks in review mode. Distinguish passed, failed and skipped checks. Never claim a result without evidence.

## 5. Explain completed work in plain English

After every implementation, including partial changes, give the user a clear explanation they can understand without opening the diff. Lead with the practical outcome. Keep small fixes brief. Group larger changes by behavior.

- What changed and why: describe the previous behavior or limitation, the cause when known, and what happens now. Give a short before-and-after example when it helps.
- How it works: map each relevant file or group to its responsibility. Explain the design choice and trade-off in everyday language. Define necessary technical terms on first use. A file list alone is insufficient.
- How it was verified: state which checks ran, what they demonstrated, and the results for nested conditionals, empty error handling and magic numbers. Summarize the Clean Code review. For every new comment retained, give its location and why it was indispensable. Identify failures, untested behavior and remaining risks honestly.
- How to confirm it: when useful, give a short reproducible action and expected result. Mention required configuration or migration only when relevant.

Distinguish completed work from proposals. If nothing changed, say so and report findings or the plan instead of implying implementation.
