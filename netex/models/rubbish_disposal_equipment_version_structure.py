from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_equipment_version_structure import (
    PassengerEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RubbishDisposalEquipmentVersionStructure(
    PassengerEquipmentVersionStructure
):
    """
    Type for RUBBISH DISPOSAL EQUIPMENT.

    Attributes:
        sharps_disposal: Whether there are disposal facilities for
            needles or medical sharps.
        recycling: Whether there is separation for recycling.
    """

    class Meta:
        name = "RubbishDisposalEquipment_VersionStructure"

    sharps_disposal: bool | None = field(
        default=None,
        metadata={
            "name": "SharpsDisposal",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    recycling: bool | None = field(
        default=None,
        metadata={
            "name": "Recycling",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
