from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.affiliations import (
    Affiliations,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.alt_name import AltName
from crossref.models.org.crossref.schema.pkg_5.pkg_5.given_name import (
    GivenName,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.orcid import Orcid
from crossref.models.org.crossref.schema.pkg_5.pkg_5.person_name_contributor_role import (
    PersonNameContributorRole,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.person_name_language import (
    PersonNameLanguage,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.person_name_name_style import (
    PersonNameNameStyle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.person_name_sequence import (
    PersonNameSequence,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.role import Role
from crossref.models.org.crossref.schema.pkg_5.pkg_5.suffix import Suffix
from crossref.models.org.crossref.schema.pkg_5.pkg_5.surname import Surname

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
    sequence: PersonNameSequence | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    contributor_role: PersonNameContributorRole | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    name_style: PersonNameNameStyle | None = field(
        default=None,
        metadata={
            "name": "name-style",
            "type": "Attribute",
        },
    )
    language: PersonNameLanguage | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
