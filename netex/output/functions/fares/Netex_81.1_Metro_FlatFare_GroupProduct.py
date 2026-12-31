from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.discounting_rule import DiscountingRule
from netex.models.discounting_rule_ref import DiscountingRuleRef
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_frame import FareFrame
from netex.models.fare_frame_ref import FareFrameRef
from netex.models.fare_price_frame import FarePriceFrame
from netex.models.fare_prices_in_frame_rel_structure import FarePricesInFrameRelStructure
from netex.models.fare_product_ref import FareProductRef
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
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignmentsRelStructure
from netex.models.group_ticket import GroupTicket
from netex.models.group_ticket_ref import GroupTicketRef
from netex.models.interchanging import Interchanging
from netex.models.logical_operation_enumeration import LogicalOperationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.price_group_ref import PriceGroupRef
from netex.models.priceable_object_version_structure import FarePricesRelStructure
from netex.models.priceable_object_version_structure import PriceGroup
from netex.models.priceable_object_version_structure import PriceGroupsRelStructure
from netex.models.pricing_parameter_set import PricingParameterSet
from netex.models.pricing_rules_rel_structure import PricingRulesRelStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.round_trip import RoundTrip
from netex.models.round_trip_type_enumeration import RoundTripTypeEnumeration
from netex.models.sales_offer_package import SalesOfferPackage
from netex.models.sales_offer_package_element import SalesOfferPackageElement
from netex.models.sales_offer_package_elements_rel_structure import SalesOfferPackageElementsRelStructure
from netex.models.sales_offer_package_price import SalesOfferPackagePrice
from netex.models.sales_offer_package_price_ref import SalesOfferPackagePriceRef
from netex.models.sales_offer_package_ref import SalesOfferPackageRef
from netex.models.sales_offer_packages_in_frame_rel_structure import SalesOfferPackagesInFrameRelStructure
from netex.models.tariff import Tariff
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.topic_temporal_scope_group_selection_validity_conditions import TopicTemporalScopeGroupSelectionValidityConditions
from netex.models.type_of_access_right_assignment import TypeOfAccessRightAssignment
from netex.models.type_of_access_right_assignment_ref import TypeOfAccessRightAssignmentRef
from netex.models.type_of_fare_product import TypeOfFareProduct
from netex.models.type_of_fare_product_ref import TypeOfFareProductRef
from netex.models.type_of_tariff import TypeOfTariff
from netex.models.type_of_tariff_ref import TypeOfTariffRef
from netex.models.type_of_travel_document import TypeOfTravelDocument
from netex.models.type_of_travel_document_ref import TypeOfTravelDocumentRef
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.usage_parameters_rel_structure import UsageParametersRelStructure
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
                                id='mybus:range',
                                version='any',
                                from_date=XmlDateTime(2011, 1, 1, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                    choice_1=[
                        FareFrameRef(
                            value='REQUEST',
                            ref='myfares:any'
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
                id='myfares:DTA@Flat',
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
                        FareFrame(
                            id='myfares:DTA@Flat@products',
                            version='1.0',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='mybus:DTA@Common_Resources'
                                    ),
                                ]
                            ),
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='myfares:Flat',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Flat  tariff',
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
                                            ref='ntx:flat'
                                        ),
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='myfares:Flat@access',
                                                    version='1.0',
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:Flat@access-1',
                                                        version='1.0',
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='ntx:v1.0',
                                                            ref='ntx:can_access'
                                                        ),
                                                        validity_parameter_grouping_type=LogicalOperationEnumeration.XOR,
                                                        validity_parameters=ValidityParametersRelStructure(
                                                            choice=[
                                                                ValidityParametersRelStructure.VehicleModes(
                                                                    value=[
                                                                        AllPublicTransportModesEnumeration.METRO,
                                                                    ]
                                                                ),
                                                                OperatorRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mybus:DTA'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='myfares:Flat@eligibility',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Eligible user types',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:Flat@eligibility-1',
                                                        version='1.0',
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
                                                                    minimum_age=17
                                                                ),
                                                                UserProfile(
                                                                    id='myfares:child',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Child Fare',
                                                                        ]
                                                                    ),
                                                                    maximum_age=16
                                                                ),
                                                                GroupTicket(
                                                                    id='myfares:group',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Group Fare - 10 or more people',
                                                                        ]
                                                                    ),
                                                                    minimum_number_of_persons=10
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='myfares:Flat@conditions_of_travel@single',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Conditions of travel',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:Flat@conditions_of_travel@single-1',
                                                        version='1.0',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Conditions of travel',
                                                            ]
                                                        ),
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='ntx:v1.0',
                                                            ref='ntx:condition_of_use'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                RoundTrip(
                                                                    id='myfares:Flat@conditions_of_travel@single@trip',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Single',
                                                                        ]
                                                                    ),
                                                                    trip_type=RoundTripTypeEnumeration.SINGLE
                                                                ),
                                                                FrequencyOfUse(
                                                                    id='myfares:Flat@conditions_of_travel@single@frequency',
                                                                    version='1.0',
                                                                    frequency_of_use_type=FrequencyOfUseTypeEnumeration.SINGLE,
                                                                    maximal_frequency=1
                                                                ),
                                                                Interchanging(
                                                                    id='myfares:Flat@conditions_of_travel@single@interchanging',
                                                                    version='1.0',
                                                                    can_interchange=True,
                                                                    from_mode=AllPublicTransportModesEnumeration.METRO,
                                                                    to_mode=AllPublicTransportModesEnumeration.METRO,
                                                                    can_break_journey=False
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='myfares:Flat@conditions_of_travel@outbound',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Conditions of travel',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:Flat@conditions_of_travel@outbound-1',
                                                        version='1.0',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Conditions of travel',
                                                            ]
                                                        ),
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='ntx:v1.0',
                                                            ref='ntx:condition_of_use'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                RoundTrip(
                                                                    id='myfares:Flat@conditions_of_travel@outbound@trip',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Outbound',
                                                                        ]
                                                                    ),
                                                                    trip_type=RoundTripTypeEnumeration.SINGLE
                                                                ),
                                                                FrequencyOfUse(
                                                                    id='myfares:Flat@conditions_of_travel@outbound@frequency',
                                                                    version='1.0',
                                                                    frequency_of_use_type=FrequencyOfUseTypeEnumeration.SINGLE,
                                                                    maximal_frequency=1
                                                                ),
                                                                Interchanging(
                                                                    id='myfares:Flat@conditions_of_travel@outbound@interchanging',
                                                                    version='1.0',
                                                                    can_interchange=True,
                                                                    can_break_journey=False
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='myfares:Flat@conditions_of_travel@inbound',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Conditions of travel',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:Flat@conditions_of_travel@inbound-1',
                                                        version='1.0',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Conditions of travel',
                                                            ]
                                                        ),
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='ntx:v1.0',
                                                            ref='ntx:condition_of_use'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                RoundTrip(
                                                                    id='myfares:Flat@conditions_of_travel@inbound@trip',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Return',
                                                                        ]
                                                                    ),
                                                                    trip_type=RoundTripTypeEnumeration.RETURN_ONLY
                                                                ),
                                                                FrequencyOfUse(
                                                                    id='myfares:Flat@conditions_of_travel@inbound@frequency',
                                                                    version='1.0',
                                                                    frequency_of_use_type=FrequencyOfUseTypeEnumeration.SINGLE,
                                                                    maximal_frequency=1
                                                                ),
                                                                Interchanging(
                                                                    id='myfares:Flat@conditions_of_travel@inbound@interchanging',
                                                                    version='1.0',
                                                                    can_interchange=True,
                                                                    can_break_journey=False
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
                                                    version='1.0',
                                                    ref='myfares:Flat'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_products=FareProductsInFrameRelStructure(
                                fare_product_dummy=[
                                    PreassignedFareProduct(
                                        id='myfares:Single_trip',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Adult  Standard Flat  fare  - One way ',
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
                                                    id='myfares:Single_trip@travel',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'A metro Trip',
                                                        ]
                                                    ),
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Flat@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Flat@eligibility'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Flat@conditions_of_travel@single'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='myfares:Single_trip@travel-1',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'First ride',
                                                        ]
                                                    ),
                                                    is_first_in_sequence=True,
                                                    is_last_in_sequence=True,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Single_trip@travel'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    PreassignedFareProduct(
                                        id='myfares:Return_trip',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Adult  Standard Flat  fare  - One way ',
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
                                                    id='myfares:Return_trip@travel@outbound',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Outbound  metro Trip',
                                                        ]
                                                    ),
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Flat@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Flat@eligibility'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Flat@conditions_of_travel@outbound'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                ValidableElement(
                                                    id='myfares:Return_trip@travel@inbound',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Return metro Trip',
                                                        ]
                                                    ),
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Flat@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Flat@eligibility'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Flat@conditions_of_travel@inbound'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='myfares:Return_trip@travel-1',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Outbound  trip',
                                                        ]
                                                    ),
                                                    is_first_in_sequence=False,
                                                    is_last_in_sequence=True,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Return_trip@travel@outbound'
                                                    )
                                                ),
                                                AccessRightInProduct(
                                                    id='myfares:Return_trip@travel-2',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Return tripe',
                                                        ]
                                                    ),
                                                    is_first_in_sequence=False,
                                                    is_last_in_sequence=True,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Return_trip@travel@inbound'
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
                                        id='myfares:Single_trip-SOP@p-ticket@individual',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Individual Single, Paper Ticket ',
                                            ]
                                        ),
                                        validity_parameter_assignments=GenericParameterAssignmentsRelStructure(
                                            generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                GenericParameterAssignment(
                                                    id='myfares:Single_trip-SOP@p-ticket@individual-1',
                                                    version='1.0',
                                                    type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                        value='',
                                                        version='ntx:v1.0',
                                                        ref='ntx:eligible'
                                                    ),
                                                    limitation_grouping_type=LogicalOperationEnumeration.XOR,
                                                    limitations=UsageParametersRelStructure(
                                                        choice=[
                                                            UserProfileRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:adult'
                                                            ),
                                                            UserProfileRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:child'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='myfares:Single_trip-SOP@p-ticket@individual-1',
                                                    version='1.0',
                                                    type_of_travel_document_ref=TypeOfTravelDocumentRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:paper_ticket'
                                                    ),
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=FareProductRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Single_trip'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    SalesOfferPackage(
                                        id='myfares:Return_trip-SOP@p-ticket@individual',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Individual Return, Paper Ticket ',
                                            ]
                                        ),
                                        validity_parameter_assignments=GenericParameterAssignmentsRelStructure(
                                            generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                GenericParameterAssignment(
                                                    id='myfares:Return_trip-SOP@p-ticket@individual-1',
                                                    version='1.0',
                                                    type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                        value='',
                                                        version='ntx:v1.0',
                                                        ref='ntx:eligible'
                                                    ),
                                                    limitation_grouping_type=LogicalOperationEnumeration.XOR,
                                                    limitations=UsageParametersRelStructure(
                                                        choice=[
                                                            UserProfileRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:adult'
                                                            ),
                                                            UserProfileRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:child'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='myfares:Return_trip-SOP@p-ticket@individual-1',
                                                    version='1.0',
                                                    type_of_travel_document_ref=TypeOfTravelDocumentRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:paper_ticket'
                                                    ),
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=FareProductRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Return_trip'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    SalesOfferPackage(
                                        id='myfares:Single_trip-SOP@p-ticket@group',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Group Single, Paper Ticket ',
                                            ]
                                        ),
                                        validity_parameter_assignments=GenericParameterAssignmentsRelStructure(
                                            generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                GenericParameterAssignment(
                                                    id='myfares:Single_trip-SOP@p-ticket@group-1',
                                                    version='1.0',
                                                    type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                        value='',
                                                        version='ntx:v1.0',
                                                        ref='ntx:eligible'
                                                    ),
                                                    limitation_grouping_type=LogicalOperationEnumeration.XOR,
                                                    limitations=UsageParametersRelStructure(
                                                        choice=[
                                                            GroupTicketRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:group'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='myfares:Single_trip-SOP@p-tickett@group-1',
                                                    version='1.0',
                                                    type_of_travel_document_ref=TypeOfTravelDocumentRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:paper_ticket'
                                                    ),
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=FareProductRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Single_trip'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    SalesOfferPackage(
                                        id='myfares:Return_trip-SOP@p-ticket@group',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Group Return , Paper Ticket ',
                                            ]
                                        ),
                                        validity_parameter_assignments=GenericParameterAssignmentsRelStructure(
                                            generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                GenericParameterAssignment(
                                                    id='myfares:Return_trip-SOP@p-ticket@group-1',
                                                    version='1.0',
                                                    type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                        value='',
                                                        version='ntx:v1.0',
                                                        ref='ntx:eligible'
                                                    ),
                                                    limitation_grouping_type=LogicalOperationEnumeration.XOR,
                                                    limitations=UsageParametersRelStructure(
                                                        choice=[
                                                            GroupTicketRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:group'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='myfares:Return_trip-SOP@p-ticket@group-1',
                                                    version='1.0',
                                                    type_of_travel_document_ref=TypeOfTravelDocumentRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:paper_ticket'
                                                    ),
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=FareProductRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Return_trip'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        FarePriceFrame(
                            id='myfares:DTA@Flat@prices',
                            version='1.0',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    FareFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='myfares:DTA@Flat@products'
                                    ),
                                ]
                            ),
                            pricing_parameter_set=PricingParameterSet(
                                id='myfares:Flat@prices',
                                version='1.0',
                                pricing_rules=PricingRulesRelStructure(
                                    pricing_rule_dummy=[
                                        DiscountingRule(
                                            id='myfares:group_discount',
                                            version='any',
                                            discount_as_percentage=Decimal(75)
                                        ),
                                    ]
                                )
                            ),
                            price_groups=FarePricesInFrameRelStructure(
                                price_group=[
                                    PriceGroup(
                                        id='myfares:Flat',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Prices for Flat  Fare Products',
                                            ]
                                        ),
                                        members=FarePricesRelStructure(
                                            fare_price_ref_or_cell_ref_dummy_or_fare_price_dummy=[
                                                SalesOfferPackagePrice(
                                                    id='myfares:Single_trip-SOP@p-ticket@individual',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Return fare',
                                                        ]
                                                    ),
                                                    amount=Decimal('1.00'),
                                                    currency='EUR',
                                                    sales_offer_package_ref_or_sales_offer_package_element_ref=SalesOfferPackageRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Single_trip-SOP@p-ticket@individual'
                                                    )
                                                ),
                                                SalesOfferPackagePrice(
                                                    id='myfares:Return_trip-SOP@p-ticket@individual',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Single fare',
                                                        ]
                                                    ),
                                                    amount=Decimal('1.75'),
                                                    currency='EUR',
                                                    sales_offer_package_ref_or_sales_offer_package_element_ref=SalesOfferPackageRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Return_trip-SOP@p-ticket@individual'
                                                    )
                                                ),
                                                SalesOfferPackagePrice(
                                                    id='Single_trip-SOP@p-ticket@group',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Group discount - all fares',
                                                        ]
                                                    ),
                                                    fare_price_ref=SalesOfferPackagePriceRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Single_trip-SOP@p-ticket@individual'
                                                    ),
                                                    discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=DiscountingRuleRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:group_discount'
                                                    ),
                                                    sales_offer_package_ref_or_sales_offer_package_element_ref=SalesOfferPackageRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Single_trip-SOP@p-ticket@group'
                                                    )
                                                ),
                                                SalesOfferPackagePrice(
                                                    id='Return_trip-SOP@p-ticket@group',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Group discount - all fares',
                                                        ]
                                                    ),
                                                    fare_price_ref=SalesOfferPackagePriceRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Return_trip-SOP@p-ticket@individual'
                                                    ),
                                                    discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=DiscountingRuleRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:group_discount'
                                                    ),
                                                    sales_offer_package_ref_or_sales_offer_package_element_ref=SalesOfferPackageRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Return_trip-SOP@p-ticket@group'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='mybus:DTA@Common_Resources',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'Common Resources',
                                ]
                            ),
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
                                                    id='ntx:unit_distance',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Unit distance (count of stops, sections, zones)',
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
                                        id='myfares:Types_of_TravelDocument',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Travel document',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfTravelDocument(
                                                    id='myfares:mobile_app',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Mobile Electronic',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTravelDocument(
                                                    id='myfares:paper_ticket',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Printed ticket',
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
                                                            'Grants access rights to use or travel on a network',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='ntx:can_access_when',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Grants access rights to use or travel within a given period',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='ntx:can_purchase_when',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Specified conditiosn on when a product can eb purchased',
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
