from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.headers.v1.base_header_type import (
    BaseHeaderType,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/headers/v1"
)


@dataclass(kw_only=True)
class QueryResultType(BaseHeaderType):
    """
    A header providing meta-data about the result of a query.
    """

    total_count: int = field(
        metadata={
            "name": "TotalCount",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
            "doc": (
                "The total number of records matched in the query and possibly"
                " returned in the payload of the response message."
            ),
        }
    )
