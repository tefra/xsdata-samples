from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt080000_uv_act_ref import CoctMt080000UvActRef
from ihe.models.coct_mt080000_uv_process import CoctMt080000UvProcess
from ihe.models.context_control import ContextControl
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.participation_type import ParticipationType

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt080000UvProduct:
    class Meta:
        name = "COCT_MT080000UV.Product"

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
    time: IvlTs | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    process_or_act_ref: CoctMt080000UvProcess | CoctMt080000UvActRef | None = (
        field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "process",
                        "type": CoctMt080000UvProcess,
                        "namespace": "urn:hl7-org:v3",
                        "nillable": True,
                    },
                    {
                        "name": "actRef",
                        "type": CoctMt080000UvActRef,
                        "namespace": "urn:hl7-org:v3",
                        "nillable": True,
                    },
                ),
            },
        )
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    type_code: ParticipationType = field(
        init=False,
        default=ParticipationType.PRD,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
            "required": True,
        },
    )
    context_control_code: ContextControl = field(
        default=ContextControl.ON,
        metadata={
            "name": "contextControlCode",
            "type": "Attribute",
        },
    )
