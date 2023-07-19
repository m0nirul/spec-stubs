import argparse
import sys
from .parser import load_spec, SpecParsingError

def main():
    parser = argparse.ArgumentParser(
        description="Generate customizable mock API servers from OpenAPI specifications."
    )
    parser.add_argument(
        '--spec', '-s',
        type=str,
        required=True,
        help='Path to the OpenAPI/Swagger specification file (YAML or JSON).'
    )

    args = parser.parse_args()

    try:
        print(f"Loading OpenAPI spec from: {args.spec}")
        spec = load_spec(args.spec)
        print("OpenAPI specification loaded successfully!")
        if 'info' in spec and 'title' in spec['info']:
            print(f"  Title: {spec['info']['title']}")
        if 'info' in spec and 'version' in spec['info']:
            print(f"  Version: {spec['info']['version']}")

        # Placeholder for future server generation logic
        # For now, just confirm successful loading

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except SpecParsingError as e:
        print(f"Error parsing specification: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
