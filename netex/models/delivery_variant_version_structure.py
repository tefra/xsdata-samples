from __future__ import annotations

from dataclasses import dataclass, field

from .delivery_variant_type_enumeration import DeliveryVariantTypeEnumeration
from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString
from .type_of_delivery_variant_ref import TypeOfDeliveryVariantRef
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeliveryVariantVersionStructure(DataManagedObjectStructure):
    """
    Type for DELIVERY VARIANT.

    Attributes:
        parent_ref: Parent of DELIVERY VARIANT.
        delivery_variant_media_type: Type of DELIVERY VARIANT.
        type_of_delivery_variant_ref:
        variant_text: NOTICE variant text.
        order: Presentation Order of variant. -v2.0
    """

    class Meta:
        name = "DeliveryVariant_VersionStructure"

    parent_ref: VersionOfObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "ParentRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    delivery_variant_media_type: DeliveryVariantTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "DeliveryVariantMediaType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "other",
        },
    )
    type_of_delivery_variant_ref: TypeOfDeliveryVariantRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfDeliveryVariantRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    variant_text: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "VariantText",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
