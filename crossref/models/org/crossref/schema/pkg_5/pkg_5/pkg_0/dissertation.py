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
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.approval_date import (
    ApprovalDate,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.archive_locations import (
    ArchiveLocations,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.citation_list import (
    CitationList,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.component_list import (
    ComponentList,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.contributors import (
    Contributors,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.crossmark import (
    Crossmark,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.degree import Degree
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.doi_data import (
    DoiData,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.institution import (
    Institution,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.isbn import Isbn
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.language_atts_language import (
    LanguageAttsLanguage,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.person_name import (
    PersonName,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.publication_type_atts_publication_type import (
    PublicationTypeAttsPublicationType,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.publisher_item import (
    PublisherItem,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.scn_policies import (
    ScnPolicies,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.titles import Titles
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.version_info import (
    VersionInfo,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Dissertation:
    """
    dissertation is the top level element for deposit of metadata about one
    or more dissertations.
    """

    class Meta:
        name = "dissertation"
        namespace = "http://www.crossref.org/schema/5.5.0"

    person_name: list[PersonName] = field(
        default_factory=list,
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
    abstract: list[Abstract] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.ncbi.nlm.nih.gov/JATS1",
        },
    )
    approval_date: list[ApprovalDate] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
            "max_occurs": 10,
        },
    )
    institution: list[Institution] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
            "max_occurs": 6,
        },
    )
    degree: list[Degree] = field(
        default_factory=list,
        metadata={
            "type": "Element",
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
    component_list: ComponentList | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    publication_type: PublicationTypeAttsPublicationType = field(
        default=PublicationTypeAttsPublicationType.FULL_TEXT,
        metadata={
            "type": "Attribute",
        },
    )
    language: LanguageAttsLanguage | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
