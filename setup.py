#!/usr/bin/env python3
"""
ROSIX Python Implementation
Resource-Oriented System Interface for X - Python Port

This package provides a Python implementation of the ROSIX interfaces,
enabling resource-oriented computing in human-machine-thing integrated systems.
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="rosix-python",
    version="0.1.0",
    author="UOS Project",
    author_email="contact@uos-project.org",
    description="Python implementation of ROSIX (Resource-Oriented System Interface for X)",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/uos-projects/rosix-python",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: System :: Distributed Computing",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
            "black>=22.0",
            "flake8>=4.0",
            "mypy>=0.900",
        ],
        "ai": [
            "openai>=1.0",
            "transformers>=4.20",
            "torch>=1.12",
        ],
        "streaming": [
            "kafka-python>=2.0",
            "redis>=4.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "rosix=rosix.cli:main",
        ],
    },
)
