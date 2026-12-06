---
repo: intro-activity-manipulating-strings (first); intro-activity-methods; intro-assessment-iterating; datastruct-activity-dynamic-strings; datastruct-assessment-dynamic-lists
activity: F09, F10, F12, F16, F18; ATA 02 WordAnalyzer, 03 ATAStringBuilder
concepts: [C112, C24]
gap_types: [Definitional, Contextual, Tradeoff, Debugging]
status: draft
---

# Strings, and why `StringBuilder` exists
**Source:** F12 Main, F16 Main · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual, Tradeoff, Debugging

## The problem it solves
Most real data is text: names, sentences, CSV lines, JSON, URLs. You need to cut it up, search it, compare it, and build
new text out of pieces, and you need to do the building efficiently.

## Definition
A `String` is an **immutable** sequence of `char`s. Every "modifying" method returns a *new* String. Core methods:

| Method | Returns | Example on `"Kenzie Academy"` |
|---|---|---|
| `length()` | int | `14` |
| `charAt(i)` | char | `charAt(0)` → `'K'` |
| `substring(start, end)` | String, **end exclusive** | `substring(0, 6)` → `"Kenzie"` |
| `indexOf(s)` / `lastIndexOf(s)` | int, `-1` if absent | `indexOf("A")` → `7` |
| `split(regex)` | String[] | `split(" ")` → `["Kenzie","Academy"]` |
| `toCharArray()` | char[] | |
| `toLowerCase()` / `trim()` / `replace(a,b)` | String | |
| `equals` / `equalsIgnoreCase` / `startsWith` / `contains` | boolean | |

A **`StringBuilder`** is a *mutable* buffer: `append`, `insert`, `replace(start, end, str)`, `deleteCharAt`,
`reverse`, then `toString()`.

## Mental model
A String is a **printed label**: to "change" it you print a new label and throw the old one away. Gluing 1,000 words
with `s = s + word` prints 1,000 ever-longer labels, so the total copying grows with the *square* of the length. A
`StringBuilder` is a **whiteboard** you keep writing on. It occasionally gets a bigger board (ATA Module 03 makes you
build exactly this).

## Minimal example
```java
String line = "  Ada, Grace , Linus ";
String[] names = line.trim().split("\\s*,\\s*");     // ["Ada","Grace","Linus"]

int firstSpace = "Grace Hopper".indexOf(' ');
String last = "Grace Hopper".substring(firstSpace + 1);   // "Hopper"

// "A, B, and C." built efficiently
StringBuilder sb = new StringBuilder("Invited: ");
for (int i = 0; i < names.length; i++) {
    if (i > 0) sb.append(i == names.length - 1 ? ", and " : ", ");
    sb.append(names[i]);
}
sb.append('.');
System.out.println(sb);    // Invited: Ada, Grace, and Linus.

String s = "hello";
s.toUpperCase();           // result thrown away!
s = s.toUpperCase();       // now s is "HELLO"
```

## When to use it
- `String` methods for searching, slicing, and comparing.
- `StringBuilder` when building text in a loop, or from many pieces.
- `split` to break structured text (sentences, CSV) into parts.

## When NOT to use it / alternatives
- Joining a fixed few pieces once: `+` is fine and clearer. The compiler optimizes simple cases.
- Joining a collection with a separator: `String.join(", ", list)` or `Collectors.joining` ([streams](streams.md)).
- Parsing real CSV or JSON: use a library (Jackson, see [http-and-json](http-and-json.md)). Hand-written `split` breaks on
  quoted commas.
- Formatting numbers into text: `String.format("%.2f", x)`.

## Common mistakes
- `==` instead of `.equals`.
- Ignoring the return value of `toUpperCase`/`replace`/`trim` (immutability).
- `substring` end index off by one. End is **exclusive**, so `substring(3, 5)` is two characters.
- `split(".")` splits on *every* character, because `.` is a regex wildcard. Use `split("\\.")`.
- Leading/trailing punctuation and double spaces producing empty "words" after `split`.

## How it shows up in this boot camp
- [ACTIVITY] **F12** is a String-method tour on one sentence (`bestThing`): first 14 characters, last 12,
  "characters between the 3rd and 5th position … (i.e., ' b')", split into words, `indexOf("only")`, words starting
  with "b", `toCharArray`, and counting "a" and then "t" "in uppercase or lowercase".
- [ACTIVITY] **F10**: "No trailing or leading punctuation, remove that first … remove whitespace characters or empty
  strings". That's the empty-word trap from the list above.
- [ACTIVITY] **F16**: "Add each word separately using the .append method (don't use +)". Exercise Three uses
  `StringBuilder.replace` and warns "you will first have to determine the start and end index of the substring".
- [ACTIVITY] **F18**: build "You have invited: A, B, and C" with "three distinct formats … depending on the number of
  attendees" "(using StringBuilder!)".
- [ACTIVITY] **ATA 02 WordAnalyzer** debugs character-scanning logic. **ATA 03 ATAStringBuilder** has you implement
  `append/insert/charAt/deleteCharAt` yourself on a growing `char[]` (see that module's local lesson).

## Check yourself
1. What is `"programming".substring(3, 7)`?
2. After `String s = "a"; s.concat("b");`, what is `s`? Why?
3. Why is `result = result + word` inside a 10,000-iteration loop slow, and what replaces it?
4. Why can `"a.b.c".split(".")` return an empty array?

<details><summary>Answers</summary>

1. `"gram"` (indices 3, 4, 5, 6).
2. `"a"`. Strings are immutable, and `concat` returned a new String that was discarded.
3. Each `+` copies the whole accumulated string into a new one, so the work grows quadratically. Use one
   `StringBuilder` and `append`.
4. `split` takes a regular expression, where `.` matches any character, so every piece is empty and trailing empties
   are removed. Use `"\\."`.
</details>
