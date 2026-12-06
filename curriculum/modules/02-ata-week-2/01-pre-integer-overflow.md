---
repo: ata-week-2
activity: UnitTesting/KenzieMath
concepts: [C22]
gap_types: [Definitional, Debugging]
status: draft
---

# Primitive ranges and integer overflow
**Source:** ATA 02 UnitTesting/KenzieMath (`add_sumOutOfBounds_throwsArithmeticException`, `add_sumOutOfBoundsUnderflow_throwsArithmeticException`) · **Tags:** [ADDED] · **Gap type:** Definitional, Debugging

## The problem it solves
`int` can't hold every whole number. Add 1 to the largest `int` and Java silently gives you a large **negative** number.
No exception, no warning. Totals, counters, and timestamps quietly become wrong. You need to know the limits and how to
detect or avoid crossing them.

## Definition
| Type | Bits | Range |
|---|---|---|
| `byte` | 8 | −128 … 127 |
| `short` | 16 | −32,768 … 32,767 |
| `int` | 32 | −2,147,483,648 … 2,147,483,647 (≈ ±2.1 billion), `Integer.MIN_VALUE`/`MAX_VALUE` |
| `long` | 64 | ≈ ±9.2 × 10¹⁸ |

- **Overflow:** the result is above the max and wraps around to negative. **Underflow** (as the boot camp uses it): below
  the min, wrapping to positive. *(Strictly, "underflow" is a floating-point term, but the tests use it for negative
  integer overflow.)*
- **Why it wraps:** two's-complement binary. Past `0111…1` comes `1000…0`, which is the minimum.
- **Detecting:** `Math.addExact(a, b)` / `multiplyExact` throw `ArithmeticException` on overflow. Or compute in a wider
  type (`long`) and compare against the bounds.
- **Integer division truncates:** `7 / 2 == 3`. Cast before dividing for a decimal result: `(double) sum / n`.

## Mental model
An `int` is a **car odometer with a fixed number of digits**: drive past 999,999 and it shows 000,000. Except Java's
odometer rolls over to *minus* 2.1 billion.

## Minimal example
```java
int big = Integer.MAX_VALUE;
System.out.println(big + 1);                 // -2147483648, silent wraparound

long safe = (long) big + 1;                  // 2147483648, widen BEFORE adding
int checked = Math.addExact(big, 1);         // throws ArithmeticException: integer overflow

int sum = 7, n = 2;
System.out.println(sum / n);                 // 3 (integer division)
System.out.println((double) sum / n);        // 3.5
```

## When to use it
- Any sum or product that could exceed about 2 billion: money in cents, file sizes, milliseconds since the epoch (use `long`).
- `Math.*Exact` when overflow would be a bug and you'd rather fail loudly.

## When NOT to use it / alternatives
- Money with fractions: use `BigDecimal`, never `double` (rounding errors).
- Truly unbounded values: `BigInteger`.

## Common mistakes
- `long total = a * b;` with `int a, b`: the multiplication happens in `int` and overflows *before* widening. Write
  `(long) a * b`.
- `(a + b) / 2` for a midpoint can overflow. Use `a + (b - a) / 2` (see
  [binary search](../08-ata-week-12/01-pre-binary-search.md)).
- `return this.x - other.x;` in `compareTo` can overflow ([comparable-and-comparator](../../concepts/comparable-and-comparator.md)).
- Using `Long` (boxed) where `long` suffices, which creates objects in a loop for no benefit.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 02 UnitTesting/KenzieMath**: `add(int[])` must throw `ArithmeticException` "if the sum overflows or
  underflows MAX_INTEGER/MIN_INTEGER". The tests `add_sumOutOfBounds_…` and `add_sumOutOfBoundsUnderflow_…` cover both
  directions. `average(int[])` divides with a `(double)` cast.
  **Flag (doc):** the constants are `Integer.MAX_VALUE`/`Integer.MIN_VALUE`. "MAX_INTEGER/MIN_INTEGER" isn't a Java name.
  **Design note:** `average` calls `add`, so averaging values whose *sum* overflows throws even when the average itself
  would fit in an `int`. That's documented ("Throws an ArithmeticException if … we overflow trying to sum"), but worth
  discussing: summing in `long` would avoid it. The checked-in solution sums into a boxed `Long longSum`; a primitive
  `long` would do.

## Check yourself
1. What does `Integer.MAX_VALUE + 1` evaluate to?
2. Why does `long x = 100_000 * 100_000;` give the wrong answer?
3. How do you make Java throw instead of wrapping?
4. What does `9 / 4` evaluate to, and how do you get 2.25?

<details><summary>Answers</summary>

1. `Integer.MIN_VALUE` (−2,147,483,648).
2. Both literals are `int`, so the product overflows in `int` before it's assigned. Use `100_000L * 100_000`.
3. `Math.addExact`, `Math.multiplyExact`, and so on.
4. `2`. Use `9 / 4.0` or `(double) 9 / 4`.
</details>
