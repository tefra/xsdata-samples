from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.payload_publication import PayloadPublication
from datexii.models.tmplan_operation import TmplanOperation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class TmplanOperationPublication(PayloadPublication):
    tmplan_operation: list[TmplanOperation] = field(
        default_factory=list,
        metadata={
            "name": "tmplanOperation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "min_occurs": 1,
        },
    )
    tmplan_operation_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tmplanOperationPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
