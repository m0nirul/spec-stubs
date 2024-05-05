import argparse
import sys
from pathlib import Path
from .parser import load_spec_file, parse_spec_data, SpecParsingError

def main():
    parser = argparse.ArgumentParser(
        description="Generate customizable mock API servers directly from OpenAPI specifications.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    parser.add_argument(
        "spec_path",
        type=Path, # Use pathlib.Path for argument type
        help="Path to the OpenAPI/Swagger specification file (YAML or JSON)."
    )
    parser.add_argument(
        "--host",
        type=str,
        default="127.0.0.1",
        help="Host address for the mock server."
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Port for the mock server."
    )

    args = parser.parse_args()

    try:
        print(f"Loading specification from: {args.spec_path}")
        raw_spec_data = load_spec_file(args.spec_path)
        print("Specification file loaded successfully. Validating...")
        spec_data = parse_spec_data(raw_spec_data)
        print("Specification validated successfully!")

        # Placeholder for server startup logic in future commits
        print(f"Starting mock server at http://{args.host}:{args.port}/ (not implemented yet)")
        # For demonstration purposes, print a snippet of the loaded spec
        print(f"Loaded spec data (first 100 chars): {str(spec_data)[:100]}{'...' if len(str(spec_data)) > 100 else ''}")

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except SpecParsingError as e:
        print(f"Error parsing specification: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
