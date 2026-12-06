---
repo: ata-week-4
activity: StringBuilder/ATAStringBuilder (also Lists/ItineraryList)
concepts: [C24, C23]
gap_types: [Conceptual bridge, Tradeoff, Definitional]
status: draft
---

# How growable sequences work: `String` immutability, `StringBuilder`, and dynamic arrays
**Source:** ATA 03 StringBuilder/ATAStringBuilder ("A mutable sequence of characters.", backed by `private List<Character> value`) · **Tags:** [ADDED] · **Gap type:** Conceptual bridge, Tradeoff, Definitional

> *Bridge B14:* Foundations (F16, F17) used `StringBuilder` and `ArrayList` as black boxes, which taught the "how".
> This lesson supplies the **why** (THIN for C24) and what happens inside, before you build your own `ATAStringBuilder`.

## The problem it solves
`String` is **immutable**: every `s = s + "x"` builds a brand-new string and copies all the old characters. Doing that in
a loop of n appends copies 1 + 2 + … + n characters, which is **O(n²)**. A **mutable** builder appends into spare
capacity instead. Arrays have the opposite limitation: fixed size. **Dynamic arrays** (`ArrayList`, `StringBuilder`'s
internal buffer) get the best of both: array-speed indexing plus growth.

## Definition
- **Immutable `String`:** once created, its characters never change. `toUpperCase`, `concat`, and `+` return *new* strings.
  This makes strings safe to share, cache, and use as map keys.
- **`StringBuilder`:** a mutable character buffer with `append`, `insert`, `setCharAt`, `deleteCharAt`, `reverse`, and
  `toString()` (which produces an immutable `String` at the end).
- **Dynamic array** (how `ArrayList` and `StringBuilder` work inside):
  - A backing array with **capacity** ≥ **size** (the number of slots actually used).
  - `add`/`append` writes into the next free slot: O(1).
  - When full, allocate a **bigger array** (about 1.5× for `ArrayList`, about 2× for `StringBuilder`), copy everything over (O(n)),
    and continue.
  - Because capacity grows **geometrically**, copies are rare, so the **amortized** cost per append is O(1).
  - `insert`/`remove` in the middle shifts later elements: O(n). `get(i)`/`charAt(i)`: O(1).

## Mental model
A dynamic array is a **restaurant table that seats more people than are present**. New guests take empty chairs
(instant). When the table is full, everyone moves to a table **twice as big**. It's a hassle, but it happens so rarely that
average seating stays instant.

## Minimal example
```java
// O(n^2): each + copies the whole string so far
String s = "";
for (int i = 0; i < 10_000; i++) s += i;

// O(n) amortized: appends into spare capacity
StringBuilder sb = new StringBuilder();
for (int i = 0; i < 10_000; i++) sb.append(i);
String result = sb.toString();

// A tiny dynamic array of chars: the core growth step
private char[] data = new char[4];
private int size = 0;
void append(char c) {
    if (size == data.length) {
        data = Arrays.copyOf(data, data.length * 2);   // grow and copy, rarely
    }
    data[size++] = c;                                  // usual case: O(1)
}
```

## When to use it
- `StringBuilder` when building a string in a loop or from many pieces.
- `ArrayList` as the default list. Pre-size it (`new ArrayList<>(n)`) when you know n.

## When NOT to use it / alternatives
- A few one-off concatenations (`"Hello, " + name`): `+` is clearer, and the compiler optimizes it.
- Frequent inserts and removes at the **front**: use `ArrayDeque` ([stacks-and-queues](../../concepts/stacks-and-queues.md)).
- A fixed, known size with primitives: a plain array avoids boxing.

## Common mistakes
- Calling `s.toUpperCase();` and expecting `s` to change (immutability). Assign the result.
- Using `==` to compare a builder's content with a string. Compare `sb.toString().equals(...)`.
- Confusing **capacity** with **size** (`length()`).
- Off-by-one bounds in `insert(offset, …)`: valid offsets are `0..length()` (inclusive of length, which means append),
  while `charAt` is `0..length()-1`. ATAStringBuilder tests both (`insertChar_indexLength_addsToEnd`,
  `charAt_indexTooLarge_throwsException`).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 03 StringBuilder/ATAStringBuilder**: implement `length`, `append(String)`, `insert(int, char)`, `charAt`,
  then the extensions `setCharAt`, `deleteCharAt`, `append(Object)`, `insert(int, String)`, `substring` ("PARTICIPANTS -
  implement here"). The backing store is a `List<Character>` (so `ArrayList` handles growth for you). Three test classes:
  Completion, ExtensionOne, ExtensionTwo. `append_nullString_nullAppended` matches the real `StringBuilder`, which appends
  the text `"null"`.
- [ACTIVITY] **ATA 03 Lists/ItineraryList**: `removeDestination_fromEmptyItinerary_throwsIndexOutOfBoundsException` shows
  the list bounds rules from the other side.

## Check yourself
1. Why is `s += x` inside a loop O(n²)?
2. What's the difference between a dynamic array's size and its capacity?
3. Why is `append` "amortized O(1)" even though growing costs O(n)?
4. What are the valid offsets for `insert` on a builder of length 5?

<details><summary>Answers</summary>

1. Each concatenation creates a new string and copies all existing characters, so the total copying is 1 + 2 + … + n.
2. Size is the number of elements stored. Capacity is how many fit before the backing array must grow.
3. Capacity doubles (or grows by a constant factor), so copies happen rarely. Spread over all appends, the cost per append
   is constant.
4. 0 through 5 (5 means append at the end).
</details>
