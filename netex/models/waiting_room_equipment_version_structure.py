from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .class_of_use_ref import ClassOfUseRef
from .fare_class_enumeration import FareClassEnumeration
from .sanitary_facility_enumeration import SanitaryFacilityEnumeration
from .waiting_equipment_version_structure import (
    WaitingEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class WaitingRoomEquipmentVersionStructure(WaitingEquipmentVersionStructure):
    """
    Type for a Waiting Room EQUIPMENT.

    Attributes:
        fare_class: Class of fare needed to use waiting room.
        women_only: Whether waiting room is only for women.
        sanitary: Sanitary facility.
        class_of_use_ref:
    """

    class Meta:
        name = "WaitingRoomEquipment_VersionStructure"

    fare_class: Sequence[FareClassEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "FareClass",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    women_only: bool | None = field(
        default=None,
        metadata={
            "name": "WomenOnly",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    sanitary: Sequence[SanitaryFacilityEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "Sanitary",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    class_of_use_ref: ClassOfUseRef | None = field(
        default=None,
        metadata={
            "name": "ClassOfUseRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
