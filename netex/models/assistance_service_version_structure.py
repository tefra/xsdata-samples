from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .accessibility_tool_enumeration import AccessibilityToolEnumeration
from .assistance_availability_enumeration import (
    AssistanceAvailabilityEnumeration,
)
from .assistance_facility_list import AssistanceFacilityList
from .emergency_service_enumeration import EmergencyServiceEnumeration
from .local_service_version_structure import LocalServiceVersionStructure
from .safety_facility_enumeration import SafetyFacilityEnumeration
from .staffing_enumeration import StaffingEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AssistanceServiceVersionStructure(LocalServiceVersionStructure):
    """
    Type for an ASSISTANCE SERVICE.

    Attributes:
        assistance_facility_list:
        assistance_availability: Availability of assistance service.
        staffing: Staffing service.
        accessibility_tool_list:
        languages: Languages spoken for assistance.
        accessibility_trained_staff: Whether staff are accessibility
            trained.
        emergency_service_list: Emergency service assistance available.
        safety_facility_list: Safety facilities.
    """

    class Meta:
        name = "AssistanceService_VersionStructure"

    assistance_facility_list: AssistanceFacilityList | None = field(
        default=None,
        metadata={
            "name": "AssistanceFacilityList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    assistance_availability: AssistanceAvailabilityEnumeration | None = field(
        default=None,
        metadata={
            "name": "AssistanceAvailability",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    staffing: StaffingEnumeration | None = field(
        default=None,
        metadata={
            "name": "Staffing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    accessibility_tool_list: Sequence[AccessibilityToolEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "AccessibilityToolList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    languages: Sequence[str] = field(
        default_factory=list,
        metadata={
            "name": "Languages",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    accessibility_trained_staff: bool | None = field(
        default=None,
        metadata={
            "name": "AccessibilityTrainedStaff",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    emergency_service_list: Sequence[EmergencyServiceEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "EmergencyServiceList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    safety_facility_list: Sequence[SafetyFacilityEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "SafetyFacilityList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
