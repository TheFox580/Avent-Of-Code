from setuptools import setup, find_packages

setup(
    name="custom_aoc_library",
    version='2026.1.0',
    packages=find_packages(),
    install_requires=["dotenv", "urllib3"],
    author="TheFox580",
    description="A custom library for the Advent Of Code",
)
