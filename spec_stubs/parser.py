import json
import yaml
from pathlib import Path

class OpenAPISpec:
    """
    Encapsulates a parsed OpenAPI specification, providing structured access
    to its components.
    """
    def __init__(self, raw_spec: dict):
        if not isinstance(raw_spec, dict):
            raise ValueError("Raw spec must be a dictionary.")
        self._raw_spec = raw_spec

    @property
    def info(self) -> dict:
        """Returns the 'info' object of the spec."""
        return self._raw_spec.get('info', {})

    @property
    def paths(self) -> dict:
        """Returns the 'paths' object of the spec."""
        return self._raw_spec.get('paths', {})

    @property
    def components(self) -> dict:
        """Returns the 'components' object of the spec."""
        return self._raw_spec.get('components', {})

    def get_raw_spec(self) -> dict:
        """Returns the complete raw specification dictionary."""
        return self._raw_spec

    def __repr__(self):
        title = self.info.get('title', 'Untitled API')
        version = self.info.get('version', 'unknown')
        return f"<OpenAPISpec: {title} v{version}>"


def load_spec_file(file_path: str) -> dict:
    """
    Loads an OpenAPI specification from a given file path.
    Supports YAML and JSON formats.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Specification file not found: '{file_path}'")

    try:
        with open(path, 'r', encoding='utf-8') as f:
            if path.suffix.lower() in ('.yaml', '.yml'):
                return yaml.safe_load(f)
            elif path.suffix.lower() == '.json':
                return json.load(f)
            else:
                raise ValueError(
                    f"Unsupported file format for '{path.name}'. "
                    "Must be YAML (.yaml, .yml) or JSON (.json)."
                )
    except yaml.YAMLError as e:
        raise ValueError(f"Error parsing YAML specification: {e}") from e
    except json.JSONDecodeError as e:
        raise ValueError(f"Error parsing JSON specification: {e}") from e
    except Exception as e:
        raise ValueError(f"An unexpected error occurred while loading specification: {e}") from e


def parse_spec(file_path: str) -> OpenAPISpec:
    """
    Parses an OpenAPI specification from a file and returns an OpenAPISpec object.
    """
    raw_spec = load_spec_file(file_path)
    return OpenAPISpec(raw_spec)
