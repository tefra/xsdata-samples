from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.compound_filter_type_logical_operator import (
    CompoundFilterTypeLogicalOperator,
)
from ihe.models.filter_type import FilterType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class CompoundFilterType(FilterType):
    left_filter: FilterType = field(
        metadata={
            "name": "LeftFilter",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        }
    )
    right_filter: FilterType = field(
        metadata={
            "name": "RightFilter",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        }
    )
    logical_operator: CompoundFilterTypeLogicalOperator = field(
        metadata={
            "name": "logicalOperator",
            "type": "Attribute",
        }
    )
