from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .actual_vehicle_equipments_rel_structure import (
    ActualVehicleEquipmentsRelStructure,
)
from .component_orientation_enumeration import ComponentOrientationEnumeration
from .facility_set_ref import FacilitySetRef
from .multilingual_string import MultilingualString
from .restricted_service_facility_set_ref import (
    RestrictedServiceFacilitySetRef,
)
from .service_facility_set_ref import ServiceFacilitySetRef
from .site_facility_set_ref import SiteFacilitySetRef
from .zone_version_structure import ZoneVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OnboardSpaceVersionStructure(ZoneVersionStructure):
    """
    Type for a ONBOARD SPACE.

    Attributes:
        label: Label of ONBOARD SPACE. e.g. seat number.
        orientation: Orientation of ONBOARD SPACE . Default is forwards.
        width: Width of ONBOARD SPACE.
        length: Length of ONBOARD SPACE.
        height: Height of ONBOARD SPACE.
        service_facility_set_ref_or_facility_set_ref:
        actual_vehicle_equipments: ACTUAL VEHICLE EQUIPMENT for element.
    """

    class Meta:
        name = "OnboardSpace_VersionStructure"

    label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    orientation: ComponentOrientationEnumeration | None = field(
        default=None,
        metadata={
            "name": "Orientation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "forwards",
        },
    )
    width: Decimal | None = field(
        default=None,
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    length: Decimal | None = field(
        default=None,
        metadata={
            "name": "Length",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    height: Decimal | None = field(
        default=None,
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    service_facility_set_ref_or_facility_set_ref: (
        RestrictedServiceFacilitySetRef
        | ServiceFacilitySetRef
        | SiteFacilitySetRef
        | FacilitySetRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "RestrictedServiceFacilitySetRef",
                    "type": RestrictedServiceFacilitySetRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServiceFacilitySetRef",
                    "type": ServiceFacilitySetRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SiteFacilitySetRef",
                    "type": SiteFacilitySetRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FacilitySetRef",
                    "type": FacilitySetRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    actual_vehicle_equipments: ActualVehicleEquipmentsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "actualVehicleEquipments",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
