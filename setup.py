from setuptools import setup, find_packages

setup(
    name="ml-project",
    version="0.1.0",
    description="Machine Learning Project",
    author="Farouk",
    packages=find_packages(),
    install_requires=[
        "numpy",
        "pandas",
        "scikit-learn",
        "matplotlib",
        "jupyter",
    ],
    python_requires=">=3.8",
)