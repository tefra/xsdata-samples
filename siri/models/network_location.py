from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.destination_abstract import DestinationAbstract
from siri.models.extension_type import ExtensionType
from siri.models.location import Location
from siri.models.supplementary_positional_description import (
    SupplementaryPositionalDescription,
)

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class NetworkLocation(Location):
    supplementary_positional_description: (
        SupplementaryPositionalDescription | None
    ) = field(
        default=None,
        metadata={
            "name": "supplementaryPositionalDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    destination: DestinationAbstract | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    network_location_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "networkLocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
