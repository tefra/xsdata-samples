from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.type_of_identifier_enum_2 import TypeOfIdentifierEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class ExternalIdentifier:
    identifier: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        }
    )
    type_of_identifier: TypeOfIdentifierEnum2 | None = field(
        default=None,
        metadata={
            "name": "typeOfIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    other_type_of_identifier: str | None = field(
        default=None,
        metadata={
            "name": "otherTypeOfIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        },
    )
    external_identifier_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_externalIdentifierExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
