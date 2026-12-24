from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class PersonNameType:
    """
    Mapping of the same named interface in ebRIM.
    """

    first_name: str | None = field(
        default=None,
        metadata={
            "name": "firstName",
            "type": "Attribute",
            "max_length": 64,
        },
    )
    middle_name: str | None = field(
        default=None,
        metadata={
            "name": "middleName",
            "type": "Attribute",
            "max_length": 64,
        },
    )
    last_name: str | None = field(
        default=None,
        metadata={
            "name": "lastName",
            "type": "Attribute",
            "max_length": 64,
        },
    )
