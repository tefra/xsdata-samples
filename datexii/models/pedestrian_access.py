from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.access import Access
from datexii.models.extension_type import ExtensionType
from datexii.models.pedestrian_access_style_enum_2 import (
    PedestrianAccessStyleEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class PedestrianAccess(Access):
    style: PedestrianAccessStyleEnum2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    number_of_portals: int | None = field(
        default=None,
        metadata={
            "name": "numberOfPortals",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    pedestrian_access_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pedestrianAccessExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
