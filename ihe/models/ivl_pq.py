from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ihe.models.ivxb_pq import IvxbPq
from ihe.models.pq import Pq
from ihe.models.sxcm_pq import SxcmPq

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class IvlPq(SxcmPq):
    class Meta:
        name = "IVL_PQ"

    choice: list[IvlPq.Low | IvlPq.Width | IvlPq.High | IvlPq.Center] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "low",
                    "type": ForwardRef("IvlPq.Low"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "width",
                    "type": ForwardRef("IvlPq.Width"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "high",
                    "type": ForwardRef("IvlPq.High"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "center",
                    "type": ForwardRef("IvlPq.Center"),
                    "namespace": "urn:hl7-org:v3",
                },
            ),
            "max_occurs": 2,
        },
    )

    @dataclass(kw_only=True)
    class Low(IvxbPq):
        pass

    @dataclass(kw_only=True)
    class Width(Pq):
        pass

    @dataclass(kw_only=True)
    class High(IvxbPq):
        pass

    @dataclass(kw_only=True)
    class Center(Pq):
        pass
