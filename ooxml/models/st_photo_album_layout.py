from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StPhotoAlbumLayout(StrEnum):
    FIT_TO_SLIDE = "fitToSlide"
    VALUE_1PIC = "1pic"
    VALUE_2PIC = "2pic"
    VALUE_4PIC = "4pic"
    VALUE_1PIC_TITLE = "1picTitle"
    VALUE_2PIC_TITLE = "2picTitle"
    VALUE_4PIC_TITLE = "4picTitle"
