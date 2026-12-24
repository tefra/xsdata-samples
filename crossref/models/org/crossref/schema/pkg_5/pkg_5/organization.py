from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.organization_contributor_role import (
    OrganizationContributorRole,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.organization_language import (
    OrganizationLanguage,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.organization_name_style import (
    OrganizationNameStyle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.organization_sequence import (
    OrganizationSequence,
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
    sequence: OrganizationSequence | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    contributor_role: OrganizationContributorRole | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    name_style: OrganizationNameStyle | None = field(
        default=None,
        metadata={
            "name": "name-style",
            "type": "Attribute",
        },
    )
    language: OrganizationLanguage | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
