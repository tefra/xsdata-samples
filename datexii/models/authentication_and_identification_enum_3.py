from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.authentication_and_identification_enum_1 import (
    AuthenticationAndIdentificationEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class AuthenticationAndIdentificationEnum3:
    class Meta:
        name = "_AuthenticationAndIdentificationEnum"

    value: AuthenticationAndIdentificationEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
