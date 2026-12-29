from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.identifier_id_type import (
    IdentifierIdType,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Identifier:
    """
    A public standard identifier that can be used to uniquely identify the
    item being registered.
    """

    class Meta:
        name = "identifier"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 1,
            "max_length": 255,
        }
    )
    id_type: IdentifierIdType = field(
        metadata={
            "type": "Attribute",
        }
    )
