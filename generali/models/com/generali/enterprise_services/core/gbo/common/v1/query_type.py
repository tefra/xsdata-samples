from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_identified_component_type import (
    BaseIdentifiedComponentType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.query_criteria_type import (
    QueryCriteriaType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.sort_expression_type import (
    SortExpressionType,
)

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbo/common/v1"


@dataclass(kw_only=True)
class QueryType:
    """
    A data object that allows simple and complex query criteria to be
    specified against which a set of business objects can be matched.
    """

    identification: BaseIdentifiedComponentType | None = field(
        default=None,
        metadata={
            "name": "Identification",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "A component within the query that specifies a specific "
                "instance of a business to retrieve. The ID specified "
                "represents the primary key of the business object as "
                "configured through the IDs/ID[/@schemeName=''] field."
            ),
        },
    )
    criteria: QueryCriteriaType | None = field(
        default=None,
        metadata={
            "name": "Criteria",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
        },
    )
    sort_expression: SortExpressionType | None = field(
        default=None,
        metadata={
            "name": "SortExpression",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            "doc": (
                "A component holding the specification of the sorting required"
                " on the query."
            ),
        },
    )
    business_object: str | None = field(
        default=None,
        metadata={
            "name": "businessObject",
            "type": "Attribute",
            "doc": (
                "If the Query object is being used as a generic query "
                "capability then this attribute indicates the VBO being "
                "searched on. If the query is on a specific VBS then it should"
                " not be present. If present and different from the VBO then "
                "it must be ignored."
            ),
        },
    )
