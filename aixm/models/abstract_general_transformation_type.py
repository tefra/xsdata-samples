from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.operation_version import OperationVersion
from aixm.models.sc_crs_property_type import (
    AbstractCoordinateOperationType,
    SourceCrs,
    TargetCrs,
)

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractGeneralTransformationType(AbstractCoordinateOperationType):
    operation_version: OperationVersion = field(
        metadata={
            "name": "operationVersion",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    source_crs: SourceCrs = field(
        metadata={
            "name": "sourceCRS",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    target_crs: TargetCrs = field(
        metadata={
            "name": "targetCRS",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
