from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.alternative_name import AlternativeName
from netex.models.alternative_names_rel_structure import AlternativeNamesRelStructure
from netex.models.booking_arrangements_structure import BookingArrangementsStructure
from netex.models.booking_method_enumeration import BookingMethodEnumeration
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.companion_profile import CompanionProfile
from netex.models.companion_profiles_rel_structure import CompanionProfilesRelStructure
from netex.models.condition_summary import ConditionSummary
from netex.models.country_ref import CountryRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_of_week_enumeration import DayOfWeekEnumeration
from netex.models.discount_basis_enumeration import DiscountBasisEnumeration
from netex.models.discounting_rule import DiscountingRule
from netex.models.discounting_rule_ref import DiscountingRuleRef
from netex.models.distance_matrix_element import DistanceMatrixElement
from netex.models.distance_matrix_element_price import DistanceMatrixElementPrice
from netex.models.distance_matrix_element_prices_rel_structure import DistanceMatrixElementPricesRelStructure
from netex.models.distance_matrix_elements_rel_structure import DistanceMatrixElementsRelStructure
from netex.models.distribution_assignment import DistributionAssignment
from netex.models.distribution_assignments_rel_structure import DistributionAssignmentsRelStructure
from netex.models.distribution_channel import DistributionChannel
from netex.models.distribution_channel_ref import DistributionChannelRef
from netex.models.distribution_channel_type_enumeration import DistributionChannelTypeEnumeration
from netex.models.distribution_channels_in_frame_rel_structure import DistributionChannelsInFrameRelStructure
from netex.models.distribution_rights_enumeration import DistributionRightsEnumeration
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import DayType
from netex.models.entity_in_version_structure import DayTypesRelStructure
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.exchanging import Exchanging
from netex.models.exchanging_ref import ExchangingRef
from netex.models.fare_class import FareClass
from netex.models.fare_class_enumeration import FareClassEnumeration
from netex.models.fare_classes import FareClasses
from netex.models.fare_frame import FareFrame
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_scheduled_stop_point import FareScheduledStopPoint
from netex.models.fare_scheduled_stop_point_ref import FareScheduledStopPointRef
from netex.models.fare_scheduled_stop_points_in_frame_rel_structure import FareScheduledStopPointsInFrameRelStructure
from netex.models.fare_structure_element import FareStructureElement
from netex.models.fare_structure_elements_rel_structure import FareStructureElementsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignmentsRelStructure
from netex.models.group_of_distance_matrix_elements import GroupOfDistanceMatrixElements
from netex.models.group_of_sales_offer_packages import GroupOfSalesOfferPackages
from netex.models.groups_of_distance_matrix_elements_rel_structure import GroupsOfDistanceMatrixElementsRelStructure
from netex.models.groups_of_sales_offer_packages_in_frame_rel_structure import GroupsOfSalesOfferPackagesInFrameRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.info_link_structure import InfoLinkStructure
from netex.models.interchanging import Interchanging
from netex.models.interchanging_ref import InterchangingRef
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.limiting_rule import LimitingRule
from netex.models.limiting_rule_ref import LimitingRuleRef
from netex.models.logical_operation_enumeration import LogicalOperationEnumeration
from netex.models.minimum_stay import MinimumStay
from netex.models.minimum_stay_ref import MinimumStayRef
from netex.models.modification_enumeration import ModificationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_ref_structure import OrganisationRefStructure
from netex.models.organisation_version_structure import OrganisationVersionStructure
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.per_basis_enumeration import PerBasisEnumeration
from netex.models.point_refs_rel_structure import PointRefsRelStructure
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.preassigned_fare_product_ref import PreassignedFareProductRef
from netex.models.pricing_parameter_set import PricingParameterSet
from netex.models.pricing_rules_rel_structure import PricingRulesRelStructure
from netex.models.proof_of_identity_enumeration import ProofOfIdentityEnumeration
from netex.models.properties_of_day_rel_structure import PropertiesOfDayRelStructure
from netex.models.property_of_day import PropertyOfDay
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.purchase_window import PurchaseWindow
from netex.models.purchase_window_ref import PurchaseWindowRef
from netex.models.purpose_of_grouping import PurposeOfGrouping
from netex.models.refunding import Refunding
from netex.models.refunding_ref import RefundingRef
from netex.models.resell_type_enumeration import ResellTypeEnumeration
from netex.models.resell_when_enumeration import ResellWhenEnumeration
from netex.models.reservation_charge_type_enumeration import ReservationChargeTypeEnumeration
from netex.models.reservation_enumeration import ReservationEnumeration
from netex.models.reserving import Reserving
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_sets_in_frame_rel_structure import ResponsibilitySetsInFrameRelStructure
from netex.models.round_trip import RoundTrip
from netex.models.round_trip_type_enumeration import RoundTripTypeEnumeration
from netex.models.rounding import Rounding
from netex.models.rounding_method_enumeration import RoundingMethodEnumeration
from netex.models.roundings_rel_structure import RoundingsRelStructure
from netex.models.routing import Routing
from netex.models.routing_ref import RoutingRef
from netex.models.sales_offer_package import SalesOfferPackage
from netex.models.sales_offer_package_element import SalesOfferPackageElement
from netex.models.sales_offer_package_elements_rel_structure import SalesOfferPackageElementsRelStructure
from netex.models.sales_offer_packages_in_frame_rel_structure import SalesOfferPackagesInFrameRelStructure
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.service_facility_set import ServiceFacilitySet
from netex.models.service_facility_sets_rel_structure import ServiceFacilitySetsRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.service_journey import ServiceJourney
from netex.models.stakeholder_role_type_enumeration import StakeholderRoleTypeEnumeration
from netex.models.tariff import Tariff
from netex.models.tariff_basis_enumeration import TariffBasisEnumeration
from netex.models.tariff_zone import TariffZone
from netex.models.tariff_zone_ref_structure import TariffZoneRefStructure
from netex.models.tariff_zones_in_frame_rel_structure import TariffZonesInFrameRelStructure
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.timetable_frame import TimetableFrame
from netex.models.train_number import TrainNumber
from netex.models.train_number_ref import TrainNumberRef
from netex.models.train_number_refs_rel_structure import TrainNumberRefsRelStructure
from netex.models.train_numbers_in_frame_rel_structure import TrainNumbersInFrameRelStructure
from netex.models.train_restrictions_enumeration import TrainRestrictionsEnumeration
from netex.models.transferability import Transferability
from netex.models.transferability_ref import TransferabilityRef
from netex.models.type_of_access_right_assignment import TypeOfAccessRightAssignment
from netex.models.type_of_access_right_assignment_ref import TypeOfAccessRightAssignmentRef
from netex.models.type_of_concession import TypeOfConcession
from netex.models.type_of_concession_ref import TypeOfConcessionRef
from netex.models.type_of_facility import TypeOfFacility
from netex.models.type_of_facility_ref import TypeOfFacilityRef
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.type_of_product_category import TypeOfProductCategory
from netex.models.type_of_product_category_ref import TypeOfProductCategoryRef
from netex.models.type_of_tariff import TypeOfTariff
from netex.models.types_of_frame_rel_structure import TypeOfFrame
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.usage_parameter_price import UsageParameterPrice
from netex.models.usage_parameter_prices_rel_structure import UsageParameterPricesRelStructure
from netex.models.usage_parameters_in_frame_rel_structure import UsageParametersInFrameRelStructure
from netex.models.usage_parameters_rel_structure import UsageParametersRelStructure
from netex.models.usage_trigger_enumeration import UsageTriggerEnumeration
from netex.models.usage_validity_period import UsageValidityPeriod
from netex.models.usage_validity_type_enumeration import UsageValidityTypeEnumeration
from netex.models.user_profile import UserProfile
from netex.models.user_profile_ref import UserProfileRef
from netex.models.validable_element import ValidableElement
from netex.models.validable_element_ref import ValidableElementRef
from netex.models.validable_elements_in_frame_rel_structure import ValidableElementsInFrameRelStructure
from netex.models.validable_elements_rel_structure import ValidableElementsRelStructure
from netex.models.validity_parameter_assignments_rel_structure import ValidityParameterAssignmentsRelStructure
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
    description=MultilingualString(
        content=[
            'Simple B.3 example',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='tap:CF001',
                version='1',
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    version='any',
                    ref='uic:B3'
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='tap:tap:tap',
                            xmlns='http://www.era.europa.eu/schemes/TAPTSI',
                            xmlns_url='http://www.era.europa.eu/schemes/TAPTSI',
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
                        ref='tap:tap:tap'
                    ),
                    default_currency='EUR'
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceFrame(
                            id='tap:SpecialFareExample',
                            modification=ModificationEnumeration.REVISE,
                            version='any',
                            tariff_zones=TariffZonesInFrameRelStructure(
                                tariff_zone_dummy=[
                                    TariffZone(
                                        id='tap:zone_Brussels_Agglo',
                                        version='01',
                                        members=PointRefsRelStructure(
                                            choice=[
                                                FareScheduledStopPointRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:008814001'
                                                ),
                                                FareScheduledStopPointRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:008812005'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='tap:SpecialFareExample',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='tap:Train01',
                                        version='01',
                                        responsibility_set_ref_attribute='B3RespSet',
                                        name=MultilingualString(
                                            content=[
                                                'Example of OFFS Fare and supplement file parameters',
                                            ]
                                        ),
                                        train_numbers=TrainNumberRefsRelStructure(
                                            train_number_ref=[
                                                TrainNumberRef(
                                                    value='',
                                                    version='any',
                                                    ref='tap:2345'
                                                ),
                                            ]
                                        ),
                                        facilities=ServiceFacilitySetsRelStructure(
                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                ServiceFacilitySet(
                                                    id='tap:Train01@available',
                                                    version='01',
                                                    type_of_facility_ref=TypeOfFacilityRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:available_classes'
                                                    ),
                                                    fare_classes=FareClasses(
                                                        value=[
                                                            FareClassEnumeration.FIRST_CLASS,
                                                            FareClassEnumeration.SECOND_CLASS,
                                                            FareClassEnumeration.BUSINESS_CLASS,
                                                        ]
                                                    )
                                                ),
                                                ServiceFacilitySet(
                                                    id='tap:Train01@for_fare_calculation',
                                                    version='01',
                                                    type_of_facility_ref=TypeOfFacilityRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:available_classes'
                                                    ),
                                                    fare_classes=FareClasses(
                                                        value=[
                                                            FareClassEnumeration.FIRST_CLASS,
                                                            FareClassEnumeration.SECOND_CLASS,
                                                        ]
                                                    )
                                                ),
                                                ServiceFacilitySet(
                                                    id='tap:Train01@for_supplement_calculation',
                                                    version='01',
                                                    type_of_facility_ref=TypeOfFacilityRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:available_classes'
                                                    ),
                                                    fare_classes=FareClasses(
                                                        value=[
                                                            FareClassEnumeration.SECOND_CLASS,
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            train_numbers=TrainNumbersInFrameRelStructure(
                                train_number_or_train_number_ref=[
                                    TrainNumber(
                                        id='tap:2345',
                                        version='any'
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='tap:SpecialFareExample',
                            version='any',
                            pricing_parameter_set=PricingParameterSet(
                                id='tap:tapway',
                                version='any',
                                pricing_rules=PricingRulesRelStructure(
                                    pricing_rule_dummy=[
                                        DiscountingRule(
                                            id='tap:50%',
                                            version='any',
                                            discount_as_percentage=Decimal(50)
                                        ),
                                        DiscountingRule(
                                            id='tap:80%',
                                            version='any',
                                            discount_as_percentage=Decimal(80)
                                        ),
                                        LimitingRule(
                                            id='tap:90%',
                                            version='any',
                                            discount_as_percentage=Decimal(90),
                                            maximum_price_as_percentage=Decimal('10.00')
                                        ),
                                        DiscountingRule(
                                            id='tap:100%',
                                            version='any',
                                            discount_as_percentage=Decimal(100)
                                        ),
                                    ]
                                ),
                                roundings=RoundingsRelStructure(
                                    rounding=[
                                        Rounding(
                                            id='tap:split',
                                            version='any',
                                            rounding_method=RoundingMethodEnumeration.SPLIT,
                                            rounding_modulus=Decimal('0.10')
                                        ),
                                    ]
                                )
                            ),
                            fare_scheduled_stop_points=FareScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point_or_fare_scheduled_stop_point=[
                                    FareScheduledStopPoint(
                                        id='tap:008814001',
                                        version='01',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Bruxelles Midi',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:008812005',
                                        version='01',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Bruxelles-Noord',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:008015750',
                                        version='01',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Köln Hbf',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='tap:Europa_Spezial_Belgien',
                                        version='01',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'EuropaSpezialBelgien',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'EuropaSpezialBelgien',
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='tap:0080'
                                        ),
                                        tariff_basis=TariffBasisEnumeration.ROUTE,
                                        return_fare_twice_single=False,
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='tap:Europa_Spezial_Belgien',
                                                    version='01',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'Flex',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignmentsRelStructure(
                                                        generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                            GenericParameterAssignment(
                                                                id='tap:Adult:FirstClass',
                                                                version='01',
                                                                order=1,
                                                                limitations=UsageParametersRelStructure(
                                                                    choice=[
                                                                        UserProfileRef(
                                                                            value='',
                                                                            ref='tap:adult'
                                                                        ),
                                                                    ]
                                                                ),
                                                                validity_parameters=ValidityParametersRelStructure(
                                                                    choice=[
                                                                        FareClass(
                                                                            value=FareClassEnumeration.FIRST_CLASS
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                            GenericParameterAssignment(
                                                                id='tap:Refunding',
                                                                version='01',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Refund rukes',
                                                                    ]
                                                                ),
                                                                order=2,
                                                                includes_grouping_type=LogicalOperationEnumeration.OR,
                                                                includes=GenericParameterAssignmentsRelStructure(
                                                                    generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                                        GenericParameterAssignment(
                                                                            id='tap:partial_refund_before',
                                                                            version='01',
                                                                            order=1,
                                                                            limitations=UsageParametersRelStructure(
                                                                                choice=[
                                                                                    RefundingRef(
                                                                                        value='',
                                                                                        version='any',
                                                                                        ref='tap:partial_refund_before'
                                                                                    ),
                                                                                ]
                                                                            )
                                                                        ),
                                                                        GenericParameterAssignment(
                                                                            id='tap:partial_refund_after',
                                                                            version='01',
                                                                            order=2,
                                                                            limitations=UsageParametersRelStructure(
                                                                                choice=[
                                                                                    RefundingRef(
                                                                                        value='',
                                                                                        version='any',
                                                                                        ref='tap:partial_refund_after'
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
                                        ),
                                        groups_of_distance_matrix_elements=GroupsOfDistanceMatrixElementsRelStructure(
                                            group_of_distance_matrix_elements_ref_or_group_of_distance_matrix_elements=[
                                                GroupOfDistanceMatrixElements(
                                                    id='tap:Europa_Spezial_Belgien',
                                                    version='01',
                                                    members=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElement(
                                                                id='tap:Flex@zone_Brussels_Agglo:008015750',
                                                                version='01',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Brussels - Köln',
                                                                    ]
                                                                ),
                                                                choice=TariffZoneRefStructure(
                                                                    value='',
                                                                    version='01',
                                                                    ref='tap:zone_Brussels_Agglo'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='01',
                                                                    ref='tap:008015750'
                                                                ),
                                                                prices=DistanceMatrixElementPricesRelStructure(
                                                                    distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:Europa_Spezial_Belgien@zone_Brussels_Agglo@008015750:1',
                                                                            version='01',
                                                                            amount=Decimal(29)
                                                                        ),
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:Europa_Spezial_Belgien@zone_Brussels_Agglo@008015750:2',
                                                                            version='01',
                                                                            amount=Decimal(39)
                                                                        ),
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:Europa_Spezial_Belgien@zone_Brussels_Agglo@008015750:3',
                                                                            version='01',
                                                                            amount=Decimal(49)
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
                            ),
                            validable_elements=ValidableElementsInFrameRelStructure(
                                validable_element=[
                                    ValidableElement(
                                        id='tap:domestic_train_ride',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'trainRide',
                                            ]
                                        ),
                                        validity_parameter_assignments=ValidityParameterAssignmentsRelStructure(
                                            access_right_parameter_assignment_dummy=[
                                                GenericParameterAssignment(
                                                    id='tap:domestic_train_ride',
                                                    version='01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Domestic>',
                                                        ]
                                                    ),
                                                    order=1,
                                                    type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:can_access'
                                                    ),
                                                    limitations=UsageParametersRelStructure(
                                                        choice=[
                                                            RoutingRef(
                                                                value='',
                                                                version='any',
                                                                ref='tap:domestic'
                                                            ),
                                                        ]
                                                    ),
                                                    validity_parameters=ValidityParametersRelStructure(
                                                        choice=[
                                                            ValidityParametersRelStructure.VehicleModes(
                                                                value=[
                                                                    AllPublicTransportModesEnumeration.RAIL,
                                                                ]
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ValidableElement(
                                        id='tap:international_train_ride',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'trainRide',
                                            ]
                                        ),
                                        validity_parameter_assignments=ValidityParameterAssignmentsRelStructure(
                                            access_right_parameter_assignment_dummy=[
                                                GenericParameterAssignment(
                                                    id='tap:international_train_ride',
                                                    version='01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'International>',
                                                        ]
                                                    ),
                                                    order=1,
                                                    type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:can_access'
                                                    ),
                                                    limitations=UsageParametersRelStructure(
                                                        choice=[
                                                            RoutingRef(
                                                                value='',
                                                                version='any',
                                                                ref='tap:international'
                                                            ),
                                                        ]
                                                    ),
                                                    validity_parameters=ValidityParametersRelStructure(
                                                        choice=[
                                                            ValidityParametersRelStructure.VehicleModes(
                                                                value=[
                                                                    AllPublicTransportModesEnumeration.RAIL,
                                                                ]
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ValidableElement(
                                        id='tap:upgrade@second-first',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'trainRide',
                                            ]
                                        ),
                                        validity_parameter_assignments=ValidityParameterAssignmentsRelStructure(
                                            access_right_parameter_assignment_dummy=[
                                                GenericParameterAssignment(
                                                    id='tap:upgrade@economy_first@From',
                                                    version='01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Upgradefrom economy first>',
                                                        ]
                                                    ),
                                                    order=1,
                                                    type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:can_purchase'
                                                    ),
                                                    validity_parameters=ValidityParametersRelStructure(
                                                        choice=[
                                                            FareClass(
                                                                value=FareClassEnumeration.ECONOMY_CLASS
                                                            ),
                                                            ValidityParametersRelStructure.VehicleModes(
                                                                value=[
                                                                    AllPublicTransportModesEnumeration.RAIL,
                                                                ]
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                GenericParameterAssignment(
                                                    id='tap:upgrade@economy_first@To',
                                                    version='01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Upgrade to first ',
                                                        ]
                                                    ),
                                                    order=2,
                                                    type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:can_purchase'
                                                    ),
                                                    validity_parameters=ValidityParametersRelStructure(
                                                        choice=[
                                                            FareClass(
                                                                value=FareClassEnumeration.FIRST_CLASS
                                                            ),
                                                            ValidityParametersRelStructure.VehicleModes(
                                                                value=[
                                                                    AllPublicTransportModesEnumeration.RAIL,
                                                                ]
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            usage_parameters=UsageParametersInFrameRelStructure(
                                usage_parameter_dummy=[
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
                                        minimum_age=16,
                                        companion_profiles=CompanionProfilesRelStructure(
                                            companion_profile_ref_or_companion_profile=[
                                                CompanionProfile(
                                                    id='tap:infant',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Accompanyiung Infants  under 5 are free max 3',
                                                        ]
                                                    ),
                                                    user_profile_ref=UserProfileRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:infant'
                                                    ),
                                                    minimum_number_of_persons=0,
                                                    maximum_number_of_persons=3,
                                                    discount_basis=DiscountBasisEnumeration.FREE
                                                ),
                                            ]
                                        )
                                    ),
                                    UserProfile(
                                        id='tap:infant',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Child Fare',
                                            ]
                                        ),
                                        prices=UsageParameterPricesRelStructure(
                                            usage_parameter_price_ref_or_usage_parameter_price_or_cell_ref=[
                                                UsageParameterPrice(
                                                    id='tap:infant',
                                                    version='any',
                                                    discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=DiscountingRuleRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:100%'
                                                    )
                                                ),
                                            ]
                                        ),
                                        type_of_concession_ref=TypeOfConcessionRef(
                                            value='',
                                            version='any',
                                            ref='tap:child'
                                        ),
                                        maximum_age=5,
                                        discount_basis=DiscountBasisEnumeration.FREE,
                                        companion_profiles=CompanionProfilesRelStructure(
                                            companion_profile_ref_or_companion_profile=[
                                                CompanionProfile(
                                                    id='tap:child',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Infants must have paying adult with them',
                                                        ]
                                                    ),
                                                    user_profile_ref=UserProfileRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:adult'
                                                    ),
                                                    minimum_number_of_persons=1,
                                                    discount_basis=DiscountBasisEnumeration.NONE
                                                ),
                                            ]
                                        )
                                    ),
                                    UserProfile(
                                        id='tap:disabled',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can have companion -50% discount',
                                            ]
                                        ),
                                        prices=UsageParameterPricesRelStructure(
                                            usage_parameter_price_ref_or_usage_parameter_price_or_cell_ref=[
                                                UsageParameterPrice(
                                                    id='tap:disabled',
                                                    version='any',
                                                    discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=DiscountingRuleRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:50%'
                                                    )
                                                ),
                                            ]
                                        ),
                                        type_of_concession_ref=TypeOfConcessionRef(
                                            value='',
                                            version='any',
                                            ref='tap:disabled'
                                        ),
                                        proof_required=[
                                            ProofOfIdentityEnumeration.MEMBERSHIP_CARD,
                                        ],
                                        companion_profiles=CompanionProfilesRelStructure(
                                            companion_profile_ref_or_companion_profile=[
                                                CompanionProfile(
                                                    id='tap:disabled_companion',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Disabled companion -80% discountEntitlementRequired',
                                                        ]
                                                    ),
                                                    prices=UsageParameterPricesRelStructure(
                                                        usage_parameter_price_ref_or_usage_parameter_price_or_cell_ref=[
                                                            UsageParameterPrice(
                                                                id='tap:disabled_companion',
                                                                version='any',
                                                                discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=DiscountingRuleRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='tap:80%'
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    user_profile_ref=UserProfileRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:adult'
                                                    ),
                                                    minimum_number_of_persons=0,
                                                    maximum_number_of_persons=1,
                                                    discount_basis=DiscountBasisEnumeration.DISCOUNT
                                                ),
                                            ]
                                        )
                                    ),
                                    RoundTrip(
                                        id='tap:single',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Single',
                                            ]
                                        ),
                                        trip_type=RoundTripTypeEnumeration.SINGLE
                                    ),
                                    RoundTrip(
                                        id='tap:return',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Return',
                                            ]
                                        ),
                                        trip_type=RoundTripTypeEnumeration.RETURN
                                    ),
                                    RoundTrip(
                                        id='tap:return_double',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Single',
                                            ]
                                        ),
                                        trip_type=RoundTripTypeEnumeration.RETURN,
                                        double_single_fare=True
                                    ),
                                    Reserving(
                                        id='tap:group_required',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Single',
                                            ]
                                        ),
                                        reserving_requirements=[
                                            ReservationEnumeration.RESERVATIONS_POSSIBLE,
                                        ],
                                        minimum_number_to_reserve=1,
                                        maximum_number_to_reserve=5,
                                        reservation_charge_type=ReservationChargeTypeEnumeration.SINGLE_FEE_FOR_RETURN_TRIP,
                                        fee_basis=PerBasisEnumeration.PER_PERSON,
                                        has_free_connecting_reservations=True,
                                        number_of_free_connecting_reservations=0,
                                        booking_arrangements_or_booking_arrangements=BookingArrangementsStructure(
                                            booking_methods=[
                                                BookingMethodEnumeration.OTHER,
                                            ],
                                            booking_url=InfoLinkStructure(
                                                value='www.bahn.de'
                                            )
                                        )
                                    ),
                                    Exchanging(
                                        id='tap:can_exchange',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can Exchange',
                                            ]
                                        ),
                                        prices=UsageParameterPricesRelStructure(
                                            usage_parameter_price_ref_or_usage_parameter_price_or_cell_ref=[
                                                UsageParameterPrice(
                                                    id='tap:exchanging',
                                                    version='any',
                                                    amount=Decimal('15.00')
                                                ),
                                            ]
                                        ),
                                        allowed=ResellTypeEnumeration.FULL,
                                        unused_tickets_only=True,
                                        resell_when=ResellWhenEnumeration.BEFORE_FIRST_USE,
                                        exchangable_from_any_time_or_exchangable_from_duration_or_exchangable_from_percent_use=XmlDuration("P91D"),
                                        exchangable_until_any_time_or_exchangable_until_duration_or_exchangable_until_percent_use=XmlDuration("-P1D"),
                                        has_fee=True,
                                        refund_basis=PerBasisEnumeration.PER_PERSON,
                                        number_of_exchanges_allowed=2
                                    ),
                                    Refunding(
                                        id='tap:can_refund',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can Refund',
                                            ]
                                        ),
                                        allowed=ResellTypeEnumeration.FULL,
                                        unused_tickets_only=True,
                                        resell_when=ResellWhenEnumeration.AFTER_FIRST_USE,
                                        exchangable_from_any_time_or_exchangable_from_duration_or_exchangable_from_percent_use=XmlDuration("P91D"),
                                        exchangable_until_any_time_or_exchangable_until_duration_or_exchangable_until_percent_use=XmlDuration("-P1D"),
                                        has_fee=True,
                                        refund_basis=PerBasisEnumeration.PER_PERSON
                                    ),
                                    Refunding(
                                        id='tap:partial_refund',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can Refund',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                '90% refund up to 1 day before travel',
                                            ]
                                        ),
                                        prices=UsageParameterPricesRelStructure(
                                            usage_parameter_price_ref_or_usage_parameter_price_or_cell_ref=[
                                                UsageParameterPrice(
                                                    id='tap:partial_refund',
                                                    version='any',
                                                    discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=LimitingRuleRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:90%'
                                                    )
                                                ),
                                            ]
                                        ),
                                        allowed=ResellTypeEnumeration.PARTIAL,
                                        unused_tickets_only=True,
                                        resell_when=ResellWhenEnumeration.BEFORE_FIRST_USE,
                                        exchangable_from_any_time_or_exchangable_from_duration_or_exchangable_from_percent_use=XmlDuration("P91D"),
                                        exchangable_until_any_time_or_exchangable_until_duration_or_exchangable_until_percent_use=XmlDuration("-P1D"),
                                        has_fee=True,
                                        refund_basis=PerBasisEnumeration.PER_PERSON
                                    ),
                                    Refunding(
                                        id='tap:partial_refund_before',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can Refund',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                '90% refund up to 1 day before travel',
                                            ]
                                        ),
                                        prices=UsageParameterPricesRelStructure(
                                            usage_parameter_price_ref_or_usage_parameter_price_or_cell_ref=[
                                                UsageParameterPrice(
                                                    id='tap:partial_refund_before',
                                                    version='any',
                                                    discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=LimitingRuleRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:90%'
                                                    )
                                                ),
                                            ]
                                        ),
                                        allowed=ResellTypeEnumeration.PARTIAL,
                                        unused_tickets_only=True,
                                        resell_when=ResellWhenEnumeration.AFTER_START_OF_VALIDITY,
                                        exchangable_from_any_time_or_exchangable_from_duration_or_exchangable_from_percent_use=XmlDuration("P91D"),
                                        exchangable_until_any_time_or_exchangable_until_duration_or_exchangable_until_percent_use=XmlDuration("-P1D"),
                                        has_fee=True,
                                        refund_basis=PerBasisEnumeration.PER_PERSON
                                    ),
                                    Refunding(
                                        id='tap:partial_refund_after',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can Refund',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                '50% refund up   after outbound leg',
                                            ]
                                        ),
                                        prices=UsageParameterPricesRelStructure(
                                            usage_parameter_price_ref_or_usage_parameter_price_or_cell_ref=[
                                                UsageParameterPrice(
                                                    id='tap:partial_refund_after',
                                                    version='any',
                                                    discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=DiscountingRuleRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:50%'
                                                    )
                                                ),
                                            ]
                                        ),
                                        allowed=ResellTypeEnumeration.PARTIAL,
                                        unused_tickets_only=True,
                                        resell_when=ResellWhenEnumeration.AFTER_FIRST_USE,
                                        has_fee=True,
                                        refund_basis=PerBasisEnumeration.PER_PERSON
                                    ),
                                    PurchaseWindow(
                                        id='tap:buy_within',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Buy at least one day, up to 91 days before',
                                            ]
                                        ),
                                        minimum_period_before_departure=XmlDuration("P1D"),
                                        maximum_period_before_departure=XmlDuration("P91D")
                                    ),
                                    Transferability(
                                        id='tap:can_transfer',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Cannot give  to someone else',
                                            ]
                                        ),
                                        can_transfer=False
                                    ),
                                    Routing(
                                        id='tap:return_same_way',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can give  to someone else',
                                            ]
                                        ),
                                        is_restricted=True,
                                        return_route_identical=True
                                    ),
                                    Routing(
                                        id='tap:unrestricted',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can give  to someone else',
                                            ]
                                        ),
                                        is_restricted=False,
                                        return_route_identical=False
                                    ),
                                    Routing(
                                        id='tap:international',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can give  to someone else',
                                            ]
                                        ),
                                        cross_border=True
                                    ),
                                    Routing(
                                        id='tap:domestic',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can give  to someone else',
                                            ]
                                        ),
                                        cross_border=False
                                    ),
                                    Interchanging(
                                        id='tap:limited',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can give  to someone else',
                                            ]
                                        ),
                                        from_mode=AllPublicTransportModesEnumeration.RAIL,
                                        to_mode=AllPublicTransportModesEnumeration.RAIL,
                                        maximum_number_of_interchanges=5,
                                        maximum_time_to_make_atransfer=XmlDuration("PT30M"),
                                        can_break_journey=False
                                    ),
                                    UsageValidityPeriod(
                                        id='tap:monthly',
                                        version='any',
                                        validity_period_type=UsageValidityTypeEnumeration.MONTHLY_PASS,
                                        standard_duration=XmlDuration("PT1M")
                                    ),
                                    UsageValidityPeriod(
                                        id='tap:single',
                                        version='any',
                                        validity_period_type=UsageValidityTypeEnumeration.SINGLE_TRIP,
                                        standard_duration=XmlDuration("PT6M")
                                    ),
                                    UsageValidityPeriod(
                                        id='tap:return',
                                        version='any',
                                        validity_period_type=UsageValidityTypeEnumeration.RETURN_TRIP,
                                        usage_trigger=UsageTriggerEnumeration.END_OUTBOUND_RIDE,
                                        standard_duration=XmlDuration("PT6M")
                                    ),
                                    MinimumStay(
                                        id='tap:minimum_stay',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Minimum stay for one day',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_products=FareProductsInFrameRelStructure(
                                fare_product_dummy=[
                                    PreassignedFareProduct(
                                        id='tap:Irt_Product',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Standard    ',
                                            ]
                                        ),
                                        condition_summary=ConditionSummary(
                                            provides_card=True,
                                            has_travel_time_restrictions=True,
                                            has_route_restrictions=True,
                                            train_restrictions=TrainRestrictionsEnumeration.RESTRICTED,
                                            can_break_journey=False,
                                            is_refundable=True,
                                            is_exchangable=True,
                                            allow_additional_discounts=True,
                                            allow_companion_discounts=True,
                                            has_purchase_conditions=True,
                                            requires_reservation=False,
                                            has_reservation_fee=True
                                        ),
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElementRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:international_train_ride'
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='tap:Nrt_Product_01',
                                                    version='01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Product covers domestic trips',
                                                        ]
                                                    ),
                                                    order=1,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='01',
                                                        ref='tap:domestic_train_ride'
                                                    )
                                                ),
                                                AccessRightInProduct(
                                                    id='tap:Nrt_Product_02',
                                                    version='01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Product covers international trips',
                                                        ]
                                                    ),
                                                    order=2,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='01',
                                                        ref='tap:international_train_ride'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            distribution_channels=DistributionChannelsInFrameRelStructure(
                                distribution_channel=[
                                    DistributionChannel(
                                        id='tap:internet_sales',
                                        version='01',
                                        short_name=MultilingualString(
                                            content=[
                                                'Internet sales',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    id='tap:internet_sales@de',
                                                    version='01',
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Internetverkauf',
                                                        ]
                                                    ),
                                                    order=1
                                                ),
                                                AlternativeName(
                                                    id='tap:internet_sales@fr',
                                                    version='01',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            "A vendre par l'internet",
                                                        ]
                                                    ),
                                                    order=2
                                                ),
                                            ]
                                        ),
                                        is_obligatory=False
                                    ),
                                    DistributionChannel(
                                        id='tap:ticket_counter',
                                        version='01',
                                        short_name=MultilingualString(
                                            content=[
                                                'Ticket counter sale',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    id='tap:ticket_counter@de',
                                                    version='01',
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Schalter',
                                                        ]
                                                    ),
                                                    order=1
                                                ),
                                                AlternativeName(
                                                    id='tap:ticket_counter@fr',
                                                    version='01',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'A vendre par le guichet',
                                                        ]
                                                    ),
                                                    order=2
                                                ),
                                            ]
                                        ),
                                        is_obligatory=False
                                    ),
                                ]
                            ),
                            sales_offer_packages=SalesOfferPackagesInFrameRelStructure(
                                sales_offer_package=[
                                    SalesOfferPackage(
                                        id='tap:Irt_Product-SOP',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='tap:Standard',
                                                        version='01',
                                                        day_types=DayTypesRelStructure(
                                                            day_type_ref_or_day_type_dummy=[
                                                                DayType(
                                                                    id='tap:Standard',
                                                                    version='01',
                                                                    properties=PropertiesOfDayRelStructure(
                                                                        property_of_day=[
                                                                            PropertyOfDay(
                                                                                days_of_week=[
                                                                                    DayOfWeekEnumeration.EVERYDAY,
                                                                                ]
                                                                            ),
                                                                        ]
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Standard Fare',
                                            ]
                                        ),
                                        validity_parameter_assignments=GenericParameterAssignmentsRelStructure(
                                            generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                GenericParameterAssignment(
                                                    id='tap:Irt_Product-SOP@conditions',
                                                    version='01',
                                                    order=1,
                                                    type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:condition_of_use'
                                                    ),
                                                    limitations=UsageParametersRelStructure(
                                                        choice=[
                                                            ExchangingRef(
                                                                value='',
                                                                version='any',
                                                                ref='tap:can_exchange'
                                                            ),
                                                            InterchangingRef(
                                                                value='',
                                                                version='any',
                                                                ref='tap:limited'
                                                            ),
                                                            MinimumStayRef(
                                                                value='',
                                                                version='any',
                                                                ref='tap:minimum_stay'
                                                            ),
                                                            PurchaseWindowRef(
                                                                value='',
                                                                version='any',
                                                                ref='tap:buy_within'
                                                            ),
                                                            RefundingRef(
                                                                value='',
                                                                version='any',
                                                                ref='tap:can_refund'
                                                            ),
                                                            TransferabilityRef(
                                                                value='',
                                                                version='any',
                                                                ref='tap:can_transfer'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                GenericParameterAssignment(
                                                    id='tap:Irt_Product@train_categories',
                                                    version='01',
                                                    order=2,
                                                    includes_grouping_type=LogicalOperationEnumeration.XOR,
                                                    includes=GenericParameterAssignmentsRelStructure(
                                                        generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                            GenericParameterAssignment(
                                                                id='tap:Irt_Product-SOP@access@ice',
                                                                version='01',
                                                                order=1,
                                                                is_allowed=True,
                                                                type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='tap:can_access'
                                                                ),
                                                                validity_parameters=ValidityParametersRelStructure(
                                                                    choice=[
                                                                        TypeOfProductCategoryRef(
                                                                            value='',
                                                                            version='any',
                                                                            ref='tap:ice'
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                            GenericParameterAssignment(
                                                                id='tap:Irt_Product-SOP@access@tha',
                                                                version='01',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Not allowed on Thalys',
                                                                    ]
                                                                ),
                                                                order=2,
                                                                is_allowed=False,
                                                                type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='tap:can_access'
                                                                ),
                                                                validity_parameters=ValidityParametersRelStructure(
                                                                    choice=[
                                                                        TypeOfProductCategoryRef(
                                                                            value='',
                                                                            version='any',
                                                                            ref='tap:tha'
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                GenericParameterAssignment(
                                                    id='tap:Irt_Product@trains',
                                                    version='01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Not allowed on train 123',
                                                        ]
                                                    ),
                                                    order=3,
                                                    is_allowed=False,
                                                    validity_parameter_grouping_type=LogicalOperationEnumeration.NOT,
                                                    validity_parameters=ValidityParametersRelStructure(
                                                        choice=[
                                                            TrainNumberRef(
                                                                value='',
                                                                ref='tap:123'
                                                            ),
                                                            TrainNumberRef(
                                                                value='',
                                                                ref='tap:155'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        distribution_assignments=DistributionAssignmentsRelStructure(
                                            distribution_assignment_ref_or_distribution_assignment=[
                                                DistributionAssignment(
                                                    id='tap:Irt_ProductPackage',
                                                    version='01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Sell ony  on internet',
                                                        ]
                                                    ),
                                                    order=1,
                                                    distribution_rights=[
                                                        DistributionRightsEnumeration.SELL,
                                                    ],
                                                    all_distribution_channels_ref_or_group_of_distribution_channels_ref_or_distribution_channel_ref=DistributionChannelRef(
                                                        value='',
                                                        version='01',
                                                        ref='tap:internet_sales'
                                                    ),
                                                    distribution_channel_type=DistributionChannelTypeEnumeration.ONLINE,
                                                    allowed_in_channel=True,
                                                    restricted_to_channel=True,
                                                    choice_1=OperatorRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:0088'
                                                    )
                                                ),
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='tap:Standard_01',
                                                    version='01',
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='01',
                                                        ref='tap:Irt_Product'
                                                    ),
                                                    order=1
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            groups_of_sales_offer_packages=GroupsOfSalesOfferPackagesInFrameRelStructure(
                                group_of_sales_offer_packages=[
                                    GroupOfSalesOfferPackages(
                                        id='tap:B2TariffRange01',
                                        version='01',
                                        distribution_assignments=DistributionAssignmentsRelStructure(
                                            distribution_assignment_ref_or_distribution_assignment=[
                                                DistributionAssignment(
                                                    id='tap:B2TariffRange01_01',
                                                    version='01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Can sell in France',
                                                        ]
                                                    ),
                                                    order=1,
                                                    distribution_rights=[
                                                        DistributionRightsEnumeration.SELL,
                                                    ],
                                                    all_countries_ref_or_country_ref=CountryRef(
                                                        value='',
                                                        ref=IanaCountryTldEnumeration.FR
                                                    ),
                                                    allowed_in_country=True,
                                                    all_distribution_channels_ref_or_group_of_distribution_channels_ref_or_distribution_channel_ref=DistributionChannelRef(
                                                        value='',
                                                        version='01',
                                                        ref='tap:internet_sales'
                                                    ),
                                                    distribution_channel_type=DistributionChannelTypeEnumeration.ONLINE,
                                                    allowed_in_channel=True,
                                                    choice_1=OperatorRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:0087'
                                                    )
                                                ),
                                                DistributionAssignment(
                                                    id='tap:B2TariffRange01_02',
                                                    version='01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Can sell in Belgium',
                                                        ]
                                                    ),
                                                    order=2,
                                                    distribution_rights=[
                                                        DistributionRightsEnumeration.SELL,
                                                    ],
                                                    all_countries_ref_or_country_ref=CountryRef(
                                                        value='',
                                                        ref=IanaCountryTldEnumeration.FR
                                                    ),
                                                    allowed_in_country=True,
                                                    all_distribution_channels_ref_or_group_of_distribution_channels_ref_or_distribution_channel_ref=DistributionChannelRef(
                                                        value='',
                                                        version='01',
                                                        ref='tap:internet_sales'
                                                    ),
                                                    distribution_channel_type=DistributionChannelTypeEnumeration.ONLINE,
                                                    allowed_in_channel=True,
                                                    choice_1=OperatorRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:0088'
                                                    )
                                                ),
                                                DistributionAssignment(
                                                    id='tap:B2TariffRange01_03',
                                                    version='01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Can sell in Germany',
                                                        ]
                                                    ),
                                                    order=3,
                                                    distribution_rights=[
                                                        DistributionRightsEnumeration.SELL,
                                                    ],
                                                    all_countries_ref_or_country_ref=CountryRef(
                                                        value='',
                                                        ref=IanaCountryTldEnumeration.FR
                                                    ),
                                                    allowed_in_country=True,
                                                    all_distribution_channels_ref_or_group_of_distribution_channels_ref_or_distribution_channel_ref=DistributionChannelRef(
                                                        value='',
                                                        version='01',
                                                        ref='tap:internet_sales'
                                                    ),
                                                    distribution_channel_type=DistributionChannelTypeEnumeration.ONLINE,
                                                    allowed_in_channel=True,
                                                    choice_1=OperatorRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:0080'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='tap:res01',
                            version='any',
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='tap:res01',
                                        version='any',
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='tap:res01@transferor_RU',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'Company code of transferor RU',
                                                        ]
                                                    ),
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.PLANNING,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='tap:0087'
                                                    )
                                                ),
                                                ResponsibilityRoleAssignment(
                                                    id='tap:res01@participating_RU',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'Company code of participating RU',
                                                        ]
                                                    ),
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.OPERATION,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='tap:0087'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    TypeOfFrame(
                                        id='uic:B3',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tap/TSI special  Fares',
                                            ]
                                        )
                                    ),
                                    ValueSet(
                                        id='tap:Types_of_ProductCategory',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Product Category',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfProductCategory(
                                                    id='tap:tha',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Adult',
                                                        ]
                                                    )
                                                ),
                                                TypeOfProductCategory(
                                                    id='tap:ice',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Child',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_PRODUCT_CATEGORY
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
                                                    id='tap:disabled',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Child',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_CONCESSION
                                    ),
                                    ValueSet(
                                        id='tap:B.1.1:0',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Tariff',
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
                                                    id='tap:can_use_to_pay_for',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Gives ability  to purchase automatically using smartcard',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_ACCESS_RIGHT_ASSIGNMENT
                                    ),
                                    ValueSet(
                                        id='tap:Classes_for_Tap_fares',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Facility for fare calculation',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFacility(
                                                    id='tap:available_classes',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Class available on the train',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFacility(
                                                    id='tap:for_Fare_Calculation',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Classes required for fare calculation',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFacility(
                                                    id='tap:for_Supplement_Calculation',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Classes required for supplement calculation',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FACILITY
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
                                        id='tap:0019',
                                        version='any',
                                        public_code=PublicCodeStructure(
                                            value='THA'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Thalys',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Thalys',
                                            ]
                                        )
                                    ),
                                    Operator(
                                        id='tap:0080',
                                        version='any',
                                        public_code=PublicCodeStructure(
                                            value='DB'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Deutsche Bahn',
                                            ]
                                        )
                                    ),
                                    Operator(
                                        id='tap:0087',
                                        version='any',
                                        public_code=PublicCodeStructure(
                                            value='SNCF'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'SNCF',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'SNCF',
                                            ]
                                        )
                                    ),
                                    Operator(
                                        id='tap:0088',
                                        version='any',
                                        public_code=PublicCodeStructure(
                                            value='SNCB/NMBS'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Belgium Railways',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Belgium Railways',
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
