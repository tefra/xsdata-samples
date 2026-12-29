from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.affiliations import (
    Affiliations,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.contributor_atts_contributor_role import (
    ContributorAttsContributorRole,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.contributor_atts_name_style import (
    ContributorAttsNameStyle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.contributor_atts_sequence import (
    ContributorAttsSequence,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.language_atts_language import (
    LanguageAttsLanguage,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.role import Role

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Anonymous:
    """
    Used to capture anonymous contributors.
    """

    class Meta:
        name = "anonymous"
        namespace = "http://www.crossref.org/schema/5.5.0"

    role: list[Role] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    affiliations: Affiliations | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    sequence: ContributorAttsSequence | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    contributor_role: ContributorAttsContributorRole | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    name_style: ContributorAttsNameStyle | None = field(
        default=None,
        metadata={
            "name": "name-style",
            "type": "Attribute",
        },
    )
    language: LanguageAttsLanguage | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
