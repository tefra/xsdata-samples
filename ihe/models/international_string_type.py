from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.localized_string import LocalizedString

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class InternationalStringType:
    localized_string: list[LocalizedString] = field(
        default_factory=list,
        metadata={
            "name": "LocalizedString",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
