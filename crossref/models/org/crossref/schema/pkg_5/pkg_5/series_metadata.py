from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.gov.nih.nlm.ncbi.jats1.abbrev import Abstract
from crossref.models.org.crossref.access_indicators.program import (
    Program as AccessIndicatorsProgram,
)
from crossref.models.org.crossref.clinicaltrials.program import (
    Program as ClinicaltrialsProgram,
)
from crossref.models.org.crossref.fundref.program import (
    Program as FundrefProgram,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.archive_locations import (
    ArchiveLocations,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.coden import Coden
from crossref.models.org.crossref.schema.pkg_5.pkg_5.contributors import (
    Contributors,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.crossmark import Crossmark
from crossref.models.org.crossref.schema.pkg_5.pkg_5.doi_data import DoiData
from crossref.models.org.crossref.schema.pkg_5.pkg_5.issn import Issn
from crossref.models.org.crossref.schema.pkg_5.pkg_5.publisher_item import (
    PublisherItem,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.series_number import (
    SeriesNumber,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.titles import Titles

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class SeriesMetadata:
    """
    Container for metadata about a series publication.

    :ivar contributors:
    :ivar titles:
    :ivar abstract: The abstract element allows depositors to include
        abstracts extracted from NLM or JATS XML in Crossref deposits.
        The jats: namespace prefix must be included.
    :ivar issn:
    :ivar coden:
    :ivar series_number:
    :ivar publisher_item:
    :ivar crossmark:
    :ivar program:
    :ivar program_1:
    :ivar program_2:
    :ivar archive_locations:
    :ivar doi_data:
    """

    class Meta:
        name = "series_metadata"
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
    abstract: list[Abstract] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.ncbi.nlm.nih.gov/JATS1",
        },
    )
    issn: list[Issn] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
            "max_occurs": 6,
        },
    )
    coden: Coden | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    series_number: SeriesNumber | None = field(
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
    crossmark: Crossmark | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    program: FundrefProgram | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/fundref.xsd",
        },
    )
    program_1: AccessIndicatorsProgram | None = field(
        default=None,
        metadata={
            "name": "program",
            "type": "Element",
            "namespace": "http://www.crossref.org/AccessIndicators.xsd",
        },
    )
    program_2: ClinicaltrialsProgram | None = field(
        default=None,
        metadata={
            "name": "program",
            "type": "Element",
            "namespace": "http://www.crossref.org/clinicaltrials.xsd",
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
