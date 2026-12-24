from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.credential_type_enum_1 import CredentialTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class CredentialTypeEnum3:
    class Meta:
        name = "_CredentialTypeEnum"

    value: CredentialTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
