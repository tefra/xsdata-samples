from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.archive_locations import (
    ArchiveLocations,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.doi_data import (
    DoiData,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.isbn import Isbn
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.noisbn import Noisbn
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.proceedings_subject import (
    ProceedingsSubject,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.proceedings_title import (
    ProceedingsTitle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.publication_date import (
    PublicationDate,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.publisher import (
    Publisher,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.publisher_item import (
    PublisherItem,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.series_metadata import (
    SeriesMetadata,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.volume import Volume

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class ProceedingsSeriesMetadata:
    """
    Container for all information that applies to a specific conference
    proceeding that is part of a series.
    """

    class Meta:
        name = "proceedings_series_metadata"
        namespace = "http://www.crossref.org/schema/5.5.0"

    series_metadata: SeriesMetadata = field(
        metadata={
            "type": "Element",
        }
    )
    proceedings_title: ProceedingsTitle | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    volume: Volume | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    proceedings_subject: ProceedingsSubject | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    publisher: list[Publisher] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
            "max_occurs": 5,
        },
    )
    publication_date: list[PublicationDate] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
            "max_occurs": 10,
        },
    )
    isbn: list[Isbn] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 100,
        },
    )
    noisbn: Noisbn | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    publisher_item: PublisherItem | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    archive_locations: ArchiveLocations | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    doi_data: DoiData | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
