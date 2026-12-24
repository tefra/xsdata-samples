from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.involvement_roles_enum_1 import InvolvementRolesEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class InvolvementRolesEnum2:
    class Meta:
        name = "_InvolvementRolesEnum"

    value: InvolvementRolesEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
