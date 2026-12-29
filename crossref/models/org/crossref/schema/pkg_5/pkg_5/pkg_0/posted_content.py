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
from crossref.models.org.crossref.relations.program import (
    Program as RelationsProgram,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.acceptance_date import (
    AcceptanceDate,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.archive_locations import (
    ArchiveLocations,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.citation_list import (
    CitationList,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.contributors import (
    Contributors,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.doi_data import (
    DoiData,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.group_title import (
    GroupTitle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.institution import (
    Institution,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.item_number import (
    ItemNumber,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.language_atts_language import (
    LanguageAttsLanguage,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.posted_content_type import (
    PostedContentType,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.posted_date import (
    PostedDate,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.scn_policies import (
    ScnPolicies,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.status import Status
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.titles import Titles
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.version_info import (
    VersionInfo,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class PostedContent:
    """
    Container for posted content metadata.
    """

    class Meta:
        name = "posted_content"
        namespace = "http://www.crossref.org/schema/5.5.0"

    group_title: GroupTitle | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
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
    posted_date: PostedDate = field(
        metadata={
            "type": "Element",
        }
    )
    acceptance_date: AcceptanceDate | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    status: list[Status] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    institution: list[Institution] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 5,
        },
    )
    item_number: list[ItemNumber] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 3,
        },
    )
    abstract: list[Abstract] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.ncbi.nlm.nih.gov/JATS1",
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
    program_3: RelationsProgram | None = field(
        default=None,
        metadata={
            "name": "program",
            "type": "Element",
            "namespace": "http://www.crossref.org/relations.xsd",
        },
    )
    archive_locations: ArchiveLocations | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    scn_policies: ScnPolicies | None = field(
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
    doi_data: DoiData = field(
        metadata={
            "type": "Element",
        }
    )
    citation_list: CitationList | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    type_value: PostedContentType = field(
        default=PostedContentType.PREPRINT,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    language: LanguageAttsLanguage | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
