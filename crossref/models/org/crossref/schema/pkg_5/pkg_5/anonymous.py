from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.affiliations import (
    Affiliations,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.anonymous_contributor_role import (
    AnonymousContributorRole,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.anonymous_language import (
    AnonymousLanguage,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.anonymous_name_style import (
    AnonymousNameStyle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.anonymous_sequence import (
    AnonymousSequence,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.role import Role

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
    sequence: AnonymousSequence | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    contributor_role: AnonymousContributorRole | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    name_style: AnonymousNameStyle | None = field(
        default=None,
        metadata={
            "name": "name-style",
            "type": "Attribute",
        },
    )
    language: AnonymousLanguage | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
