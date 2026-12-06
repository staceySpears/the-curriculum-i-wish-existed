---
repo: ata-unit-two-project (lambda packages); ata-unit-three-project (expense Lambdas + API Gateway); ata-unit-five-project; ata-capstone-project
activity: 07 Unit Two Project; 11 Unit Three Project; 20 Unit Five Project; 21 Capstone
concepts: [C85]
gap_types: [Definitional, Contextual, Assumed prerequisite, Tradeoff]
status: draft
---

# AWS Lambda handlers and API Gateway
**Source:** P3 `CreateExpense implements RequestHandler<APIGatewayProxyRequestEvent, APIGatewayProxyResponseEvent>` · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual, Assumed prerequisite, Tradeoff

> **Gap note (assumed-before-taught, C85):** P2 (module 07) ships `lambda` packages, but no activity introduces Lambda
> before the projects. This card explains what those handler classes are.

## The problem it solves
Running a web service normally means a server that's always on: you patch it, scale it, and pay for it even when idle.
**AWS Lambda** runs one function per request. AWS starts it, scales it, and bills per invocation. **API Gateway** turns an
HTTP request (`POST /expenses`) into a Lambda invocation and turns the function's return value back into an HTTP
response.

## Definition
- **Handler:** a class that implements `RequestHandler<I, O>` with `O handleRequest(I input, Context context)`. AWS
  deserializes the event into `I`, calls the method, and serializes `O`.
- **Handler string:** the deployment config names the method AWS should call, e.g.
  `ata.unit.three.project.expense.lambda.CreateExpense::handleRequest` (in a CloudFormation template).
- **API Gateway proxy integration:** the input is `APIGatewayProxyRequestEvent` (path, query params, headers, `getBody()`
  as a JSON string) and the output is `APIGatewayProxyResponseEvent` (`withStatusCode`, `withBody`, headers). *You*
  choose the HTTP status code.
- **Cold start:** the first invocation on a new container loads the JVM and your classes (can be seconds). Later
  invocations reuse the warm container. That's why expensive objects (DAOs, clients, Dagger components) are built
  **once**, in a static field or `App` factory, not inside `handleRequest`.
- **Stateless:** don't rely on memory surviving between invocations. Keep state in DynamoDB or Redis.
- `Context` gives you a logger (`context.getLogger()`), the request id, and the remaining time.

## Mental model
A Lambda handler is a **controller method with no server around it**. API Gateway is the receptionist: it takes the HTTP
call, hands your function a form (the event), and mails back whatever you return, with the status code you put on the
envelope.

## Minimal example
```java
public class GetBookHandler
        implements RequestHandler<APIGatewayProxyRequestEvent, APIGatewayProxyResponseEvent> {

    private static final BookService SERVICE = AppFactory.bookService();   // built once per container
    private static final Gson GSON = new Gson();

    @Override
    public APIGatewayProxyResponseEvent handleRequest(APIGatewayProxyRequestEvent req, Context ctx) {
        String isbn = req.getPathParameters().get("isbn");
        APIGatewayProxyResponseEvent res = new APIGatewayProxyResponseEvent();
        try {
            Book book = SERVICE.getBook(isbn);
            return res.withStatusCode(200).withBody(GSON.toJson(book));
        } catch (BookNotFoundException e) {
            return res.withStatusCode(404).withBody("{\"error\":\"not found\"}");
        } catch (IllegalArgumentException e) {
            return res.withStatusCode(400).withBody("{\"error\":\"" + e.getMessage() + "\"}");
        }
    }
}
```
Keep the handler **thin**: parse the input, call the service, map the result or exception to a status code. All the
logic lives in the service, which you unit-test without AWS. See [layered-architecture](layered-architecture.md).

## When to use it
- Spiky or low-traffic APIs, event processing (S3 upload, queue message), scheduled jobs.
- When you want no servers to manage and per-request billing.

## When NOT to use it / alternatives
- Latency-critical paths where cold starts hurt, or long-running work (Lambda has a 15-minute limit).
- Heavy in-memory state or steady high traffic, where a long-running service (e.g. Spring Boot on a container, as in
  modules 13–21) is often simpler and cheaper. See [spring-boot](spring-boot.md).

## Common mistakes
- Putting business logic in `handleRequest`, which can't be unit-tested without AWS. (The boot camp excludes handlers
  from coverage with `@ExcludeFromJacocoGeneratedReport` because they're meant to be thin.)
- Creating DAOs or clients inside `handleRequest`, which pays the setup cost on every call.
- Returning 200 for every outcome and putting the error in the body. Map exceptions to 4xx/5xx.
- Forgetting that `getBody()` is a **string**. You must parse it (`gson.fromJson(body, X.class)`).
- Logging the whole environment or context. See the flag below.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 07 Unit Two Project**: `lambda` packages such as `ViewEmployeePayCheck implements
  RequestHandler<ViewEmployeePayCheckRequest, Employee>` (plain POJO in and out, not API Gateway events), each delegating
  to `App.employeeService()`.
  **Flag:** each handler has the comment `// Handler value: example.Handler`, left over from the AWS sample. It isn't the
  real handler string. **Flag (security):** they log `System.getenv()`, which includes temporary AWS credentials on Lambda.
  See [logging](logging.md).
- [ACTIVITY] **ATA 11 Unit Three Project**: the expense handlers (`CreateExpense`, `DeleteExpense`,
  `AddExpenseItemToList`, …) use API Gateway proxy events. `CreateExpense` maps `InvalidDataException` to `400` and success
  to `200` with the new id: "// Your Code Here".
- [ACTIVITY] **ATA 20 Unit Five Project** and **ATA 21 Capstone** deploy services through CloudFormation. See
  [infrastructure](infrastructure.md).

## Check yourself
1. What two types does `RequestHandler<I, O>` need, and who serializes them?
2. Why build the service in a static field instead of inside `handleRequest`?
3. With API Gateway proxy integration, how do you return a 404?
4. Why should a handler contain almost no logic?
5. What's wrong with logging `System.getenv()` in a Lambda?

<details><summary>Answers</summary>

1. The input event type and the output type. The Lambda runtime deserializes the input and serializes the output.
2. Static fields survive across warm invocations, so expensive setup runs once per container instead of once per request.
3. `return new APIGatewayProxyResponseEvent().withStatusCode(404).withBody(...)`.
4. Logic in a handler can only be tested by invoking Lambda. Logic in a service is easy to unit-test and reuse.
5. The Lambda environment contains temporary AWS credentials, which would end up in CloudWatch Logs.
</details>
