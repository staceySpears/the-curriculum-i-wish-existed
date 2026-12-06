---
repo: ata-week-14 (template.yaml per activity); ata-week-17 (EventPlanner README create/update-stack); ata-unit-three-project (createPipeline.sh, buildspec); ata-week-28 (runLocalRedis.sh); ata-unit-four-project (local-dynamodb.sh)
activity: 09 *; 12 KenzieGaming; 13 EventPlanner; 14; 19 GoodReads, Leaderboard; P2–CAP
concepts: [C15, C16, C17, C86]
gap_types: [Definitional, Contextual, Procedural, Assumed prerequisite]
status: draft
---

# Infrastructure: CloudFormation, the AWS CLI, CI/CD pipelines, and local Docker
**Source:** ATA 13 KenzieEventPlanner README (`aws cloudformation create-stack … --template-body file://…`) · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual, Procedural, Assumed prerequisite

> **Gap note (assumed-before-taught, C15):** CloudFormation templates sit in module 09's activities, but the
> create/update-stack workflow isn't spelled out until module 13. The AWS CLI and credentials (C16), CI/CD (C17), and
> local Docker (C86) are never taught at all.

## The problem it solves
Your code needs things to run against: tables, caches, functions, permissions. Creating them by clicking in the AWS
console is slow, error-prone, and impossible to repeat exactly or review. **Infrastructure as code** describes those
resources in a file you commit. A **pipeline** builds, tests, and deploys every push automatically. **Local containers**
let you run the same databases on your laptop for fast, free development and integration tests.

## Definition
- **CloudFormation template** (YAML/JSON): a declarative list of `Resources` (e.g. `Type: AWS::DynamoDB::Table` with its
  `KeySchema`), plus `Parameters` and `Outputs`.
- **Stack:** one deployed instance of a template. `aws cloudformation create-stack`, then `update-stack` when the
  template changes, and `delete-stack` to tear everything down. CloudFormation works out what to add, change, or remove.
- **AWS CLI:** `aws <service> <command>`. It needs **credentials** (access key/secret, or a session from a lab
  environment like Vocareum) and a **region** (`--region us-west-2`). Resources exist per region.
- **CI/CD pipeline:** *continuous integration* (every push is built and tested) plus *continuous delivery* (passing builds
  deploy). In AWS: CodePipeline runs stages, and CodeBuild runs a **`buildspec.yml`** (install → build → test → artifacts).
- **Docker:** runs software in isolated **containers** from **images**. `docker run -p 8000:8000 amazon/dynamodb-local`
  starts a local DynamoDB. `-p host:container` publishes a port.

## Mental model
A template is a **blueprint**, a stack is the **building** constructed from it, and `update-stack` is a **renovation**
done from the revised blueprint. The pipeline is a **factory line**: code goes in at one end, and tested, deployed software
comes out the other, with a stop if any station fails. Docker is a **sandboxed copy of a production service** running on
your laptop.

## Minimal example
```yaml
# books-table.yaml
AWSTemplateFormatVersion: '2010-09-09'
Resources:
  BooksTable:
    Type: AWS::DynamoDB::Table
    Properties:
      TableName: Books
      BillingMode: PAY_PER_REQUEST
      AttributeDefinitions:
        - { AttributeName: isbn, AttributeType: S }
      KeySchema:
        - { AttributeName: isbn, KeyType: HASH }
```
```bash
aws cloudformation create-stack --region us-west-2 --stack-name books-dev --template-body file://books-table.yaml
aws cloudformation describe-stacks --region us-west-2 --stack-name books-dev   # watch for CREATE_COMPLETE
# edit the template, then:
aws cloudformation update-stack --region us-west-2 --stack-name books-dev --template-body file://books-table.yaml

# Local alternative for development/integration tests:
docker run -d --name books-ddb -p 8000:8000 amazon/dynamodb-local
```
```yaml
# buildspec.yml (CodeBuild)
version: 0.2
phases:
  build:
    commands:
      - ./gradlew build          # compiles and runs unit tests; a failure stops the pipeline
artifacts:
  files: ['build/libs/*.jar']
```

