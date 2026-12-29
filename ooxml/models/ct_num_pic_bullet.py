from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_drawing_3 import CtDrawing3
from ooxml.models.ct_picture_4 import CtPicture4

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtNumPicBullet:
    class Meta:
        name = "CT_NumPicBullet"

    pict_or_drawing: CtPicture4 | CtDrawing3 = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "pict",
                    "type": CtPicture4,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "drawing",
                    "type": CtDrawing3,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        }
    )
    num_pic_bullet_id: int = field(
        metadata={
            "name": "numPicBulletId",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
