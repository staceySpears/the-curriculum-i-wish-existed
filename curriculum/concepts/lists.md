---
repo: datastruct-activity-dynamic-arrays (first); datastruct-assessment-dynamic-lists; design-assessment-oop; ata-week-4 Lists; ata-week-12 Recursion/LinkedList
activity: F17, F18, F21; ATA 03 ItineraryList, 08 LinkedList, and nearly every later activity
concepts: [C28, C95]
gap_types: [Definitional, Tradeoff]
status: draft
---

# Lists: `ArrayList`, `LinkedList`, and the `List` interface
**Source:** F17 Main, ATA 03 Lists/ItineraryList, ATA 08 Recursion/LinkedList · **Tags:** [ADDED] · **Gap type:** Definitional, Tradeoff

## The problem it solves
Arrays can't grow ([arrays](arrays.md)). Most real collections — attendees, orders, songs — change size as the program
runs. A **list** is an ordered collection that grows and shrinks for you.

## Definition
- `List<E>` is an **interface**: ordered, indexed, allows duplicates. Key methods: `add(e)`, `add(i, e)`, `get(i)`,
  `set(i, e)`, `remove(i)` / `remove(obj)`, `size()`, `contains(obj)`, `indexOf(obj)`, `isEmpty()`.
- **`ArrayList`** stores elements in an internal array that it replaces with a bigger one when full.
- **`LinkedList`** stores each element in a **node** that points to the next (and previous) node.
- Helpers: `Collections.sort(list)`, `List.of(a, b)` (immutable), `Arrays.asList(arr)` (fixed-size view),
  `list.toArray(new String[0])`.
- `<E>` is the element type ([generics](generics.md)). Lists hold objects, so `int` is stored as `Integer` (autoboxing).

## Mental model
- `ArrayList` = **a numbered row of lockers that the building quietly moves to a bigger row when full**. `get(i)` is
  instant. Inserting at the front means shifting everyone over.
- `LinkedList` = **a scavenger hunt**: each clue says where the next one is. Inserting is just rewriting two clues,
  but finding item #500 means following 500 clues.

| Operation | ArrayList | LinkedList |
|---|---|---|
| `get(i)` | O(1) | O(n) |
| add at end | O(1) on average | O(1) |
| add/remove at front or middle | O(n) shift | O(1) once you're there, O(n) to get there |

(O-notation: [big-o](big-o.md).)

## Minimal example
```java
List<String> rsvps = new ArrayList<>();      // declare as the interface
rsvps.add("Ada");
rsvps.add("Linus");
rsvps.add(0, "Grace");                        // [Grace, Ada, Linus]
rsvps.set(1, "Barbara");                      // [Grace, Barbara, Linus]
rsvps.remove("Linus");                        // by value → [Grace, Barbara]
Collections.sort(rsvps);                      // [Barbara, Grace]
String[] arr = rsvps.toArray(new String[0]);

List<Integer> nums = new ArrayList<>(List.of(5, 10, 15));
nums.remove(Integer.valueOf(10));             // by value — remove(10) would mean index 10!

// A hand-rolled singly linked node
class Node<T> { T value; Node<T> next; Node(T v, Node<T> n) { value = v; next = n; } }
Node<String> head = new Node<>("a", new Node<>("b", null));
```

## When to use it
- `ArrayList` is the default list. Use it unless you have a measured reason not to.
- Declare variables and parameters as `List<…>`, not `ArrayList<…>`, so callers aren't tied to one implementation.
- `LinkedList` mainly as a `Queue`/`Deque` ([stacks-and-queues](stacks-and-queues.md)).

## When NOT to use it / alternatives
- Lookup by key → `Map`. Uniqueness / fast `contains` → `Set` ([maps-and-sets](maps-and-sets.md)). `contains` on a list
  is O(n).
- FIFO/LIFO processing → `ArrayDeque`.
- Fixed size with primitives → array.

## Common mistakes
- `list.remove(5)` on a `List<Integer>` removes **index** 5, not the value 5.
- `Arrays.asList(...)` is fixed-size, so `add` throws `UnsupportedOperationException`. So does `List.of(...)`.
- Modifying a list while iterating it with for-each ([loops](loops.md)).
- Off-by-one with `size()` like with `length`.
- Choosing `LinkedList` for "fast inserts" and then calling `get(i)` in a loop, which is O(n²).

## How it shows up in this boot camp
- [ACTIVITY] **F17** tours `ArrayList`: create and add, `size`, `get`, count occurrences of "Cake", `set`, "Sort
  favoriteFood alphabetically … Don't use the ArrayList sort method, there is an easier one inside Collections",
  convert to `String[]` and back.
- [ACTIVITY] **F18** collects attendees into a list in an input loop. **F21** keeps `ArrayList<StickyNote>` and filters
  it (`getActiveNotes`, `getPriorityNotes`).
- [ACTIVITY] **ATA 03 Lists/ItineraryList**: an `Itinerary` backed by `List<Destination>`, with index errors.
- [ACTIVITY] **ATA 08 Recursion/LinkedList**: you write recursive `sum/reverse/size/contains/max/equals/hashCode` on a
  provided singly linked list (`get`, `addFirst`, `addLast` are given). That's where the node model above stops being abstract.
- Bridge B05: a node that points to "the rest of the list" is a recursive structure. See [recursion](recursion.md), and
  [grids-and-bfs](grids-and-bfs.md) for the same node idea generalised to graphs.
- Bridge B14: Foundations used a growable list; **ATA 03 ATAStringBuilder** makes you implement the growth.

## Check yourself
1. Why declare `List<String> x = new ArrayList<>();` instead of `ArrayList<String> x = …`?
2. `List<Integer> l = new ArrayList<>(List.of(7, 8, 9)); l.remove(1);` — what's left?
3. Which is faster for `get(5000)`: `ArrayList` or `LinkedList`? Why?
4. Why does `Arrays.asList("a","b").add("c")` throw?

<details><summary>Answers</summary>

1. Code depends only on the `List` behavior, so you can swap implementations without changing callers.
2. `[7, 9]`. `remove(int)` removes by index.
3. `ArrayList`: O(1) index into its internal array. `LinkedList` walks about 5000 nodes.
4. It returns a fixed-size list backed by the array. Wrap it: `new ArrayList<>(Arrays.asList(...))`.
</details>
