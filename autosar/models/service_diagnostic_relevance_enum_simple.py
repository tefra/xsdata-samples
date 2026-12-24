from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class ServiceDiagnosticRelevanceEnumSimple(StrEnum):
    """
    :cvar IS_NOT_RELEVANT: This value indicates that a relevance for
        diagnostics does not exist.
    :cvar IS_RELEVANT: This value indicates a relevance for diagnostics.
    """

    IS_NOT_RELEVANT = "IS-NOT-RELEVANT"
    IS_RELEVANT = "IS-RELEVANT"
