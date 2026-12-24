from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class LogTraceDefaultLogLevelEnumSimple(StrEnum):
    """
    :cvar DEBUG: Detailed information for programmers
    :cvar ERROR: Error with impact to correct functionality
    :cvar FATAL: Fatal error
    :cvar INFO: High level information
    :cvar OFF: logging is turned off
    :cvar VERBOSE: Verbose debug message
    :cvar WARN: Warning if correct behavior cannot be ensured
    """

    DEBUG = "DEBUG"
    ERROR = "ERROR"
    FATAL = "FATAL"
    INFO = "INFO"
    OFF = "OFF"
    VERBOSE = "VERBOSE"
    WARN = "WARN"