## When to use it
- **Templates** for any resource that more than one person or environment needs.
- **Pipelines** for anything that gets deployed more than once.
- **Local Docker** for development loops and integration tests that shouldn't touch (or pay for) the cloud.

## When NOT to use it / alternatives
- A one-off experiment in a personal sandbox can be done in the console, then deleted.
- Other IaC tools (Terraform, AWS CDK, SAM) solve the same problem. CloudFormation is what the boot camp uses.
- Local emulators aren't perfect copies. Run a final check against the real service.

## Common mistakes
- **Region mismatch.** The stack was created in `us-east-1` and the code reads `us-west-2`, so "table not found".
- `create-stack` on a stack that already exists fails. Use `update-stack` (or delete it first).
- Expired lab credentials ("ExpiredToken"). Lab sessions time out, so refresh them.
- Changing a table's key schema in an update replaces the table, **deleting its data**.
- Docker container name already in use. The boot camp scripts handle this with `docker stop`/`docker rm` first.
- Committing secrets in templates or scripts. Pass them as `NoEcho` parameters or use a secrets manager.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 09**: each DynamoDB activity ships a `template.yaml` (Grocery: "CFT for DynamoDB table setup for Week 14
  ATA Grocery Activity", `PAY_PER_REQUEST`, point-in-time recovery, tags `InstructorMade: true`).
- [ACTIVITY] **ATA 13 GroupWork/KenzieEventPlanner** README: `aws cloudformation create-stack --region us-west-2
  --stack-name dynamodbindexes-eventstable01 --template-body file://cloudformation/… --capabilities CAPABILITY_IAM`, then
  `update-stack` after adding an index.
- [ACTIVITY] **P2–CAP**: `createPipeline.sh` checks environment variables ("Make sure that you have filled out
  setupEnvironment.sh") and then calls `aws cloudformation create-stack … --template-url
  https://ata-deployment-scripts.s3.us-east-1.amazonaws.com/CICDPipeline-Unit3.yml`. The repos also carry a local copy in
  `buildScripts/` alongside `buildspec.yml`, `integrationspec.yml`, and `runIntegrationTests.sh`.
  **Flag:** the S3 template URL is a boot-camp-hosted dependency and may no longer exist. Point at the local
  `buildScripts/CICDPipeline-*.yml` with `--template-body file://…` instead. **Flag (security):** `GITHUB_TOKEN` is passed
  as a stack parameter, and the local `buildScripts/CICDPipeline-Unit3.yml` declares `GithubToken` as `Type: String`
  without `NoEcho: true`, so the token is visible in the CloudFormation console. Rotate it after the course.
- [ACTIVITY] **ATA 19** `runLocalRedis.sh` (`docker run -d --network kenzie-local --name redis-stack -p 6379:6379 -p 8001:8001
  redis/redis-stack:latest`). **P4** `local-dynamodb.sh` ("Waiting 10 seconds for dynamodb to boot…"). Integration tests
  then target localhost. See [test-types](test-types.md).

## Check yourself
1. What's the difference between a template and a stack?
2. You added a GSI to your template. Which command applies it?
3. Your code says the table doesn't exist, but you can see it in the console. What do you check first?
4. What does `-p 8000:8000` do in `docker run`?
5. What happens in a pipeline when a unit test fails?

<details><summary>Answers</summary>

1. A template is the file (the blueprint). A stack is a deployed set of resources created from it.
2. `aws cloudformation update-stack … --template-body file://…`.
3. The region (and the account/credentials) your code is using.
4. It maps port 8000 on your machine to port 8000 inside the container, so `localhost:8000` reaches the service.
5. The build stage fails and the pipeline stops, so nothing is deployed.
</details>
