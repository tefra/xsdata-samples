from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.gdd_structure import GddStructure
from datexii.models.information_type_enum_2 import InformationTypeEnum2
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class Pictogram:
    custom_pictogram_code: str | None = field(
        default=None,
        metadata={
            "name": "customPictogramCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        },
    )
    additional_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "additionalDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    pictogram_flashing: bool | None = field(
        default=None,
        metadata={
            "name": "pictogramFlashing",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    pictogram_in_inverse_colour: bool | None = field(
        default=None,
        metadata={
            "name": "pictogramInInverseColour",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vienna_convention_compliant: bool | None = field(
        default=None,
        metadata={
            "name": "viennaConventionCompliant",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    pictogram_information_type: InformationTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "pictogramInformationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    gdd_structure: GddStructure | None = field(
        default=None,
        metadata={
            "name": "gddStructure",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    pictogram_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pictogramExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
