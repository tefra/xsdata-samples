from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class ProgramminglanguageEnumSimple(StrEnum):
    """
    :cvar C: C language
    :cvar CPP: C++ language
    :cvar JAVA: Java language
    :cvar RUST: Rust language
    """

    C = "C"
    CPP = "CPP"
    JAVA = "JAVA"
    RUST = "RUST"
