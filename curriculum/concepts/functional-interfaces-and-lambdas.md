---
repo: ata-week-16 (LambdaExpressions/CustomerManager, NumberGenerator, PriceManager, ShippingHelper; GroupActivity/IceCream); ata-week-17 (IceCreamParlor Phase 4)
activity: 12 CustomerManager, NumberGenerator, PriceManager, ShippingHelper, IceCream; 13 IceCreamParlor; 17 *
concepts: [C48, C49, C50, C51]
gap_types: [Definitional, Procedural, Conceptual bridge]
status: draft
---

# Lambdas, functional interfaces, and method references
**Source:** ATA 12 LambdaExpressions/NumberGenerator ("TODO: replace second argument with a lambda expression that implements Supplier<Integer>") · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Procedural, Conceptual bridge

## The problem it solves
Sometimes you want to pass **behavior** as an argument: "apply *this* pricing rule to every price", "remove orders
*matching this condition*", "generate numbers *this way*". Before Java 8, that meant writing a whole (often anonymous)
class for one method. **Lambdas** are a compact way to write that one method inline, and **functional interfaces** give
it a type.

## Definition
- **Functional interface:** an interface with exactly **one abstract method** (optionally marked `@FunctionalInterface`).
- **Lambda expression:** an inline implementation of that method: `(params) -> expression` or `(params) -> { statements; }`.
  Parameter types are usually inferred.
- **Core `java.util.function` interfaces:**

| Interface | Method | Shape | Example |
|---|---|---|---|
| `Supplier<T>` | `T get()` | () → T | `() -> random.nextInt(100)` |
| `Consumer<T>` | `void accept(T)` | T → nothing | `c -> emailer.send(c)` |
| `Function<T,R>` | `R apply(T)` | T → R | `price -> price.multiply(TAX)` |
| `Predicate<T>` | `boolean test(T)` | T → boolean | `o -> o.getItemCount() > 1` |
| `BiFunction<T,U,R>`, `UnaryOperator<T>`, `BinaryOperator<T>` | | variants | |

- **Method reference:** shorthand for a lambda that only calls an existing method: `String::toUpperCase`,
  `System.out::println`, `ordersDao::getOrdersByUser`, `ArrayList::new`.
- **Collection methods that take lambdas:** `list.forEach(Consumer)`, `list.removeIf(Predicate)`,
  `list.replaceAll(UnaryOperator)`, `list.sort(Comparator)`, `map.computeIfAbsent(k, Function)`.
- **Effectively final:** a lambda can read local variables only if they're never reassigned.

## Mental model
A lambda is a **sticky note with instructions** that you hand to someone else to carry out later, as many times as they
need. The functional interface is the **shape of the note**: what goes in, what comes out.

## Minimal example
```java
List<String> names = new ArrayList<>(List.of("ada", "", "grace", "linus"));

names.removeIf(String::isEmpty);                       // Predicate via method reference
names.replaceAll(n -> n.substring(0, 1).toUpperCase() + n.substring(1));   // UnaryOperator
names.forEach(System.out::println);                    // Consumer: Ada, Grace, Linus

Function<Double, Double> withTax = p -> p * 1.08;
Function<Double, Double> withShipping = p -> p + 5.0;
Function<Double, Double> total = withTax.andThen(withShipping);   // compose behaviors
total.apply(100.0);                                    // 113.0

Supplier<Integer> dice = () -> ThreadLocalRandom.current().nextInt(1, 7);

// Your own method that accepts behavior
static List<Double> applyAll(List<Double> prices, Function<Double, Double> rule) {
    List<Double> out = new ArrayList<>();
    for (Double p : prices) out.add(rule.apply(p));
    return out;
}
applyAll(List.of(10.0, 20.0), withTax);
```

## When to use it
- Passing a small piece of behavior (a filter, transform, comparator, callback).
- Collection operations (`removeIf`, `forEach`, `sort`) and streams ([streams](streams.md)).
- Strategy-style APIs where the caller supplies the rule (pricing, validation).

## When NOT to use it / alternatives
- Logic longer than a few lines: give it a named method and use a method reference, or a named class.
- When you need state or several methods, a regular class is clearer.
- `forEach` with side effects that build up results is often better as a plain loop or a stream `collect`.

## Common mistakes
- Modifying a captured local variable inside a lambda ("variable used in lambda expression should be final or
  effectively final"). Use the return value, a stream `collect`, or a field.
- Calling `list.remove(x)` inside `list.forEach(...)`, which throws a `ConcurrentModificationException`. Use `removeIf`.
- Choosing the wrong interface: a `Consumer` returns nothing, so you can't use it to compute a value. That needs a `Function`.
- Overly clever chains no one can debug. Name intermediate functions.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 12 LambdaExpressions/NumberGenerator**: "replace second argument with a lambda expression that
  implements Supplier<Integer>", then "Replace argument to add() with a call to numberGenerator's method" (method
  references).
- [ACTIVITY] **ATA 12 LambdaExpressions/CustomerManager**: "Use List's forEach() method with a lambda expression to check the
  status for each customer" (a `Consumer`).
- [ACTIVITY] **ATA 12 LambdaExpressions/PriceManager**: `calculateTotalPrices(prices, Function<BigDecimal, BigDecimal>
  priceComputer)`: "Call PriceCalculator's method calculateTotalPrices by giving an argument that is a lambda expression"
  (behavior as a parameter).
- [ACTIVITY] **ATA 12 LambdaExpressions/ShippingHelper**: "Use list's removeIf method to remove orders larger than one item"
  (a `Predicate`).
- [ACTIVITY] **ATA 12 GroupActivity/IceCream**: "PHASE 1: Use removeIf() to remove any empty cartons", "PHASE 2: Use
  forEach() to add one scoop of each flavor", "PHASE 3: … use map() to convert List<Recipe> to List<Queue<Ingredient>>",
  which previews streams. Module 13 IceCreamParlor Phase 4 continues it.
- [ACTIVITY] Also seen earlier without explanation: `CacheLoader.from(ordersDAO::getOrdersByUser)` in Orders (same
  module), and `Comparator.comparing(...)` ([comparable-and-comparator](comparable-and-comparator.md)).
  *Bridge B06:* functional interfaces are the vocabulary of streams.

## Check yourself
1. What makes an interface "functional"?
2. Which interface fits each: (a) generate a random id, (b) decide if an order ships free, (c) convert a price to a price
   with tax, (d) send an email to a customer?
3. Rewrite `s -> s.length()` as a method reference.
4. Why does `int count = 0; list.forEach(x -> count++);` not compile?
5. How would you remove all negative numbers from an `ArrayList<Integer>` in one line?

<details><summary>Answers</summary>

1. It has exactly one abstract method.
2. (a) `Supplier`, (b) `Predicate`, (c) `Function` (or `UnaryOperator`), (d) `Consumer`.
3. `String::length`.
4. `count` is captured by the lambda and reassigned, so it isn't effectively final.
5. `list.removeIf(n -> n < 0);`
</details>
