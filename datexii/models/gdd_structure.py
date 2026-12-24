from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.gdd_pictogram_attributes import GddPictogramAttributes
from datexii.models.gdd_pictogram_identification_2 import (
    GddPictogramIdentification2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class GddStructure:
    gdd_pictogram_identification: GddPictogramIdentification2 = field(
        metadata={
            "name": "gddPictogramIdentification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    gdd_pictogram_attributes: GddPictogramAttributes | None = field(
        default=None,
        metadata={
            "name": "gddPictogramAttributes",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    gdd_structure_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_gddStructureExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
