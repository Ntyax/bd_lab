from setuptools import setup, find_packages

setup(
    name="my_project",
    version="1.0.0",
    description="Lab 4: Back-End (Flask + MySQL)",
    packages=find_packages(exclude=("tests",)),
    install_requires=["Flask>=3.0", "PyMySQL>=1.1", "cryptography>=42.0", "PyYAML>=6.0"],
    python_requires=">=3.9",
)
