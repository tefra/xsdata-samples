from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_class import ActClass
from ihe.models.act_mood_criterion import ActMoodCriterion
from ihe.models.cd import Cd
from ihe.models.coct_mt510000_uv06_reference2 import CoctMt510000Uv06Reference2
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.mo import Mo
from ihe.models.null_flavor import NullFlavor
from ihe.models.real import Real
from ihe.models.rto_mo_pq import RtoMoPq
from ihe.models.rto_pq_pq import RtoPqPq

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt510000Uv06FinancialParticipationCharge:
    class Meta:
        name = "COCT_MT510000UV06.FinancialParticipationCharge"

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
    id: list[Ii] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    code: Cd | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    effective_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    unit_quantity: RtoPqPq | None = field(
        default=None,
        metadata={
            "name": "unitQuantity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    unit_price_amt: RtoMoPq | None = field(
        default=None,
        metadata={
            "name": "unitPriceAmt",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    net_amt: Mo | None = field(
        default=None,
        metadata={
            "name": "netAmt",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    factor_number: Real | None = field(
        default=None,
        metadata={
            "name": "factorNumber",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    reference: list[CoctMt510000Uv06Reference2 | None] = field(
        default_factory=list,
        metadata={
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
    class_code: ActClass = field(
        init=False,
        default=ActClass.INVE,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
        },
    )
    mood_code: ActMoodCriterion = field(
        metadata={
            "name": "moodCode",
            "type": "Attribute",
        }
    )
