from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="CHAD",
    version="0.1.0",
    author="Parth G",
    description="A virtual desktop cat pet with personality and monitoring capabilities",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: Microsoft :: Windows",
    ],
    python_requires=">=3.9",
    install_requires=[
        "PyQt6>=6.6.0",
        "psutil>=5.9.0",
        "pywin32>=306",
        "python-dotenv>=1.0.0",
        "Pillow>=10.0.0",
        "numpy>=1.24.0",
        "watchdog>=3.0.0",
    ],
    entry_points={
        "console_scripts": [
            "chad=chad.main:main",
        ],
    },
)
