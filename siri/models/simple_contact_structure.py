from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SimpleContactStructure:
    """
    Type for Simple Contact Details.

    :ivar phone_number: Phone number (since SIRI 2.0)
    :ivar url: Url for contact (since SIRI 2.0)
    """

    phone_number: str | None = field(
        default=None,
        metadata={
            "name": "PhoneNumber",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    url: str | None = field(
        default=None,
        metadata={
            "name": "Url",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
