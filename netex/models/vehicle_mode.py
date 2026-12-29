from __future__ import annotations

from dataclasses import dataclass, field

from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMode:
    """
    PUBLIC TRANSPORT MODE: a characterisation of the operation according to
    the means of transport (bus, tram, metro, train, ferry, ship).
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: AllPublicTransportModesEnumeration = field()
