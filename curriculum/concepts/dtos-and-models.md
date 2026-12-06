---
repo: realworld-activity-input-http (first named); realworld-assessment-input-output; design-assessment-package; foundations-capstone; ata-week-14, 17, unit projects
activity: F24 BookRequestDTO/documentDTO, F26 ActivityDTO, F27 FruitDTO, F29 CluesDTO; ATA 09 IceCream converters, 11, 13 VideoContentService, 15–21
concepts: [C69, C70]
gap_types: [Contextual, Tradeoff, Conceptual bridge]
status: draft
---

# DTOs, domain models, and converters
**Source:** F26 `ActivityDTO`, F27 `FruitDTO` + `Nutritions`; ATA request/response models and converters · **Tags:** [ADDED] · **Gap type:** Contextual, Tradeoff, Conceptual bridge

## The problem it solves
The shape data has **on the wire** (a JSON API's field names and nesting), **in storage** (a DynamoDB item), and
**in your program's logic** are rarely the same, and they change for different reasons. If one class serves all three,
a renamed API field ripples into your business logic, and internal fields leak out to clients. Separate classes for
each boundary, with **converters** between them, contain those changes.

## Definition
- **DTO (Data Transfer Object):** a plain class whose job is to carry data across a boundary: fields, getters and
  setters, no logic. Shaped to match the JSON or the API. *Synonyms in the repos:* "request/response model",
  `*Request`, `*Response`, `*DTO`.
- **Domain model:** the class your business logic works with, with validation and behavior and names that make sense
  to you.
- **Data/storage model:** shaped for the database (ATA: DynamoDB-annotated classes in `dynamodb/models`).
- **Converter (mapper):** a small class or static method that turns one into another (`ModelConverter.toResponse(order)`).

## Mental model
A **customs checkpoint** at each border. Inside the country you speak your own language (domain model). At the border,
goods are repacked into the format the other side expects (DTO). Converters are the customs officers. The country can
change its internal language without renegotiating treaties.

## Minimal example
```java
// Wire format the API sends: {"product_name":"Pear","nutrition":{"cal":57}}
public class ProductDTO {
    @JsonProperty("product_name") private String productName;
    private NutritionDTO nutrition;
    // getters/setters …
}
public class NutritionDTO { private int cal; /* getter/setter */ }

// Domain model your logic uses
public class Product {
    private final String name; private final int calories;
    public Product(String name, int calories) {
        if (calories < 0) throw new IllegalArgumentException("calories");
        this.name = name; this.calories = calories;
    }
    public boolean isLowCalorie() { return calories < 100; }
}

// Converter at the boundary
public final class ProductConverter {
    private ProductConverter() { }
    public static Product toDomain(ProductDTO dto) {
        return new Product(dto.getProductName(), dto.getNutrition().getCal());
    }
}
```

## When to use it
- At every system boundary: HTTP in/out, the database, external APIs.
- When the external shape is awkward (snake_case, deep nesting) or might change.
- Response models let you choose exactly which fields clients see.

## When NOT to use it / alternatives
- A tiny script or exercise: one class may be fine. Three layers of models for a one-file program is ceremony.
- If the shapes really are identical and owned by you, a single class may do for now. Split it when they diverge.
- Java `record`s make DTOs much shorter (`record ProductDTO(String productName, NutritionDTO nutrition) {}`).

## Common mistakes
- Returning storage models straight from an API, which leaks internal fields (and sometimes secrets).
- Putting business logic in DTOs.
- Converters scattered inline in controllers instead of one place.
- Forgetting nested DTOs (`Nutritions` inside `FruitDTO`), so Jackson can't map the inner object.

## How it shows up in this boot camp
- [ACTIVITY] **F26** `ActivityDTO` mirrors the Bored API JSON (`activity`, `type`, `participants`, `price`, `link`, `key`,
  `accessibility`). **F27**: "use DTO Generator to fill in getters and setters for FruitDTO and Nutritions … make sure to
  remove 'abstract'". **F24** has `BookRequestDTO` and `documentDTO`. **F29** has `CluesDTO`. Foundations *uses* DTOs but
  never contrasts them with domain models. That contrast is what this card adds.
- [ACTIVITY] **ATA 09 DynamoDBScan/IceCream** stores sundaes via custom converters. **ATA 11** (unit three) has
  converters between DynamoDB models and API models. **ATA 13 APIDesign/VideoContentService** asks for request/response
  models in a Spring controller.
- *Bridge B17:* Foundations DTO + Jackson → ATA 09 serialization → ATA 13 API models.

## Check yourself
1. Why not return your DynamoDB-annotated class directly from a REST endpoint?
2. The external API renames `product_name` to `name`. With DTO + converter, what changes?
3. Where should "a product under 100 calories is low-calorie" live: DTO or domain model?
4. Name a cost of separate models.

<details><summary>Answers</summary>

1. It couples clients to your storage schema and can expose internal fields. Changing the table then breaks the API.
2. Only the DTO's mapping (`@JsonProperty`) and maybe the converter. Domain logic is untouched.
3. The domain model. It's a business rule.
4. More classes and conversion code to maintain, and fields that must be kept in sync.
</details>
