from __future__ import annotations

from dataclasses import dataclass

from .individual_passenger_info_ref_structure import (
    IndividualPassengerInfoRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class IndividualPassengerInfoRef(IndividualPassengerInfoRefStructure):
    """
    Reference to a INDIVIDUAL PASSENGER INFO. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
