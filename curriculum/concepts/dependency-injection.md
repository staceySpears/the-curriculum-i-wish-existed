---
repo: ata-week-2 SubscribeAndSave (App, first); ata-week-7 Mocks; ata-unit-three-project (Dagger); Spring repos (13+)
activity: 02 SubscribeAndSave, 05 Mocks/*, 11 project (Dagger), 13–21 (Spring)
concepts: [C65, C66]
gap_types: [Definitional, Contextual, Tradeoff, Conceptual bridge]
status: draft
---

# Dependency injection (and Dagger)
**Source:** ATA 02 `App.java` ("Provides inversion of control … by instantiating all of the dependencies"); ATA 11 Dagger `@Module`/`@Component` · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual, Tradeoff, Conceptual bridge

## The problem it solves
If `OrderService` does `new DynamoDbOrderDao()` inside itself, three problems follow. You can't test it without
DynamoDB. You can't switch to a caching DAO without editing it. And every class that needs a DAO builds its own,
possibly configured differently. The Singleton (F24) solves "one shared instance" by making it global, which makes
testing worse (Bridge B18).

## Definition
- **Dependency:** an object another object needs to do its job (a DAO, a client, a logger).
- **Dependency injection (DI):** a class **receives** its dependencies (usually through its constructor) instead of
  creating them.
- **Inversion of control (IoC):** the general idea that something outside the class (a wiring class or a framework)
  controls object creation and assembly.
- **Composition root:** the one place where the object graph is built. [ACTIVITY] ATA 02's `App` class.
- **DI container:** a library that builds the graph for you.
  - **Dagger** (ATA 11): compile-time. `@Inject` constructors, `@Module` classes with `@Provides` methods for things
    it can't construct itself, and a `@Component` interface that exposes the finished objects. `@Singleton` means one
    per component.
  - **Spring** (ATA 13+): runtime classpath scanning, `@Component`/`@Service`/`@Repository`, `@Autowired`
    ([spring-boot](spring-boot.md)). Bridge B11.

## Mental model
A class lists what it needs in its constructor, like an **ingredient list on a recipe**. It doesn't go shopping. Someone
else (the composition root or the container) shops once and hands the ingredients over. In a test, you hand over fake
ingredients.

## Minimal example
```java
public class ReceiptService {
    private final OrderDao orderDao;
    private final Clock clock;
    public ReceiptService(OrderDao orderDao, Clock clock) {   // dependencies declared
        this.orderDao = orderDao;
        this.clock = clock;
    }
}

// Hand-written composition root (what ATA 02's App does)
public class App {
    public static ReceiptService receiptService() {
        return new ReceiptService(new DynamoOrderDao(dynamoClient()), Clock.systemUTC());
    }
}

// In a test: inject fakes — no DynamoDB, fixed time
ReceiptService svc = new ReceiptService(new InMemoryOrderDao(), Clock.fixed(Instant.EPOCH, ZoneOffset.UTC));

// The same graph with Dagger
@Module class AppModule {
    @Provides @Singleton OrderDao orderDao(DynamoDBMapper m) { return new DynamoOrderDao(m); }
    @Provides Clock clock() { return Clock.systemUTC(); }
    @Provides @Singleton DynamoDBMapper mapper() { return new DynamoDBMapper(/* client */); }
}
@Singleton @Component(modules = AppModule.class)
interface AppComponent { ReceiptService receiptService(); }   // ReceiptService has an @Inject constructor
```

## When to use it
- Any class that talks to I/O (storage, network, time, randomness). Inject it so tests can control it.
- Constructor injection by default: dependencies are explicit, `final`, and present from the start.
- A container once hand-wiring becomes long and repetitive (dozens of classes).

## When NOT to use it / alternatives
- Value objects and DTOs aren't injected. Just `new` them.
- Pure utility functions with no state don't need injecting.
- A container in a 5-class program adds magic for no gain. A hand-written `App` is clearer.
- Field injection (`@Autowired` on a field) works but hides dependencies and blocks `final`. Prefer constructors.

## Common mistakes
- Calling `new` for a dependency inside a method "just this once", which brings back the untestable coupling.
- Constructors with eight dependencies: a sign the class does too much.
- Dagger "cannot be provided without an @Inject constructor or an @Provides-annotated method": the container doesn't
  know how to build something. Add `@Inject` to its constructor or a `@Provides` method.
- Circular dependencies (A needs B, B needs A).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 02 SubscribeAndSave**: `App` "Provides inversion of control for the SNS MLP by instantiating all of
  the dependencies needed by the SubscriptionDebugUtil and its dependency classes", and constructors take their
  collaborators (e.g. `SubscriptionDebugUtil(service, inputHandler)`). DI is present in week 2 and never named (trap
  C65).
- [ACTIVITY] **ATA 05 Mocks**: `@InjectMocks` works *because* classes take dependencies through constructors (Bridge B01,
  [mocking](mocking.md)).
- [ACTIVITY] **ATA 11 unit-three project**: Dagger `@Module` / `@Component`, checked by introspection tests.
- [ACTIVITY] **ATA 13–21**: Spring wiring (`@Autowired`, `@Service`).

## Check yourself
1. Why is `private final OrderDao dao = new DynamoOrderDao();` a problem for testing?
2. What's a composition root, and which class plays that role in ATA 02?
3. Dagger vs Spring: when does each one build the object graph?
4. Why does DI make the Singleton pattern unnecessary for "one shared instance"?

<details><summary>Answers</summary>

1. The test can't replace the DAO, so it needs real DynamoDB, which is slow and fragile, and can't simulate failures.
2. The single place where objects are created and wired. In ATA 02 that's `App`.
3. Dagger generates the wiring code at compile time (errors at build time). Spring discovers and wires beans at runtime
   when the application starts.
4. The container (or `App`) creates one instance and passes it to everyone who needs it. Tests can pass a different one,
   and there's no global access point.
</details>
