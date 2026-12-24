from __future__ import annotations

from dataclasses import dataclass

from aixm.models.sc_crs_property_type import AbstractCoordinateOperationType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractOperation(AbstractCoordinateOperationType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
