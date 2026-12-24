from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.mobility_type_enum_2 import MobilityTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class Mobility:
    mobility_type: MobilityTypeEnum2 = field(
        metadata={
            "name": "mobilityType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    speed: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    mobility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_mobilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
