from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.simple_filter_type import SimpleFilterType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class BooleanFilterType(SimpleFilterType):
    value: bool = field(
        metadata={
            "type": "Attribute",
        }
    )
