from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_sect_pr_base import CtSectPrBase
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtSectPrChange(CtTrackChange):
    class Meta:
        name = "CT_SectPrChange"

    sect_pr: CtSectPrBase | None = field(
        default=None,
        metadata={
            "name": "sectPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
