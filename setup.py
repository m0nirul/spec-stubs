import setuptools

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setuptools.setup(
    name="spec-stubs",
    version="0.1.0",
    author="Your Name/Organization", # Placeholder
    author_email="your_email@example.com", # Placeholder
    description="A Python tool to generate customizable mock API servers directly from OpenAPI specifications.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-org/spec-stubs", # Placeholder
    packages=setuptools.find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License", # Assuming MIT for now
        "Operating System :: OS Independent",
        "Topic :: Software Development :: Testing",
        "Topic :: Internet :: WWW/HTTP :: WSGI :: Application",
        "Framework :: FastAPI", # Connexion uses Starlette/FastAPI under the hood
    ],
    python_requires=">=3.8",
    install_requires=[
        "pyyaml>=6.0",
        "connexion[uvicorn]>=2.14.0",
        "click>=8.1.3",
        "jsonschema>=4.17.3",
        "faker>=18.0.0",
    ],
    entry_points={
        "console_scripts": [
            "spec-stubs=spec_stubs.cli:cli",
        ],
    },
)