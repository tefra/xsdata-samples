from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.type_of_identifier_enum_1 import TypeOfIdentifierEnum1
from datexii.models.type_of_identifier_enum_extension_type import (
    TypeOfIdentifierEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class TypeOfIdentifierEnum2:
    class Meta:
        name = "_TypeOfIdentifierEnum"

    value: TypeOfIdentifierEnum1 = field()
    extended_value: TypeOfIdentifierEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
