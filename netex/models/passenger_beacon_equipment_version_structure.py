from __future__ import annotations

from dataclasses import dataclass, field

from .accessibility_assessment import AccessibilityAssessment
from .beacon_direction_enumeration import BeaconDirectionEnumeration
from .beacon_protocol_enumeration import BeaconProtocolEnumeration
from .beacon_type_enumeration import BeaconTypeEnumeration
from .passenger_equipment_version_structure import (
    PassengerEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerBeaconEquipmentVersionStructure(
    PassengerEquipmentVersionStructure
):
    """
    Type for a BEACON EQUIPMENT.

    Attributes:
        accessibility_assessment:
        beacon_type: The type of the beacon
        beacon_direction: If the Beacon is unidirectional or
            bidirectional
        beacon_protocol: The relevant Beacon Protocol used.
        beacon_backend_url: The to reach the back end system for the
            usage of the beacon.
    """

    class Meta:
        name = "PassengerBeaconEquipment_VersionStructure"

    accessibility_assessment: AccessibilityAssessment | None = field(
        default=None,
        metadata={
            "name": "AccessibilityAssessment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    beacon_type: BeaconTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "BeaconType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    beacon_direction: BeaconDirectionEnumeration | None = field(
        default=None,
        metadata={
            "name": "BeaconDirection",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    beacon_protocol: BeaconProtocolEnumeration | None = field(
        default=None,
        metadata={
            "name": "BeaconProtocol",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    beacon_backend_url: str | None = field(
        default=None,
        metadata={
            "name": "BeaconBackendUrl",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
