from netex.models.delivery_variant_type_enumeration import DeliveryVariantTypeEnumeration
from netex.models.destination_display import DestinationDisplay
from netex.models.destination_display_variant import DestinationDisplayVariant
from netex.models.destination_display_variants_rel_structure import DestinationDisplayVariantsRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.public_code_structure import PublicCodeStructure


obj = DestinationDisplay(
    id='1',
    side_text=MultilingualString(
        content=[
            'L23',
        ]
    ),
    front_text=MultilingualString(
        content=[
            'Linje 23',
        ]
    ),
    public_code=PublicCodeStructure(
        value='Linje23'
    ),
    variants=DestinationDisplayVariantsRelStructure(
        destination_display_variant=[
            DestinationDisplayVariant(
                id='1',
                destination_display_variant_media_type=DeliveryVariantTypeEnumeration.PRINTED,
                front_text=MultilingualString(
                    content=[
                        'Linje 23 (buss)',
                    ]
                )
            ),
        ]
    )
)
