from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ihe.models.ivxb_real import IvxbReal
from ihe.models.real import Real
from ihe.models.sxcm_real import SxcmReal

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class IvlReal(SxcmReal):
    class Meta:
        name = "IVL_REAL"

    choice: list[
        IvlReal.Low | IvlReal.Width | IvlReal.High | IvlReal.Center
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "low",
                    "type": ForwardRef("IvlReal.Low"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "width",
                    "type": ForwardRef("IvlReal.Width"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "high",
                    "type": ForwardRef("IvlReal.High"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "center",
                    "type": ForwardRef("IvlReal.Center"),
                    "namespace": "urn:hl7-org:v3",
                },
            ),
            "max_occurs": 2,
        },
    )

    @dataclass(kw_only=True)
    class Low(IvxbReal):
        pass

    @dataclass(kw_only=True)
    class Width(Real):
        pass

    @dataclass(kw_only=True)
    class High(IvxbReal):
        pass

    @dataclass(kw_only=True)
    class Center(Real):
        pass
