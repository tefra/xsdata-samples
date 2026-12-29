from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.conference_paper import (
    ConferencePaper,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.contributors import (
    Contributors,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.event_metadata import (
    EventMetadata,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.proceedings_metadata import (
    ProceedingsMetadata,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.proceedings_series_metadata import (
    ProceedingsSeriesMetadata,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Conference:
    """
    Container for all information about a single conference and its
    proceedings.

    If a conference proceedings spans multiple volumes, each volume must be
    contained in a unique conference element.
    """

    class Meta:
        name = "conference"
        namespace = "http://www.crossref.org/schema/5.5.0"

    contributors: Contributors | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    event_metadata: EventMetadata = field(
        metadata={
            "type": "Element",
        }
    )
    proceedings_series_metadata: ProceedingsSeriesMetadata | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    proceedings_metadata: ProceedingsMetadata | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    conference_paper: list[ConferencePaper] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
