---
repo: design-assessment-package (provided HTTP code); realworld-activity-input-http (first written); realworld-assessment-input-output; foundations-capstone
activity: F24 BookRequest, F26 Main, F27 FruitHttpClient, F29 CustomHttpClient; ATA 09 Serialization/Order, 13 APIDesign, all services after
concepts: [C114, C56]
gap_types: [Definitional, Contextual, Debugging]
status: draft
---

# HTTP requests and JSON with Jackson
**Source:** F26 Main (`java.net.http.HttpClient`, `ObjectMapper.readValue`), F27 FruitHttpClient (GET list, PUT) · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual, Debugging

## The problem it solves
Most useful data lives on someone else's computer: an activity suggestion service, a fruit nutrition database, a trivia
API. Programs talk to these over **HTTP**. The data comes back as text, usually **JSON**, which you must turn into Java
objects to use, and turn your objects back into JSON to send.

## Definition
**HTTP** is a request/response protocol.
- **Request:** a **method** (`GET` read, `POST` create, `PUT` replace/update, `DELETE`), a **URL**
  (`https://host/path?key=value&key2=value2`, where the part after `?` is the **query string**), **headers**
  (`Content-Type: application/json`), and an optional **body**.
- **Response:** a **status code** plus headers and a body. `2xx` success (200 OK, 201 Created, 202 Accepted), `4xx`
  your request was wrong (400 bad, 404 not found), `5xx` the server failed.

**Java 11+ client:**
```java
HttpClient client = HttpClient.newHttpClient();
HttpRequest req = HttpRequest.newBuilder(URI.create(url)).GET().build();
HttpResponse<String> res = client.send(req, HttpResponse.BodyHandlers.ofString());
res.statusCode(); res.body();
```

**JSON** is text holding objects `{}`, arrays `[]`, strings, numbers, booleans, and `null`.
**Jackson** maps it to Java:
- `new ObjectMapper().readValue(json, ActivityDTO.class)` — JSON → object (**deserialize**)
- `readValue(json, new TypeReference<List<FruitDTO>>() {})` — JSON array → typed list
- `writeValueAsString(obj)` — object → JSON (**serialize**)

By default Jackson matches JSON keys to getter/setter names. It needs a no-arg constructor.

## Mental model
HTTP is **mailing a form and getting a letter back**. The status code is the first line of the letter: read it before
the rest. JSON is the **packing format** for the contents. Jackson **unpacks** the letter into an object shaped like it
(a DTO, see [dtos-and-models](dtos-and-models.md)) and **packs** objects for sending.

## Minimal example
```java
import com.fasterxml.jackson.databind.*;
import java.net.URI;
import java.net.http.*;

public class WeatherDTO {               // shape matches the JSON
    private String city; private double tempC;
    public String getCity() { return city; } public void setCity(String c) { city = c; }
    public double getTempC() { return tempC; } public void setTempC(double t) { tempC = t; }
}

static WeatherDTO fetch(String city) throws Exception {
    String url = "https://example.test/weather?city=" + java.net.URLEncoder.encode(city, "UTF-8");
    HttpResponse<String> res = HttpClient.newHttpClient().send(
            HttpRequest.newBuilder(URI.create(url)).GET().build(),
            HttpResponse.BodyHandlers.ofString());
    if (res.statusCode() != 200) {
        throw new IllegalStateException("GET failed: " + res.statusCode());
    }
    ObjectMapper mapper = new ObjectMapper()
            .configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
    return mapper.readValue(res.body(), WeatherDTO.class);
}
```

## When to use it
- Calling any remote service, or reading or writing JSON files.
- Separate the steps: build URL → send → check status → map JSON → use the object. Each can then be tested.

## When NOT to use it / alternatives
- Inside the same program, call methods. Don't go over HTTP to yourself.
- Big frameworks generate clients for you: Spring's `RestTemplate`/`WebClient`, AWS SDK clients (ATA). The concepts are
  the same.
- Don't hand-concatenate JSON strings (`"{\"name\":\"" + name + "\"}"`). Escaping bugs follow. Serialize an object.

## Common mistakes
- Not checking the status code, then parsing an error page as JSON.
- Unknown JSON fields → `UnrecognizedPropertyException`. Either model them or disable `FAIL_ON_UNKNOWN_PROPERTIES`.
- Spaces or special characters in query values that aren't URL-encoded. [ACTIVITY] F24 does this by hand: "replace all
  spaces in title and author with %20".
- Missing no-arg constructor or setters on the DTO.
- **The API is gone.** Public demo APIs disappear. Keep a saved JSON sample and test parsing against it.

## How it shows up in this boot camp
- [ACTIVITY] **F24** gives you working HTTP + Jackson code for Open Library search (`sendGET`, "convert json string to
  object", and "total hack: the first element is a master record…"). You only call it.
- [ACTIVITY] **F26**: "Formats URL query string with one property" / "Overload method: … with two properties", then
  `getURLResponse` checks `statusCode == 200` and returns `"GET request failed: %d status code received"`, and
  `ObjectMapper.readValue(jsonString, ActivityDTO.class)`. "Test for error checking: this last one does not have a
  return. Should print 'No activity found'".
- [ACTIVITY] **F27**: "look through the documentation to determine the correct URL" (all / low-carb / high-calorie
  variants), `TypeReference<List<FruitDTO>>`, then "convert FruitDTO to JSON using the Jackson library" and "make a PUT
  request", accepting 201/202.
- [ACTIVITY] **F29**: "You must write the HTTP GET call inside the CustomHttpClient.sendGET(String URL) method".
- [ACTIVITY] **ATA 09 Serialization/Order**: `toJSON`/`toOrder` with `ObjectMapper`. From **ATA 13** on, Spring does
  this mapping for you in controllers ([rest-api-design](rest-api-design.md)).
- **Offline note:** `boredapi.com`, `fruityvice.com`, `jservice.kenzie.academy` may be down (flag 24). Use the checked-in
  `input.txt`/`demo.txt`, `all_fruits.json`, and `clues.json` as saved responses.

## Check yourself
1. What do status codes 200, 201, 404, and 500 tell you?
2. Why check the status code before calling `readValue`?
3. Why does deserializing a JSON *array* of fruits need a `TypeReference`?
4. The API added a new field and your code now throws `UnrecognizedPropertyException`. Two fixes?

<details><summary>Answers</summary>

1. OK, Created, Not Found (client asked for something missing), and Internal Server Error (the server failed).
2. On failure the body is usually an error message, not your JSON shape. Parsing it gives a confusing exception that
   hides the real cause.
3. Erasure: `List.class` doesn't carry the element type, so `TypeReference` captures `List<FruitDTO>`.
4. Add the field to the DTO, or configure `FAIL_ON_UNKNOWN_PROPERTIES = false` (or annotate
   `@JsonIgnoreProperties(ignoreUnknown = true)`).
</details>
