from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.update import Update

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Updates:
    """
    A document might provide updates (e.g. corrections, clarifications,
    retractions) to several other documents.

    When this is the case, the DOIs of the documents that are being
    *updated* should be listed here.
    """

    class Meta:
        name = "updates"
        namespace = "http://www.crossref.org/schema/5.5.0"

    update: list[Update] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
        },
    )
