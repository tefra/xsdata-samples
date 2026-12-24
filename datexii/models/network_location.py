from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.destination import Destination
from datexii.models.extension_type import ExtensionType
from datexii.models.location import Location
from datexii.models.supplementary_positional_description import (
    SupplementaryPositionalDescription,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class NetworkLocation(Location):
    supplementary_positional_description: (
        SupplementaryPositionalDescription | None
    ) = field(
        default=None,
        metadata={
            "name": "supplementaryPositionalDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    destination: Destination | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    network_location_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_networkLocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
