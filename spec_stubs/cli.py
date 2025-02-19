import argparse
import sys
from .parser import parse_spec, OpenAPISpec

def main():
    parser = argparse.ArgumentParser(
        description="Generate customizable mock API servers directly from OpenAPI specifications.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "spec_file",
        help="Path to the OpenAPI specification file (YAML or JSON).",
        type=str
    )
    parser.add_argument(
        "-p", "--port",
        type=int,
        default=8000,
        help="Port to run the mock server on (default: 8000)."
    )
    parser.add_argument(
        "-H", "--host",
        type=str,
        default="127.0.0.1",
        help="Host address to bind the server to (default: 127.0.0.1)."
    )


    args = parser.parse_args()

    try:
        # Use the refactored parse_spec that returns an OpenAPISpec object
        spec: OpenAPISpec = parse_spec(args.spec_file)
        print(f"Successfully loaded OpenAPI spec: {spec}")
        # In future commits, this is where we'd pass 'spec' to a server builder
        print(f"Mock server is configured for http://{args.host}:{args.port}/. (Server functionality not yet implemented)")

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error parsing specification: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
