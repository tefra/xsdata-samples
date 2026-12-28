from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class AbstractObjectType:
    class Meta:
        name = "AbstractObject_Type"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    uuid: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
