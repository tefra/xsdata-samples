from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.role_type import RoleType
from crossref.models.org.crossref.schema.pkg_5.pkg_5.role_vocab import (
    RoleVocab,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Role:
    """
    specific contribution made by an individual or organisation to
    research.
    """

    class Meta:
        name = "role"
        namespace = "http://www.crossref.org/schema/5.5.0"

    type_value: RoleType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    vocab: RoleVocab = field(
        metadata={
            "type": "Attribute",
        }
    )
