from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.any import AnyType

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Bl(AnyType):
    """
    The Boolean type stands for the values of two-valued logic.

    A Boolean value can be either true or false, or, as any other value may
    be NULL.
    """

    class Meta:
        name = "BL"

    value: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
