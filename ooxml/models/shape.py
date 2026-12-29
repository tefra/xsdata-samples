from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_shape_6 import CtShape6

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Shape(CtShape6):
    class Meta:
        name = "shape"
        namespace = "urn:schemas-microsoft-com:vml"
