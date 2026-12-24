from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.value import Value

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ValueListType:
    value: list[Value] = field(
        default_factory=list,
        metadata={
            "name": "Value",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
