from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.filter_type import FilterType
from ihe.models.simple_filter_type_comparator import SimpleFilterTypeComparator

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class SimpleFilterType(FilterType):
    domain_attribute: str = field(
        metadata={
            "name": "domainAttribute",
            "type": "Attribute",
        }
    )
    comparator: SimpleFilterTypeComparator = field(
        metadata={
            "type": "Attribute",
        }
    )
