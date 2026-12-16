# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Replacing a file by name, held readers waited out."""

from typing import Protocol


class FilesPort(Protocol):
    """The kernel port for replacing a file by name, a held reader waited out."""
