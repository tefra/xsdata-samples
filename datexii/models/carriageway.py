from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.carriageway_enum_2 import CarriagewayEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.lane import Lane

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class Carriageway:
    carriageway: CarriagewayEnum2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    original_number_of_lanes: int | None = field(
        default=None,
        metadata={
            "name": "originalNumberOfLanes",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    lane: list[Lane] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    carriageway_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_carriagewayExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
