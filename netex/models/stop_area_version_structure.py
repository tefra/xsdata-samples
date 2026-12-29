from __future__ import annotations

from dataclasses import dataclass, field

from .public_code_structure import PublicCodeStructure
from .stop_area_ref_structure import StopAreaRefStructure
from .topographic_place_ref import TopographicPlaceRef
from .topographic_place_view import TopographicPlaceView
from .zone_version_structure import ZoneVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopAreaVersionStructure(ZoneVersionStructure):
    """
    Type for a STOP AREA.

    Attributes:
        public_code: Alternative public facing Code that uniquely
            identifies the STOP AREA.
        parent_stop_area_ref: Reference to any parent STOP AREA of the
            STOP AREA.
        topographic_place_ref_or_topographic_place_view:
    """

    class Meta:
        name = "StopArea_VersionStructure"

    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parent_stop_area_ref: StopAreaRefStructure | None = field(
        default=None,
        metadata={
            "name": "ParentStopAreaRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    topographic_place_ref_or_topographic_place_view: (
        TopographicPlaceRef | TopographicPlaceView | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TopographicPlaceRef",
                    "type": TopographicPlaceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TopographicPlaceView",
                    "type": TopographicPlaceView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
