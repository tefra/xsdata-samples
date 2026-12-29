from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_shape_layout import CtShapeLayout

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Shapelayout(CtShapeLayout):
    class Meta:
        name = "shapelayout"
        namespace = "urn:schemas-microsoft-com:office:office"
