from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_err_bar_type import StErrBarType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtErrBarType:
    class Meta:
        name = "CT_ErrBarType"

    val: StErrBarType = field(
        default=StErrBarType.BOTH,
        metadata={
            "type": "Attribute",
        },
    )
