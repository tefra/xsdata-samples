from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticStatusBitHandlingTestFailedSinceLastClearEnumSimple(StrEnum):
    """
    :cvar STATUS_BIT_AGING_AND_DISPLACEMENT: The
        "TestFailedSinceLastClear" status bits are reset to 0, if aging
        or displacement applies.
    :cvar STATUS_BIT_NORMAL: Aging and displacement has no impact on the
        "TestFailedSinceLastClear" status bits.
    """

    STATUS_BIT_AGING_AND_DISPLACEMENT = "STATUS-BIT-AGING-AND-DISPLACEMENT"
    STATUS_BIT_NORMAL = "STATUS-BIT-NORMAL"
