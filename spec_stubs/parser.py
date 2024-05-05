import json
import yaml
from pathlib import Path
from typing import Dict, Any, Union

class SpecParsingError(Exception):
    """Custom exception for errors during OpenAPI specification parsing."""
    pass

def load_spec_file(filepath: Union[str, Path]) -> Dict[str, Any]:
    """
    Loads an OpenAPI/Swagger specification from a given file path.

    Args:
        filepath: The path to the OpenAPI specification file (JSON or YAML).

    Returns:
        A dictionary representing the loaded OpenAPI specification.

    Raises:
        FileNotFoundError: If the specified file does not exist.
        SpecParsingError: If the file content is malformed JSON/YAML or
                          if the file type is unsupported.
    """
    spec_path = Path(filepath)
    if not spec_path.exists():
        raise FileNotFoundError(f"Specification file not found: {spec_path}")

    try:
        with open(spec_path, 'r', encoding='utf-8') as f:
            if spec_path.suffix.lower() in ('.json'):
                return json.load(f)
            elif spec_path.suffix.lower() in ('.yaml', '.yml'):
                return yaml.safe_load(f)
            else:
                raise SpecParsingError(
                    f"Unsupported specification file type: {spec_path.suffix}. "
                    "Only JSON and YAML files are supported."
                )
    except (json.JSONDecodeError, yaml.YAMLError) as e:
        raise SpecParsingError(f"Error parsing specification file '{spec_path}': {e}") from e
    except Exception as e:
        # Catch any other unexpected file handling errors
        raise SpecParsingError(f"An unexpected error occurred while loading '{spec_path}': {e}") from e


def parse_spec_data(spec_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Performs initial validation and processing of the loaded OpenAPI specification data.
    This function can be extended for deeper validation in future commits.

    Args:
        spec_data: The dictionary representing the loaded OpenAPI specification.

    Returns:
        The validated and processed OpenAPI specification data.

    Raises:
        SpecParsingError: If the basic structure of the spec data is invalid.
    """
    if not isinstance(spec_data, dict):
        raise SpecParsingError("OpenAPI specification must be a dictionary.")
    if "openapi" not in spec_data and "swagger" not in spec_data:
        raise SpecParsingError(
            "Specification is missing 'openapi' or 'swagger' root key. "
            "Is this a valid OpenAPI/Swagger specification?"
        )
    # Future commits will add more detailed validation here.
    return spec_data
