---
repo: ata-week-17 (APIDesign/VideoContentService); ata-week-20 (Application, IntegrationTests, UserSystem); ata-unit-four-project; ata-lbc-project; ata-unit-five-project; ata-capstone-project
activity: 13 VideoContentService; 14 *; 15; 16; 20; 21
concepts: [C67, C84]
gap_types: [Definitional, Conceptual bridge, Assumed prerequisite, Procedural]
status: draft
---

# Spring Boot: controllers, services, dependency injection, and Spring Data repositories
**Source:** ATA 13 VideoContentService (`@SpringBootApplication`, `@RestController`, `@Service`); ATA 14 `CommentRepository extends CrudRepository<CommentRecord, String>` · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Conceptual bridge, Assumed prerequisite, Procedural

> **Gap note (C84):** Spring Data repositories (`CrudRepository`, `@EnableScan`) are used from module 14 on with no
> introducing activity.

## The problem it solves
Building a web service by hand means parsing HTTP, routing URLs to methods, converting JSON, managing object lifetimes,
and wiring dependencies, all before writing any business logic. **Spring Boot** does that plumbing. You annotate classes
(`@RestController`, `@Service`), and Spring creates them, injects their dependencies, maps URLs to methods, and converts
JSON for you.

## Definition
- **`@SpringBootApplication`** on the main class turns on auto-configuration and **component scanning** of that package
  and its subpackages. `SpringApplication.run(App.class, args)` starts an embedded web server (Tomcat, port 8080 by default).
- **Beans:** objects Spring creates and manages (singletons by default). Mark classes with stereotypes:
  - `@RestController`: HTTP endpoints, return values become JSON.
  - `@Service`: business logic.
  - `@Repository`: data access.
  - `@Configuration` + `@Bean` methods: build objects Spring can't scan (clients, `DynamoDBMapper`, caches).
- **Dependency injection:** declare dependencies as **constructor parameters**, and Spring passes the matching beans in
  (`@Autowired` is optional for a single constructor). This is the same idea as Dagger in modules 06–12, with discovery
  by scanning instead of an explicit component.
- **Request mapping:** `@RequestMapping("/shows")` on the class; `@GetMapping("/{id}")`, `@PostMapping`, `@PutMapping`,
  `@DeleteMapping` on methods. Parameters: `@PathVariable`, `@RequestParam`, `@RequestBody` (JSON → DTO). Return
  `ResponseEntity<T>` to control the status code.
- **Spring Data repositories:** declare `interface FooRepository extends CrudRepository<FooRecord, String> {}` and Spring
  generates `save`, `findById` (returns `Optional`), `findAll`, `deleteById`. With the DynamoDB community module, enable
  them with `@EnableDynamoDBRepositories(basePackages = …)`. `@EnableScan` permits methods that scan.
- **Configuration:** `application.properties`/`.yml` holds ports, endpoints, and feature flags.

## Mental model
Spring is a **general contractor**. You hand it a list of workers (beans) and what each one needs (constructor
parameters). It hires them in the right order, introduces them to each other, and routes incoming customers (HTTP
requests) to the right worker by URL. You write only the work itself.

## Minimal example
```java
@SpringBootApplication
public class LibraryApp {
    public static void main(String[] args) { SpringApplication.run(LibraryApp.class, args); }
}

@RestController
@RequestMapping("/books")
public class BookController {
    private final BookService service;
    public BookController(BookService service) { this.service = service; }      // injected

    @GetMapping("/{isbn}")
    public ResponseEntity<BookResponse> get(@PathVariable String isbn) {
        return service.find(isbn)
                .map(b -> ResponseEntity.ok(BookResponse.from(b)))
                .orElse(ResponseEntity.notFound().build());
    }

    @PostMapping
    public ResponseEntity<BookResponse> create(@RequestBody BookCreateRequest req) {
        Book saved = service.create(req.getTitle(), req.getAuthor());
        return ResponseEntity.created(URI.create("/books/" + saved.getIsbn())).body(BookResponse.from(saved));
    }
}

@Service
public class BookService {
    private final BookRepository repo;
    public BookService(BookRepository repo) { this.repo = repo; }
    public Optional<Book> find(String isbn) { return repo.findById(isbn).map(Book::fromRecord); }
    public Book create(String title, String author) { /* validate, build record, repo.save(...) */ return null; }
}

public interface BookRepository extends CrudRepository<BookRecord, String> {}     // implementation generated
```

