from __future__ import annotations

from dataclasses import dataclass

from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LogEntriesRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of LOG ENTRies +v1.1.
    """

    class Meta:
        name = "logEntries_RelStructure"
