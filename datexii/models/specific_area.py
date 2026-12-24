from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.characteristics import Characteristics
from datexii.models.extension_type import ExtensionType
from datexii.models.identified_area import IdentifiedArea

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class SpecificArea(IdentifiedArea):
    characteristics: Characteristics | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    specific_area_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_specificAreaExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
