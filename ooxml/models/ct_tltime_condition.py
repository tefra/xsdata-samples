from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tltime_target_element import CtTltimeTargetElement
from ooxml.models.ct_tltrigger_runtime_node import CtTltriggerRuntimeNode
from ooxml.models.ct_tltrigger_time_node_id import CtTltriggerTimeNodeId
from ooxml.models.st_tltime_indefinite import StTltimeIndefinite
from ooxml.models.st_tltrigger_event import StTltriggerEvent

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTltimeCondition:
    class Meta:
        name = "CT_TLTimeCondition"

    tgt_el_or_tn_or_rtn: (
        CtTltimeTargetElement
        | CtTltriggerTimeNodeId
        | CtTltriggerRuntimeNode
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tgtEl",
                    "type": CtTltimeTargetElement,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "tn",
                    "type": CtTltriggerTimeNodeId,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "rtn",
                    "type": CtTltriggerRuntimeNode,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        },
    )
    evt: StTltriggerEvent | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    delay: int | StTltimeIndefinite | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
