from __future__ import annotations

from dataclasses import dataclass, field

from .destination_display_variants_rel_structure import (
    DestinationDisplayVariantsRelStructure,
)
from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString
from .presentation_structure import PresentationStructure
from .private_code import PrivateCode
from .public_code_structure import PublicCodeStructure
from .vias_rel_structure import ViasRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DestinationDisplayVersionStructure(DataManagedObjectStructure):
    """
    Type for a DESTINATION DISPLAY.

    Attributes:
        name: Name of destination on DESTINATION DISPLAY.
        short_name: Short Name on DESTINATION DISPLAY.
        side_text: Name of destination to show on side of VEHICLE.
        front_text: Name of destination to show on front of VEHICLE.
        driver_display_text: Text to show to Driver or Staff for the
            DESTINATION DISPLAY.
        short_code: Short code associated with Destination display used
            vehicle display controller which describes the format of the
            destination text in the front and side display in the
            vehicle. (VDV).
        public_code: Public code to show for Destination.
        private_code: DEPRECATED - use privateCodes. -v2.0
        presentation: Preferred presentation attributes to use when
            rendering destination on maps, etc. +v1.1
        vias: Headings that distinguish the route by which the service
            runs to the Destination Name .
        variants: DESTINATION DISPLAY VARIANT for DESTINATION DISPLAY.
            Variants may be for use in a specific context or on a
            specific media, or a combination of both.
    """

    class Meta:
        name = "DestinationDisplay_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    side_text: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "SideText",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    front_text: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "FrontText",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    driver_display_text: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "DriverDisplayText",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_code: str | None = field(
        default=None,
        metadata={
            "name": "ShortCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    presentation: PresentationStructure | None = field(
        default=None,
        metadata={
            "name": "Presentation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vias: ViasRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    variants: DestinationDisplayVariantsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
