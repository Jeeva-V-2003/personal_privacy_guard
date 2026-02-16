from setuptools import setup, find_packages

setup(
    name="sentinel-shield",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "scapy>=2.5.0",
        "bytewax>=0.19.1",
        "ollama>=0.1.7",
        "lancedb>=0.5.7",
        "fastapi>=0.109.2",
        "uvicorn[standard]>=0.27.1",
        "apprise>=1.7.2",
        "pydantic>=2.6.1",
        "pydantic-settings>=2.1.0",
        "python-dotenv>=1.0.1",
        "pyarrow>=15.0.0",
    ],
    entry_points={
        "console_scripts": [
            "sentinel-shield=sentinel_shield.main:main",
        ],
    },
    python_requires=">=3.9",
)
