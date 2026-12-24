from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.junction_information import JunctionInformation

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class AccessJunction:
    distance: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    junction_information: JunctionInformation = field(
        metadata={
            "name": "junctionInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    access_junction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_accessJunctionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
