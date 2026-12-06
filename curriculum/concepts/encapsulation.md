---
repo: datastruct-assessment-classes (first); design-activity-oop-abstraction; ata-week-7 Mocks/Portfolio
activity: F15 Account, F19 Clock/Wallet; ATA 05 Portfolio, 05 RackMonitor, 14 PalindromeChecker (09)
concepts: [C20, C21]
gap_types: [Definitional, Contextual, Tradeoff]
status: draft
---

# Encapsulation, immutability, and defensive copies
**Source:** F15 Account; ATA 05 Mocks/Portfolio (`getStocks` copy) · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual, Tradeoff

## The problem it solves
If any code anywhere can write `account.balance = -1_000_000`, no rule about balances can be trusted. Every bug
becomes a search through the whole codebase for who changed it. Encapsulation gives each object **one door** for
changes, so it can enforce its rules (its **invariants**) and change its internals later without breaking callers.

## Definition
- **Access modifiers:**

| Modifier | Visible to |
|---|---|
| `private` | this class only |
| *(none)* "package-private" | classes in the same package |
| `protected` | same package + subclasses |
| `public` | everyone |

- **Encapsulation:** fields `private`, and access only through methods that enforce rules (`deposit`, `withdraw`),
  not a bare `setBalance`.
- **Invariant:** a statement that is always true about an object (e.g. "balance ≥ 0").
- **Immutable object:** its state can't change after construction (`final` fields, no setters). `String` is one.
- **Defensive copy:** returning or storing a *copy* of a mutable object (like a `List`) so outside code can't change
  your internals through a shared reference.

## Mental model
An object is a **bank teller window**. You can ask for a deposit or a withdrawal, and the teller checks the rules. You
can't reach over the counter into the drawer. A getter that returns your internal `List` hands the customer the drawer.

## Minimal example
```java
public class Playlist {
    private final List<String> songs = new ArrayList<>();
    private final int maxSongs;

    public Playlist(int maxSongs) {
        if (maxSongs <= 0) throw new IllegalArgumentException("maxSongs must be positive");
        this.maxSongs = maxSongs;
    }

    public boolean add(String song) {                // the only way in — rule enforced
        if (songs.size() >= maxSongs) return false;
        return songs.add(song);
    }

    public List<String> getSongs() {
        return new ArrayList<>(songs);               // defensive copy
        // or: return Collections.unmodifiableList(songs);  (read-only view)
    }
}

Playlist p = new Playlist(2);
p.getSongs().add("sneaky");   // changes only the copy; the rule is safe
```

## When to use it
- By default: fields `private`. Widen visibility only when you have a reason.
- Return copies or unmodifiable views of internal collections.
- Make small value types (coordinates, money, keys) immutable. They're safe to share and to use as map/cache keys.

## When NOT to use it / alternatives
- Don't write a getter and setter for every field by reflex. A public setter with no checks is a public field with
  extra steps. Expose *operations* (`withdraw`) instead.
- DTOs (data that just crosses a boundary, [dtos-and-models](dtos-and-models.md)) often do have plain getters/setters,
  because libraries like Jackson need them. That's an accepted tradeoff.
- Copying huge collections on every call is costly. Use an unmodifiable view, or return a stream/iterator.

## Common mistakes
- `return this.items;`, which leaks your mutable internals.
- Storing a caller's list directly in the constructor (`this.items = items;`). The caller can still change it. Copy
  on the way in too.
- Marking a field `final` and assuming the object it points to is immutable. `final List` stops reassignment, not
  `add`.
- Validating in the setter but not in the constructor (or the other way round).

## How it shows up in this boot camp
- [ACTIVITY] **F15**: private instance variables plus `makeWithdrawal`, where "If the account does not have enough
  money, then return 0 and do not modify the balance". The invariant is enforced at the door.
- [ACTIVITY] **F19**: "incorrect values leads to default values" (ClockTest). The class protects its own state.
- [ACTIVITY] **ATA 05 Mocks/Portfolio** tests `Portfolio` encapsulation: `getStocks` must return a copy.
- [ACTIVITY] **ATA 05 RackMonitor** (`HealthIncident`) and the **ATA 10** puzzles (`Coordinate`) assume immutable
  value objects. **ATA 09 PalindromeChecker** must check its input queue "without destroying" it, which is the same
  idea.

## Check yourself
1. Why is a public `setBalance(double)` with no checks no better than a public field?
2. A getter returns `this.stocks` (an `ArrayList`). Write a line of client code that breaks the class's invariants.
3. Does `private final List<String> names` make `names` immutable?
4. Why are immutable objects safe to use as `HashMap` keys?

<details><summary>Answers</summary>

1. Anyone can still set any value, so the object can't enforce "balance ≥ 0" or keep a transaction history.
2. `portfolio.getStocks().clear();` or `.add(fakeStock)` — the change goes straight into the private list.
3. No. `final` prevents reassigning the reference. The list's contents can still change. Use
   `List.copyOf(...)`/`Collections.unmodifiableList`.
4. Their `hashCode` can't change after insertion. A mutated key gets "lost" in the wrong bucket
   ([equals-and-hashcode](equals-and-hashcode.md)).
</details>
