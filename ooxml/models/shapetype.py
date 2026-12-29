from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_shapetype import CtShapetype

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Shapetype(CtShapetype):
    class Meta:
        name = "shapetype"
        namespace = "urn:schemas-microsoft-com:vml"
