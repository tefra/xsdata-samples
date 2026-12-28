from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.anynon_null import AnynonNull

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Bn(AnynonNull):
    """
    The BooleanNonNull type is used where a Boolean cannot have a null
    value.

    A Boolean value can be either true or false.
    """

    class Meta:
        name = "BN"

    value: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
