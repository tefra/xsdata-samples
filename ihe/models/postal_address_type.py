from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class PostalAddressType:
    """
    Mapping of the same named interface in ebRIM.
    """

    city: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "max_length": 64,
        },
    )
    country: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "max_length": 64,
        },
    )
    postal_code: str | None = field(
        default=None,
        metadata={
            "name": "postalCode",
            "type": "Attribute",
            "max_length": 64,
        },
    )
    state_or_province: str | None = field(
        default=None,
        metadata={
            "name": "stateOrProvince",
            "type": "Attribute",
            "max_length": 64,
        },
    )
    street: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "max_length": 64,
        },
    )
    street_number: str | None = field(
        default=None,
        metadata={
            "name": "streetNumber",
            "type": "Attribute",
            "max_length": 32,
        },
    )
