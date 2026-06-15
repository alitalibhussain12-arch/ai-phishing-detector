from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="phishguard-ai",
    version="1.0.0",
    author="Open Source Security Team",
    author_email="security@example.com",
    description="PhishGuard AI: phishing email detection for Kali Linux.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/example/phishguard-ai",
    packages=find_packages(include=["phishguard*"]),
    python_requires=">=3.12",
    install_requires=[
        "Flask>=2.3.0",
        "scikit-learn>=1.4.0",
        "pandas>=2.0.0",
        "numpy>=1.26.0",
        "joblib>=1.3.0",
        "python-dotenv>=1.0.0"
    ],
    entry_points={
        "console_scripts": [
            "phishguard=phishguard.cli.commands:main"
        ]
    },
    classifiers=[
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: POSIX :: Linux"
    ],
)
