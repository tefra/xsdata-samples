from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.v1.collation_algorithm_code_type import (
    CollationAlgorithmCodeType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.sort_order_code_type import (
    SortOrderCodeType,
)

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbo/common/v1"


@dataclass(kw_only=True)
class SortExpressionType:
    """
    A component holding the specification of the sorting required on the
    query.
    """

    path_text: list[str] = field(
        default_factory=list,
        metadata={
            "name": "PathText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "min_occurs": 1,
            "doc": (
                "The path by which to sort the result set returned from the "
                "query."
            ),
        },
    )
    sort_order_code: SortOrderCodeType | None = field(
        default=None,
        metadata={
            "name": "sortOrderCode",
            "type": "Attribute",
            "doc": "The direction by which to sort a set of values.",
        },
    )
    collation_algorithm_code: CollationAlgorithmCodeType | None = field(
        default=None,
        metadata={
            "name": "collationAlgorithmCode",
            "type": "Attribute",
            "doc": (
                "The collation (sort) algorithm to use in the sorting to the "
                "result set"
            ),
        },
    )
