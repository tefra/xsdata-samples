from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.authentication_and_identification_enum_2 import (
    AuthenticationAndIdentificationEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class AuthenticationAndIdentificationEnum4:
    class Meta:
        name = "_AuthenticationAndIdentificationEnum"

    value: AuthenticationAndIdentificationEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
