from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_shape_defaults_2 import CtShapeDefaults2

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Shapedefaults(CtShapeDefaults2):
    class Meta:
        name = "shapedefaults"
        namespace = "urn:schemas-microsoft-com:office:office"
