import click
import connexion
import yaml
import json
import uvicorn
import logging
from connexion.options import SwaggerUIOptions
from connexion.mock import MockResolver
from connexion.spec import Specification

# Setup basic logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SpecStubsMockResolver(MockResolver):
    """
    Custom resolver that prioritizes 'example' fields from the OpenAPI spec
    before falling back to Connexion's default mock generation.
    """
    def resolve_operation_response(self, operation):
        """
        Overrides the default mock response generation to first look for
        'example' in the spec, then 'examples', then fall back to Connexion's
        dynamic generation.
        """
        if "responses" not in operation:
            return None

        # Sort responses to prioritize 2xx, then other success codes.
        # Connexion's default mock resolver picks the first valid response.
        # We want to be explicit about 2xx.
        sorted_response_codes = sorted(operation["responses"].keys(), key=lambda x: (not x.startswith("2"), x))

        for status_code_str in sorted_response_codes:
            response_spec = operation["responses"][status_code_str]
            # Ensure it's a success status code we want to mock (e.g., 2xx)
            if not status_code_str.startswith("2"):
                continue # Skip non-2xx responses for example extraction here

            if "content" in response_spec:
                for media_type, media_type_spec in response_spec["content"].items():
                    # Prioritize 'example' keyword directly in media type
                    if "example" in media_type_spec:
                        logger.debug(f"Returning 'example' from spec for {operation.get('operationId', 'unknown')}")
                        # Connexion expects a callable that returns the (body, status, headers) tuple
                        status = int(status_code_str) if status_code_str.isdigit() else 200 # Default to 200 if not a number
                        headers = {'Content-Type': media_type}
                        return lambda *args, **kwargs: (media_type_spec["example"], status, headers)
                    
                    # Then 'examples' (multiple examples)
                    if "examples" in media_type_spec:
                        first_example_name = next(iter(media_type_spec["examples"]), None)
                        if first_example_name:
                            example_value = media_type_spec["examples"][first_example_name].get("value")
                            if example_value is not None:
                                logger.debug(f"Returning first 'examples' value from spec for {operation.get('operationId', 'unknown')}")
                                status = int(status_code_str) if status_code_str.isdigit() else 200
                                headers = {'Content-Type': media_type}
                                return lambda *args, **kwargs: (example_value, status, headers)

        # Fallback to Connexion's default mock generation
        # This will use jsonschema-faker internally if no example is found
        logger.debug(f"Falling back to Connexion's dynamic mock generation for {operation.get('operationId', 'unknown')}")
        return super().resolve_operation_response(operation)


@click.group()
def cli():
    """
    spec-stubs: Generate customizable mock API servers directly from OpenAPI specifications.
    """
    pass

@cli.command()
@click.argument("spec_path", type=click.Path(exists=True, dir_okay=False))
@click.option("--port", "-p", default=8000, type=int, help="Port to run the mock server on.")
@click.option("--host", "-h", default="127.0.0.1", help="Host to run the mock server on.")
@click.option("--no-swagger-ui", is_flag=True, help="Disable the Swagger UI.")
@click.option("--base-path", default=None, help="Base path for the API (e.g., /api/v1). Overrides spec's servers.url.")
@click.option("--debug", is_flag=True, help="Enable debug logging.")
def serve(spec_path, port, host, no_swagger_ui, base_path, debug):
    """
    Serve a mock API server from an OpenAPI specification.
    """
    if debug:
        logger.setLevel(logging.DEBUG)
        logging.getLogger('connexion').setLevel(logging.DEBUG)
        logging.getLogger('uvicorn').setLevel(logging.DEBUG)

    logger.info(f"Loading OpenAPI specification from: {spec_path}")

    try:
        if spec_path.endswith((".yaml", ".yml")):
            with open(spec_path, "r", encoding="utf-8") as f:
                spec_dict = yaml.safe_load(f)
        elif spec_path.endswith(".json"):
            with open(spec_path, "r", encoding="utf-8") as f:
                spec_dict = json.load(f)
        else:
            raise ValueError("Unsupported specification file type. Must be .yaml, .yml, or .json.")
    except Exception as e:
        logger.error(f"Error loading specification: {e}")
        raise click.Abort()

    # Connexion 2.x expects specification_dir for file-based specs, or a Specification object.
    # For a pre-loaded dict, we can use Specification.from_dict.
    openapi_spec = Specification.from_dict(spec_dict)

    # Configure Swagger UI
    swagger_ui_options = SwaggerUIOptions(swagger_ui=not no_swagger_ui)
    
    # Initialize Connexion app using FastAPI as the underlying framework.
    # 'connexion.App' now defaults to FastAPI as its underlying framework.
    app = connexion.App(
        __name__, 
        specification=openapi_spec, # Pass the Specification object directly
        options=swagger_ui_options,
        base_path=base_path,
        resolver=SpecStubsMockResolver(), # Set our custom resolver
        strict_validation=False, # Disable request/response validation for mock server flexibility
        validate_responses=False,
        validate_spec=True # Always good to validate the spec itself at startup
    )

    # No need to call add_api separately if 'specification' is passed to App constructor.
    # Connexion automatically processes the spec and adds routes.
    logger.info(f"API loaded successfully. {len(openapi_spec.paths)} paths defined.")

    if no_swagger_ui:
        logger.info("Swagger UI is disabled.")
    else:
        # Connexion automatically mounts Swagger UI at /ui or /<base_path>/ui
        base_path_prefix = base_path if base_path else ''
        swagger_url = f"http://{host}:{port}{base_path_prefix}/ui"
        logger.info(f"Swagger UI available at: {swagger_url}")

    logger.info(f"Starting mock server on http://{host}:{port}")
    # Run the underlying ASGI application (FastAPI app in this case) with uvicorn
    uvicorn.run(app.app, host=host, port=port)


if __name__ == "__main__":
    cli()