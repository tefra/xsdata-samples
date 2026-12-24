from __future__ import annotations

from dataclasses import dataclass

from ihe.models.filter_query_type import FilterQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class BranchType(FilterQueryType):
    pass
