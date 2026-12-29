from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_hps_measure import CtHpsMeasure
from ooxml.models.ct_on_off_2 import CtOnOff2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFfcheckBox:
    class Meta:
        name = "CT_FFCheckBox"

    size_or_size_auto: CtHpsMeasure | CtOnOff2 = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "size",
                    "type": CtHpsMeasure,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "sizeAuto",
                    "type": CtOnOff2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        }
    )
    default: CtOnOff2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    checked: CtOnOff2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
