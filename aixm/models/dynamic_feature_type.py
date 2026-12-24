from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_feature_type import AbstractFeatureType
from aixm.models.data_source import DataSource
from aixm.models.data_source_reference import DataSourceReference
from aixm.models.history import History
from aixm.models.track import Track
from aixm.models.valid_time import ValidTime

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DynamicFeatureType(AbstractFeatureType):
    valid_time: ValidTime | None = field(
        default=None,
        metadata={
            "name": "validTime",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    track_or_history: Track | History | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "track",
                    "type": Track,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "history",
                    "type": History,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    data_source: DataSource | None = field(
        default=None,
        metadata={
            "name": "dataSource",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    data_source_reference: DataSourceReference | None = field(
        default=None,
        metadata={
            "name": "dataSourceReference",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
