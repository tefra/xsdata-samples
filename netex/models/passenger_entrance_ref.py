from __future__ import annotations

from dataclasses import dataclass

from .passenger_entrance_ref_structure import PassengerEntranceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerEntranceRef(PassengerEntranceRefStructure):
    """
    Reference to a PASSENGER ENTRANCE. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
