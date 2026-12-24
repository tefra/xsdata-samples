from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class TelephoneNumberType:
    """
    TelephoneNumber is the mapping of the same named interface in ebRIM.
    """

    area_code: str | None = field(
        default=None,
        metadata={
            "name": "areaCode",
            "type": "Attribute",
            "max_length": 8,
        },
    )
    country_code: str | None = field(
        default=None,
        metadata={
            "name": "countryCode",
            "type": "Attribute",
            "max_length": 8,
        },
    )
    extension: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "max_length": 8,
        },
    )
    number: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "max_length": 16,
        },
    )
    phone_type: str | None = field(
        default=None,
        metadata={
            "name": "phoneType",
            "type": "Attribute",
            "max_length": 32,
        },
    )
