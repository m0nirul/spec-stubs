import json
import os
import yaml

class SpecParsingError(Exception):
    """Custom exception for errors during OpenAPI spec parsing."""
    pass

def load_spec(file_path: str) -> dict:
    """
    Loads and parses an OpenAPI specification from the given file path.

    Supports both YAML and JSON file formats.

    Args:
        file_path: The path to the OpenAPI specification file.

    Returns:
        A dictionary representing the parsed OpenAPI specification.

    Raises:
        FileNotFoundError: If the specified file does not exist.
        SpecParsingError: If the file is not a valid YAML or JSON, or
                          if its extension is not recognized.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"OpenAPI specification file not found: {file_path}")

    _, ext = os.path.splitext(file_path)
    ext = ext.lower()

    with open(file_path, 'r', encoding='utf-8') as f:
        try:
            if ext in ('.yaml', '.yml'):
                return yaml.safe_load(f)
            elif ext == '.json':
                return json.load(f)
            else:
                raise SpecParsingError(
                    f"Unsupported file extension '{ext}'. "
                    "Please provide a .yaml, .yml, or .json file."
                )
        except (yaml.YAMLError, json.JSONDecodeError) as e:
            raise SpecParsingError(f"Error parsing spec file '{file_path}': {e}") from e

