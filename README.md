# api validation

API Guard is a real‑time API validation engine that automatically generates documentation, checks consistency, and integrates seamlessly with low‑code platforms. Designed for product teams, it helps you monitor API calls as they happen, keep your contracts up to date, and prevent breaking changes before they reach production.

## Problem

Product managers and low‑code developers often struggle with:

- **Inconsistent API contracts** that lead to runtime errors.
- **Manual documentation** that quickly becomes outdated.
- **Delayed feedback** on breaking changes, causing costly rework.
- **Limited visibility** into API usage across low‑code environments.

These issues reduce developer productivity and increase the risk of releasing unstable features.

## Solution

API Guard provides a single, lightweight service that:

- Validates every API request and response in real time.
- Generates up‑to‑date OpenAPI documentation automatically.
- Blocks calls that violate defined schemas, ensuring API consistency.
- Offers native connectors for popular low‑code platforms, letting product teams enforce governance without writing code.

By catching inconsistencies at the edge, API Guard turns API validation into a continuous, automated part of your product workflow.

## Who is it for

- **Product managers** who need confidence that APIs behave as documented.
- **Low‑code development teams** seeking built‑in API governance.
- **Product owners** responsible for maintaining API quality across multiple services.
- **Engineering leads** looking to boost developer productivity with automated testing and documentation.

## Features

- **Real‑time API monitoring** – every request is validated against the latest schema.
- **Automatic API documentation** – OpenAPI spec is generated and refreshed on each schema change.
- **Low‑code integration** – ready‑to‑use adapters for platforms such as Bubble, OutSystems, and Mendix.
- **Configurable policies** – define strictness levels, custom error messages, and alerting hooks.
- **Dashboard & health endpoint** – `/health` reports service status; a demo endpoint illustrates validation in action.
- **Docker support** – run the guard anywhere with a single container.

## Use cases

1. **Prevent breaking changes** – when a new field is added to a response, API Guard rejects calls that don’t include it, giving immediate feedback to the low‑code builder.
2. **Keep documentation current** – as developers modify endpoints, the generated OpenAPI spec updates automatically, eliminating stale docs.
3. **Enforce contract compliance** – product teams can set policies that require all payloads to follow naming conventions or data types, ensuring consistency across micro‑services.
4. **Accelerate onboarding** – new team members can rely on the live documentation and validation feedback to understand API expectations without digging through code.

## Installation and configuration

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

For Docker:

```bash
docker build -t app .
docker run -p 8000:8000 app
```

The service exposes two endpoints by default:

- `GET /health` – returns `{ "status": "ok" }`
- `GET /demo` – a sample endpoint that demonstrates real‑time validation and documentation generation.

Configuration is driven by a `config.yaml` file where you define schemas, validation rules, and low‑code connector settings.

## Usage examples

```bash
# Check service health
curl http://localhost:8000/health
#> {"status":"ok"}

# Call the demo endpoint with a valid payload
curl -X POST http://localhost:8000/demo \
  -H "Content-Type: application/json" \
  -d '{"userId":123,"action":"click"}'
#> {"message":"validated"}

# Call the demo endpoint with an invalid payload (missing required field)
curl -X POST http://localhost:8000/demo \
  -H "Content-Type: application/json" \
  -d '{"action":"click"}'
#> {"error":"validation failed: 'userId' is required"}
```

The OpenAPI documentation is available at `http://localhost:8000/openapi.json` and updates automatically whenever the schema definitions change.

## Limitations

- API Guard currently supports JSON payloads; binary or multipart data require custom extensions.
- Real‑time validation is limited to HTTP/REST endpoints; gRPC or GraphQL support is planned for future releases.
- Integration adapters are provided for a selected set of low‑code platforms; adding new platforms may need a small amount of custom code.
