from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtProtectedRange:
    class Meta:
        name = "CT_ProtectedRange"

    security_descriptor: list[str] = field(
        default_factory=list,
        metadata={
            "name": "securityDescriptor",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    password: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "length": 2,
            "format": "base16",
        },
    )
    sqref: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
            "required": True,
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    security_descriptor_attribute: str | None = field(
        default=None,
        metadata={
            "name": "securityDescriptor",
            "type": "Attribute",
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
