from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.queryable_data_source_type_2 import (
    QueryableDataSourceType2,
)

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/registry"


@dataclass(frozen=True, kw_only=True)
class DataSourceType:
    """
    DataSourceType specifies the properties of a data or metadata source.

    Either a simple data source, a queryable data source, or both must be
    specified.
    """

    simple_data_source_or_queryable_data_source: tuple[
        str | QueryableDataSourceType2, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SimpleDataSource",
                    "type": str,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/registry",
                    "max_occurs": 2,
                },
                {
                    "name": "QueryableDataSource",
                    "type": QueryableDataSourceType2,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/registry",
                    "max_occurs": 2,
                },
            ),
            "min_occurs": 1,
            "max_occurs": 2,
        },
    )
