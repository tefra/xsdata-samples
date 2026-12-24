from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.payload_publication import PayloadPublication
from datexii.models.warning_without_regulation import WarningWithoutRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class WarningPublication(PayloadPublication):
    warning_without_regulation: list[WarningWithoutRegulation] = field(
        default_factory=list,
        metadata={
            "name": "warningWithoutRegulation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "min_occurs": 1,
        },
    )
    warning_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_warningPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
