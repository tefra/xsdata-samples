from __future__ import annotations

from dataclasses import dataclass

from .travel_specification_summary_view_structure import (
    TravelSpecificationSummaryViewStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TravelSpecificationSummaryView(TravelSpecificationSummaryViewStructure):
    """
    Summary of key aspects of TRAVEL SPECIFICATION. +v1.1.

    This data should all be derivable from the PARAMETER ASSIGNMENTs.
    +v1.1.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
