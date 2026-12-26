from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.authority import Authority
from netex.models.authority_ref import AuthorityRef
from netex.models.charging_moment import ChargingMoment
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.distance_matrix_element import DistanceMatrixElement
from netex.models.distance_matrix_element_price import DistanceMatrixElementPrice
from netex.models.distance_matrix_element_ref import DistanceMatrixElementRef
from netex.models.distance_matrix_elements_rel_structure import DistanceMatrixElementsRelStructure
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_frame import FareFrame
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_structure_element import FareStructureElement
from netex.models.fare_structure_element_ref import FareStructureElementRef
from netex.models.fare_structure_element_refs_rel_structure import FareStructureElementRefsRelStructure
from netex.models.fare_structure_elements_rel_structure import FareStructureElementsRelStructure
from netex.models.fare_table_ref import FareTableRef
from netex.models.fare_tables_in_frame_rel_structure import FareTablesInFrameRelStructure
from netex.models.frequency_of_use import FrequencyOfUse
from netex.models.frequency_of_use_type_enumeration import FrequencyOfUseTypeEnumeration
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.interchanging import Interchanging
from netex.models.logical_operation_enumeration import LogicalOperationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.preassigned_fare_product_ref import PreassignedFareProductRef
from netex.models.priceable_object_refs_rel_structure import PriceableObjectRefsRelStructure
from netex.models.priceable_object_version_structure import CellsRelStructure
from netex.models.priceable_object_version_structure import FareTable
from netex.models.priceable_object_version_structure import FareTablesRelStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.purchase_moment_enumeration import PurchaseMomentEnumeration
from netex.models.purchase_window import PurchaseWindow
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.service_frame_ref import ServiceFrameRef
from netex.models.tariff import Tariff
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.type_of_access_right_assignment_ref import TypeOfAccessRightAssignmentRef
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.type_of_tariff import TypeOfTariff
from netex.models.type_of_tariff_ref import TypeOfTariffRef
from netex.models.types_of_frame_rel_structure import TypeOfFrame
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.usage_parameters_rel_structure import UsageParametersRelStructure
from netex.models.validable_element import ValidableElement
from netex.models.validable_element_ref import ValidableElementRef
from netex.models.validable_elements_rel_structure import ValidableElementsRelStructure
from netex.models.validity_parameters_rel_structure import ValidityParametersRelStructure
from netex.models.value_set import ValueSet
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.version_frame_refs_rel_structure import VersionFrameRefsRelStructure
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
            'Example6  of GTFS Agency Fare  data',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='mygtfsxm:CompositeFrame:DTA',
                version='1',
                name=MultilingualString(
                    content=[
                        'GTFS Example 7 : Zonal  fare  structure',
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
                                    'Demo AGency',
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
                        ResourceFrame(
                            id='mygtfsxm:DTA@agency',
                            version='1.0',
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
                        ServiceFrame(
                            id='mygtfsxm:DTA@network',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'Stop points - these could be external references but are declared explicitly here for  clarity ',
                                ]
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='mygtfsxm:DTA@agency'
                                    ),
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='mygtfsxm:S1',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Stop S1',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='mygtfsxm:S2',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Stop S2',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='mygtfsxm:S3',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Stop S3',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='mygtfsxm:S4',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Stop S4',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='mygtfsxm:S5',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Stop S5',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='mygtfsxm:S6',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Stop S6',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='mygtfsxm:S7',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Stop S7',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='mygtfsxm:S8',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Stop S8',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='mygtfsxm:S9',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Stop S9',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='mygtfsxm:S10',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Stop S10',
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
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
                            version='1.0',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ServiceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='mygtfsxm:DTA@network'
                                    ),
                                ]
                            ),
                            transport_organisation_ref=AuthorityRef(
                                value='',
                                ref='mygtfsxm:Authority:DTA'
                            ),
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='mygtfsxm:BOILERPLATE_P2P',
                                        version='any',
                                        type_of_tariff_ref=TypeOfTariffRef(
                                            value='',
                                            version='gtfs:1.5',
                                            ref='gtfs:point_to_point'
                                        ),
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='myfares:BOILERPLATE_P2P@access',
                                                    version='1.0',
                                                    choice_1=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='mygtfsxm:S1_to_S2'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='mygtfsxm:S1_to_S3'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='mygtfsxm:S1_to_S4'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='mygtfsxm:S1_to_S10'
                                                            ),
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:BOILERPLATE_P2P@access',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='fxc:can_access',
                                                            version_ref='fxc:v1.0'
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
                                                                    ref='mygtfsxm:Authority:DTA'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='myfares:BOILERPLATE_P2P@conditions_of_travel',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Conditions of travel',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:BOILERPLATE_P2P@conditions_of_travel',
                                                        version='1.0',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Conditions of travel',
                                                            ]
                                                        ),
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='fxc:condition_of_use',
                                                            version_ref='fxc:v1.0'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                FrequencyOfUse(
                                                                    id='mygtfsxm:BOILERPLATE_P2P@oneTrip',
                                                                    version='any',
                                                                    frequency_of_use_type=FrequencyOfUseTypeEnumeration.SINGLE,
                                                                    maximal_frequency=1
                                                                ),
                                                                Interchanging(
                                                                    id='mygtfsxm:BOILERPLATE_P2P@interchanging',
                                                                    version='any',
                                                                    can_interchange=True
                                                                ),
                                                                PurchaseWindow(
                                                                    id='mygtfsxm:BOILERPLATE_P2P@purchase',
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
                                        distance_matrix_elements=DistanceMatrixElementsRelStructure(
                                            distance_matrix_element_ref_or_distance_matrix_element=[
                                                DistanceMatrixElement(
                                                    id='mygtfsxm:S1_to_S2',
                                                    version='any',
                                                    choice=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:S1'
                                                    ),
                                                    choice_1=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:S2'
                                                    )
                                                ),
                                                DistanceMatrixElement(
                                                    id='mygtfsxm:S1_to_S3',
                                                    version='any',
                                                    choice=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:S1'
                                                    ),
                                                    choice_1=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:S3'
                                                    )
                                                ),
                                                DistanceMatrixElement(
                                                    id='mygtfsxm:S1_to_S4',
                                                    version='any',
                                                    choice=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:S1'
                                                    ),
                                                    choice_1=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:S4'
                                                    )
                                                ),
                                                DistanceMatrixElement(
                                                    id='mygtfsxm:S1_to_S10',
                                                    version='any',
                                                    choice=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:S1'
                                                    ),
                                                    choice_1=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:S10'
                                                    )
                                                ),
                                            ]
                                        ),
                                        fare_tables=FareTablesRelStructure(
                                            fare_table_ref_or_fare_table_dummy=[
                                                FareTableRef(
                                                    value='',
                                                    version='any',
                                                    ref='mygtfsxm:BOILERPLATE_P2P'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_products=FareProductsInFrameRelStructure(
                                fare_product_dummy=[
                                    PreassignedFareProduct(
                                        id='mygtfsxm:BOILERPLATE_P2P',
                                        version='any',
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='mygtfsxm:trip',
                                                    version='any',
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:BOILERPLATE_P2P@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:BOILERPLATE_P2P@conditions_of_travel'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='mygtfsxm:BOILERPLATE_P2P',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'A trip on the network',
                                                        ]
                                                    ),
                                                    order=1,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:trip'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_tables=FareTablesInFrameRelStructure(
                                fare_table_dummy=[
                                    FareTable(
                                        id='mygtfsxm:BOILERPLATE_P2P',
                                        version='any',
                                        prices_for=PriceableObjectRefsRelStructure(
                                            choice=[
                                                PreassignedFareProductRef(
                                                    value='',
                                                    version='any',
                                                    ref='mygtfsxm:BOILERPLATE_P2P'
                                                ),
                                            ]
                                        ),
                                        cells=CellsRelStructure(
                                            choice=[
                                                DistanceMatrixElementPrice(
                                                    id='mygtfsxm:S1_to_S2',
                                                    version='any',
                                                    amount=Decimal('1.75'),
                                                    currency='USD',
                                                    distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:S1_to_S2'
                                                    )
                                                ),
                                                DistanceMatrixElementPrice(
                                                    id='mygtfsxm:S1_to_S3',
                                                    version='any',
                                                    amount=Decimal('3.25'),
                                                    currency='USD',
                                                    distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:S1_to_S3'
                                                    )
                                                ),
                                                DistanceMatrixElementPrice(
                                                    id='mygtfsxm:S1_to_S4',
                                                    version='any',
                                                    amount=Decimal('5.65'),
                                                    currency='USD',
                                                    distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:S1_to_S4'
                                                    )
                                                ),
                                                DistanceMatrixElementPrice(
                                                    id='mygtfsxm:S1_to_S10',
                                                    version='any',
                                                    amount=Decimal('4.55'),
                                                    currency='USD',
                                                    distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:S1_to_S10'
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
)
