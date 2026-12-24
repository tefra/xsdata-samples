from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.branch_type import BranchType
from ihe.models.filter_type import FilterType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class InternationalStringBranchType(BranchType):
    localized_string_filter: list[FilterType] = field(
        default_factory=list,
        metadata={
            "name": "LocalizedStringFilter",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
