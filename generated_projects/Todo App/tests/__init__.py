# tests/__init__.py

"""Test package initialization."""
from pathlib import Path
import sys

# Add the app directory to the Python path
sys.path.append(str(Path(__file__).parent.parent / "app"))