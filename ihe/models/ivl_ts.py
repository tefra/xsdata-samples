from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ihe.models.ivxb_ts import IvxbTs
from ihe.models.pq import Pq
from ihe.models.sxcm_ts import SxcmTs
from ihe.models.ts import Ts

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class IvlTs(SxcmTs):
    class Meta:
        name = "IVL_TS"

    choice: list[IvlTs.Low | Pq | IvlTs.High | Ts] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "low",
                    "type": ForwardRef("IvlTs.Low"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "width",
                    "type": Pq,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "high",
                    "type": ForwardRef("IvlTs.High"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "center",
                    "type": Ts,
                    "namespace": "urn:hl7-org:v3",
                },
            ),
            "max_occurs": 2,
        },
    )

    @dataclass(kw_only=True)
    class Low(IvxbTs):
        pass

    @dataclass(kw_only=True)
    class High(IvxbTs):
        pass
