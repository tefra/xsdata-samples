from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_time_object_type import AbstractTimeObjectType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractTimeComplexType(AbstractTimeObjectType):
    pass
