from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="ad-agent",
    version="0.1.0",
    author="AI Developer",
    author_email="developer@example.com",
    description="A general AI Agent framework based on LangChain",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/ad-agent",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "langchain",
        "langchain-openai",
        "pyyaml",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "black>=22.0",
            "flake8>=4.0",
        ],
    },
)