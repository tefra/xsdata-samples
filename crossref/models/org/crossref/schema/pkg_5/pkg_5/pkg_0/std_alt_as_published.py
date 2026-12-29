from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlPeriod

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.std_alt_as_published_reason import (
    StdAltAsPublishedReason,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.std_designator_t import (
    StdDesignatorT,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class StdAltAsPublished(StdDesignatorT):
    class Meta:
        name = "std_alt_as_published"
        namespace = "http://www.crossref.org/schema/5.5.0"

    reason: list[StdAltAsPublishedReason] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
            "required": True,
        },
    )
    approved_month: int | None = field(
        default=None,
        metadata={
            "name": "approvedMonth",
            "type": "Attribute",
            "min_inclusive": 1,
            "max_inclusive": 12,
            "total_digits": 2,
        },
    )
    approved_year: XmlPeriod = field(
        metadata={
            "name": "approvedYear",
            "type": "Attribute",
        }
    )
