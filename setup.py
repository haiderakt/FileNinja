from setuptools import setup, find_packages

setup(
    name="fileninja",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "typer[all]>=0.12.0",
        "rich>=13.7.0",
    ],
    entry_points={
        "console_scripts": [
            "fileninja=fileninja.main:app",
        ],
    },
    author="Haider Ali",
    description="A lightweight CLI tool for bulk file organization and renaming",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    python_requires=">=3.7",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
