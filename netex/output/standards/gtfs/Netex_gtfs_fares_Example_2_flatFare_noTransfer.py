from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.authority_ref import AuthorityRef
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_frame import FareFrame
from netex.models.fare_prices_in_frame_rel_structure import FarePricesInFrameRelStructure
from netex.models.fare_product_price import FareProductPrice
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_structure_element import FareStructureElement
from netex.models.fare_structure_element_ref import FareStructureElementRef
from netex.models.fare_structure_element_refs_rel_structure import FareStructureElementRefsRelStructure
from netex.models.fare_structure_elements_rel_structure import FareStructureElementsRelStructure
from netex.models.frequency_of_use import FrequencyOfUse
from netex.models.frequency_of_use_type_enumeration import FrequencyOfUseTypeEnumeration
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.interchanging import Interchanging
from netex.models.logical_operation_enumeration import LogicalOperationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.participant_ref import ParticipantRef
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.preassigned_fare_product_ref import PreassignedFareProductRef
from netex.models.price_group_ref import PriceGroupRef
from netex.models.priceable_object_version_structure import FarePricesRelStructure
from netex.models.priceable_object_version_structure import PriceGroup
from netex.models.priceable_object_version_structure import PriceGroupsRelStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.purchase_moment_enumeration import PurchaseMomentEnumeration
from netex.models.purchase_window import PurchaseWindow
from netex.models.tariff import Tariff
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.type_of_tariff_ref import TypeOfTariffRef
from netex.models.usage_end_enumeration import UsageEndEnumeration
from netex.models.usage_parameters_rel_structure import UsageParametersRelStructure
from netex.models.usage_validity_period import UsageValidityPeriod
from netex.models.validable_element import ValidableElement
from netex.models.validable_element_ref import ValidableElementRef
from netex.models.validable_elements_rel_structure import ValidableElementsRelStructure
from netex.models.validity_parameters_rel_structure import ValidityParametersRelStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_refresh_interval=XmlDuration("P3M"),
    description=MultilingualString(
        content=[
            'Example 2 of GTFS Agency  data',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='mygtfsxm:DTA',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            ValidBetween(
                                from_date=XmlDateTime(2011, 12, 30, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                ],
                version='1',
                name=MultilingualString(
                    content=[
                        'GTFS Example 2 : Flat Fare, No Transfers',
                    ]
                ),
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    ref='gtfs:GTFS_profile@composite',
                    version_ref='gtfs:1.5'
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='mygtfsxm',
                            xmlns='mygtfsxm',
                            xmlns_url='http://www.demoagency.com/',
                            description=MultilingualString(
                                content=[
                                    'Demo Agency',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='mygtfsxm'
                    ),
                    default_currency='USD'
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        FareFrame(
                            id='mygtfsxm:only_fare',
                            version='any',
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='mygtfsxm:only_fare',
                                        version='any',
                                        type_of_tariff_ref=TypeOfTariffRef(
                                            value='',
                                            ref='gtfs:flat',
                                            version_ref='gtfs:1.5'
                                        ),
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='mygtfsxm:only_fare@access',
                                                    version='any',
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='mygtfsxm:only_fare@access',
                                                        version='any',
                                                        order=1,
                                                        validity_parameter_grouping_type=LogicalOperationEnumeration.AND,
                                                        validity_parameters=ValidityParametersRelStructure(
                                                            choice=[
                                                                ValidityParametersRelStructure.VehicleModes(
                                                                    value=[
                                                                        AllPublicTransportModesEnumeration.BUS,
                                                                    ]
                                                                ),
                                                                AuthorityRef(
                                                                    value='',
                                                                    ref='mygtfsxm:DTA',
                                                                    version_ref='authority.txt'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='mygtfsxm:only_fare@conditions_of_travel',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Conditions of travel',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='mygtfsxm:only_fare@conditions_of_travel',
                                                        version='any',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Conditions of travel',
                                                            ]
                                                        ),
                                                        order=1,
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                UsageValidityPeriod(
                                                                    id='mygtfsxm:only_fare@conditions_of_travel@validity',
                                                                    version='any',
                                                                    usage_end=UsageEndEnumeration.END_OF_RIDE
                                                                ),
                                                                FrequencyOfUse(
                                                                    id='mygtfsxm:only_fare@conditions_of_travel@frequency',
                                                                    version='any',
                                                                    frequency_of_use_type=FrequencyOfUseTypeEnumeration.SINGLE
                                                                ),
                                                                Interchanging(
                                                                    id='mygtfsxm:only_fare@conditions_of_travel@interchanging',
                                                                    version='any',
                                                                    can_interchange=False,
                                                                    maximum_number_of_interchanges=0
                                                                ),
                                                                PurchaseWindow(
                                                                    id='mygtfsxm:only_fare@purchase',
                                                                    version='any',
                                                                    purchase_moment=[
                                                                        PurchaseMomentEnumeration.BEFORE_BOARDING,
                                                                    ]
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                            ]
                                        ),
                                        price_groups=PriceGroupsRelStructure(
                                            price_group_ref_or_price_group=[
                                                PriceGroupRef(
                                                    value='',
                                                    version='any',
                                                    ref='mygtfsxm:only_fare'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_products=FareProductsInFrameRelStructure(
                                fare_product_dummy=[
                                    PreassignedFareProduct(
                                        id='mygtfsxm:only_fare',
                                        version='any',
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='mygtfsxm:only_fare',
                                                    version='any',
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='mygtfsxm:only_fare@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='mygtfsxm:only_fare@conditions_of_travel'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='mygtfsxm:only_fare',
                                                    version='any',
                                                    order=1,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:only_fare'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            price_groups=FarePricesInFrameRelStructure(
                                price_group=[
                                    PriceGroup(
                                        id='mygtfsxm:only_fare',
                                        version='any',
                                        members=FarePricesRelStructure(
                                            fare_price_ref_or_cell_ref_dummy_or_fare_price_dummy=[
                                                FareProductPrice(
                                                    id='mygtfsxm:only_fare',
                                                    version='any',
                                                    amount=Decimal('1.0'),
                                                    currency='USD',
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:only_fare'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
