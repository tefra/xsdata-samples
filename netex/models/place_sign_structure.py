from __future__ import annotations

from dataclasses import dataclass, field

from .multilingual_string import MultilingualString
from .place_ref import PlaceRef
from .sign_equipment_version_structure import SignEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PlaceSignStructure(SignEquipmentVersionStructure):
    """
    Type for a PLACE SIGN.

    Attributes:
        place_name: Name of Stop.
        place_ref:
    """

    place_name: MultilingualString = field(
        metadata={
            "name": "PlaceName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    place_ref: PlaceRef | None = field(
        default=None,
        metadata={
            "name": "PlaceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
