from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.any import Any

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Bl(Any):
    """
    The Boolean type stands for the values of two-valued logic.

    A Boolean value can be either true or false, or, as any other value may
    be NULL.
    """

    class Meta:
        name = "BL"

    value: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
