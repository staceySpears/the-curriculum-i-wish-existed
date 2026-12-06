---
repo: ata-week-14
activity: GroupWork/KenzieJavaCompiler
concepts: [C77, C78, C79, C80, C81, C15, C16, C56, C69, C70, C57, C31, C97, C39]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# Debrief — GroupWork/KenzieJavaCompiler
**Source:** ata-week-14 / GroupWork/KenzieJavaCompiler · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [09](00-module.md)

## What you built
`BalancedCurlyBraceValidator.check(fileCharacters)`: true when every `{` has a matching `}` in order. There's also an
extension version that prints debug info. `KenzieJavaFileCompiler` runs it over sample `.java` files in `resources/`.

## Why it was designed this way
[ADDED] Bracket matching is the textbook stack problem. Running it over real files makes "balanced" concrete. The source is
explicit about scope: "This check does not perform any validation that the curly braces are in legal locations in the
file."

## What to notice
- Push only on `{`. On `}`: if the stack is empty, return false (the `rightBraceBeforeLeftBrace` test); otherwise pop.
  Ignore everything else. At the end, return `stack.isEmpty()`.
- A counter (`+1`/`-1`, fail if negative) also works for a *single* bracket type. The stack is what lets you extend to
  `()[]{}` (module 10).
- The integration tests (`compile_classWithExtraMethodBrace_returnsFalse`, …) use the resource files: real input, not
  hand-built strings.

## Where people get stuck
- Pushing every character (see flag), or checking only that the counts are equal. `}{` has equal counts but is unbalanced.

## Flags in the source
- The checked-in learner `check()` pushes every non-closing character onto a raw `Stack`, so any real file reports
  unbalanced (flag 33). `// TODO: complete this method` remains. `// TODO: uncomment to run extension code` in the compiler.
- `//CodeCite: webrewrite.com`.

## Connects forward
[stack-based matching](01-pre-stack-based-matching.md) → module 10's BalancedParens drills, which add multiple bracket types
and an emoticon rule.
