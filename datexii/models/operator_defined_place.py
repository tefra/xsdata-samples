from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.organisation_1 import Organisation1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class OperatorDefinedPlace:
    identifier: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "max_length": 1024,
        }
    )
    organisation: list[Organisation1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    operator_defined_place_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatorDefinedPlaceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
