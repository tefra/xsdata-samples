from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.composite_pictogram_enum_2 import CompositePictogramEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.pictogram import Pictogram
from datexii.models.regular_pictogram import RegularPictogram

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class CompositePictogram(Pictogram):
    pictogram_description: CompositePictogramEnum2 = field(
        metadata={
            "name": "pictogramDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    regular_pictogram: RegularPictogram = field(
        metadata={
            "name": "regularPictogram",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    composite_pictogram_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_compositePictogramExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
