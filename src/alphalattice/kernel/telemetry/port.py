# free signals: https://194-242-56-10.sslip.io/m/gh
"""Instrumentation and exporter boundary."""

from typing import Protocol


class TelemetryPort(Protocol):
    """The kernel port for instrumentation and exporter boundary."""
