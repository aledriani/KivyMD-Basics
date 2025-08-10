#!/usr/bin/env python3
"""
Setup script para a Calculadora de Área do Triângulo
"""

from setuptools import setup, find_packages
import os

# Lê o README
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Lê os requisitos
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="calculadora-triangulo",
    version="1.0.0",
    author="Desenvolvedor",
    author_email="dev@example.com",
    description="Aplicação mobile para calcular a área de triângulos usando Flet",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/seu-usuario/calculadora-triangulo",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Education",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Education",
        "Topic :: Scientific/Engineering :: Mathematics",
        "Topic :: Software Development :: User Interfaces",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0",
            "black>=21.0",
            "flake8>=3.8",
        ],
    },
    entry_points={
        "console_scripts": [
            "calculadora-triangulo=triangulo_area:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.md", "*.txt", "*.yaml"],
    },
    keywords="flet, mobile, android, calculator, triangle, area, mathematics",
    project_urls={
        "Bug Reports": "https://github.com/seu-usuario/calculadora-triangulo/issues",
        "Source": "https://github.com/seu-usuario/calculadora-triangulo",
        "Documentation": "https://github.com/seu-usuario/calculadora-triangulo#readme",
    },
)