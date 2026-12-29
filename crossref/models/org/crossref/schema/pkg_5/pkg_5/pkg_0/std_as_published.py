from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.std_designator_t import (
    StdDesignatorT,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class StdAsPublished(StdDesignatorT):
    """
    Designator or other primary identifier for the standard being
    deposited.
    """

    class Meta:
        name = "std_as_published"
        namespace = "http://www.crossref.org/schema/5.5.0"

    family: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    set: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    undated: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
