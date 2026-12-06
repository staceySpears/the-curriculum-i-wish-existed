---
repo: ata-week-4 (Comparable/UserPageVisit, GroupActivity/BigSpender); ata-code-puzzles-set-two (sorting as preprocessing)
activity: 03 UserPageVisit, BigSpender; 17 Groupwork; 18 Backpacking, MeetingRoom, ThreeSum
concepts: [C26, C27, C106]
gap_types: [Definitional, Tradeoff, Debugging, Conceptual bridge]
status: draft
---

# Ordering objects: `Comparable` and `Comparator`
**Source:** ATA 03 UserPageVisit ("PARTICIPANTS: implement compareTo method here"), ATA 03 BigSpender · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Tradeoff, Debugging, Conceptual bridge

## The problem it solves
`Collections.sort` can sort `Integer`s and `String`s because Java knows how to order them. It has no idea how to order
*your* `Customer` objects: by name, by join date, or by spend? You have to tell it. Java gives you two ways: one built
into the class (**natural order**) and one supplied from outside (**a comparator**).

## Definition
- **`Comparable<T>`** is implemented *by the class itself*, with one method: `int compareTo(T other)`. This is the class's
  **natural ordering**, the one ordering that's obviously "right" for it. `Collections.sort(list)` and `TreeMap` use it.
- **`Comparator<T>`** is a *separate object* with `int compare(T a, T b)`. Use it for any other ordering, or for
  classes you can't edit. Pass it in with `list.sort(cmp)` or `Collections.sort(list, cmp)`.
- **The contract:** return a **negative** number if `this`/`a` comes first, **zero** if they're tied, and **positive**
  if it comes second. Only the *sign* matters; −1/0/1 is convention.
- **Consistent with equals:** `a.compareTo(b) == 0` should mean `a.equals(b)`. If it doesn't, sorted sets and maps
  will silently drop "duplicates" that `equals` considers different.
- **Sorting as preprocessing (C106):** many problems become easy once the input is sorted. Equal items end up adjacent
  (so you can group them), and the next-best item is always next (the basis for greedy algorithms).

## Mental model
`compareTo` answers: **"Should I stand in front of you in line?"** Negative means yes, positive means no, zero means we're
interchangeable. A `Comparator` is a **referee you bring along**. The objects don't need to know how they're being
ranked.

## Minimal example
```java
public class Book implements Comparable<Book> {
    private final String author;
    private final String title;
    private final int pages;
    // constructor, getters …

    @Override
    public int compareTo(Book other) {            // natural order: author, then title
        int byAuthor = this.author.compareTo(other.author);
        if (byAuthor != 0) {
            return byAuthor;                       // tie-break only when needed
        }
        return this.title.compareTo(other.title);
    }
}

List<Book> shelf = new ArrayList<>(books);
Collections.sort(shelf);                                        // natural order

shelf.sort(Comparator.comparingInt(Book::getPages));            // shortest first
shelf.sort(Comparator.comparingInt(Book::getPages).reversed()); // longest first
shelf.sort(Comparator.comparing(Book::getTitle)
                     .thenComparing(Book::getAuthor));          // multi-key
```

## When to use it
- **`Comparable`** when there's one ordering any reader would expect (IDs, names, dates).
- **`Comparator`** for report-specific orders ("top spenders first"), for reversing an order, or for classes you don't own.
- **Sort first** when you need to group equal items, find duplicates, or always take the next-best item.

## When NOT to use it / alternatives
- Don't put a *business-specific* ordering in `compareTo`. "Sort customers by this month's spend" is a `Comparator`.
- Don't sort just to find a min or max. A single O(n) pass or `Collections.max` is cheaper than an O(n log n) sort.
- To keep items ordered as you insert them, use `TreeSet`/`TreeMap`/`PriorityQueue` rather than re-sorting a list.

## Common mistakes
- **`return this.count - other.count;`** overflows for large or negative values and flips the sign. Use
  `Integer.compare(a, b)`.
- **Missing tie-breaker.** Two customers with the same name compare as 0 even though they differ, which makes
  `compareTo` inconsistent with `equals`. BigSpender's `Customer` tests have exactly this case
  (`compareTo_withSameCustomerNameLaterJoinDate_returnsNegative`).
- Getting the direction backwards: if `a.compareTo(b)` is negative, `a` sorts **first** (ascending).
- **Sorting the caller's list in place** when the caller didn't expect it. UserPageVisit tests
  `groupUserPageVisits_visitsThatNeedToBeSorted_inputListIsNotModified`: copy first, then sort the copy.
- Comparing `String`s with `<` or `==` instead of `compareTo`.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 03 Comparable/UserPageVisit**: implement `compareTo` (by `userId`, then page), then implement
  `UserPageVisitGrouper.groupUserPageVisits` ("PARTICIPANTS: add logic to implement groupUserPageVisits here"). The tests
  check sign *and* consistency with `equals` (`compareTo_…_resultMatchesResultOfCallingEquals`). The aggregator relies on
  sort-then-group: once sorted, visits for the same user and page sit next to each other (C106).
- [ACTIVITY] **ATA 03 GroupActivity/BigSpender**: `Customer.compareTo` (name, then join date) and
  `CustomerServiceSpend.compareTo`. `AwsCustomerStatistics` asks "PARTICIPANTS: Which list needs to be sorted and
  returned?" (`getTopTotalSpends`: "CustomerServiceSpends are ordered by customer name, ascending"). The itemized test
  says "nedflix is the largest total spender so they should be first", which is a non-natural order and a job for a
  `Comparator`. Note the source typo `compareTo_withEarlierCustomerName_returnsPostiive` (test name only, harmless).
- [ACTIVITY] **ATA 18 Backpacking, MeetingRoom, ThreeSum**: each starts by sorting with a comparator. *Bridge B03:*
  `Comparable` → sorting → [greedy](greedy.md).

## Check yourself
1. `a.compareTo(b)` returns `-7`. Which one comes first in an ascending sort?
2. Why is `return this.age - other.age;` dangerous?
3. You need customers sorted by spend on one report and by name everywhere else. Which goes in `compareTo`?
4. What breaks if `compareTo` returns 0 for two objects that aren't `equals`?
5. Why does sorting make "group the identical visits" easy?

<details><summary>Answers</summary>

1. `a`. Negative means `a` comes before `b`.
2. Subtraction can overflow (e.g. `Integer.MIN_VALUE - 1`) and flip the sign. Use `Integer.compare`.
3. Name is the natural order, so it goes in `compareTo`. Spend is a `Comparator` used by that one report.
4. `TreeSet`/`TreeMap` treat them as the same key and silently drop one. Sort-then-group logic also merges them.
5. After sorting, equal items are adjacent, so one linear pass that compares each item with the previous one finds
   every group.
</details>
