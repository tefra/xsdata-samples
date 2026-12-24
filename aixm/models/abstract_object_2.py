from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_object_type import AbstractObjectType

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class AbstractObject2(AbstractObjectType):
    class Meta:
        name = "AbstractObject"
        namespace = "http://www.isotc211.org/2005/gco"
