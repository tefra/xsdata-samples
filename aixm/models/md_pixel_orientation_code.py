from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.md_pixel_orientation_code_type import (
    MdPixelOrientationCodeType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdPixelOrientationCode:
    class Meta:
        name = "MD_PixelOrientationCode"
        namespace = "http://www.isotc211.org/2005/gmd"

    value: MdPixelOrientationCodeType = field()
