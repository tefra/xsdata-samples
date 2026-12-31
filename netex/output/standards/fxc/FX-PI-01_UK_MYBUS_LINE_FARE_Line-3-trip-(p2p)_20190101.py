from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.all_modes_enumeration import AllModesEnumeration
from netex.models.branding import Branding
from netex.models.branding_ref import BrandingRef
from netex.models.charging_moment_enumeration import ChargingMomentEnumeration
from netex.models.charging_moment_ref import ChargingMomentRef
from netex.models.codespace import Codespace
from netex.models.codespace_ref import CodespaceRef
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.condition_summary import ConditionSummary
from netex.models.contact_structure import ContactStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_role_type_enumeration import DataRoleTypeEnumeration
from netex.models.data_source import DataSource
from netex.models.data_source_ref_structure import DataSourceRefStructure
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.distance_matrix_element import DistanceMatrixElement
from netex.models.distance_matrix_element_price import DistanceMatrixElementPrice
from netex.models.distance_matrix_element_ref import DistanceMatrixElementRef
from netex.models.distance_matrix_elements_rel_structure import DistanceMatrixElementsRelStructure
from netex.models.distribution_assignment import DistributionAssignment
from netex.models.distribution_assignments_rel_structure import DistributionAssignmentsRelStructure
from netex.models.distribution_channel_type_enumeration import DistributionChannelTypeEnumeration
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_frame import FareFrame
from netex.models.fare_frame_ref import FareFrameRef
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_structure_element import FareStructureElement
from netex.models.fare_structure_element_ref import FareStructureElementRef
from netex.models.fare_structure_element_refs_rel_structure import FareStructureElementRefsRelStructure
from netex.models.fare_structure_elements_rel_structure import FareStructureElementsRelStructure
from netex.models.fare_structure_type_enumeration import FareStructureTypeEnumeration
from netex.models.fare_table_specifics_structure import FareTableSpecificsStructure
from netex.models.fare_tables_in_frame_rel_structure import FareTablesInFrameRelStructure
from netex.models.fulfilment_method_ref import FulfilmentMethodRef
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.interchanging import Interchanging
from netex.models.layer_ref import LayerRef
from netex.models.line import Line
from netex.models.line_ref import LineRef
from netex.models.line_type_enumeration import LineTypeEnumeration
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.logical_operation_enumeration import LogicalOperationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.network_filter_by_value_structure import NetworkFilterByValueStructure
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.object_by_value_group_object_references import ObjectByValueGroupObjectReferences
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_ref_structure import OrganisationRefStructure
from netex.models.organisation_type_enumeration import OrganisationTypeEnumeration
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.payment_method_enumeration import PaymentMethodEnumeration
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.preassigned_fare_product_enumeration import PreassignedFareProductEnumeration
from netex.models.preassigned_fare_product_ref import PreassignedFareProductRef
from netex.models.priceable_object_refs_rel_structure import PriceableObjectRefsRelStructure
from netex.models.priceable_object_version_structure import FarePricesRelStructure
from netex.models.priceable_object_version_structure import FareTable
from netex.models.private_code import PrivateCode
from netex.models.private_codes import PrivateCodes
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.relative_operator_enumeration import RelativeOperatorEnumeration
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_sets_in_frame_rel_structure import ResponsibilitySetsInFrameRelStructure
from netex.models.round_trip import RoundTrip
from netex.models.round_trip_type_enumeration import RoundTripTypeEnumeration
from netex.models.sales_offer_package import SalesOfferPackage
from netex.models.sales_offer_package_element import SalesOfferPackageElement
from netex.models.sales_offer_package_elements_rel_structure import SalesOfferPackageElementsRelStructure
from netex.models.sales_offer_package_ref import SalesOfferPackageRef
from netex.models.sales_offer_packages_in_frame_rel_structure import SalesOfferPackagesInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.service_frame_ref import ServiceFrameRef
from netex.models.stakeholder_role_type_enumeration import StakeholderRoleTypeEnumeration
from netex.models.tariff import Tariff
from netex.models.tariff_basis_enumeration import TariffBasisEnumeration
from netex.models.tariff_ref import TariffRef
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.ticketing_service_facility_enumeration import TicketingServiceFacilityEnumeration
from netex.models.ticketing_service_facility_list import TicketingServiceFacilityList
from netex.models.topic_temporal_scope_group_selection_validity_conditions import TopicTemporalScopeGroupSelectionValidityConditions
from netex.models.topographic_place_ref import TopographicPlaceRef
from netex.models.topographic_place_view import TopographicPlaceView
from netex.models.transport_organisation_group_address import TransportOrganisationGroupAddress
from netex.models.type_of_access_right_assignment_ref import TypeOfAccessRightAssignmentRef
from netex.models.type_of_fare_product_ref import TypeOfFareProductRef
from netex.models.type_of_fare_structure_element_ref import TypeOfFareStructureElementRef
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.type_of_sales_offer_package_ref import TypeOfSalesOfferPackageRef
from netex.models.type_of_travel_document_ref import TypeOfTravelDocumentRef
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.usage_parameters_rel_structure import UsageParametersRelStructure
from netex.models.used_in_refs_rel_structure import UsedInRefsRelStructure
from netex.models.user_profile import UserProfile
from netex.models.user_profile_ref import UserProfileRef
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
    publication_timestamp=XmlDateTime(2019, 1, 1, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2019, 1, 1, 9, 30, 46, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        ),
        description=MultilingualString(
            content=[
                'Request for Mybus 1  tariff',
            ]
        ),
        topics=PublicationRequestStructure.Topics(
            network_frame_topic=[
                NetworkFrameTopicStructure(
                    choice=TopicTemporalScopeGroupSelectionValidityConditions(
                        validity_condition_dummy=[
                            AvailabilityCondition(
                                id='r1',
                                version='1.0',
                                from_date=XmlDateTime(2019, 1, 1, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                    type_of_frame_ref=TypeOfFrameRef(
                        value='',
                        ref='fxc:UK:DFT:TypeOfFrame_UK_PI_LINE_FARE_OFFER:FXCP',
                        version_ref='fxc:v1.0'
                    ),
                    choice_1=[
                        NetworkFilterByValueStructure(
                            layer_ref=LayerRef(
                                value='',
                                ref='fxc:fareNetwork_fareProducts_farePrices'
                            ),
                            object_references=ObjectByValueGroupObjectReferences(
                                choice=[
                                    OperatorRef(
                                        value='',
                                        version='1.0',
                                        ref='noc:MYBUS'
                                    ),
                                    LineRef(
                                        value='',
                                        ref='myb:Line_3'
                                    ),
                                ]
                            )
                        ),
                    ]
                ),
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P1M"),
    description=MultilingualString(
        content=[
            'Example  of simple point to point fares',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='epd:UK:myb:CompositeFrame_UK_PI_LINE_FARE_OFFER:Trip@Line_3',
                validity_conditions_or_valid_between=[
                    ValidBetween(
                        from_date=XmlDateTime(2019, 1, 1, 0, 0, 0),
                        to_date=XmlDateTime(2020, 12, 31, 12, 0, 0)
                    ),
                ],
                data_source_ref_attribute='myb:Mybus',
                version='1.0',
                responsibility_set_ref_attribute='myb:tariffs',
                name=MultilingualString(
                    content=[
                        'Mybus 1 0 - Fares Example',
                    ]
                ),
                description=MultilingualString(
                    content=[
                        'This is a basic example of point to point fares for e',
                    ]
                ),
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    ref='fxc:UK:DFT:TypeOfFrame_UK_PI_LINE_FARE_OFFER:FXCP',
                    version_ref='fxc:v1.0'
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        CodespaceRef(
                            value='',
                            ref='fxc_metadata'
                        ),
                        CodespaceRef(
                            value='',
                            ref='noc_data'
                        ),
                        CodespaceRef(
                            value='',
                            ref='naptStop_data'
                        ),
                        CodespaceRef(
                            value='',
                            ref='myb_data'
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='myb_data'
                    ),
                    default_data_source_ref=DataSourceRefStructure(
                        value='',
                        version='1.0',
                        ref='myb:Mybus'
                    ),
                    default_currency='GBP'
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceFrame(
                            id='epd:UK:myb:ServiceFrame_UK_PI_NETWORK:Line_3:myb',
                            data_source_ref_attribute='myb:Mybus',
                            version='1.0',
                            responsibility_set_ref_attribute='myb:tariffs',
                            name=MultilingualString(
                                content=[
                                    'Stops for Mybus Line  3',
                                ]
                            ),
                            description=MultilingualString(
                                content=[
                                    'This frame contains the stop and line definitions for the service. It could also be exchanged separately.',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='fxc:UK:DFT:TypeOfFrame_UK_PI_NETWORK:FXCP',
                                version_ref='fxc:v1.0'
                            ),
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    CodespaceRef(
                                        value='',
                                        ref='naptStop_data'
                                    ),
                                ]
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='epd:UK:MYBUS:ResourceFrame_UK_PI_COMMON:MYBUS:myb'
                                    ),
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='myb:Line_3',
                                        version='1.0',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='METR_1',
                                                    type_value='noc_data'
                                                ),
                                            ]
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Mybus 3',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Alpha - -Gamma',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='3'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='137122',
                                            version='1.0',
                                            ref='noc:MYBUS'
                                        ),
                                        line_type=LineTypeEnumeration.LOCAL,
                                        payment_methods=[
                                            PaymentMethodEnumeration.CASH,
                                        ]
                                    ),
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='naptStop:4400CY0037',
                                        version='naptStop:any',
                                        name=MultilingualString(
                                            content=[
                                                'Alpha',
                                            ]
                                        ),
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceView(
                                            topographic_place_ref=TopographicPlaceRef(
                                                value='',
                                                ref='nptgLocality:E0056633',
                                                version_ref='nptg:any'
                                            ),
                                            name=MultilingualString(
                                                content=[
                                                    'Barchester',
                                                ]
                                            ),
                                            qualifier_name=MultilingualString(
                                                content=[
                                                    'Barsetshire',
                                                ]
                                            )
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptStop:4400CY0038',
                                        version='naptStop:any',
                                        name=MultilingualString(
                                            content=[
                                                'Beta',
                                            ]
                                        ),
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                            value='',
                                            ref='nptgLocality:E0056633',
                                            version_ref='nptg:any'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptStop:4400CY0039',
                                        version='naptStop:any',
                                        name=MultilingualString(
                                            content=[
                                                'Gama',
                                            ]
                                        ),
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                            value='',
                                            ref='nptgLocality:E0056633',
                                            version_ref='nptg:any'
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='epd:UK:myb:FareFrame_UK_PI_FARE_PRODUCT:Trip@Line_3:myb',
                            data_source_ref_attribute='myb:Mybus',
                            version='1.0',
                            responsibility_set_ref_attribute='myb:tariffs',
                            name=MultilingualString(
                                content=[
                                    'Mybus 1',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='fxc:UK:DFT:TypeOfFrame_UK_PI_FARE_PRODUCT:FXCP',
                                version_ref='fxc:v1.0'
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ServiceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='epd:UK:myb:ServiceFrame_UK_PI_NETWORK:Line_3:myb'
                                    ),
                                ]
                            ),
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='myb:Tariff@single@Line_3',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    ValidBetween(
                                                        from_date=XmlDateTime(2017, 1, 1, 0, 0, 0, 0, 0),
                                                        to_date=XmlDateTime(2018, 1, 1, 0, 0, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Mybus 1 - Single  Fares',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Alpha - Gamma',
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='137122',
                                            version='1.0',
                                            ref='noc:MYBUS'
                                        ),
                                        line_ref_or_group_of_lines_ref=LineRef(
                                            value='',
                                            version='1.0',
                                            ref='myb:Line_3'
                                        ),
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='myb:Tariff@single@access',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'O/d pairs for Line 3',
                                                        ]
                                                    ),
                                                    type_of_fare_structure_element_ref=TypeOfFareStructureElementRef(
                                                        value='',
                                                        ref='fxc:access',
                                                        version_ref='fxc:v1.0'
                                                    ),
                                                    choice_1=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElement(
                                                                id='myb:4400CY0037+4400CY0038',
                                                                version='1.0',
                                                                choice=ScheduledStopPointRefStructure(
                                                                    value='Alpha',
                                                                    version='naptStop:any',
                                                                    ref='naptStop:4400CY0037'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='Beta',
                                                                    version='naptStop:any',
                                                                    ref='naptStop:4400CY0038'
                                                                )
                                                            ),
                                                            DistanceMatrixElement(
                                                                id='myb:4400CY0037+4400CY0039',
                                                                version='1.0',
                                                                choice=ScheduledStopPointRefStructure(
                                                                    value='Alpha',
                                                                    version='naptStop:any',
                                                                    ref='naptStop:4400CY0037'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='Gamma',
                                                                    version='naptStop:any',
                                                                    ref='naptStop:4400CY0039'
                                                                )
                                                            ),
                                                            DistanceMatrixElement(
                                                                id='myb:4400CY0038+4400CY0039',
                                                                version='1.0',
                                                                choice=ScheduledStopPointRefStructure(
                                                                    value='Beta',
                                                                    version='naptStop:any',
                                                                    ref='naptStop:4400CY0038'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='Gamma',
                                                                    version='naptStop:any',
                                                                    ref='naptStop:4400CY0039'
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myb:Tariff@single@access',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='fxc:can_access',
                                                            version_ref='fxc:v1.0'
                                                        ),
                                                        validity_parameter_assignment_type=RelativeOperatorEnumeration.EQ,
                                                        validity_parameters=ValidityParametersRelStructure(
                                                            choice=[
                                                                LineRef(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='myb:Line_3'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='myb:Tariff@single@eligibility',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'eligible user types',
                                                        ]
                                                    ),
                                                    type_of_fare_structure_element_ref=TypeOfFareStructureElementRef(
                                                        value='',
                                                        ref='fxc:eligibility',
                                                        version_ref='fxc:v1.0'
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myb:Tariff@single@eligibility',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='fxc:eligible',
                                                            version_ref='fxc:v1.0'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.XOR,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                UserProfile(
                                                                    id='myb:adult',
                                                                    version='1.0',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Adult',
                                                                        ]
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='myb:Tariff@single@conditions_of_travel',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'COnditions on travel',
                                                        ]
                                                    ),
                                                    type_of_fare_structure_element_ref=TypeOfFareStructureElementRef(
                                                        value='',
                                                        ref='fxc:travel_conditions',
                                                        version_ref='fxc:v1.0'
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myb:Tariff@single@travel_conditions',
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
                                                                RoundTrip(
                                                                    id='myb:Trip@travel@condition@direction',
                                                                    version='1.0',
                                                                    trip_type=RoundTripTypeEnumeration.SINGLE
                                                                ),
                                                                Interchanging(
                                                                    id='myb:Trip@single@NoTransfers',
                                                                    version='1.0',
                                                                    maximum_number_of_interchanges=0
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_products=FareProductsInFrameRelStructure(
                                fare_product_dummy=[
                                    PreassignedFareProduct(
                                        id='myb:Trip@single',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                ' Single Ticket',
                                            ]
                                        ),
                                        charging_moment_ref=ChargingMomentRef(
                                            value='',
                                            ref='fxc:prepayment',
                                            version_ref='fxc:v1.0'
                                        ),
                                        charging_moment_type=ChargingMomentEnumeration.BEFORE_TRAVEL,
                                        type_of_fare_product_ref_or_types_of_fare_product=TypeOfFareProductRef(
                                            value='',
                                            ref='fxc:standard_product@trip@single',
                                            version_ref='fxc:v1.0'
                                        ),
                                        organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=OperatorRef(
                                            value='137122',
                                            version='1.0',
                                            ref='noc:MYBUS'
                                        ),
                                        condition_summary=ConditionSummary(
                                            fare_structure_type=FareStructureTypeEnumeration.POINT_TO_POINT_FARE,
                                            tariff_basis=TariffBasisEnumeration.POINT_TO_POINT,
                                            is_personal=False,
                                            is_refundable=True,
                                            has_discounted_fares=True
                                        ),
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='myb:Trip@single@travel',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Single  ride',
                                                        ]
                                                    ),
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myb:Tariff@single@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myb:Tariff@single@eligibility'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myb:Tariff@single@conditions_of_travel'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='myb:Trip@single',
                                                    version='1.0',
                                                    order=1,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myb:Trip@single@travel'
                                                    )
                                                ),
                                            ]
                                        ),
                                        product_type=PreassignedFareProductEnumeration.SINGLE_TRIP
                                    ),
                                ]
                            ),
                            sales_offer_packages=SalesOfferPackagesInFrameRelStructure(
                                sales_offer_package=[
                                    SalesOfferPackage(
                                        id='myb:Trip@single-SOP@p-ticket',
                                        version='1.0',
                                        branding_ref=BrandingRef(
                                            value='',
                                            version='1.0',
                                            ref='myb:Mybus@brand'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Mybus Cash',
                                            ]
                                        ),
                                        type_of_sales_offer_package_ref=TypeOfSalesOfferPackageRef(
                                            value='',
                                            ref='fxc:standard_product@operator',
                                            version_ref='fxc:v1.0'
                                        ),
                                        distribution_assignments=DistributionAssignmentsRelStructure(
                                            distribution_assignment_ref_or_distribution_assignment=[
                                                DistributionAssignment(
                                                    id='myb:Trip@single-SOP@p-ticket@onBoard',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Onboard',
                                                        ]
                                                    ),
                                                    order=2,
                                                    distribution_channel_type=DistributionChannelTypeEnumeration.ON_BOARD,
                                                    ticketing_service_facility_list=TicketingServiceFacilityList(
                                                        value=[
                                                            TicketingServiceFacilityEnumeration.PURCHASE,
                                                        ]
                                                    ),
                                                    payment_methods=[
                                                        PaymentMethodEnumeration.CASH_AND_CARD,
                                                    ],
                                                    fulfilment_method_ref=FulfilmentMethodRef(
                                                        value='',
                                                        ref='fxc:collect_on_board',
                                                        version_ref='fxc:v1.0'
                                                    )
                                                ),
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='myb:Trip@single-SOP@p-ticket',
                                                    version='1.0',
                                                    type_of_travel_document_ref=TypeOfTravelDocumentRef(
                                                        value='',
                                                        ref='fxc:printed_ticket',
                                                        version_ref='fxc:v1.0'
                                                    ),
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myb:Trip@single'
                                                    ),
                                                    order=1
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='epd:UK:myb:FareFrame_UK_PI_FARE_PRICE:Trip@Line_3:myb',
                            data_source_ref_attribute='myb:Mybus',
                            version='1.0',
                            responsibility_set_ref_attribute='myb:tariffs',
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='fxc:UK:DFT:TypeOfFrame_UK_PI_FARE_PRICE:FXCP',
                                version_ref='fxc:v1.0'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_currency='GBP'
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    FareFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='epd:UK:myb:FareFrame_UK_PI_FARE_PRODUCT:Trip@Line_3:myb'
                                    ),
                                ]
                            ),
                            fare_tables=FareTablesInFrameRelStructure(
                                fare_table_dummy=[
                                    FareTable(
                                        id='myb:Trip@single-SOP@p-ticket@Line_3@adult',
                                        version='1.0',
                                        description=MultilingualString(
                                            content=[
                                                'Adult Single Fares - Organised as a fare triangle',
                                            ]
                                        ),
                                        prices_for=PriceableObjectRefsRelStructure(
                                            choice=[
                                                PreassignedFareProductRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='myb:Trip@single'
                                                ),
                                                SalesOfferPackageRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='myb:Trip@single-SOP@p-ticket'
                                                ),
                                                UserProfileRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='myb:adult'
                                                ),
                                            ]
                                        ),
                                        used_in=UsedInRefsRelStructure(
                                            choice=[
                                                TariffRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='myb:Tariff@single@Line_3'
                                                ),
                                            ]
                                        ),
                                        specifics=FareTableSpecificsStructure(
                                            line_ref=LineRef(
                                                value='',
                                                version='1.0',
                                                ref='myb:Line_3'
                                            ),
                                            type_of_travel_document_ref=TypeOfTravelDocumentRef(
                                                value='',
                                                ref='fxc:printed_ticket',
                                                version_ref='fxc:v1.0'
                                            )
                                        ),
                                        prices=FarePricesRelStructure(
                                            fare_price_ref_or_cell_ref_dummy_or_fare_price_dummy=[
                                                DistanceMatrixElementPrice(
                                                    id='myb:Trip@single-SOP@p-ticket@Line_3@adult@4400CY0037+4400CY0038',
                                                    version='1.0',
                                                    amount=Decimal('1.60'),
                                                    distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myb:4400CY0037+4400CY0038'
                                                    )
                                                ),
                                                DistanceMatrixElementPrice(
                                                    id='myb:Trip@single-SOP@p-ticket@Line_3@adult@4400CY0037+4400CY0039',
                                                    version='1.0',
                                                    amount=Decimal('2.40'),
                                                    distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myb:4400CY0037+4400CY0039'
                                                    )
                                                ),
                                                DistanceMatrixElementPrice(
                                                    id='myb:Trip@single-SOP@p-ticket@Line_3@adult@4400CY0038+4400CY0039',
                                                    version='1.0',
                                                    amount=Decimal('1.80'),
                                                    distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myb:4400CY0038+4400CY0039'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='epd:UK:MYBUS:ResourceFrame_UK_PI_COMMON:MYBUS:myb',
                            data_source_ref_attribute='myb:Mybus',
                            version='1.0',
                            responsibility_set_ref_attribute='myb:network_data',
                            name=MultilingualString(
                                content=[
                                    'Mybus Operator specific  common resources',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='fxc:UK:DFT:TypeOfFrame_UK_PI_COMMON:FXCP',
                                version_ref='fxc:v1.0'
                            ),
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='myb_data',
                                        xmlns='myb',
                                        xmlns_url='http://www.Mybus.co.uk/',
                                        description=MultilingualString(
                                            content=[
                                                'Mybus data',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='myb:Mybus',
                                        version='1.0',
                                        email='feedback@Mybus.co.uk'
                                    ),
                                    DataSource(
                                        id='fxc:dft',
                                        version='fxc:v1.0'
                                    ),
                                ]
                            ),
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='myb:tariffs',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Operator Tariffs',
                                            ]
                                        ),
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='myb:tariff_data@creates',
                                                    version='1.0',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.CREATES,
                                                    ],
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.FARE_MANAGEMENT,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='Mybus',
                                                        version='1.0',
                                                        ref='noc:MYBUS'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    ValueSet(
                                        id='myb:Branding',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Operator Branding',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                Branding(
                                                    id='myb:Mybus@brand',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Mybus',
                                                        ]
                                                    ),
                                                    url='https://www.Mybus.co.uk/static/images/colorways/Mybus/logo.png'
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.BRANDING
                                    ),
                                ]
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='noc:MYBUS',
                                        version='1.0',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='nocn:987122',
                                                    type_value='nocn'
                                                ),
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='MYBU'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Mybus',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Mybus',
                                            ]
                                        ),
                                        trading_name=MultilingualString(
                                            content=[
                                                'Mybus Ltd',
                                            ]
                                        ),
                                        contact_details=ContactStructure(
                                            phone='01283 449191'
                                        ),
                                        organisation_type=[
                                            OrganisationTypeEnumeration.OPERATOR,
                                        ],
                                        address=TransportOrganisationGroupAddress(
                                            street=MultilingualString(
                                                content=[
                                                    'The Close',
                                                ]
                                            ),
                                            town=MultilingualString(
                                                content=[
                                                    'Barchester',
                                                ]
                                            ),
                                            post_code='BT10 9XA',
                                            postal_region='Barsetshire'
                                        ),
                                        primary_mode=AllModesEnumeration.BUS
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            ),
            ResourceFrame(
                id='fxc:UK:DFT:TypeOfFrame_UK_PI_METADATA:FXCP:fxc',
                data_source_ref_attribute='fxc:dft',
                version='fxc:v1.0',
                responsibility_set_ref_attribute='fxc:FXC_metadata',
                name=MultilingualString(
                    content=[
                        'UK FXCP COdepaces only',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='naptStop_data',
                            xmlns='naptStop',
                            xmlns_url='http://www.naptan.org.uk/stops',
                            description=MultilingualString(
                                content=[
                                    'UK National Public Transport Access Nodes: Stops.',
                                ]
                            )
                        ),
                        Codespace(
                            id='fxc_metadata',
                            xmlns='fxc',
                            xmlns_url='netex.org.uk/fxc',
                            description=MultilingualString(
                                content=[
                                    'UK FareXChange Profile metadata',
                                ]
                            )
                        ),
                        Codespace(
                            id='noc_data',
                            xmlns='noc',
                            xmlns_url='http://www.traveline.co.uk/noc',
                            description=MultilingualString(
                                content=[
                                    'UK national operator codes',
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    ),
    version='1.1'
)
