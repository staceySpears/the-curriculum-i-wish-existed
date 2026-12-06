---
repo: intro-activity-methods (first); intro-assessment-iterating; realworld-activity-input-http (overloading)
activity: F09, F10, F15 (overloaded constructors), F26 (overloaded formatURL)
concepts: [C111]
gap_types: [Definitional, Contextual]
status: draft
---

# Methods, parameters, return values, overloading
**Source:** F09 Main, F10 Main, F26 Main · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual

## The problem it solves
A `main` with 200 lines can't be read, reused, or tested. When the same steps appear three times, a fix has to be
made three times. Methods give a block of logic a **name** and **inputs/outputs**, so you can call it, test it, and
reason about it on its own.

## Definition
```java
public static int countLetter(char letter, String text) { … return count; }
// modifiers   return  name        parameters             body
```
- **Parameters** are the inputs. Java passes a **copy of each value**. For objects, that value is a reference, so the
  method can change the object but can't make your variable point somewhere else.
- **Return type** is the single output (`void` = none). `return` ends the method.
- **`static`** means the method belongs to the class, not an object. Call it as `Main.countLetter(…)` or just
  `countLetter(…)` from inside `Main`. (Instance methods come with [classes-and-objects](classes-and-objects.md).)
- **Overloading**: several methods share a name with different parameter lists (`formatURL(String k, String v)`
  and `formatURL(String k1, String v1, String k2, String v2)`). The compiler picks one by the arguments.
- **Signature** = name + parameter types (not the return type).

## Mental model
A method is a **vending machine**: specific coins in (parameters), one item out (return value), and the inside is
none of the caller's business. If you can describe what a method does in one sentence without "and", it's the right
size.

## Minimal example
```java
public class TextTools {
    public static int countVowels(String s) {
        int n = 0;
        for (char c : s.toLowerCase().toCharArray()) {
            if ("aeiou".indexOf(c) >= 0) n++;
        }
        return n;
    }

    public static String repeat(String s) { return repeat(s, 2); }      // overload delegates
    public static String repeat(String s, int times) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < times; i++) sb.append(s);
        return sb.toString();
    }

    public static void main(String[] args) {
        System.out.println(countVowels("Kenzie Academy"));   // 6
        System.out.println(repeat("ab"));                     // abab
    }
}
```

## When to use it
- Any time you'd copy-paste logic.
- To name a step, even one used once (`isValidWeek(week)` reads better than the raw condition).
- To separate **computing** from **printing**: return a value and let the caller print it. That's what makes code
  testable.

## When NOT to use it / alternatives
- Don't pass many related parameters around. Group them into a class ([classes-and-objects](classes-and-objects.md)).
- Don't overload methods whose meaning differs. Overloads should do *the same thing* with different inputs. If they
  don't, give them different names.
- Logic that belongs to an object's data should be an instance method on that object, not a `static` helper taking
  the object as a parameter.

## Common mistakes
- Printing instead of returning. Tests can't check what was printed as easily as a return value.
- Forgetting `return` on some path (compile error: "missing return statement").
- Expecting a method to change a caller's `int` variable. Primitives are copied.
- Calling a non-`static` method from `static main` without an object (compile error).

## How it shows up in this boot camp
- [ACTIVITY] **F09**: "Your methods should all be public static methods". Write `displayArray` ("Make sure to not
  have an extra comma at the end of the last element"), `convertString` ("takes a string and returns an array of
  individual words"), `countLetter` ("Count both upper and lower case versions"). Then the "Calling Methods" katas call
  them repeatedly. That's the payoff: write once, call five times for five vowels.
- [ACTIVITY] **F10** lists methods to create one by one: `formatString`, `countVowel`, `countPunctuation`,
  `countLetters`, `countWords`, `longestWord`, `shortestWord`, `lastThreeWords`, `displayPrompt`, `displayResults`.
  Prompting, computing, and displaying are kept separate.
- [ACTIVITY] **F26** marks `formatURL` as "Overload method: Formats URL query string with two properties". **F15**
  overloads constructors (name only / name + id / name + id + balance) before overloading has been named.

## Check yourself
1. What is the signature of `public static double average(int[] nums)`?
2. Can you overload two methods that differ only in return type? Why not?
3. `static void addOne(int x) { x++; }`, then `int n = 5; addOne(n);`. What is `n`? What if the parameter were an
   `int[]` and you did `arr[0]++`?
4. Why does F10 separate `countVowel` from `displayResults`?

<details><summary>Answers</summary>

1. `average(int[])`. Name plus parameter types. `static`, `double`, and the parameter name aren't part of it.
2. No. A call like `f(3);` gives the compiler no way to choose by return type, so it's ambiguous.
3. `n` is still 5 (the method got a copy). With an array, the copied reference points to the same array, so
   `arr[0]++` is visible to the caller.
4. Computing returns values that can be tested and reused. Displaying is I/O. Mixing them means you can't check the
   count without capturing console output.
</details>
