from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.anonymous import (
    Anonymous,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.organization import (
    Organization,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.person_name import (
    PersonName,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Contributors:
    """
    The container for all who contributed to authoring or editing an item.
    """

    class Meta:
        name = "contributors"
        namespace = "http://www.crossref.org/schema/5.5.0"

    organization: list[Organization] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    person_name: list[PersonName] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    anonymous: list[Anonymous] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
