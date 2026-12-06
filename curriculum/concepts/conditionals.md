---
repo: intro-activity-conditionals (first), intro-assessment-decision-making
activity: F03 Main; F04 TemperatureConversion
concepts: [C109]
gap_types: [Contextual, Debugging]
status: draft
---

# Conditionals and boolean logic
**Source:** F03 Main, F04 TemperatureConversion · **Tags:** [ADDED] · **Gap type:** Contextual, Debugging

## The problem it solves
Most useful programs act differently depending on their data: free shipping over $25, an error on bad input, a
different conversion for °C and °F. Conditionals let one program choose between paths.

## Definition
- `if (condition) { … }` runs the block only when `condition` is `true`.
- `else if (other) { … }` is checked only if every earlier condition was false.
- `else { … }` runs when nothing above matched.
- A **condition** is a `boolean` expression built from comparisons (`<`, `<=`, `>`, `>=`, `==`, `!=`) and logic
  operators: `&&` (and), `||` (or), `!` (not).
- **Short-circuit:** `a && b` skips `b` if `a` is false. `a || b` skips `b` if `a` is true.

Also: `switch` (pick by exact value) and the ternary `cond ? x : y` (a conditional expression).

## Mental model
An `if / else if / else` chain is a **sieve read top to bottom**. The first matching branch wins and the rest are
skipped. Order matters whenever conditions overlap. Put the **most specific** test first, or a broader one above it
will catch its cases.

## Minimal example
```java
int total = 32;
String shipping;
if (total >= 100) {
    shipping = "free + gift";
} else if (total >= 25) {
    shipping = "free";
} else {
    shipping = "$5.99";
}
// total = 32 → "free". Swap the first two branches and 150 would wrongly get only "free".

boolean member = true;
if (member || total >= 25) { /* … */ }
String label = (total % 2 == 0) ? "even" : "odd";
```

## When to use it
- Two or three paths based on ranges or flags.
- **Guard clauses**: check bad input first and return early, so the main path isn't nested (see
  [input-validation](input-validation.md)).

## When NOT to use it / alternatives
- **Many exact values** of one variable → `switch`, or a `Map` lookup ([maps-and-sets](maps-and-sets.md)).
- **Behavior that depends on an object's type** → polymorphism, not `if (x instanceof …)`. See
  [inheritance-and-polymorphism](inheritance-and-polymorphism.md).
- **Deep nesting** (an `if` inside an `if` inside an `if`) → combine conditions with `&&`, or use guard clauses.

## Common mistakes
- Comparing Strings with `==`. It compares identity, not text. Use `.equals` (or `.equalsIgnoreCase` for user input).
- Overlapping ranges in the wrong order.
- Off-by-one at boundaries (`>` vs `>=`). Test the boundary value itself.
- A stray semicolon `if (x > 10);` makes the body run every time.

## How it shows up in this boot camp
- [ACTIVITY] **F03** builds up step by step: one `if`; an `if / else if / else` color chain; even/odd with "the
  'Remainder' operator"; and a ranges exercise with 16, 10–20, ≥20, and ≤10. It says: "A good practice is to take the
  most restrictive condition and check it first (like 16), then work your way to the most broad condition." That is
  the sieve model. *(Flag: this exercise reuses the heading "Determining a color".)*
- [ACTIVITY] **F04 TemperatureConversion**: "they could enter a capital or lowercase letter! It's probably best to check
  for both." `unit.equalsIgnoreCase("c")` handles that in one call.

## Check yourself
1. `x = 16`. In what order must you test "exactly 16", "between 10 and 20", and "20 or greater" so that 16 prints "16!"?
2. Why might `if (name == "Ann")` be false even when the user typed Ann?
3. `if (list != null && list.size() > 0)` — why doesn't this crash when `list` is `null`?
4. When would you replace an `else if` chain with polymorphism?

<details><summary>Answers</summary>

1. "Exactly 16" first. "Between 10 and 20" also matches 16, so it must come after.
2. `==` compares whether they are the same object. Text read from input is a different object. Use
   `"Ann".equals(name)`.
3. Short-circuit: when `list != null` is false, `&&` never evaluates `list.size()`.
4. When the branches pick behavior by the *kind* of object (e.g. `if type == HUNTER … else if type == DOCTOR`). Give each
   kind its own class with an overridden method.
</details>
