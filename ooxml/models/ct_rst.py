from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_phonetic_pr import CtPhoneticPr
from ooxml.models.ct_phonetic_run import CtPhoneticRun
from ooxml.models.ct_relt import CtRelt

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRst:
    class Meta:
        name = "CT_Rst"

    t: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    r: list[CtRelt] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    r_ph: list[CtPhoneticRun] = field(
        default_factory=list,
        metadata={
            "name": "rPh",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    phonetic_pr: CtPhoneticPr | None = field(
        default=None,
        metadata={
            "name": "phoneticPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
