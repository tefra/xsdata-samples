from __future__ import annotations

from dataclasses import dataclass, field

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

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Organization:
    """
    The name of an organization (as opposed to a person) that contributed
    to an item.

    If an item was authored by individuals in addition to one or more
    organizations, person_name and organization may be freely intermixed
    within contributors.
    """

    class Meta:
        name = "organization"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 1,
            "max_length": 511,
            "white_space": "collapse",
        }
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
