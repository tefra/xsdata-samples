from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.prpa_mt201306_uv02_match_algorithm import (
    PrpaMt201306Uv02MatchAlgorithm,
)
from ihe.models.prpa_mt201306_uv02_match_weight import (
    PrpaMt201306Uv02MatchWeight,
)
from ihe.models.prpa_mt201306_uv02_minimum_degree_match import (
    PrpaMt201306Uv02MinimumDegreeMatch,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaMt201306Uv02MatchCriterionList:
    class Meta:
        name = "PRPA_MT201306UV02.MatchCriterionList"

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
    id: Ii | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    match_algorithm: PrpaMt201306Uv02MatchAlgorithm | None = field(
        default=None,
        metadata={
            "name": "matchAlgorithm",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    match_weight: PrpaMt201306Uv02MatchWeight | None = field(
        default=None,
        metadata={
            "name": "matchWeight",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    minimum_degree_match: PrpaMt201306Uv02MinimumDegreeMatch | None = field(
        default=None,
        metadata={
            "name": "minimumDegreeMatch",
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
