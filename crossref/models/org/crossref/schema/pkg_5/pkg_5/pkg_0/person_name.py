from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.affiliations import (
    Affiliations,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.alt_name import (
    AltName,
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
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.given_name import (
    GivenName,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.language_atts_language import (
    LanguageAttsLanguage,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.orcid import Orcid
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.role import Role
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.suffix import Suffix
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.surname import (
    Surname,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class PersonName:
    """
    The name of a person (as opposed to an organization) that contributed
    to an item.
    """

    class Meta:
        name = "person_name"
        namespace = "http://www.crossref.org/schema/5.5.0"

    given_name: GivenName | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    surname: Surname = field(
        metadata={
            "type": "Element",
        }
    )
    suffix: Suffix | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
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
    orcid: Orcid | None = field(
        default=None,
        metadata={
            "name": "ORCID",
            "type": "Element",
        },
    )
    alt_name: AltName | None = field(
        default=None,
        metadata={
            "name": "alt-name",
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
