from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_gmltype import AbstractGmltype
from aixm.models.data_source import DataSource
from aixm.models.valid_time import ValidTime

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractTimeSliceType(AbstractGmltype):
    valid_time: ValidTime = field(
        metadata={
            "name": "validTime",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    data_source: DataSource | None = field(
        default=None,
        metadata={
            "name": "dataSource",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
