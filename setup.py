import setuptools


# Read version and metadata directly from files instead of importing the package
def get_version():
    with open("allcities/__init__.py", "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("__version__"):
                return line.split("=")[1].strip().strip('"').strip("'")
    return "0.0.0"


def get_metadata(key):
    with open("allcities/__init__.py", "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith(f"__{key}__"):
                return line.split("=")[1].strip().strip('"').strip("'")
    return ""


with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setuptools.setup(
    name="allcities",
    version=get_version(),
    author=get_metadata("author"),
    author_email=get_metadata("author_email"),
    description="A Python library for city data",  # Or read from __init__.py's __doc__
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Jonchun/allcities",
    packages=setuptools.find_packages(),
    install_requires=[
        "requests",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    include_package_data=True,
    package_data={
        "allcities": ["data/*"],
    },
    license="MIT",
)
