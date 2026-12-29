from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_entrance_version_structure import (
    PassengerEntranceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerEntrance(PassengerEntranceVersionStructure):
    """
    A normal entrance for passengers to or within a DECK. +v2.0.

    Attributes:
        id: Identifier of PASSENGER ENTRANCE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
