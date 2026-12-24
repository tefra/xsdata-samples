from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class EmailAddressType:
    """
    Mapping of the same named interface in ebRIM.
    """

    address: str = field(
        metadata={
            "type": "Attribute",
            "max_length": 64,
        }
    )
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
            "max_length": 32,
        },
    )
