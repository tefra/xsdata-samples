from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.name import Name
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.string_name import (
    StringName,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class AltName:
    class Meta:
        name = "alt-name"
        namespace = "http://www.crossref.org/schema/5.5.0"

    name: list[Name] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    string_name: list[StringName] = field(
        default_factory=list,
        metadata={
            "name": "string-name",
            "type": "Element",
        },
    )
