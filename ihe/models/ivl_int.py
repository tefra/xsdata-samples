from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ihe.models.int_mod import Int
from ihe.models.ivxb_int import IvxbInt
from ihe.models.sxcm_int import SxcmInt

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class IvlInt(SxcmInt):
    class Meta:
        name = "IVL_INT"

    choice: list[IvlInt.Low | IvlInt.Width | IvlInt.High | IvlInt.Center] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "low",
                        "type": ForwardRef("IvlInt.Low"),
                        "namespace": "urn:hl7-org:v3",
                    },
                    {
                        "name": "width",
                        "type": ForwardRef("IvlInt.Width"),
                        "namespace": "urn:hl7-org:v3",
                    },
                    {
                        "name": "high",
                        "type": ForwardRef("IvlInt.High"),
                        "namespace": "urn:hl7-org:v3",
                    },
                    {
                        "name": "center",
                        "type": ForwardRef("IvlInt.Center"),
                        "namespace": "urn:hl7-org:v3",
                    },
                ),
                "max_occurs": 2,
            },
        )
    )

    @dataclass(kw_only=True)
    class Low(IvxbInt):
        pass

    @dataclass(kw_only=True)
    class Width(Int):
        pass

    @dataclass(kw_only=True)
    class High(IvxbInt):
        pass

    @dataclass(kw_only=True)
    class Center(Int):
        pass
