from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_picture_format import StPictureFormat

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtPictureFormat:
    class Meta:
        name = "CT_PictureFormat"

    val: StPictureFormat = field(
        metadata={
            "type": "Attribute",
        }
    )
