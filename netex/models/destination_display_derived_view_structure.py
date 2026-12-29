from __future__ import annotations

from dataclasses import dataclass, field

from .derived_view_structure import DerivedViewStructure
from .destination_display_ref import DestinationDisplayRef
from .key_list import KeyList
from .multilingual_string import MultilingualString
from .private_code import PrivateCode
from .public_code_structure import PublicCodeStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DestinationDisplayDerivedViewStructure(DerivedViewStructure):
    """
    Type for Simplified DESTINATION DISPLAY.

    Attributes:
        key_list: A list of alternative Key values for an element.
        destination_display_ref:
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
    """

    class Meta:
        name = "DestinationDisplay_DerivedViewStructure"

    key_list: KeyList | None = field(
        default=None,
        metadata={
            "name": "keyList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    destination_display_ref: DestinationDisplayRef | None = field(
        default=None,
        metadata={
            "name": "DestinationDisplayRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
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
