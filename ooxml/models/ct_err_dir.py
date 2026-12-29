from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_err_dir import StErrDir

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtErrDir:
    class Meta:
        name = "CT_ErrDir"

    val: StErrDir = field(
        metadata={
            "type": "Attribute",
        }
    )
