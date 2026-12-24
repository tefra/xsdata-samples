from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_2 import FacilityObject2
from datexii.models.user_type_enum_4 import UserTypeEnum4

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class DedicatedParkingSpaces(FacilityObject2):
    number_of_spaces: int = field(
        metadata={
            "name": "numberOfSpaces",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    user_specific: list[UserTypeEnum4] = field(
        default_factory=list,
        metadata={
            "name": "userSpecific",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    dedicated_parking_spaces_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_dedicatedParkingSpacesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
