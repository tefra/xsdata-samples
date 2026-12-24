from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class AnyType:
    """
    Defines the basic properties of every data value.

    This is an abstract type, meaning that no value can be just a data
    value without belonging to any concrete type. Every concrete type is a
    specialization of this general abstract DataValue type.

    Parameters
    ----------
    null_flavor
        An exceptional value expressing missing information and possibly the
        reason why the information is missing.
    """

    class Meta:
        name = "ANY"

    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
