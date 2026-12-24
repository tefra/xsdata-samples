from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class VersionInfoType:
    version_name: str = field(
        default="1.1",
        metadata={
            "name": "versionName",
            "type": "Attribute",
            "max_length": 16,
        },
    )
    comment: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
