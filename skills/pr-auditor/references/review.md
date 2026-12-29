# Review checks

Select checks by the changed behavior and its real downstream effects. For every proposed finding identify what can go wrong, who is affected and the smallest useful change.

## Business rules and compatibility

Trace acceptance criteria through positive, negative and boundary cases. Check states, transitions, permissions, tenant isolation, time zones, rounding, amounts and currency only where applicable. Compare old and new public types, response shapes, events, defaults, config and migration order. Confirm whether callers depend on the old behavior. Distinguish intentional contract changes from regressions.

## Clean Code and comments

Apply Robert C. Martin's Clean Code pragmatically. Look for misleading names, mixed abstraction levels, unrelated responsibilities, hidden mutations, duplication of domain rules, unused code, needless dependencies and speculative abstractions. Check nested conditionals, magic numbers and empty or error-swallowing handlers. Prefer guard clauses that preserve validation order, named domain values and explicit error handling. Explain the specific maintenance cost. Avoid arbitrary length thresholds or requiring a pattern by name.

Recommend removing a comment only after reading adjacent code and confirming no useful information would disappear. In frontend code favor self-explanatory names and remove obvious narration. Inspect ESLint, Sonar, compiler and coverage directives against configuration. Preserve justified exceptions and never recommend removal solely because a directive is present. In backend code check business rationale, transaction boundaries, compatibility and external constraints first. Preserve essential context, public documentation and legal notices in either layer. If uncertain, omit the removal suggestion. Correct misleading explanations when deleting them would lose important context.

## Design, UI and services

Consider composition or shared hooks for repeated UI behavior, reducers for complex transitions, Adapter at provider boundaries, Strategy for distinct interchangeable rules, and Repository only for a useful persistence boundary. Compare with simpler alternatives. Do not propose new features. Flag large optional redesigns separately.

Check loading, empty, error and retry states, double submission, stale results, listener cleanup, keyboard access, accessible labels and localization. Check iframe messaging boundaries, expected sender and origin, payload schema and sensitive data handling when relevant.

Review transaction scope, duplicate effects, concurrent changes, timeouts, partial failure and safe recovery. Check database constraints, migration compatibility, data preservation and rollback. Trace repeated queries and unbounded collections. Require evidence before asserting performance impact. Check whether errors remain diagnosable without exposing private information. Inspect dependency changes, lockfile drift and available CI alerts.

## Defensive checks

Review whether the change preserves existing access controls, validation, safe data handling, secret hygiene and logging policies. Use documented requirements, existing safeguards and available scanner reports as evidence. Do not expose credentials or personal data. Redact sensitive values, avoid exploit instructions and keep remediation focused on protective controls.

## Tests

Map each changed behavior to assertions, including rejection paths, boundary values, retries, regression cases and relevant integration or contract checks. Inspect existing shared fixtures and suites before declaring a gap. Look for assertions that cannot fail, excessive mocks hiding behavior, shared mutable state, flaky timing, disabled tests and weakened coverage thresholds. Do not equate a coverage percentage with correctness.

For missing tests, specify the smallest useful test level, setup, action and observable expectation. Explain what regression would escape. Prefer behavioral assertions. For a defect include the regression test in the same draft when possible. If access is partial, specify which suites were visible. Never infer passing tests from inspection.
