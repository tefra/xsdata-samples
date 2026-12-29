from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFileSharing:
    class Meta:
        name = "CT_FileSharing"

    read_only_recommended: bool = field(
        default=False,
        metadata={
            "name": "readOnlyRecommended",
            "type": "Attribute",
        },
    )
    user_name: str | None = field(
        default=None,
        metadata={
            "name": "userName",
            "type": "Attribute",
        },
    )
    reservation_password: bytes | None = field(
        default=None,
        metadata={
            "name": "reservationPassword",
            "type": "Attribute",
            "length": 2,
            "format": "base16",
        },
    )
    algorithm_name: str | None = field(
        default=None,
        metadata={
            "name": "algorithmName",
            "type": "Attribute",
        },
    )
    hash_value: bytes | None = field(
        default=None,
        metadata={
            "name": "hashValue",
            "type": "Attribute",
            "format": "base64",
        },
    )
    salt_value: bytes | None = field(
        default=None,
        metadata={
            "name": "saltValue",
            "type": "Attribute",
            "format": "base64",
        },
    )
    spin_count: int | None = field(
        default=None,
        metadata={
            "name": "spinCount",
            "type": "Attribute",
        },
    )
