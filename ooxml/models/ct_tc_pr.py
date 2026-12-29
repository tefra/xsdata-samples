from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tc_pr_change import CtTcPrChange
from ooxml.models.ct_tc_pr_inner import CtTcPrInner

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTcPr(CtTcPrInner):
    class Meta:
        name = "CT_TcPr"

    tc_pr_change: CtTcPrChange | None = field(
        default=None,
        metadata={
            "name": "tcPrChange",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
