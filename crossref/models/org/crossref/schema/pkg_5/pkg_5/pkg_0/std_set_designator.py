from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.std_designator_t import (
    StdDesignatorT,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class StdSetDesignator(StdDesignatorT):
    """
    Provides for defining a DOI for a set of standards (sometimes know as
    truncated form).
    """

    class Meta:
        name = "std_set_designator"
        namespace = "http://www.crossref.org/schema/5.5.0"

    family: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
