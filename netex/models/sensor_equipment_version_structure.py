from __future__ import annotations

from dataclasses import dataclass, field

from .installed_equipment_version_structure import (
    InstalledEquipmentVersionStructure,
)
from .sensor_communications_enumeration import SensorCommunicationsEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SensorEquipmentVersionStructure(InstalledEquipmentVersionStructure):
    class Meta:
        name = "SensorEquipment_VersionStructure"

    communication_method: SensorCommunicationsEnumeration | None = field(
        default=None,
        metadata={
            "name": "CommunicationMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
