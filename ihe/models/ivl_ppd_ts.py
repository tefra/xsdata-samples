from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ihe.models.ivxb_ppd_ts import IvxbPpdTs
from ihe.models.ppd_pq import PpdPq
from ihe.models.ppd_ts import PpdTs
from ihe.models.sxcm_ppd_ts import SxcmPpdTs

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class IvlPpdTs(SxcmPpdTs):
    class Meta:
        name = "IVL_PPD_TS"

    choice: list[IvlPpdTs.Low | PpdPq | IvlPpdTs.High | PpdTs] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "low",
                    "type": ForwardRef("IvlPpdTs.Low"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "width",
                    "type": PpdPq,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "high",
                    "type": ForwardRef("IvlPpdTs.High"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "center",
                    "type": PpdTs,
                    "namespace": "urn:hl7-org:v3",
                },
            ),
            "max_occurs": 2,
        },
    )

    @dataclass(kw_only=True)
    class Low(IvxbPpdTs):
        pass

    @dataclass(kw_only=True)
    class High(IvxbPpdTs):
        pass
