from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ihe.models.ivxb_ppd_pq import IvxbPpdPq
from ihe.models.ppd_pq import PpdPq
from ihe.models.sxcm_ppd_pq import SxcmPpdPq

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class IvlPpdPq(SxcmPpdPq):
    class Meta:
        name = "IVL_PPD_PQ"

    choice: list[
        IvlPpdPq.Low | IvlPpdPq.Width | IvlPpdPq.High | IvlPpdPq.Center
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "low",
                    "type": ForwardRef("IvlPpdPq.Low"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "width",
                    "type": ForwardRef("IvlPpdPq.Width"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "high",
                    "type": ForwardRef("IvlPpdPq.High"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "center",
                    "type": ForwardRef("IvlPpdPq.Center"),
                    "namespace": "urn:hl7-org:v3",
                },
            ),
            "max_occurs": 2,
        },
    )

    @dataclass(kw_only=True)
    class Low(IvxbPpdPq):
        pass

    @dataclass(kw_only=True)
    class Width(PpdPq):
        pass

    @dataclass(kw_only=True)
    class High(IvxbPpdPq):
        pass

    @dataclass(kw_only=True)
    class Center(PpdPq):
        pass
