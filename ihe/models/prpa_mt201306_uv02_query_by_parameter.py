from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cd import Ce
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.int_mod import Int
from ihe.models.null_flavor import NullFlavor
from ihe.models.prpa_mt201306_uv02_match_criterion_list import (
    PrpaMt201306Uv02MatchCriterionList,
)
from ihe.models.prpa_mt201306_uv02_parameter_list import (
    PrpaMt201306Uv02ParameterList,
)
from ihe.models.prpa_mt201306_uv02_sort_control import (
    PrpaMt201306Uv02SortControl,
)
from ihe.models.ts import Ts

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaMt201306Uv02QueryByParameter:
    class Meta:
        name = "PRPA_MT201306UV02.QueryByParameter"

    realm_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "realmCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    type_id: Ii | None = field(
        default=None,
        metadata={
            "name": "typeId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    template_id: list[Ii] = field(
        default_factory=list,
        metadata={
            "name": "templateId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    query_id: Ii | None = field(
        metadata={
            "name": "queryId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    status_code: Cs | None = field(
        metadata={
            "name": "statusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    modify_code: Cs | None = field(
        default=None,
        metadata={
            "name": "modifyCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    response_element_group_id: list[Ii] = field(
        default_factory=list,
        metadata={
            "name": "responseElementGroupId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    response_modality_code: Cs | None = field(
        default=None,
        metadata={
            "name": "responseModalityCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    response_priority_code: Cs | None = field(
        default=None,
        metadata={
            "name": "responsePriorityCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    initial_quantity: Int | None = field(
        default=None,
        metadata={
            "name": "initialQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    initial_quantity_code: Ce | None = field(
        default=None,
        metadata={
            "name": "initialQuantityCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    execution_and_delivery_time: Ts | None = field(
        default=None,
        metadata={
            "name": "executionAndDeliveryTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    match_criterion_list: PrpaMt201306Uv02MatchCriterionList | None = field(
        default=None,
        metadata={
            "name": "matchCriterionList",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    parameter_list: PrpaMt201306Uv02ParameterList | None = field(
        metadata={
            "name": "parameterList",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    sort_control: list[PrpaMt201306Uv02SortControl | None] = field(
        default_factory=list,
        metadata={
            "name": "sortControl",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
