# spec-stubs

A Python tool to generate customizable mock API servers directly from OpenAPI specifications. Facilitates rapid frontend and integration testing by providing a configurable, spec-compliant mock backend, reducing dependency on a live API.

## Installation

### From PyPI (Coming soon)
```bash
pip install spec-stubs
```

### From Source
1. Clone the repository:
   ```bash
   git clone https://github.com/your-org/spec-stubs.git
   cd spec-stubs
   ```
2. Install dependencies:
   ```bash
   pip install -e .
   # Or using requirements.txt:
   # pip install -r requirements.txt
   ```

## Usage

To start a mock server from an OpenAPI specification:

```bash
spec-stubs serve <path-to-your-openapi-spec.yaml>
```

**Example:**

Assume you have an `api.yaml` file:

```yaml
openapi: 3.0.0
info:
  title: My Example API
  version: 1.0.0
paths:
  /users:
    get:
      summary: Get all users
      operationId: listUsers
      responses:
        '200':
          description: A list of users
          content:
            application/json:
              schema:
                type: array
                items:
                  type: object
                  properties:
                    id:
                      type: integer
                      format: int64
                    name:
                      type: string
              example:
                - id: 1
                  name: Alice
                - id: 2
                  name: Bob
```

Run the mock server:

```bash
spec-stubs serve api.yaml
```

The server will typically start on `http://127.0.0.1:8000`. You can then access:

```
GET http://127.0.0.1:8000/users
```

This will return the example response defined in `api.yaml`.

## Features (Planned)

*   Parse OpenAPI/Swagger specifications (YAML/JSON)
*   Automatically generate HTTP endpoints based on defined paths and methods
*   Return example responses or dynamically generated data conforming to schemas
*   Support for configurable response delays, custom status codes, and headers
*   Command-line interface for easy server startup and specification loading