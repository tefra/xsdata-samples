from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.credential_type_enum_2 import CredentialTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class CredentialTypeEnum4:
    class Meta:
        name = "_CredentialTypeEnum"

    value: CredentialTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
