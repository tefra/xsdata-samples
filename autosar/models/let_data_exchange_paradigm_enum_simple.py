from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class LetDataExchangeParadigmEnumSimple(StrEnum):
    """
    :cvar INTER_LET_ONLY: All ExecutableEntitys mapped to this LET
        interval exchange data ONLY at the release and terminate event
        of the LET interval.

        This allows for a straightforward translation of the required
        label buffering but results in longer end-to-end latencies
        (multiple of the period). The execution order of
        ExecutableEntitys within the LET interval does not affect the
        data flow.
    :cvar INTRA_LET_EOC: The ExecutableEntitys that belong to the same
        EOCExecutableEntityRefGroup and are mapped to this LET interval
        are executed in the order defined by the
        EOCExecutableEntityRefGroup and exchange data directly within
        this LET interval according to implicit semantics.

        Only at the borders of the LET interval or between independent
        EOCExecutableEntityRefGroups, is data propagated according to
        the LET paradigm.
    """

    INTER_LET_ONLY = "INTER-LET-ONLY"
    INTRA_LET_EOC = "INTRA-LET-EOC"