## When to use it
- Long-running HTTP services with several endpoints, which is what modules 13–21 build.
- When you want conventions, testing support (`@SpringBootTest`, `MockMvc`), and a large ecosystem.

- [ADDED] **Derived queries:** Spring Data reads a repository method's *name* and generates the query: `findByAuthor(String)`
  queries on the `author` attribute (with DynamoDB, through the GSI annotated on that field). Rename the field or the
  method and the query changes (ATA 16 `BookRepository`).

## When NOT to use it / alternatives
- A single small function triggered by events may be simpler as a Lambda ([aws-lambda](aws-lambda.md)). Spring's startup
  time makes cold starts worse.
- Tiny CLIs or libraries don't need a framework.
- Lighter alternatives (Micronaut, Quarkus, Javalin) exist. Dagger is the compile-time DI used earlier in the boot camp.

## Common mistakes
- A class outside the main application's package (or subpackages) isn't scanned: "No qualifying bean of type …".
- Creating dependencies with `new` inside a bean instead of injecting them, which bypasses Spring and makes mocking
  impossible.
- Field injection (`@Autowired private Foo foo;`) instead of constructor injection. It works, but it hides dependencies
  and complicates tests.
- Putting business logic in controllers. Keep controllers thin (DTO in → service → DTO out). See
  [layered-architecture](layered-architecture.md).
- Returning internal records from controllers instead of response DTOs.
- Forgetting `@RequestBody`, so the parameter arrives with all fields null.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 13 APIDesign/VideoContentService**: first Spring Boot app. `@SpringBootApplication` main,
  `ShowController` (`@RestController`, `@RequestMapping({"/show"})`, constructor-injected `ContentService`),
  `ContentService` (`@Service`), and `ContentRepository`, also annotated `@Service` (`@Repository` would be the conventional
  stereotype; it works either way). Tests autowire `MockMvc`. See [rest-api-design](rest-api-design.md) for notes on the
  endpoint design.
- [ACTIVITY] **ATA 14**: `DynamoDbConfig` with `@EnableDynamoDBRepositories(basePackages = "com.kenzie.chat.webapi.repositories")`
  and `CommentRepository extends CrudRepository<CommentRecord, String>` with `@EnableScan`. A test comment contrasts the
  two persistence styles: "the UserSystem uses DynamoDB mapper instead of Springboot CrudRepository".
- [ACTIVITY] **P4, LBC, P5, CAP**: all Spring Boot services, with controllers, services, repositories, and `@Configuration`
  beans (e.g. P4's `CacheStore`, see [caching](caching.md)).
- *Bridge B10:* the layering you practiced with DAOs becomes Spring's controller/service/repository layering. *Bridge B11:*
  Dagger's `@Inject` constructors and `@Provides` methods correspond to Spring's injected constructors and `@Bean` methods.
  Same idea, different discovery.

## Check yourself
1. What does `@SpringBootApplication` turn on?
2. How does Spring know to pass a `BookService` into `BookController`'s constructor?
3. Which annotation reads JSON from the request body into a DTO?
4. What does `CrudRepository<BookRecord, String>` give you for free?
5. Compare Dagger and Spring DI in one sentence.

<details><summary>Answers</summary>

1. Auto-configuration, component scanning of its package and subpackages, and configuration support (it starts the
   embedded server when run).
2. `BookService` is a bean (`@Service`, found by scanning), and Spring matches constructor parameter types to beans.
3. `@RequestBody`.
4. Generated `save`, `findById` (Optional), `findAll`, `deleteById`, `count`, and so on, with no implementation code.
5. Both inject constructor dependencies. Dagger wires them at compile time from explicit modules and components, while
   Spring discovers beans at runtime by scanning and configuration.
</details>
