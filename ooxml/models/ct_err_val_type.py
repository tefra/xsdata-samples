from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_err_val_type import StErrValType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtErrValType:
    class Meta:
        name = "CT_ErrValType"

    val: StErrValType = field(
        default=StErrValType.FIXED_VAL,
        metadata={
            "type": "Attribute",
        },
    )
