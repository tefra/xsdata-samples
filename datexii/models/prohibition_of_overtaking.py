from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.type_of_regulation import TypeOfRegulation
from datexii.models.vehicle_characteristics import VehicleCharacteristics

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class ProhibitionOfOvertaking(TypeOfRegulation):
    do_not_overtake: list[VehicleCharacteristics] = field(
        default_factory=list,
        metadata={
            "name": "doNotOvertake",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    permission_to_overtake: list[VehicleCharacteristics] = field(
        default_factory=list,
        metadata={
            "name": "permissionToOvertake",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    prohibition_of_overtaking_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_prohibitionOfOvertakingExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
