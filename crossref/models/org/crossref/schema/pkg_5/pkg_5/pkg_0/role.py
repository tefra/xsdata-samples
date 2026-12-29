from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.roles_atts_type import (
    RolesAttsType,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.roles_atts_vocab import (
    RolesAttsVocab,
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

    type_value: RolesAttsType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    vocab: RolesAttsVocab = field(
        metadata={
            "type": "Attribute",
        }
    )
