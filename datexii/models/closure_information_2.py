from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class ClosureInformation2:
    class Meta:
        name = "ClosureInformation"

    permananently_closed: bool | None = field(
        default=None,
        metadata={
            "name": "permananentlyClosed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    temporarily_closed: bool | None = field(
        default=None,
        metadata={
            "name": "temporarilyClosed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    closed_from: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "closedFrom",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    temporarily_closed_until: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "temporarilyClosedUntil",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    closure_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_closureInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
