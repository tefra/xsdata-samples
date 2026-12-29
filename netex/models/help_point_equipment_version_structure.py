from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDuration

from .accessibility_assessment import AccessibilityAssessment
from .passenger_equipment_version_structure import (
    PassengerEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class HelpPointEquipmentVersionStructure(PassengerEquipmentVersionStructure):
    """
    Type for a HELP POINT EQUIPMENT.

    Attributes:
        accessibility_assessment:
        height_from_ground: Height of HELP POINT from ground.
        phone: Whether help point is a phone.
        induction_loop: Whether there is an induction loop.
        induction_loop_sign: Whether there is an indication that there
            is an induction loop.
        stop_request_button: Whether there is a button to request a
            vehicle to stop.
        stop_request_timeout: Timeout for a stop request. After this
            interval after pressing request button a request will be
            ignored and a new request must be made.
    """

    class Meta:
        name = "HelpPointEquipment_VersionStructure"

    accessibility_assessment: AccessibilityAssessment | None = field(
        default=None,
        metadata={
            "name": "AccessibilityAssessment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    height_from_ground: Decimal | None = field(
        default=None,
        metadata={
            "name": "HeightFromGround",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    phone: bool | None = field(
        default=None,
        metadata={
            "name": "Phone",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    induction_loop: bool | None = field(
        default=None,
        metadata={
            "name": "InductionLoop",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    induction_loop_sign: bool | None = field(
        default=None,
        metadata={
            "name": "InductionLoopSign",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    stop_request_button: bool | None = field(
        default=None,
        metadata={
            "name": "StopRequestButton",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    stop_request_timeout: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "StopRequestTimeout",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
