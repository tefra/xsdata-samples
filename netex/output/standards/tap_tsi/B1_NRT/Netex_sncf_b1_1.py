from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.alternative_name import AlternativeName
from netex.models.alternative_names_rel_structure import AlternativeNamesRelStructure
from netex.models.class_of_use import ClassOfUse
from netex.models.class_of_use_ref import ClassOfUseRef
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.discounting_rule import DiscountingRule
from netex.models.discounting_rule_ref import DiscountingRuleRef
from netex.models.distance_matrix_element import DistanceMatrixElement
from netex.models.distance_matrix_element_ref import DistanceMatrixElementRef
from netex.models.distance_matrix_elements_rel_structure import DistanceMatrixElementsRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_frame import FareFrame
from netex.models.fare_frame_ref import FareFrameRef
from netex.models.fare_price_frame import FarePriceFrame
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_scheduled_stop_point import FareScheduledStopPoint
from netex.models.fare_scheduled_stop_point_ref import FareScheduledStopPointRef
from netex.models.fare_scheduled_stop_points_in_frame_rel_structure import FareScheduledStopPointsInFrameRelStructure
from netex.models.fare_structure_element import FareStructureElement
from netex.models.fare_structure_element_ref import FareStructureElementRef
from netex.models.fare_structure_element_refs_rel_structure import FareStructureElementRefsRelStructure
from netex.models.fare_structure_elements_rel_structure import FareStructureElementsRelStructure
from netex.models.fare_tables_in_frame_rel_structure import FareTablesInFrameRelStructure
from netex.models.frequency_of_use import FrequencyOfUse
from netex.models.frequency_of_use_type_enumeration import FrequencyOfUseTypeEnumeration
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignmentsRelStructure
from netex.models.group_of_distance_matrix_elements import GroupOfDistanceMatrixElements
from netex.models.group_of_distance_matrix_elements_ref import GroupOfDistanceMatrixElementsRef
from netex.models.group_ticket import GroupTicket
from netex.models.group_ticket_ref import GroupTicketRef
from netex.models.groups_of_distance_matrix_elements_rel_structure import GroupsOfDistanceMatrixElementsRelStructure
from netex.models.interchanging import Interchanging
from netex.models.logical_operation_enumeration import LogicalOperationEnumeration
from netex.models.modification_enumeration import ModificationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_version_structure import OrganisationVersionStructure
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.preassigned_fare_product_ref import PreassignedFareProductRef
from netex.models.priceable_object_refs_rel_structure import PriceableObjectRefsRelStructure
from netex.models.priceable_object_version_structure import FareTable
from netex.models.priceable_object_version_structure import FareTablesRelStructure
from netex.models.pricing_parameter_set import PricingParameterSet
from netex.models.pricing_rule import PricingRule
from netex.models.pricing_rule_ref import PricingRuleRef
from netex.models.pricing_rules_rel_structure import PricingRulesRelStructure
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.purpose_of_grouping import PurposeOfGrouping
from netex.models.purpose_of_grouping_ref import PurposeOfGroupingRef
from netex.models.relative_direction_enumeration import RelativeDirectionEnumeration
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.round_trip import RoundTrip
from netex.models.round_trip_type_enumeration import RoundTripTypeEnumeration
from netex.models.sales_offer_package import SalesOfferPackage
from netex.models.sales_offer_package_element import SalesOfferPackageElement
from netex.models.sales_offer_package_elements_rel_structure import SalesOfferPackageElementsRelStructure
from netex.models.sales_offer_packages_in_frame_rel_structure import SalesOfferPackagesInFrameRelStructure
from netex.models.scheduled_stop_point_derived_view_structure import ScheduledStopPointDerivedViewStructure
from netex.models.series_constraint import SeriesConstraint
from netex.models.series_constraint_ref import SeriesConstraintRef
from netex.models.series_constraints_rel_structure import SeriesConstraintsRelStructure
from netex.models.series_type_enumeration import SeriesTypeEnumeration
from netex.models.standard_fare_table import StandardFareTable
from netex.models.standard_fare_table_ref import StandardFareTableRef
from netex.models.tariff import Tariff
from netex.models.tariff_basis_enumeration import TariffBasisEnumeration
from netex.models.tariff_ref import TariffRef
from netex.models.tariff_refs_rel_structure import TariffRefsRelStructure
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.type_of_access_right_assignment import TypeOfAccessRightAssignment
from netex.models.type_of_access_right_assignment_ref import TypeOfAccessRightAssignmentRef
from netex.models.type_of_concession import TypeOfConcession
from netex.models.type_of_concession_ref import TypeOfConcessionRef
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.type_of_tariff import TypeOfTariff
from netex.models.type_of_tariff_ref import TypeOfTariffRef
from netex.models.types_of_frame_rel_structure import TypeOfFrame
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.usage_parameter_price import UsageParameterPrice
from netex.models.usage_parameter_prices_rel_structure import UsageParameterPricesRelStructure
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


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    description=MultilingualString(
        content=[
            'Simple Series example',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='tap:NRT_Example',
                version='1',
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    version='any',
                    ref='uic:B1'
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='tap:tap',
                            xmlns='zbt',
                            xmlns_url='http://www.era.eu/b1',
                            description=MultilingualString(
                                content=[
                                    'TAP TSI location ',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='tap:tap'
                    ),
                    default_currency='EUR'
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        FareFrame(
                            id='tap:NRT_Example@products',
                            modification=ModificationEnumeration.REVISE,
                            version='1.0',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='tap:Common_resources'
                                    ),
                                ]
                            ),
                            fare_scheduled_stop_points=FareScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point_or_fare_scheduled_stop_point=[
                                    FareScheduledStopPoint(
                                        id='tap:213001',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Lille',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:213002',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Valenciennes',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='tap:NRT_Standard',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                id='tap:Tariff01',
                                                version='1.0',
                                                from_date=XmlDateTime(2011, 1, 1, 0, 0, 0, 0, 0),
                                                to_date=XmlDateTime(2014, 1, 1, 0, 0, 0, 0, 0)
                                            ),
                                        ],
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Standard route based Fare table 1',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    id='tap:Tariff01@of',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'My Standard  Fare table    description in the Offical Language',
                                                        ]
                                                    ),
                                                    order=1
                                                ),
                                                AlternativeName(
                                                    id='tap:Tariff01@fr',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'My  Standard Fare tabledescription in the French',
                                                        ]
                                                    ),
                                                    order=2
                                                ),
                                                AlternativeName(
                                                    id='tap:Tariff01@de',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'My Standard Fare table description in German',
                                                        ]
                                                    ),
                                                    order=3
                                                ),
                                                AlternativeName(
                                                    id='tap:Tariff01@en',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'My Standard Fare table description in English',
                                                        ]
                                                    ),
                                                    order=4
                                                ),
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='tap:0105'
                                        ),
                                        type_of_tariff_ref=TypeOfTariffRef(
                                            value='',
                                            version='any',
                                            ref='tap:B.1.1:01'
                                        ),
                                        tariff_basis=TariffBasisEnumeration.ROUTE,
                                        return_fare_twice_single=True,
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='tap:NRT_Standard@access',
                                                    version='1.0',
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='tap:NRT_Standard@access',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='ntx:can_access',
                                                            version_ref='ntx:v1.0'
                                                        ),
                                                        validity_parameter_grouping_type=LogicalOperationEnumeration.AND,
                                                        validity_parameters=ValidityParametersRelStructure(
                                                            vehicle_modes_or_transport_modes=[
                                                                [
                                                                    AllPublicTransportModesEnumeration.RAIL,
                                                                ],
                                                            ]
                                                        ),
                                                        includes=GenericParameterAssignmentsRelStructure(
                                                            generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                                GenericParameterAssignment(
                                                                    id='tap:NRT_Standard@access@series',
                                                                    version='1.0',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Series',
                                                                        ]
                                                                    ),
                                                                    order=1,
                                                                    type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                                        value='',
                                                                        ref='ntx:can_access',
                                                                        version_ref='ntx:v1.0'
                                                                    ),
                                                                    validity_parameter_grouping_type=LogicalOperationEnumeration.XOR,
                                                                    validity_parameters=ValidityParametersRelStructure(
                                                                        directions=[
                                                                            RelativeDirectionEnumeration.BOTH,
                                                                        ],
                                                                        series_constraint_ref=[
                                                                            SeriesConstraintRef(
                                                                                value='',
                                                                                version='1.0',
                                                                                ref='tap:Lille+Valenciennes',
                                                                                order=1
                                                                            ),
                                                                        ]
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='tap:NRT_Standard@eligibility',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Eligible user types',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='tap:NRT_Standard@eligibility',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='ntx:eligible',
                                                            version_ref='ntx:v1.0'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.XOR,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                UserProfile(
                                                                    id='tap:adult',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Adult Fare - 17 or over',
                                                                        ]
                                                                    ),
                                                                    type_of_concession_ref=TypeOfConcessionRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='tap:adult'
                                                                    ),
                                                                    minimum_age=17
                                                                ),
                                                                UserProfile(
                                                                    id='tap:child',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Child Fare',
                                                                        ]
                                                                    ),
                                                                    type_of_concession_ref=TypeOfConcessionRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='tap:child'
                                                                    ),
                                                                    maximum_age=12
                                                                ),
                                                                UserProfile(
                                                                    id='tap:senior_profile',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Senior fare over 60',
                                                                        ]
                                                                    ),
                                                                    type_of_concession_ref=TypeOfConcessionRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='tap:adult'
                                                                    ),
                                                                    minimum_age=61
                                                                ),
                                                                UserProfile(
                                                                    id='tap:fip_profile',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'FIP member',
                                                                        ]
                                                                    ),
                                                                    type_of_concession_ref=TypeOfConcessionRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='tap:staff'
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='tap:NRT_Standard@classes_of_use',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Available classes of use',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='tap:NRT_Standard@classes_of_use',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='ntx:can_access',
                                                            version_ref='ntx:v1.0'
                                                        ),
                                                        validity_parameter_grouping_type=LogicalOperationEnumeration.XOR,
                                                        validity_parameters=ValidityParametersRelStructure(
                                                            class_of_use_ref=[
                                                                ClassOfUseRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='tap:second'
                                                                ),
                                                                ClassOfUseRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='tap:first'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='tap:NRT_Standard@conditions_of_travel@single',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Conditions of travel',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='tap:NRT_Standard@conditions_of_travel@single',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='ntx:condition_of_use',
                                                            version_ref='ntx:v1.0'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                RoundTrip(
                                                                    id='tap:NRT_Standard@conditions_of_travel@single',
                                                                    version='1.0',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Single Trip',
                                                                        ]
                                                                    ),
                                                                    trip_type=RoundTripTypeEnumeration.SINGLE
                                                                ),
                                                                FrequencyOfUse(
                                                                    id='tap:NRT_Standard@conditions_of_travel@single',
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
                                                                    id='tap:NRT_Standard@conditions_of_travel@single',
                                                                    version='1.0',
                                                                    can_interchange=True,
                                                                    can_break_journey=False,
                                                                    cross_border=False
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='tap:NRT_Standard@conditions_of_travel@return_out',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Conditions of travel',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='tap:NRT_Standard@conditions_of_travel@return_out',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='ntx:condition_of_use',
                                                            version_ref='ntx:v1.0'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                RoundTrip(
                                                                    id='tap:NRT_Standard@conditions_of_travel@return_out',
                                                                    version='1.0',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Return Trip',
                                                                        ]
                                                                    ),
                                                                    trip_type=RoundTripTypeEnumeration.RETURN
                                                                ),
                                                                FrequencyOfUse(
                                                                    id='tap:NRT_Standard@conditions_of_travel@return_out',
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
                                                                    id='tap:NRT_Standard@conditions_of_travel@return_out',
                                                                    version='1.0',
                                                                    can_interchange=True,
                                                                    can_break_journey=False,
                                                                    cross_border=False
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='tap:NRT_Standard@conditions_of_travel@return_back',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Conditions of travel',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='tap:NRT_Standard@conditions_of_travel@return_back',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='ntx:condition_of_use',
                                                            version_ref='ntx:v1.0'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                RoundTrip(
                                                                    id='tap:NRT_Standard@conditions_of_travel@return_back',
                                                                    version='1.0',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Return Trip',
                                                                        ]
                                                                    ),
                                                                    trip_type=RoundTripTypeEnumeration.RETURN
                                                                ),
                                                                FrequencyOfUse(
                                                                    id='tap:NRT_Standard@conditions_of_travel@return_back',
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
                                                                    id='tap:NRT_Standard@conditions_of_travel@return_back',
                                                                    version='1.0',
                                                                    can_interchange=True,
                                                                    can_break_journey=False,
                                                                    cross_border=False
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                            ]
                                        ),
                                        groups_of_distance_matrix_elements=GroupsOfDistanceMatrixElementsRelStructure(
                                            group_of_distance_matrix_elements_ref_or_group_of_distance_matrix_elements=[
                                                GroupOfDistanceMatrixElements(
                                                    id='tap:series',
                                                    version='1.0',
                                                    members=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElement(
                                                                id='tap:Lille+Valenciennes',
                                                                validity_conditions_or_valid_between=[
                                                                    ValidityConditionsRelStructure(
                                                                        choice=[
                                                                            AvailabilityCondition(
                                                                                id='tap:Lille+Valenciennes',
                                                                                version='1.0',
                                                                                from_date=XmlDateTime(2011, 1, 1, 0, 0, 0, 0, 0),
                                                                                to_date=XmlDateTime(2014, 1, 1, 0, 0, 0, 0, 0),
                                                                                is_available=True
                                                                            ),
                                                                        ]
                                                                    ),
                                                                ],
                                                                version='1.0',
                                                                choice=ScheduledStopPointDerivedViewStructure(
                                                                    scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                        value='',
                                                                        ref='tap:999123'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Lille',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Lille',
                                                                        ]
                                                                    )
                                                                ),
                                                                choice_1=ScheduledStopPointDerivedViewStructure(
                                                                    scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                        value='',
                                                                        ref='tap:99234'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Valenciennes',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Valenciennes',
                                                                        ]
                                                                    )
                                                                ),
                                                                series_constraints=SeriesConstraintsRelStructure(
                                                                    series_constraint_ref_or_series_constraint=[
                                                                        SeriesConstraint(
                                                                            id='tap:Lille+Valenciennes',
                                                                            version='1.0',
                                                                            discounting_rule_ref_or_pricing_rule_ref=PricingRuleRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='tap:route'
                                                                            ),
                                                                            itinerary=MultilingualString(
                                                                                content=[
                                                                                    'Lille * Valenciennes',
                                                                                ]
                                                                            ),
                                                                            series_type=SeriesTypeEnumeration.STATION_TO_STATION,
                                                                            first_class_distance=Decimal(19),
                                                                            second_class_distance=Decimal(20),
                                                                            order=1
                                                                        ),
                                                                    ]
                                                                ),
                                                                tariffs=TariffRefsRelStructure(
                                                                    tariff_ref=[
                                                                        TariffRef(
                                                                            value='',
                                                                            version='1.0',
                                                                            ref='tap:NRT_Standard'
                                                                        ),
                                                                        TariffRef(
                                                                            value='',
                                                                            version='1.0',
                                                                            ref='tap:NRT_Group'
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        fare_tables=FareTablesRelStructure(
                                            fare_table_ref_or_fare_table_dummy=[
                                                StandardFareTableRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:Lille+Valenciennes@Individual'
                                                ),
                                            ]
                                        )
                                    ),
                                    Tariff(
                                        id='tap:NRT_Group',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Fare table 2',
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='tap:0105'
                                        ),
                                        type_of_tariff_ref=TypeOfTariffRef(
                                            value='',
                                            version='any',
                                            ref='tap:B.1.1:04'
                                        ),
                                        tariff_basis=TariffBasisEnumeration.GROUP,
                                        return_fare_twice_single=True,
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElementRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:NRT_Standard@access'
                                                ),
                                                FareStructureElement(
                                                    id='tap:NRT_Group@eligibility',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Eligible user types',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='tap:NRT_Group@eligibility',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='ntx:eligible',
                                                            version_ref='ntx:v1.0'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.XOR,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                GroupTicket(
                                                                    id='tap:group',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Group ticket',
                                                                        ]
                                                                    ),
                                                                    prices=UsageParameterPricesRelStructure(
                                                                        usage_parameter_price_ref_or_usage_parameter_price_or_cell_ref=[
                                                                            UsageParameterPrice(
                                                                                id='tap:group',
                                                                                version='any',
                                                                                discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=DiscountingRuleRef(
                                                                                    value='',
                                                                                    version='any',
                                                                                    ref='tap:20%'
                                                                                )
                                                                            ),
                                                                        ]
                                                                    ),
                                                                    minimum_number_of_persons=3,
                                                                    maximum_number_of_persons=10
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElementRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:NRT_Standard@classes_of_use'
                                                ),
                                                FareStructureElementRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:NRT_Standard@conditions_of_travel@single'
                                                ),
                                                FareStructureElementRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:NRT_Standard@conditions_of_travel@return_out'
                                                ),
                                                FareStructureElementRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:NRT_Standard@conditions_of_travel@return_back'
                                                ),
                                            ]
                                        ),
                                        groups_of_distance_matrix_elements=GroupsOfDistanceMatrixElementsRelStructure(
                                            group_of_distance_matrix_elements_ref_or_group_of_distance_matrix_elements=[
                                                GroupOfDistanceMatrixElementsRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:series'
                                                ),
                                            ]
                                        ),
                                        fare_tables=FareTablesRelStructure(
                                            fare_table_ref_or_fare_table_dummy=[
                                                StandardFareTableRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:Lille+Valenciennes@Group'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_products=FareProductsInFrameRelStructure(
                                fare_product_dummy=[
                                    PreassignedFareProduct(
                                        id='tap:Nrt_Product@Single_trip',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Standard Single  ',
                                            ]
                                        ),
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='tap:NRT_Product@single_trip@travel',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Ride on a train',
                                                        ]
                                                    ),
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Standard@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Standard@eligibility'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Group@eligibility'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Standard@classes_of_use'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Standard@conditions_of_travel@single'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='tap:NRT_Product@single_trip@domestic_train_ride',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Product covers domestic trips',
                                                        ]
                                                    ),
                                                    is_first_in_sequence=True,
                                                    is_last_in_sequence=True,
                                                    order=1,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='tap:NRT_Product@single_trip@travel'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    PreassignedFareProduct(
                                        id='tap:Nrt_Product@Return_trip',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Standard Return',
                                            ]
                                        ),
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='tap:NRT_Product@Return_trip@travel@out',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Ride on a train',
                                                        ]
                                                    ),
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Standard@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Standard@eligibility'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Group@eligibility'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Standard@classes_of_use'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Standard@conditions_of_travel@return_out'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                ValidableElement(
                                                    id='tap:NRT_Product@Return_trip@travel@back',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Ride on a train',
                                                        ]
                                                    ),
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Standard@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Standard@eligibility'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Standard@classes_of_use'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Standard@conditions_of_travel@return_back'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='tap:NRT_Product@single_trip@travel@out',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Product covers domestic trips',
                                                        ]
                                                    ),
                                                    is_first_in_sequence=True,
                                                    is_last_in_sequence=False,
                                                    order=1,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='tap:NRT_Product@Return_trip@travel@out'
                                                    )
                                                ),
                                                AccessRightInProduct(
                                                    id='tap:NRT_Product@single_trip@travel@back',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Product covers domestic trips',
                                                        ]
                                                    ),
                                                    is_first_in_sequence=False,
                                                    is_last_in_sequence=True,
                                                    order=2,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='tap:NRT_Product@Return_trip@travel@back'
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
                                        id='tap:Nrt_Product@Single_trip-SOP',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Standard Fare',
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='tap:Nrt_Product@Single_trip-SOP',
                                                    version='1.0',
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='tap:Nrt_Product@Single_trip'
                                                    ),
                                                    order=1
                                                ),
                                            ]
                                        )
                                    ),
                                    SalesOfferPackage(
                                        id='tap:Nrt_Product@Return_trip-SOP',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Standard Fare',
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='tap:Nrt_Product@Return_trip-SOP',
                                                    version='1.0',
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='tap:Nrt_Product@Return_trip'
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
                            id='tap:NRT_Example@prices',
                            modification=ModificationEnumeration.REVISE,
                            version='1.0',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    FareFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='tap:NRT_Example@products'
                                    ),
                                ]
                            ),
                            pricing_parameter_set=PricingParameterSet(
                                id='tap:tap',
                                version='any',
                                pricing_rules=PricingRulesRelStructure(
                                    pricing_rule_dummy=[
                                        PricingRule(
                                            id='tap:route',
                                            version='any',
                                            name=MultilingualString(
                                                content=[
                                                    'Tap Route based pricing',
                                                ]
                                            )
                                        ),
                                        PricingRule(
                                            id='tap:distance',
                                            version='any',
                                            name=MultilingualString(
                                                content=[
                                                    'Tap Distance based pricing',
                                                ]
                                            )
                                        ),
                                        DiscountingRule(
                                            id='tap:20%',
                                            version='any',
                                            discount_as_percentage=Decimal(20)
                                        ),
                                        DiscountingRule(
                                            id='tap:25%',
                                            version='any',
                                            discount_as_percentage=Decimal(25)
                                        ),
                                    ]
                                )
                            ),
                            fare_tables=FareTablesInFrameRelStructure(
                                fare_table_dummy=[
                                    FareTable(
                                        id='tap:NRT_Tariff',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'NRT Fares ',
                                            ]
                                        ),
                                        purpose_of_grouping_ref=PurposeOfGroupingRef(
                                            value='',
                                            version='any',
                                            ref='tap:route'
                                        ),
                                        prices_for=PriceableObjectRefsRelStructure(
                                            choice=[
                                                PreassignedFareProductRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:Nrt_Product@Single_trip'
                                                ),
                                                PreassignedFareProductRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:Nrt_Product@Return_trip'
                                                ),
                                            ]
                                        ),
                                        includes=FareTablesRelStructure(
                                            fare_table_ref_or_fare_table_dummy=[
                                                StandardFareTable(
                                                    id='tap:Lille+Valenciennes@Individual',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Standard point to point Fares for  Lille to Valenciennce ',
                                                        ]
                                                    ),
                                                    prices_for=PriceableObjectRefsRelStructure(
                                                        choice=[
                                                            UserProfileRef(
                                                                value='',
                                                                version='any',
                                                                ref='tap:adult'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:Lille+Valenciennes'
                                                            ),
                                                        ]
                                                    ),
                                                    used_in=UsedInRefsRelStructure(
                                                        choice=[
                                                            TariffRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Standard'
                                                            ),
                                                        ]
                                                    ),
                                                    first_class_single=Decimal('15.00'),
                                                    second_class_single=Decimal('10.00'),
                                                    first_class_return=Decimal('22.00'),
                                                    second_class_return=Decimal('15.00')
                                                ),
                                                StandardFareTable(
                                                    id='tap:Lille+Valenciennes@Group',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Group point to point Fares for  Lille to Valenciennes ',
                                                        ]
                                                    ),
                                                    prices_for=PriceableObjectRefsRelStructure(
                                                        choice=[
                                                            GroupTicketRef(
                                                                value='',
                                                                version='any',
                                                                ref='tap:group'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:Lille+Valenciennes'
                                                            ),
                                                        ]
                                                    ),
                                                    used_in=UsedInRefsRelStructure(
                                                        choice=[
                                                            TariffRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='tap:NRT_Group'
                                                            ),
                                                        ]
                                                    ),
                                                    first_class_single=Decimal('15.00'),
                                                    second_class_single=Decimal('10.00'),
                                                    first_class_return=Decimal('22.00'),
                                                    second_class_return=Decimal('15.00')
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='tap:Common_resources',
                            version='1.0',
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    TypeOfFrame(
                                        id='uic:B1',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'NRT Fares',
                                            ]
                                        )
                                    ),
                                    ValueSet(
                                        id='tap:Purposes_of_Grouping',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Fare Table Types ',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                PurposeOfGrouping(
                                                    id='tap:distance',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'H DistanceRoute Fare Price Table',
                                                        ]
                                                    )
                                                ),
                                                PurposeOfGrouping(
                                                    id='tap:route',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'I Route Fare Price Table',
                                                        ]
                                                    )
                                                ),
                                                PurposeOfGrouping(
                                                    id='tap:set',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'J Set  Fare Price Table',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.PURPOSE_OF_GROUPING
                                    ),
                                    ValueSet(
                                        id='tap:Types_of_Concession',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of concession',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfConcession(
                                                    id='tap:adult',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Adult',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='tap:child',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Child',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='tap:staff',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Staff',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='tap:student',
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
                                        id='tap:Types_of_Tariff',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of concession',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfTariff(
                                                    id='tap:B.1.1:01',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'TCV Full Fare',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='tap:B.1.1:02',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Distance based Fare',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='tap:B.1.1:03',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'MarketFare',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='tap:B.1.1:04',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Group Fare',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='tap:B.1.1:05',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Surcharges',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='tap:B.1.1:06',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Supplements',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_TARIFF
                                    ),
                                    ValueSet(
                                        id='tap:Classes_of_Use',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Classes of Use',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                ClassOfUse(
                                                    id='tap:first',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Firt calss',
                                                        ]
                                                    )
                                                ),
                                                ClassOfUse(
                                                    id='tap:second',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Second ',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.CLASS_OF_USE
                                    ),
                                    ValueSet(
                                        id='tap:Types_of_AccessRightAssignment',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of  Access right Assignment',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfAccessRightAssignment(
                                                    id='tap:eligible',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Eligible for  a product or discount',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='tap:can_access',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Grants access rights  to use or travel on',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='tap:can_access_if_purchased',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Right defines a property that may be Accesssed if pourchased',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='tap:condition_of_use',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Defines a condition or restriction on use',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='tap:condition_of_sale',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Defines a condition or restriction on purchase',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='tap:can_purchase',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Gives right to purchase',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='tap:can_use+pay_for',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Givesability  to purchase automatically using smartcard',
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
                                        id='tap:0003',
                                        version='any',
                                        public_code=PublicCodeStructure(
                                            value='UIC'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'International Union of Railways',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'UIC',
                                            ]
                                        ),
                                        validity_period=OrganisationVersionStructure.ValidityPeriod(
                                            from_date=XmlDateTime(2001, 1, 1, 0, 0, 0, 0, 0),
                                            to_date=XmlDateTime(2020, 1, 1, 0, 0, 0, 0, 0)
                                        )
                                    ),
                                    Operator(
                                        id='tap:0105',
                                        version='any',
                                        public_code=PublicCodeStructure(
                                            value='SNCF'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Societe Nationale des chemins de fer',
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
