from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tlby_hsl_color_transform import CtTlbyHslColorTransform
from ooxml.models.ct_tlby_rgb_color_transform import CtTlbyRgbColorTransform

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlbyAnimateColorTransform:
    class Meta:
        name = "CT_TLByAnimateColorTransform"

    rgb_or_hsl: CtTlbyRgbColorTransform | CtTlbyHslColorTransform = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "rgb",
                    "type": CtTlbyRgbColorTransform,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "hsl",
                    "type": CtTlbyHslColorTransform,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        }
    )
