from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_1 import Facility1
from datexii.models.facility_type_enum_6 import FacilityTypeEnum6
from datexii.models.multilingual_string import MultilingualString
from datexii.models.pt_schedule import PtSchedule

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class SpecificDestinationFacility(Facility1):
    type_value: FacilityTypeEnum6 = field(
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        }
    )
    other_specific_destination_facility: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "otherSpecificDestinationFacility",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    free_parking: bool | None = field(
        default=None,
        metadata={
            "name": "freeParking",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    pt_schedule: list[PtSchedule] = field(
        default_factory=list,
        metadata={
            "name": "ptSchedule",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    specific_destination_facility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_specificDestinationFacilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
