from __future__ import annotations

from dataclasses import dataclass, field

from .delivery_variant_type_enumeration import DeliveryVariantTypeEnumeration
from .destination_display_context_enumeration import (
    DestinationDisplayContextEnumeration,
)
from .destination_display_ref import DestinationDisplayRef
from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString
from .presentation_structure import PresentationStructure
from .vias_rel_structure import ViasRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DestinationDisplayVariantVersionStructure(DataManagedObjectStructure):
    """
    Type for DESTINATION DISPLAY VARIANT.

    Attributes:
        destination_display_ref:
        destination_display_context: Context in which to use the
            secondary name. Default is 'any'+v1.1
        destination_display_variant_media_type: Type of DESTINATION
            DISPLAY VARIANT. Default is 'any'.
        name: Name of destination on DESTINATION DISPLAY.
        short_name: Short Name on DESTINATION DISPLAY.
        side_text: Name of destination to show on side of VEHICLE.
        front_text: Name of destination to show on front of VEHICLE.
        driver_display_text: Text to show to Driver or Staff for the
            DESTINATION DISPLAY.
        presentation: Presentation values to use when rendering
            DESTINATION DISPLAY VARIANT, such as a colour.
        vias: Destinations that the Service goes via.
    """

    class Meta:
        name = "DestinationDisplayVariant_VersionStructure"

    destination_display_ref: DestinationDisplayRef | None = field(
        default=None,
        metadata={
            "name": "DestinationDisplayRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    destination_display_context: (
        DestinationDisplayContextEnumeration | None
    ) = field(
        default=None,
        metadata={
            "name": "DestinationDisplayContext",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "any",
        },
    )
    destination_display_variant_media_type: DeliveryVariantTypeEnumeration = (
        field(
            default=DeliveryVariantTypeEnumeration.ANY,
            metadata={
                "name": "DestinationDisplayVariantMediaType",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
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
