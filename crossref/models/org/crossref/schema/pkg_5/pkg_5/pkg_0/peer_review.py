from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.access_indicators.program import (
    Program as AccessIndicatorsProgram,
)
from crossref.models.org.crossref.relations.program import (
    Program as RelationsProgram,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.competing_interest_statement import (
    CompetingInterestStatement,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.contributors import (
    Contributors,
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
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.peer_review_recommendation import (
    PeerReviewRecommendation,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.peer_review_stage import (
    PeerReviewStage,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.peer_review_type import (
    PeerReviewType,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.review_date import (
    ReviewDate,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.running_number import (
    RunningNumber,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.scn_policies import (
    ScnPolicies,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.titles import Titles

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class PeerReview:
    """
    The peer_review content type is intended for assigning DOIs to the
    reports and other artifacts associated with the review of published
    content.

    Attributes:
        contributors:
        titles:
        review_date:
        institution:
        competing_interest_statement:
        running_number:
        program:
        crossref_org_relations_program:
        scn_policies:
        doi_data:
        stage:
        type_value:
        recommendation:
        revision_round: Required attribute. First submission defined as
            revision round zero
        language:
    """

    class Meta:
        name = "peer_review"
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
    review_date: ReviewDate = field(
        metadata={
            "type": "Element",
        }
    )
    institution: list[Institution] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 5,
        },
    )
    competing_interest_statement: CompetingInterestStatement | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    running_number: RunningNumber | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    program: AccessIndicatorsProgram | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/AccessIndicators.xsd",
        },
    )
    crossref_org_relations_program: RelationsProgram = field(
        metadata={
            "name": "program",
            "type": "Element",
            "namespace": "http://www.crossref.org/relations.xsd",
        }
    )
    scn_policies: ScnPolicies | None = field(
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
    stage: PeerReviewStage | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: PeerReviewType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    recommendation: PeerReviewRecommendation | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    revision_round: int | None = field(
        default=None,
        metadata={
            "name": "revision-round",
            "type": "Attribute",
        },
    )
    language: LanguageAttsLanguage | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
