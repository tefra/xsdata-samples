from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ihe.models.ivxb_mo import IvxbMo
from ihe.models.mo import Mo
from ihe.models.sxcm_mo import SxcmMo

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class IvlMo(SxcmMo):
    class Meta:
        name = "IVL_MO"

    choice: list[IvlMo.Low | IvlMo.Width | IvlMo.High | IvlMo.Center] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "low",
                    "type": ForwardRef("IvlMo.Low"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "width",
                    "type": ForwardRef("IvlMo.Width"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "high",
                    "type": ForwardRef("IvlMo.High"),
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "center",
                    "type": ForwardRef("IvlMo.Center"),
                    "namespace": "urn:hl7-org:v3",
                },
            ),
            "max_occurs": 2,
        },
    )

    @dataclass(kw_only=True)
    class Low(IvxbMo):
        pass

    @dataclass(kw_only=True)
    class Width(Mo):
        pass

    @dataclass(kw_only=True)
    class High(IvxbMo):
        pass

    @dataclass(kw_only=True)
    class Center(Mo):
        pass
