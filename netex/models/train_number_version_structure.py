from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainNumberVersionStructure(DataManagedObjectStructure):
    """
    Type for TRAIN NUMBER.

    Attributes:
        description: Description of TRAIN NUMBER.
        for_advertisement: TRAIN NUMBER to use when advertising Train
            -If different from Id.
        for_production: TRAIN NUMBER to use for production -If different
            from Id.
    """

    class Meta:
        name = "TrainNumber_VersionStructure"

    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    for_advertisement: str | None = field(
        default=None,
        metadata={
            "name": "ForAdvertisement",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    for_production: str | None = field(
        default=None,
        metadata={
            "name": "ForProduction",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
