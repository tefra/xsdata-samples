from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.relations.program import Program
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.archive_locations import (
    ArchiveLocations,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.contributors import (
    Contributors,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.database_date import (
    DatabaseDate,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.description import (
    Description,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.doi_data import (
    DoiData,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.institution import (
    Institution,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.language_atts_language import (
    LanguageAttsLanguage,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.publisher import (
    Publisher,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.publisher_item import (
    PublisherItem,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.titles import Titles
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.version_info import (
    VersionInfo,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class DatabaseMetadata:
    """
    database_metadata contains metadata about the database.
    """

    class Meta:
        name = "database_metadata"
        namespace = "http://www.crossref.org/schema/5.5.0"

    contributors: Contributors | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    titles: Titles = field(
        metadata={
            "type": "Element",
        }
    )
    description: Description | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    database_date: list[DatabaseDate] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 10,
        },
    )
    publisher: Publisher | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    institution: list[Institution] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 10,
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
    version_info: VersionInfo | None = field(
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
    program: Program | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/relations.xsd",
        },
    )
    language: LanguageAttsLanguage | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
