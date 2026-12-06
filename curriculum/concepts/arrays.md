---
repo: intro-activity-arrays (first); intro-activity-for-loops; intro-assessment-programming-logic; datastruct-activity-modifying-arrays; realworld-assessment-working-with-files
activity: F05, F07, F08, F13, F28 (2-D); ATA 01 ShoppingCart, 03 ATAStringBuilder, 10/18 puzzles
concepts: [C23, C116]
gap_types: [Definitional, Tradeoff]
status: draft
---

# Arrays (and 2-D arrays)
**Source:** F05 Main, F13 Main, F28 Main · **Tags:** [ADDED] · **Gap type:** Definitional, Tradeoff

## The problem it solves
Five separate variables (`score1` … `score5`) can't be looped over, and the count is fixed in your code. An array holds
many values of one type under one name, numbered by position, so a loop can process all of them.

## Definition
An **array** is a fixed-length, ordered block of elements of one type.

```java
int[] scores = new int[5];             // five zeros
String[] colors = {"red", "teal", "gold"};
colors[0]          // "red" — indices start at 0
colors.length      // 3 — a field, not a method
colors[3]          // ArrayIndexOutOfBoundsException
```

A **2-D array** is an array of arrays: `String[][] grid = new String[rows][cols]; grid[r][c]`.

## Mental model
A row of numbered lockers bolted to the floor. You can open any locker instantly by number (**O(1) access**). You
**can't add a locker**. To "grow" an array you build a bigger row and move everything over. That one fact explains why
`ArrayList` exists ([lists](lists.md)) and why F13 makes you loop twice.

## Minimal example
```java
int[] temps = {61, 58, 70, 64};

int max = temps[0];
for (int t : temps) {                 // for-each: read every element
    if (t > max) max = t;
}

for (int i = 0; i < temps.length; i++) {   // index loop: needed to modify in place
    temps[i] = temps[i] + 1;
}

// "Filter" into a new array: count first, then copy
int count = 0;
for (int t : temps) if (t >= 62) count++;
int[] warm = new int[count];
int j = 0;
for (int t : temps) if (t >= 62) warm[j++] = t;

System.out.println(java.util.Arrays.toString(warm));   // [71, 65]  (temps were incremented)
```

## When to use it
- The size is known and fixed (days of the week, a board, the result of a computation).
- Performance-sensitive code, or primitive data (`int[]` avoids boxing every number).
- An API requires one (`String[] args`, `split` returns one).

## When NOT to use it / alternatives
- The size changes (adding or removing items) → `ArrayList` ([lists](lists.md)).
- You look things up by key, not position → `HashMap` ([maps-and-sets](maps-and-sets.md)).
- **Tradeoff:** arrays give fast indexed access and low memory but a fixed size. Lists cost a bit more but grow.

## Common mistakes
- Off-by-one: `i <= arr.length` runs past the end. The last index is `length - 1`.
- Printing the array directly (`System.out.println(arr)` shows `[I@1b6d3586`). Use `Arrays.toString(arr)`.
- Assigning to the for-each variable expecting it to change the array (`for (String w : words) w = "x";` changes
  nothing).
- `int[] b = a;` copies the *reference*, not the elements. Both names point to one array. Use `Arrays.copyOf`.

## How it shows up in this boot camp
- [ACTIVITY] **F05**: "Log the word 'jumped' … by accessing it in the array", "Log the last word", then sum by
  hand, "Create a new array … named 'colors'", "Using the index variable, assign the name 'Albert'".
- [ACTIVITY] **F13 Exercise Three** is the count-then-copy pattern above: "you don't know how big this new array
  should be! … You will have to loop TWICE." Exercise Six: reverse in place "you will need to create a 'temp'
  variable". Exercise Five: replacing in a for-each fails silently. Your own commented-out attempt in the repo shows
  `word = newValue;`.
- [ACTIVITY] **F28** loads CSV rows into a 2-D array: "create a multidimensional array with numRows rows and numColumns
  columns … use a nested loop".
- [ACTIVITY] **ATA 01 ShoppingCart** returns an array. **ATA 03 ATAStringBuilder** asks you to grow a `char[]` yourself.

## Check yourself
1. `int[] a = {4, 8, 15};` What are `a.length`, `a[a.length - 1]`, and `a[3]`?
2. Why does F13's filter exercise need two loops?
3. After `int[] b = a; b[0] = 99;`, what is `a[0]`? Why?
4. When would you pick `int[]` over `ArrayList<Integer>`?

<details><summary>Answers</summary>

1. `3`, `15`, and an `ArrayIndexOutOfBoundsException`.
2. You must create the result array with an exact size before filling it, so first count, then copy.
3. `99`. `b = a` copies the reference, so both names refer to the same array.
4. When the size is fixed and known, for primitives in hot loops (no boxing), or when an API needs an array.
</details>
