from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.class_of_use import ClassOfUse
from netex.models.class_of_use_ref import ClassOfUseRef
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.discounting_rule import DiscountingRule
from netex.models.discounting_rule_ref import DiscountingRuleRef
from netex.models.distance_matrix_element import DistanceMatrixElement
from netex.models.distance_matrix_element_price import DistanceMatrixElementPrice
from netex.models.distance_matrix_element_price_ref import DistanceMatrixElementPriceRef
from netex.models.distance_matrix_element_prices_rel_structure import DistanceMatrixElementPricesRelStructure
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
from netex.models.fare_price_frame import FarePriceFrame
from netex.models.fare_prices_in_frame_rel_structure import FarePricesInFrameRelStructure
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_structure_element import FareStructureElement
from netex.models.fare_structure_element_ref import FareStructureElementRef
from netex.models.fare_structure_element_refs_rel_structure import FareStructureElementRefsRelStructure
from netex.models.fare_structure_elements_rel_structure import FareStructureElementsRelStructure
from netex.models.fare_table_ref import FareTableRef
from netex.models.fare_table_specifics_structure import FareTableSpecificsStructure
from netex.models.fare_tables_in_frame_rel_structure import FareTablesInFrameRelStructure
from netex.models.frequency_of_use import FrequencyOfUse
from netex.models.frequency_of_use_type_enumeration import FrequencyOfUseTypeEnumeration
from netex.models.fulfilment_method_ref import FulfilmentMethodRef
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.group_of_lines import GroupOfLines
from netex.models.group_of_lines_ref import GroupOfLinesRef
from netex.models.groups_of_lines_in_frame_rel_structure import GroupsOfLinesInFrameRelStructure
from netex.models.interchanging import Interchanging
from netex.models.line import Line
from netex.models.line_ref import LineRef
from netex.models.line_refs_rel_structure import LineRefsRelStructure
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.location_structure_2 import LocationStructure2
from netex.models.logical_operation_enumeration import LogicalOperationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.payment_method_enumeration import PaymentMethodEnumeration
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.preassigned_fare_product_ref import PreassignedFareProductRef
from netex.models.price_group_ref import PriceGroupRef
from netex.models.priceable_object_refs_rel_structure import PriceableObjectRefsRelStructure
from netex.models.priceable_object_version_structure import CellsRelStructure
from netex.models.priceable_object_version_structure import FarePricesRelStructure
from netex.models.priceable_object_version_structure import FareTable
from netex.models.priceable_object_version_structure import FareTablesRelStructure
from netex.models.priceable_object_version_structure import PriceGroup
from netex.models.priceable_object_version_structure import PriceGroupsRelStructure
from netex.models.pricing_parameter_set import PricingParameterSet
from netex.models.pricing_rules_rel_structure import PricingRulesRelStructure
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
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
from netex.models.tariff import Tariff
from netex.models.tariff_ref import TariffRef
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.ticketing_service_facility_enumeration import TicketingServiceFacilityEnumeration
from netex.models.ticketing_service_facility_list import TicketingServiceFacilityList
from netex.models.topic_temporal_scope_group_selection_validity_conditions import TopicTemporalScopeGroupSelectionValidityConditions
from netex.models.type_of_access_right_assignment import TypeOfAccessRightAssignment
from netex.models.type_of_access_right_assignment_ref import TypeOfAccessRightAssignmentRef
from netex.models.type_of_concession import TypeOfConcession
from netex.models.type_of_concession_ref import TypeOfConcessionRef
from netex.models.type_of_fare_product import TypeOfFareProduct
from netex.models.type_of_fare_product_ref import TypeOfFareProductRef
from netex.models.type_of_tariff import TypeOfTariff
from netex.models.type_of_tariff_ref import TypeOfTariffRef
from netex.models.type_of_travel_document import TypeOfTravelDocument
from netex.models.type_of_travel_document_ref import TypeOfTravelDocumentRef
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.usage_parameter_price import UsageParameterPrice
from netex.models.usage_parameter_refs_rel_structure import UsageParameterRefsRelStructure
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
    publication_timestamp=XmlDateTime(2010, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2010, 12, 17, 9, 30, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        ),
        topics=PublicationRequestStructure.Topics(
            network_frame_topic=[
                NetworkFrameTopicStructure(
                    choice=TopicTemporalScopeGroupSelectionValidityConditions(
                        validity_condition_dummy=[
                            AvailabilityCondition(
                                id='hde:range',
                                version='any',
                                from_date=XmlDateTime(2011, 1, 1, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                    choice_1=[
                        FareFrameRef(
                            value='REQUEST',
                            ref='myfares:FF01'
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
                id='myfares:DTA@Line24',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            ValidBetween(
                                from_date=XmlDateTime(2011, 1, 1, 0, 0, 0, 0, 0),
                                to_date=XmlDateTime(2011, 7, 1, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                ],
                version='1',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='mybus',
                            xmlns='mybus',
                            xmlns_url='http://www.mybuses.eu/stuff',
                            description=MultilingualString(
                                content=[
                                    'My buses',
                                ]
                            )
                        ),
                        Codespace(
                            id='myfares',
                            xmlns='myfares',
                            xmlns_url='http://www.myfares.com/fares',
                            description=MultilingualString(
                                content=[
                                    'Fare data',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='myfares'
                    ),
                    default_currency='EUR'
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceFrame(
                            id='mybus:DTA@Line24@network',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'Stops for Winter timetable for route 24 ',
                                ]
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='mybus:DTA@Common_resources'
                                    ),
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='mybus:LN_24',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Line 24 Alpha to Charley',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='24'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='mybus:DTA'
                                        )
                                    ),
                                ]
                            ),
                            groups_of_lines=GroupsOfLinesInFrameRelStructure(
                                group_of_lines=[
                                    GroupOfLines(
                                        id='mybus:my_lines',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Express routes',
                                            ]
                                        ),
                                        members=LineRefsRelStructure(
                                            line_ref=[
                                                LineRef(
                                                    value='',
                                                    version='any',
                                                    ref='mybus:LN_24'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='mybus:SSP_001',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Alpha & Castle',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.0000'),
                                            latitude=Decimal('0.1000')
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Alpha',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='ALPH'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bravo Street',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.2000'),
                                            latitude=Decimal('0.2000')
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Bravo',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='BRAV'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_077',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Charley Crescent',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.3000'),
                                            latitude=Decimal('0.3000')
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Charley',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='CHAS'
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='myfares:DTA@Line24@products',
                            version='1.0',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ServiceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='mybus:DTA@Line24@network'
                                    ),
                                ]
                            ),
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='myfares:PointToPoint_01',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Point to Point   Tariff',
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='mybus:DTA'
                                        ),
                                        type_of_tariff_ref=TypeOfTariffRef(
                                            value='',
                                            version='ntx:v1.0',
                                            ref='ntx:point_to_point'
                                        ),
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='myfares:PointToPoint_01@access',
                                                    version='1.0',
                                                    choice_1=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:SSP_001+SSP_002'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:SSP_001+SSP_077'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:SSP_002+SSP_077'
                                                            ),
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:PointToPoint_01@access',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='ntx:v1.0',
                                                            ref='ntx:can_access'
                                                        ),
                                                        validity_parameter_grouping_type=LogicalOperationEnumeration.XOR,
                                                        validity_parameters=ValidityParametersRelStructure(
                                                            choice=[
                                                                GroupOfLinesRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mybus:my_lines'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='myfares:PointToPoint_01@eligibility',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Eligible user types',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:PointToPoint_01@eligibility',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='ntx:v1.0',
                                                            ref='ntx:eligible'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.XOR,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                UserProfile(
                                                                    id='myfares:adult',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Child Fare',
                                                                        ]
                                                                    ),
                                                                    type_of_concession_ref=TypeOfConcessionRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='myfares:adult'
                                                                    ),
                                                                    maximum_age=16
                                                                ),
                                                                UserProfile(
                                                                    id='myfares:child',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Child Fare',
                                                                        ]
                                                                    ),
                                                                    type_of_concession_ref=TypeOfConcessionRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='myfares:child'
                                                                    ),
                                                                    maximum_age=16
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='myfares:PointToPoint_01@classes_of_use',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Available classes of use',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:PointToPoint_01@classes_of_use',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='ntx:v1.0',
                                                            ref='ntx:can_access'
                                                        ),
                                                        validity_parameter_grouping_type=LogicalOperationEnumeration.XOR,
                                                        validity_parameters=ValidityParametersRelStructure(
                                                            choice=[
                                                                ClassOfUseRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='myfares:standard'
                                                                ),
                                                                ClassOfUseRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='myfares:first'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='myfares:PointToPoint_01@conditions_of_travel',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Conditions of travel',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:PointToPoint_01@conditions_of_travel',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='ntx:v1.0',
                                                            ref='ntx:condition_of_use'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                RoundTrip(
                                                                    id='myfares:PointToPoint_01@conditions_of_travel@trip',
                                                                    version='1.0',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Single Trip',
                                                                        ]
                                                                    ),
                                                                    trip_type=RoundTripTypeEnumeration.SINGLE
                                                                ),
                                                                FrequencyOfUse(
                                                                    id='myfares:PointToPoint_01@conditions_of_travel@frequency',
                                                                    version='1.0',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'One trip no transfers',
                                                                        ]
                                                                    ),
                                                                    frequency_of_use_type=FrequencyOfUseTypeEnumeration.SINGLE,
                                                                    maximal_frequency=1
                                                                ),
                                                                Interchanging(
                                                                    id='myfares:PointToPoint_01@conditions_of_travel@interchanging',
                                                                    version='1.0',
                                                                    from_mode=AllPublicTransportModesEnumeration.BUS,
                                                                    to_mode=AllPublicTransportModesEnumeration.BUS,
                                                                    maximum_number_of_interchanges=0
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
                                                    id='myfares:SSP_001+SSP_002',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'A to B',
                                                        ]
                                                    ),
                                                    choice=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001'
                                                    ),
                                                    choice_1=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002'
                                                    ),
                                                    prices=DistanceMatrixElementPricesRelStructure(
                                                        distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                            DistanceMatrixElementPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@p-ticket@SSP_001+SSP_002@standard'
                                                            ),
                                                            DistanceMatrixElementPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@p-ticket@SSP_001+SSP_002@first'
                                                            ),
                                                            DistanceMatrixElementPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@m-ticket@SSP_001+SSP_002@standard'
                                                            ),
                                                            DistanceMatrixElementPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@m-ticket@SSP_001+SSP_002@first'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                DistanceMatrixElement(
                                                    id='myfares:SSP_001+SSP_077',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'A to C',
                                                        ]
                                                    ),
                                                    choice=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001'
                                                    ),
                                                    choice_1=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_077'
                                                    ),
                                                    prices=DistanceMatrixElementPricesRelStructure(
                                                        distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                            DistanceMatrixElementPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@p-ticket@SSP_001+SSP_077@standard'
                                                            ),
                                                            DistanceMatrixElementPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@p-ticket@SSP_001+SSP_077@first'
                                                            ),
                                                            DistanceMatrixElementPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@m-ticket@SSP_001+SSP_077@standard'
                                                            ),
                                                            DistanceMatrixElementPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@m-ticket@SSP_001+SSP_077@first'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                DistanceMatrixElement(
                                                    id='myfares:SSP_002+SSP_077',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'B to C',
                                                        ]
                                                    ),
                                                    choice=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002'
                                                    ),
                                                    choice_1=ScheduledStopPointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_077'
                                                    ),
                                                    prices=DistanceMatrixElementPricesRelStructure(
                                                        distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                            DistanceMatrixElementPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@p-ticket@SSP_002+SSP_077@standard'
                                                            ),
                                                            DistanceMatrixElementPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@p-ticket@SSP_002+SSP_077@first'
                                                            ),
                                                            DistanceMatrixElementPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@m-ticket@SSP_002+SSP_077@standard'
                                                            ),
                                                            DistanceMatrixElementPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@m-ticket@SSP_002+SSP_077@first'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        price_groups=PriceGroupsRelStructure(
                                            price_group_ref_or_price_group=[
                                                PriceGroupRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='myfares:Line24@discounts'
                                                ),
                                            ]
                                        ),
                                        fare_tables=FareTablesRelStructure(
                                            fare_table_ref_or_fare_table_dummy=[
                                                FareTableRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='myfares:Line24'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_products=FareProductsInFrameRelStructure(
                                fare_product_dummy=[
                                    PreassignedFareProduct(
                                        id='myfares:Trip',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Standard Point To Point Trip  fare   ',
                                            ]
                                        ),
                                        type_of_fare_product_ref_or_types_of_fare_product=TypeOfFareProductRef(
                                            value='',
                                            version='ntx:v1.0',
                                            ref='ntx:trip'
                                        ),
                                        organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='mybus:DTA'
                                        ),
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='myfares:Trip@travel',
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
                                                                ref='myfares:PointToPoint_01@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@eligibility'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@classes_of_use'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:PointToPoint_01@conditions_of_travel'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='myfares:Trip',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'First ride',
                                                        ]
                                                    ),
                                                    is_first_in_sequence=True,
                                                    is_last_in_sequence=True,
                                                    order=1,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Trip@travel'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            sales_offer_packages=SalesOfferPackagesInFrameRelStructure(
                                sales_offer_package=[
                                    SalesOfferPackage(
                                        id='myfares:Trip-SOP@p-ticket',
                                        version='1.0',
                                        name=MultilingualString(

                                        ),
                                        distribution_assignments=DistributionAssignmentsRelStructure(
                                            distribution_assignment_ref_or_distribution_assignment=[
                                                DistributionAssignment(
                                                    id='myfares:Trip-SOP@p-ticket@atStop',
                                                    version='10',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Onboard',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Pay for ticket onboard',
                                                        ]
                                                    ),
                                                    order=1,
                                                    distribution_channel_type=DistributionChannelTypeEnumeration.AT_STOP,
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
                                                        ref='ntx:collect_on_board',
                                                        version_ref='ntx:v1.0'
                                                    )
                                                ),
                                                DistributionAssignment(
                                                    id='myfares:Trip-SOP@p-ticket@onBoard',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Onboard',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Pay for ticket onboard',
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
                                                        ref='ntx:collect_on_board',
                                                        version_ref='ntx:v1.0'
                                                    )
                                                ),
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='myfares:Trip-SOP@p-ticket',
                                                    version='1.0',
                                                    type_of_travel_document_ref=TypeOfTravelDocumentRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:printed_ticket'
                                                    ),
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Trip'
                                                    ),
                                                    order=1
                                                ),
                                            ]
                                        )
                                    ),
                                    SalesOfferPackage(
                                        id='myfares:Trip-SOP@m-ticket',
                                        version='1.0',
                                        name=MultilingualString(

                                        ),
                                        distribution_assignments=DistributionAssignmentsRelStructure(
                                            distribution_assignment_ref_or_distribution_assignment=[
                                                DistributionAssignment(
                                                    id='myfares:Trip-SOP@m-ticket@online',
                                                    version='10',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Online',
                                                        ]
                                                    ),
                                                    order=1,
                                                    distribution_channel_type=DistributionChannelTypeEnumeration.MOBILE_DEVICE,
                                                    payment_methods=[
                                                        PaymentMethodEnumeration.CARDS_ONLY,
                                                    ],
                                                    fulfilment_method_ref=FulfilmentMethodRef(
                                                        value='',
                                                        ref='ntx:mobile_app',
                                                        version_ref='ntx:v1.0'
                                                    )
                                                ),
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='myfares:Trip-SOP@m-ticket',
                                                    version='1.0',
                                                    type_of_travel_document_ref=TypeOfTravelDocumentRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:mobile_app'
                                                    ),
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Trip'
                                                    ),
                                                    order=1
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        FarePriceFrame(
                            id='myfares:DTA@Line24@prices',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'Prices for Line 24',
                                ]
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    FareFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='myfares:DTA@Line24@products'
                                    ),
                                ]
                            ),
                            pricing_parameter_set=PricingParameterSet(
                                id='myfares:Line24',
                                version='1.0',
                                pricing_rules=PricingRulesRelStructure(
                                    pricing_rule_dummy=[
                                        DiscountingRule(
                                            id='myfares:0%',
                                            version='1.0',
                                            discount_as_percentage=Decimal(0)
                                        ),
                                        DiscountingRule(
                                            id='myfares:50%',
                                            version='1.0',
                                            discount_as_percentage=Decimal(50)
                                        ),
                                    ]
                                )
                            ),
                            price_groups=FarePricesInFrameRelStructure(
                                price_group=[
                                    PriceGroup(
                                        id='myfares:Line24@discounts',
                                        version='1.0',
                                        members=FarePricesRelStructure(
                                            fare_price_ref_or_cell_ref_dummy_or_fare_price_dummy=[
                                                UsageParameterPrice(
                                                    id='myfares:adult',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Adult price',
                                                        ]
                                                    ),
                                                    discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=DiscountingRuleRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:0%'
                                                    ),
                                                    choice=UserProfileRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:adult'
                                                    )
                                                ),
                                                UsageParameterPrice(
                                                    id='myfares:child',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Child discount - all fares',
                                                        ]
                                                    ),
                                                    discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=DiscountingRuleRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:50%'
                                                    ),
                                                    choice=UserProfileRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:child'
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
                                        id='myfares:Line24',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Prices for Point to Point  Trip Product',
                                            ]
                                        ),
                                        prices_for=PriceableObjectRefsRelStructure(
                                            choice=[
                                                PreassignedFareProductRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='myfares:Trip'
                                                ),
                                            ]
                                        ),
                                        used_in=UsedInRefsRelStructure(
                                            choice=[
                                                TariffRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='myfares:PointToPoint_01'
                                                ),
                                            ]
                                        ),
                                        limitations=UsageParameterRefsRelStructure(
                                            choice=[
                                                UserProfileRef(
                                                    value='',
                                                    version='any',
                                                    ref='myfares:adult'
                                                ),
                                            ]
                                        ),
                                        includes=FareTablesRelStructure(
                                            fare_table_ref_or_fare_table_dummy=[
                                                FareTable(
                                                    id='myfares:Line24@p-ticket',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Prices for Point to Point  Trip Product - paper ticket',
                                                        ]
                                                    ),
                                                    prices_for=PriceableObjectRefsRelStructure(
                                                        choice=[
                                                            SalesOfferPackageRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Trip-SOP@p-ticket'
                                                            ),
                                                        ]
                                                    ),
                                                    includes=FareTablesRelStructure(
                                                        fare_table_ref_or_fare_table_dummy=[
                                                            FareTable(
                                                                id='myfares:PointToPoint_01@p-ticket@standard',
                                                                version='1.0',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Prices for Point to Point Trip Product  - Standard',
                                                                    ]
                                                                ),
                                                                specifics=FareTableSpecificsStructure(
                                                                    class_of_use_ref=ClassOfUseRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='myfares:standard'
                                                                    )
                                                                ),
                                                                cells=CellsRelStructure(
                                                                    choice=[
                                                                        DistanceMatrixElementPrice(
                                                                            id='myfares:PointToPoint_01@p-ticket@SSP_001+SSP_002@standard',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Alpha to Beta - Price',
                                                                                ]
                                                                            ),
                                                                            amount=Decimal('1.00'),
                                                                            distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='myfares:SSP_001+SSP_002'
                                                                            )
                                                                        ),
                                                                        DistanceMatrixElementPrice(
                                                                            id='myfares:PointToPoint_01@p-ticket@SSP_001+SSP_077@standard',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Alpha  to Charley - Price',
                                                                                ]
                                                                            ),
                                                                            amount=Decimal('3.00'),
                                                                            distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='myfares:SSP_001+SSP_077'
                                                                            )
                                                                        ),
                                                                        DistanceMatrixElementPrice(
                                                                            id='myfares:PointToPoint_01@p-ticket@SSP_002+SSP_077@standard',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Beta  to Charley - Price',
                                                                                ]
                                                                            ),
                                                                            amount=Decimal('2.00'),
                                                                            distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='myfares:SSP_002+SSP_077'
                                                                            )
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                            FareTable(
                                                                id='myfares:PointToPoint_01@p-ticket@first',
                                                                version='any',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Prices for  Point to Point Fare Product  - First Class',
                                                                    ]
                                                                ),
                                                                specifics=FareTableSpecificsStructure(
                                                                    class_of_use_ref=ClassOfUseRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='myfares:first'
                                                                    )
                                                                ),
                                                                cells=CellsRelStructure(
                                                                    choice=[
                                                                        DistanceMatrixElementPrice(
                                                                            id='myfares:PointToPoint_01@p-ticket@SSP_001+SSP_002@first',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Alpha to Beta - Price',
                                                                                ]
                                                                            ),
                                                                            amount=Decimal('1.50'),
                                                                            distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='myfares:SSP_001+SSP_002'
                                                                            )
                                                                        ),
                                                                        DistanceMatrixElementPrice(
                                                                            id='myfares:PointToPoint_01@p-ticket@SSP_001+SSP_077@first',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Alpha  to Charley - Price',
                                                                                ]
                                                                            ),
                                                                            amount=Decimal('5.00'),
                                                                            distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='myfares:SSP_001+SSP_077'
                                                                            )
                                                                        ),
                                                                        DistanceMatrixElementPrice(
                                                                            id='myfares:PointToPoint_01@p-ticket@SSP_002+SSP_077@first',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Beta  to Charley - Price',
                                                                                ]
                                                                            ),
                                                                            amount=Decimal('3.00'),
                                                                            distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='myfares:SSP_002+SSP_077'
                                                                            )
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                FareTable(
                                                    id='myfares:Line24@m-ticket',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Prices for Point to Point  Trip Product - Mobile app',
                                                        ]
                                                    ),
                                                    prices_for=PriceableObjectRefsRelStructure(
                                                        choice=[
                                                            SalesOfferPackageRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Trip-SOP@m-ticket'
                                                            ),
                                                        ]
                                                    ),
                                                    includes=FareTablesRelStructure(
                                                        fare_table_ref_or_fare_table_dummy=[
                                                            FareTable(
                                                                id='myfares:PointToPoint_01@m-ticket@standard',
                                                                version='1.0',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Prices for Point to Point Trip Product  - Mobile app - Standard',
                                                                    ]
                                                                ),
                                                                specifics=FareTableSpecificsStructure(
                                                                    class_of_use_ref=ClassOfUseRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='myfares:standard'
                                                                    )
                                                                ),
                                                                cells=CellsRelStructure(
                                                                    choice=[
                                                                        DistanceMatrixElementPrice(
                                                                            id='myfares:PointToPoint_01@m-ticket@SSP_001+SSP_002@standard',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Alpha to Beta - Price',
                                                                                ]
                                                                            ),
                                                                            amount=Decimal('0.90'),
                                                                            distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='myfares:SSP_001+SSP_002'
                                                                            )
                                                                        ),
                                                                        DistanceMatrixElementPrice(
                                                                            id='myfares:PointToPoint_01@m-ticket@SSP_001+SSP_077@standard',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Alpha  to Charley - Price',
                                                                                ]
                                                                            ),
                                                                            amount=Decimal('2.70'),
                                                                            distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='myfares:SSP_001+SSP_077'
                                                                            )
                                                                        ),
                                                                        DistanceMatrixElementPrice(
                                                                            id='myfares:PointToPoint_01@m-ticket@SSP_002+SSP_077@standard',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Beta  to Charley - Price',
                                                                                ]
                                                                            ),
                                                                            amount=Decimal('1.90'),
                                                                            distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='myfares:SSP_002+SSP_077'
                                                                            )
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                            FareTable(
                                                                id='myfares:PointToPoint_01@m-ticket@first',
                                                                version='any',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Prices for  Point to Point Fare Product  - Mobile app - First Class',
                                                                    ]
                                                                ),
                                                                specifics=FareTableSpecificsStructure(
                                                                    class_of_use_ref=ClassOfUseRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='myfares:first'
                                                                    )
                                                                ),
                                                                cells=CellsRelStructure(
                                                                    choice=[
                                                                        DistanceMatrixElementPrice(
                                                                            id='myfares:PointToPoint_01@m-ticket@SSP_001+SSP_002@first',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Alpha to Beta - Price',
                                                                                ]
                                                                            ),
                                                                            amount=Decimal('1.40'),
                                                                            distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='myfares:SSP_001+SSP_002'
                                                                            )
                                                                        ),
                                                                        DistanceMatrixElementPrice(
                                                                            id='myfares:PointToPoint_01@m-ticket@SSP_001+SSP_077@first',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Alpha  to Charley - Price',
                                                                                ]
                                                                            ),
                                                                            amount=Decimal('4.80'),
                                                                            distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='myfares:SSP_001+SSP_077'
                                                                            )
                                                                        ),
                                                                        DistanceMatrixElementPrice(
                                                                            id='myfares:PointToPoint_01@m-ticket@SSP_002+SSP_077@first',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Beta  to Charley - Price',
                                                                                ]
                                                                            ),
                                                                            amount=Decimal('2.80'),
                                                                            distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='myfares:SSP_002+SSP_077'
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
                        ),
                        ResourceFrame(
                            id='mybus:DTA@Common_resources',
                            version='1.0',
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='ntx',
                                        xmlns='ntx',
                                        xmlns_url='http://netex.org.uk/',
                                        description=MultilingualString(
                                            content=[
                                                'Netex built in value',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    ValueSet(
                                        id='ntx:Types_of_Tariff',
                                        version='ntx:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Tariff',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfTariff(
                                                    id='ntx:Distance_kilometers',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Kilometer Distance Kilometers',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:flat',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Flat',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:point_to_point',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Point to point',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:zone_to_zone',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Zone to Zone',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:zonal',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Zonal',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:section',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Section',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:banded',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Section',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:stored_value',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Stored value',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:discount',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Discount value',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:multitrip',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Multitrip carnet',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:identity_card',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'SIdentity',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_TARIFF
                                    ),
                                    ValueSet(
                                        id='ntx:Types_of_FareProduct',
                                        version='ntx:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Fare Product',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFareProduct(
                                                    id='ntx:trip',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Trip product',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='ntx:multi_trip',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Multitrip / carnet  product',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='ntx:period_pass',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Peroid pass product',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='ntx:day_pass',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Day pass product',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='ntx:discount_card',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Discount  product',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FARE_PRODUCT
                                    ),
                                    ValueSet(
                                        id='myfares:Classes_of_Use',
                                        version='any',
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                ClassOfUse(
                                                    id='myfares:first',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'First',
                                                        ]
                                                    )
                                                ),
                                                ClassOfUse(
                                                    id='myfares:standard',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Standard',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.CLASS_OF_USE
                                    ),
                                    ValueSet(
                                        id='myfares:Types_of_Concession',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of concession',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfConcession(
                                                    id='myfares:adult',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Adult',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='myfares:child',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Student',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_CONCESSION
                                    ),
                                    ValueSet(
                                        id='myfares:Types_of_TravelDocument',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of concession',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfTravelDocument(
                                                    id='myfares:printed_ticket',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Paper ticket',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTravelDocument(
                                                    id='myfares:mobile_app',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Mobile app',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_TRAVEL_DOCUMENT
                                    ),
                                    ValueSet(
                                        id='ntx:Types_of_AccessRightAssignment',
                                        version='ntx:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Access Right Assignment',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfAccessRightAssignment(
                                                    id='ntx:eligible',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Eligible for a product or discount',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='ntx:can_access',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Grants access rights to use or travel on',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='ntx:condition_of_use',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Defines a condition or restriction on use',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_ACCESS_RIGHT_ASSIGNMENT
                                    ),
                                ]
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='mybus:DTA',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Demo Transit Authority',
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
