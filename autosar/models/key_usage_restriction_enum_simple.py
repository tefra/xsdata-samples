from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class KeyUsageRestrictionEnumSimple(StrEnum):
    """
    :cvar GENERATE: Key is used for generation.
    :cvar GENERATE_AND_VERIFY: Key is used for generation and
        verification.
    :cvar VERIFY: Key is used for verification.
    """

    GENERATE = "GENERATE"
    GENERATE_AND_VERIFY = "GENERATE-AND-VERIFY"
    VERIFY = "VERIFY"
