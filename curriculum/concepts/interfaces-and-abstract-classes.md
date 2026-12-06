---
repo: design-activity-package-interfaces (first); design-activity-package-architecting; ata-week-5; ata-week-7 HandlingExceptions
activity: F22 OrderSystem (Customer, Payment), F23 Game; ATA 04 ShoppingAdvisor, 05 Bank (BankAccount), 05 Cookies (CookieInspector), 19 GoodReads (ReadingLogDao), 20 Task 4
concepts: [C34, C35, C74]
gap_types: [Definitional, Contextual, Tradeoff]
status: draft
---

# Interfaces and abstract classes
**Source:** F22 OrderSystem ("Interfaces: Customer, Payment / Abstract Classes: OrderSystem, Order, Menu, MenuItem") · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual, Tradeoff

## The problem it solves
Code that calls a concrete class (`CreditCardPayment`) is welded to it. Adding `GiftCardPayment` means editing every
caller, and tests can't substitute a fake. You want callers to depend on **what something can do**, not **what it is**.
Separately, you want to share partial implementations among related classes while forcing each to fill in the rest.

## Definition
- **Interface:** a named set of method signatures, i.e. a contract. `class CardPayment implements Payment`.
  - Methods are implicitly `public abstract` (Java 8+ also allows `default` and `static` methods with bodies).
  - Fields are implicitly `public static final` constants.
  - A class can implement **many** interfaces.
- **Abstract class:** a class marked `abstract` that can't be instantiated. It can have fields, constructors, concrete
  methods, and `abstract` methods (no body) that subclasses must implement. A class extends **one**.

| | Interface | Abstract class |
|---|---|---|
| Purpose | capability / contract ("can pay") | partial implementation of a family ("is a game") |
| State (instance fields) | no | yes |
| Constructors | no | yes |
| Multiple per class | yes | no (single inheritance) |
| Method visibility | public | any |

## Mental model
- Interface = a **job description**: anyone who can do these tasks can take the job.
- Abstract class = a **half-built house kit**: walls and plumbing included, you must add the kitchen.

## Minimal example
```java
public interface Notifier {                     // capability
    void send(String to, String message);
}
public class EmailNotifier implements Notifier {
    public void send(String to, String message) { /* SMTP… */ }
}
public class FakeNotifier implements Notifier {  // for tests
    public final List<String> sent = new ArrayList<>();
    public void send(String to, String message) { sent.add(to + ":" + message); }
}

public abstract class Report {                   // family with shared steps
    public final String render() { return header() + "\n" + body(); }   // template method
    protected String header() { return "== " + title() + " =="; }
    protected abstract String title();
    protected abstract String body();
}

public class SignupService {
    private final Notifier notifier;             // depends on the contract
    public SignupService(Notifier notifier) { this.notifier = notifier; }
    public void signUp(String email) { notifier.send(email, "Welcome!"); }
}
```

## When to use it
- **Interface** at boundaries you might swap or fake: data access (DAO interfaces), external services, payment
  methods. Also for capabilities unrelated classes share (`Comparable`).
- **Abstract class** when subclasses share real code and state and differ in a few steps (the template-method shape
  above).
- Often both: an interface for callers, plus an abstract base class implementing the shared parts.

## When NOT to use it / alternatives
- One implementation that will never vary and isn't a test boundary → just a class. An interface for everything is
  ceremony.
- Sharing code between unrelated classes → composition ([inheritance-and-polymorphism](inheritance-and-polymorphism.md)),
  not an abstract base they don't really belong to.

## Common mistakes
- Trying `new Payment()` on an interface or abstract class.
- Putting state in an interface: its fields are constants, not instance fields.
- Declaring interface methods `private` in a design diagram. [ACTIVITY] The F22 UML marks `Payment`'s methods `-`
  (private), but interface methods are public (flag 21).
- Forgetting to implement every abstract method, which gives the compile error "is not abstract and does not override
  abstract method…".

## How it shows up in this boot camp
- [ACTIVITY] **F22**: `OrderSystem.java` says "Define your objects here. Interfaces: Customer, Payment. Abstract
  Classes: OrderSystem, Order, Menu, MenuItem". The provided UML diagram shows the fields and methods. Tests
  (`canCreateCardPayment`, `canCreateCustomer`, …) check that concrete subclasses can be created.
- [ACTIVITY] **F23**: "Define abstract classes here" — `Player`, `CardHand`, `Card`, `Game` — then a `Poker`
  implementation (`canCreatePoker`).
- [ACTIVITY] **ATA 04 ShoppingAdvisor**: extend abstract `ShoppingAdviserWidget`. **ATA 05 Bank**: a `BankAccount`
  interface. **ATA 05 Cookies**: a `CookieInspector` interface. **ATA 19 GoodReads**: a `ReadingLogDao` interface lets a
  caching DAO replace the plain one (see [caching](caching.md)). **ATA 20 Task 4**: introduce DAO interfaces.
- Interface vs abstract class (C74) is never compared in the repos. The table above fills that gap.

## Check yourself
1. A class needs behavior from two parents. Which construct allows that, and why?
2. Why does `SignupService` take a `Notifier` rather than an `EmailNotifier`?
3. You have `Poker` and `Blackjack` sharing deck-handling code and fields. Interface or abstract class?
4. Can an interface have a method with a body?

<details><summary>Answers</summary>

1. Interfaces: a class can implement many interfaces but extend only one class.
2. So any implementation, including a test fake, can be passed in without changing the service.
3. An abstract class (`Game`): it holds shared state and implementation. You can still add an interface for callers.
4. Yes, `default` and `static` methods (Java 8+), but no instance state.
</details>
