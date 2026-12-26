from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.authority import Authority
from netex.models.authority_ref import AuthorityRef
from netex.models.charging_moment import ChargingMoment
from netex.models.charging_moment_ref import ChargingMomentRef
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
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
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignmentsRelStructure
from netex.models.interchanging import Interchanging
from netex.models.line_ref import LineRef
from netex.models.logical_operation_enumeration import LogicalOperationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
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
from netex.models.resource_frame import ResourceFrame
from netex.models.tariff import Tariff
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.type_of_access_right_assignment_ref import TypeOfAccessRightAssignmentRef
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.type_of_tariff import TypeOfTariff
from netex.models.type_of_tariff_ref import TypeOfTariffRef
from netex.models.types_of_frame_rel_structure import TypeOfFrame
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.usage_end_enumeration import UsageEndEnumeration
from netex.models.usage_parameters_rel_structure import UsageParametersRelStructure
from netex.models.usage_validity_period import UsageValidityPeriod
from netex.models.validable_element import ValidableElement
from netex.models.validable_element_ref import ValidableElementRef
from netex.models.validable_elements_rel_structure import ValidableElementsRelStructure
from netex.models.validity_parameters_rel_structure import ValidityParametersRelStructure
from netex.models.value_set import ValueSet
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
            'Example 4 of GTFS Agency Fare  data',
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
                        'GTFS Example 4: Flat Fare, by Line',
                    ]
                ),
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    version='gtfs:1.5',
                    ref='gtfs:GTFS_profile@composite'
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
                            id='mygtfsxm:local_fare',
                            version='any',
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='mygtfsxm:local_fare',
                                        version='any',
                                        type_of_tariff_ref=TypeOfTariffRef(
                                            value='',
                                            version='gtfs:1.5',
                                            ref='gtfs:flat'
                                        ),
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='mygtfsxm:local_fare@access',
                                                    version='any',
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='mygtfsxm:local_fare@access',
                                                        version='any',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='ntx:can_access',
                                                            version_ref='ntx:v1.0'
                                                        ),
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
                                                                    ref='mygtfsxm:DTA'
                                                                ),
                                                            ]
                                                        ),
                                                        includes=GenericParameterAssignmentsRelStructure(
                                                            generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                                GenericParameterAssignment(
                                                                    id='mygtfsxm:local_fare@access@details',
                                                                    version='any',
                                                                    order=1,
                                                                    type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                                        value='',
                                                                        ref='ntx:can_access',
                                                                        version_ref='ntx:v1.0'
                                                                    ),
                                                                    validity_parameter_grouping_type=LogicalOperationEnumeration.XOR,
                                                                    validity_parameters=ValidityParametersRelStructure(
                                                                        choice=[
                                                                            LineRef(
                                                                                value='gtfs:route_id',
                                                                                ref='mygtfsxm:Route_1',
                                                                                version_ref='routes.txt'
                                                                            ),
                                                                        ]
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='mygtfsxm:local_fare@conditions_of_travel',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Conditions of travel',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='mygtfsxm:local_fare@conditions_of_travel',
                                                        version='any',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Conditions of travel',
                                                            ]
                                                        ),
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='ntx:condition_of_use',
                                                            version_ref='ntx:v1.0'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                UsageValidityPeriod(
                                                                    id='mygtfsxm:local_fare@validity',
                                                                    version='any',
                                                                    usage_end=UsageEndEnumeration.END_OF_RIDE
                                                                ),
                                                                Interchanging(
                                                                    id='mygtfsxm:local_fare@interchanging',
                                                                    version='any',
                                                                    can_interchange=False,
                                                                    maximum_number_of_interchanges=10
                                                                ),
                                                                PurchaseWindow(
                                                                    id='mygtfsxm:local_fare@purchase',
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
                                                    ref='mygtfsxm:local_fare'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_products=FareProductsInFrameRelStructure(
                                fare_product_dummy=[
                                    PreassignedFareProduct(
                                        id='mygtfsxm:local_fare',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Single flat fare to ride as long as you like on the DTA',
                                            ]
                                        ),
                                        charging_moment_ref=ChargingMomentRef(
                                            value='',
                                            version='gtfs:1.5',
                                            ref='gtfs:0'
                                        ),
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='mygtfsxm:local_fare',
                                                    version='any',
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='mygtfsxm:local_fare@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='mygtfsxm:local_fare@conditions_of_travel'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='mygtfsxm:local_fare',
                                                    version='any',
                                                    order=1,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:local_fare'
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
                                        id='mygtfsxm:local_fare',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'local_fare  1.75  USD  0  0',
                                            ]
                                        ),
                                        members=FarePricesRelStructure(
                                            fare_price_ref_or_cell_ref_dummy_or_fare_price_dummy=[
                                                FareProductPrice(
                                                    id='mygtfsxm:local_fare',
                                                    version='any',
                                                    amount=Decimal('1.75'),
                                                    currency='USD',
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:local_fare'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='mygtfsxm:express_fare',
                            version='any',
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='mygtfsxm:express_fare',
                                        version='any',
                                        type_of_tariff_ref=TypeOfTariffRef(
                                            value='',
                                            version='gtfs:1.5',
                                            ref='gtfs:flat'
                                        ),
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='mygtfsxm:express_fare@access',
                                                    version='any',
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='mygtfsxm:express_fare@access',
                                                        version='any',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='ntx:can_access',
                                                            version_ref='ntx:v1.0'
                                                        ),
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
                                                                    ref='mygtfsxm:DTA'
                                                                ),
                                                            ]
                                                        ),
                                                        includes=GenericParameterAssignmentsRelStructure(
                                                            generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                                GenericParameterAssignment(
                                                                    id='mygtfsxm:express_fare@access@details',
                                                                    version='any',
                                                                    order=1,
                                                                    type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                                        value='',
                                                                        ref='ntx:can_access',
                                                                        version_ref='ntx:v1.0'
                                                                    ),
                                                                    validity_parameter_grouping_type=LogicalOperationEnumeration.XOR,
                                                                    validity_parameters=ValidityParametersRelStructure(
                                                                        choice=[
                                                                            LineRef(
                                                                                value='gtfs:route_id',
                                                                                ref='mygtfsxm:Route_2',
                                                                                version_ref='routes.txt'
                                                                            ),
                                                                            LineRef(
                                                                                value='gtfs:route_id',
                                                                                ref='mygtfsxm:Route_3',
                                                                                version_ref='routes.txt'
                                                                            ),
                                                                        ]
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='mygtfsxm:express_fare@conditions_of_travel',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Conditions of travel',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='mygtfsxm:express_fare@conditions_of_travel',
                                                        version='any',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Conditions of travel',
                                                            ]
                                                        ),
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='ntx:condition_of_use',
                                                            version_ref='ntx:v1.0'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                UsageValidityPeriod(
                                                                    id='mygtfsxm:express_fare@validity',
                                                                    version='any',
                                                                    usage_end=UsageEndEnumeration.END_OF_RIDE
                                                                ),
                                                                Interchanging(
                                                                    id='mygtfsxm:express_fare@interchanging',
                                                                    version='any',
                                                                    can_interchange=False,
                                                                    maximum_number_of_interchanges=0
                                                                ),
                                                                PurchaseWindow(
                                                                    id='mygtfsxm:express_fare@purchase',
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
                                                    ref='mygtfsxm:express_fare'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_products=FareProductsInFrameRelStructure(
                                fare_product_dummy=[
                                    PreassignedFareProduct(
                                        id='mygtfsxm:express_fare',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Single flat fare to ride as long as you like on the DTA',
                                            ]
                                        ),
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='mygtfsxm:express_fare',
                                                    version='any',
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='mygtfsxm:express_fare@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='mygtfsxm:express_fare@conditions_of_travel'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='mygtfsxm:express_fare',
                                                    version='any',
                                                    order=1,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:express_fare'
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
                                        id='mygtfsxm:express_fare',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'express_fare  5.00  USD  0  0',
                                            ]
                                        ),
                                        members=FarePricesRelStructure(
                                            fare_price_ref_or_cell_ref_dummy_or_fare_price_dummy=[
                                                FareProductPrice(
                                                    id='mygtfsxm:express_fare',
                                                    version='any',
                                                    amount=Decimal('5.00'),
                                                    currency='USD',
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:express_fare'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='mygtfsxm:DTA@agency',
                            version='any',
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Authority(
                                        id='mygtfsxm:DTA',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Demo Transit Authority',
                                            ]
                                        ),
                                        contact_details=ContactStructure(
                                            url='http://code.google.com/p/googletransitdatafeed/wiki/FareExamples'
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='gtfs:GTFS',
                            version='gtfs:1.5',
                            name=MultilingualString(
                                content=[
                                    'Built-in GTFS Code Values',
                                ]
                            ),
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='gtfs',
                                        xmlns='gtfs',
                                        xmlns_url='http://www.google.com/transit/gtfs',
                                        description=MultilingualString(
                                            content=[
                                                'GTFS code values',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='gtfs'
                                )
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    ValueSet(
                                        id='gtfs:Charging_Moments',
                                        version='gtfs:1.5',
                                        name=MultilingualString(
                                            content=[
                                                'GTFS Built in  Charging Methods: FareAttribute@payment_method',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                ChargingMoment(
                                                    id='gtfs:0',
                                                    version='gtfs:1.5',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Pay on Boarding',
                                                        ]
                                                    )
                                                ),
                                                ChargingMoment(
                                                    id='gtfs:1',
                                                    version='gtfs:1.5',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Fare must be paid before boarding',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.CHARGING_MOMENT
                                    ),
                                    ValueSet(
                                        id='gtfs:GTFS_Types_of_Frame',
                                        version='gtfs:1.5',
                                        name=MultilingualString(
                                            content=[
                                                'GTFS Built in Types of Frame',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFrame(
                                                    id='gtfs:GTFS_profile@composite',
                                                    changed=XmlDateTime(2011, 1, 20, 0, 0, 0),
                                                    version='gtfs:1.5',
                                                    name=MultilingualString(
                                                        content=[
                                                            'GTFS Built in Types of Frame - flat fare structure',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FRAME
                                    ),
                                    ValueSet(
                                        id='gtfs:GTFS_Types_of_Tariff',
                                        version='gtfs:1.5',
                                        name=MultilingualString(
                                            content=[
                                                'GTFS Built in Types of Frame',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfTariff(
                                                    id='gtfs:flat',
                                                    changed=XmlDateTime(2011, 1, 20, 0, 0, 0),
                                                    version='gtfs:1.5',
                                                    name=MultilingualString(
                                                        content=[
                                                            'GTFS Built in Types of Tariff - flat fare  ',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='gtfs:point_to_point',
                                                    changed=XmlDateTime(2011, 1, 20, 0, 0, 0),
                                                    version='gtfs:1.5',
                                                    name=MultilingualString(
                                                        content=[
                                                            'GTFS Built in Types of Tariff - fpoint to point',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='gtfs:zone_sequence',
                                                    changed=XmlDateTime(2011, 1, 20, 0, 0, 0),
                                                    version='gtfs:1.5',
                                                    name=MultilingualString(
                                                        content=[
                                                            'GTFS Built in Types of Tariff - zone sequence ',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_TARIFF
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
