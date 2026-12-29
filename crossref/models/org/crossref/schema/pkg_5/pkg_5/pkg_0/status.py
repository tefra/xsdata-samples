from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.description import (
    Description,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.status_type import (
    StatusType,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Status:
    class Meta:
        name = "status"
        namespace = "http://www.crossref.org/schema/5.5.0"

    description: list[Description] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
        },
    )
    type_value: StatusType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    date: XmlDate | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
