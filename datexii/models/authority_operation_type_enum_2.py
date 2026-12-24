from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.authority_operation_type_enum_1 import (
    AuthorityOperationTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class AuthorityOperationTypeEnum2:
    class Meta:
        name = "_AuthorityOperationTypeEnum"

    value: AuthorityOperationTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
