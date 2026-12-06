---
repo: intro-activity-variables-and-numbers (first), intro-assessment-decision-making
activity: F02 Main; F04 LifetimeSupply, FutureAge, TemperatureConversion
concepts: [C108]
gap_types: [Definitional, Debugging]
status: draft
---

# Variables, primitive types, and arithmetic
**Source:** F02 Main, F04 TemperatureConversion · **Tags:** [ADDED] · **Gap type:** Definitional, Debugging

## The problem it solves
Programs need to remember values (a price, an age, a count) and compute new ones. Java also makes you say *what kind*
of value each one is. That catches mistakes before the program runs, but it creates surprises such as `5 / 2` being
`2`.

## Definition
A **variable** is a named box holding a value of a declared **type**. `int count = 3;` declares the type (`int`) and
the name (`count`) and assigns the value `3`. The common **primitive types**:

| Type | Holds | Example |
|---|---|---|
| `int` | whole numbers (≈ ±2.1 billion) | `int pets = 2;` |
| `long` | bigger whole numbers | `long views = 9_000_000_000L;` |
| `double` | decimals (approximate) | `double price = 4.25;` |
| `boolean` | `true` / `false` | `boolean done = false;` |
| `char` | one character | `char grade = 'A';` |

`String` is not a primitive (it's an object; see [strings](strings.md)), but you'll use it just as often.

**Operators:** `+ - * /` and `%` (remainder). **Precedence:** `*`, `/`, `%` happen before `+` and `-`. Parentheses
override that.

## Mental model
The type decides the arithmetic. `int / int` is **integer division**: Java throws away the remainder, it doesn't
round. If either side is a `double`, you get decimal division. The type of the *operands* decides this, not the type
of the variable you assign into:

```java
double a = 7 / 2;     // 3.0  (int division happened first, then widened)
double b = 7 / 2.0;   // 3.5
```

## Minimal example
```java
int minutes = 135;
int hours = minutes / 60;        // 2
int leftover = minutes % 60;     // 15
System.out.println(hours + "h " + leftover + "m");   // 2h 15m

double celsius = 30;
double fahrenheit = celsius * 9 / 5 + 32;            // 86.0
int isEven = 10 % 2;                                  // 0 → even
```

## When to use it
- `int` for counts and indices. `double` for measurements. `boolean` for yes/no state.
- Names that say what the value means (`numEggsInFridge`, not `n`), in **camelCase**.
- `%` for "every Nth", even/odd, and wrapping around.

## When NOT to use it / alternatives
- **Money:** `double` can't represent 0.10 exactly (`0.1 + 0.2` is `0.30000000000000004`). Use `BigDecimal` (it
  appears in ATA Module 12 PriceManager) or count in cents with `long`.
- **Values that never change:** make them constants (`static final`). See [static-and-constants](static-and-constants.md).
- **Very large whole numbers:** `int` silently wraps around past 2,147,483,647. See Module 02's integer-overflow lesson.

## Common mistakes
- Integer division when you meant decimal (the classic temperature-converter bug).
- `=` (assign) vs `==` (compare).
- Reusing one variable for two meanings.
- Expecting `double` arithmetic to be exact.

## How it shows up in this boot camp
- [ACTIVITY] **F02** walks through it in order: print 16, print `6 / 3`, "Add parenthesis to the expression below so
  that it prints 16 to the console (instead of 13)", a `double` named `otherNumber`, `result = myFavoriteNumber *
  otherNumber`, and "Subtract b from a … This should print a negative number!". The last exercise asks for meaningful
  camelCase names ("numHats", "numEggsInFridge").
- [ACTIVITY] **F04 TemperatureConversion** says it outright: "Remember that in order to divide a number accurately, you
  must use a double! If you use an int then you will get no numbers after the decimal place."
- [ACTIVITY] **F04 FutureAge**: born 1988, then in 2026 "you'll be either 37 or 38". Two variables, because the
  subtraction alone can't know the month.

## Check yourself
1. What do `17 / 5`, `17 % 5`, and `17 / 5.0` evaluate to?
2. `double avg = sum / count;` with `int sum = 7, count = 2`. What is `avg`, and how do you fix it?
3. Rewrite `2 + 3 * 4 - 1` with parentheses so it equals 19.
4. Why shouldn't a bank balance be a `double`?

<details><summary>Answers</summary>

1. `3`, `2`, `3.4`.
2. `3.0`, because the int division happens before the assignment. Fix: `(double) sum / count` or `sum / (double) count`.
3. `(2 + 3) * 4 - 1` = 19.
4. Binary floating point can't represent most decimal fractions exactly, so errors build up over many operations.
   Use `BigDecimal` or whole cents.
</details>
