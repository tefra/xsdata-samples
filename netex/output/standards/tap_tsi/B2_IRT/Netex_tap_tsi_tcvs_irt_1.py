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
from netex.models.connection import Connection
from netex.models.connection_ref_structure import ConnectionRefStructure
from netex.models.country_ref import CountryRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_of_week_enumeration import DayOfWeekEnumeration
from netex.models.delivery_variant import DeliveryVariant
from netex.models.delivery_variants_rel_structure import DeliveryVariantsRelStructure
from netex.models.discount_basis_enumeration import DiscountBasisEnumeration
from netex.models.discounting_rule import DiscountingRule
from netex.models.discounting_rule_ref import DiscountingRuleRef
from netex.models.distance_matrix_element import DistanceMatrixElement
from netex.models.distance_matrix_element_ref import DistanceMatrixElementRef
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
from netex.models.fare_frame import FareFrame
from netex.models.fare_point_in_pattern import FarePointInPattern
from netex.models.fare_points_in_pattern_rel_structure import FarePointsInPatternRelStructure
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_scheduled_stop_point import FareScheduledStopPoint
from netex.models.fare_scheduled_stop_point_ref import FareScheduledStopPointRef
from netex.models.fare_scheduled_stop_points_in_frame_rel_structure import FareScheduledStopPointsInFrameRelStructure
from netex.models.fare_tables_in_frame_rel_structure import FareTablesInFrameRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignmentsRelStructure
from netex.models.group_check_in_enumeration import GroupCheckInEnumeration
from netex.models.group_of_distance_matrix_elements import GroupOfDistanceMatrixElements
from netex.models.group_of_distance_matrix_elements_ref import GroupOfDistanceMatrixElementsRef
from netex.models.group_of_sales_offer_packages import GroupOfSalesOfferPackages
from netex.models.group_ticket import GroupTicket
from netex.models.group_ticket_ref import GroupTicketRef
from netex.models.groups_of_distance_matrix_elements_rel_structure import GroupsOfDistanceMatrixElementsRelStructure
from netex.models.groups_of_sales_offer_packages_in_frame_rel_structure import GroupsOfSalesOfferPackagesInFrameRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.info_link_structure import InfoLinkStructure
from netex.models.interchanging import Interchanging
from netex.models.interchanging_ref import InterchangingRef
from netex.models.logical_operation_enumeration import LogicalOperationEnumeration
from netex.models.minimum_stay import MinimumStay
from netex.models.minimum_stay_ref import MinimumStayRef
from netex.models.modification_enumeration import ModificationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.notice import Notice
from netex.models.notice_assignment import NoticeAssignment
from netex.models.notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from netex.models.notice_ref import NoticeRef
from netex.models.notices_in_frame_rel_structure import NoticesInFrameRelStructure
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_version_structure import OrganisationVersionStructure
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.per_basis_enumeration import PerBasisEnumeration
from netex.models.point_refs_rel_structure import PointRefsRelStructure
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.preassigned_fare_product_ref import PreassignedFareProductRef
from netex.models.priceable_object_refs_rel_structure import PriceableObjectRefsRelStructure
from netex.models.pricing_parameter_set import PricingParameterSet
from netex.models.pricing_rule import PricingRule
from netex.models.pricing_rule_ref import PricingRuleRef
from netex.models.pricing_rules_rel_structure import PricingRulesRelStructure
from netex.models.proof_of_identity_enumeration import ProofOfIdentityEnumeration
from netex.models.properties_of_day_rel_structure import PropertiesOfDayRelStructure
from netex.models.property_of_day import PropertyOfDay
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.purchase_window import PurchaseWindow
from netex.models.purchase_window_ref import PurchaseWindowRef
from netex.models.purpose_of_grouping import PurposeOfGrouping
from netex.models.purpose_of_grouping_ref import PurposeOfGroupingRef
from netex.models.refunding import Refunding
from netex.models.refunding_ref import RefundingRef
from netex.models.resell_type_enumeration import ResellTypeEnumeration
from netex.models.resell_when_enumeration import ResellWhenEnumeration
from netex.models.reservation_charge_type_enumeration import ReservationChargeTypeEnumeration
from netex.models.reservation_enumeration import ReservationEnumeration
from netex.models.reserving import Reserving
from netex.models.resource_frame import ResourceFrame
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
from netex.models.sales_offer_package_price_versioned_child_structure import SalesOfferPackagePriceVersionedChildStructure
from netex.models.sales_offer_package_prices_rel_structure import SalesOfferPackagePricesRelStructure
from netex.models.sales_offer_package_ref_structure import SalesOfferPackageRefStructure
from netex.models.sales_offer_package_substitution import SalesOfferPackageSubstitution
from netex.models.sales_offer_package_substitutions_rel_structure import SalesOfferPackageSubstitutionsRelStructure
from netex.models.sales_offer_packages_in_frame_rel_structure import SalesOfferPackagesInFrameRelStructure
from netex.models.scheduled_stop_point_derived_view_structure import ScheduledStopPointDerivedViewStructure
from netex.models.scheduled_stop_point_view import ScheduledStopPointView
from netex.models.series_constraint import SeriesConstraint
from netex.models.series_constraints_rel_structure import SeriesConstraintsRelStructure
from netex.models.series_presentation_enumeration import SeriesPresentationEnumeration
from netex.models.series_type_enumeration import SeriesTypeEnumeration
from netex.models.service_frame import ServiceFrame
from netex.models.standard_fare_table import StandardFareTable
from netex.models.standard_fare_table_ref import StandardFareTableRef
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.tariff import Tariff
from netex.models.tariff_basis_enumeration import TariffBasisEnumeration
from netex.models.tariff_ref import TariffRef
from netex.models.tariff_refs_rel_structure import TariffRefsRelStructure
from netex.models.tariff_zone import TariffZone
from netex.models.tariff_zone_ref import TariffZoneRef
from netex.models.tariff_zones_in_frame_rel_structure import TariffZonesInFrameRelStructure
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.train_number_ref import TrainNumberRef
from netex.models.train_restrictions_enumeration import TrainRestrictionsEnumeration
from netex.models.transferability import Transferability
from netex.models.transferability_ref import TransferabilityRef
from netex.models.transfers_in_frame_rel_structure import TransfersInFrameRelStructure
from netex.models.type_of_access_right_assignment import TypeOfAccessRightAssignment
from netex.models.type_of_access_right_assignment_ref import TypeOfAccessRightAssignmentRef
from netex.models.type_of_concession import TypeOfConcession
from netex.models.type_of_concession_ref import TypeOfConcessionRef
from netex.models.type_of_delivery_variant_ref import TypeOfDeliveryVariantRef
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.type_of_notice_ref import TypeOfNoticeRef
from netex.models.type_of_product_category import TypeOfProductCategory
from netex.models.type_of_product_category_ref import TypeOfProductCategoryRef
from netex.models.type_of_tariff import TypeOfTariff
from netex.models.type_of_tariff_ref import TypeOfTariffRef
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
from netex.models.zone_derived_view_structure import ZoneDerivedViewStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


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
                id='tap:CF001',
                version='1',
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    version='any',
                    ref='uic:B2'
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='tap:tap:tap',
                            xmlns='zbt',
                            xmlns_url='http://www.era.eu/ru',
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
                            id='tap:IRTExample',
                            modification=ModificationEnumeration.REVISE,
                            version='any',
                            tariff_zones=TariffZonesInFrameRelStructure(
                                tariff_zone_dummy=[
                                    TariffZone(
                                        id='tap:zoneA',
                                        version='01',
                                        members=PointRefsRelStructure(
                                            choice=[
                                                FareScheduledStopPointRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:16043'
                                                ),
                                                FareScheduledStopPointRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:26002'
                                                ),
                                            ]
                                        )
                                    ),
                                    TariffZone(
                                        id='tap:zoneB',
                                        version='01',
                                        members=PointRefsRelStructure(
                                            choice=[
                                                FareScheduledStopPointRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:17001'
                                                ),
                                                FareScheduledStopPointRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:17002'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='tap:IRTExample',
                            version='any',
                            pricing_parameter_set=PricingParameterSet(
                                id='tap:tapway',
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
                            notices=NoticesInFrameRelStructure(
                                notice=[
                                    Notice(
                                        id='tap:SeriesInfo123',
                                        version='01',
                                        text=MultilingualString(
                                            content=[
                                                'Infor 123 text ',
                                            ]
                                        ),
                                        type_of_notice_ref=TypeOfNoticeRef(
                                            value='',
                                            ref='tap:seriesInfo'
                                        ),
                                        variants=DeliveryVariantsRelStructure(
                                            delivery_variant=[
                                                DeliveryVariant(
                                                    id='tap:SeriesInfo123@of',
                                                    version='01',
                                                    type_of_delivery_variant_ref=TypeOfDeliveryVariantRef(
                                                        value='',
                                                        ref='tap:seriesInfoOfficial'
                                                    ),
                                                    variant_text=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'text line 1  im Deutsch  / text line 2  im Deutsch  / text line 3  im Deutsch  / text line 4  im Deutsch   ',
                                                        ]
                                                    )
                                                ),
                                                DeliveryVariant(
                                                    id='tap:SeriesInfo123@fr',
                                                    version='01',
                                                    type_of_delivery_variant_ref=TypeOfDeliveryVariantRef(
                                                        value='',
                                                        ref='tap:seriesInfoFr'
                                                    ),
                                                    variant_text=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'text line 1  en francais / text line 2 en francais / text line 3  en francais  / text line 4  en francais  ',
                                                        ]
                                                    )
                                                ),
                                                DeliveryVariant(
                                                    id='tap:SeriesInfo123@de',
                                                    version='01',
                                                    type_of_delivery_variant_ref=TypeOfDeliveryVariantRef(
                                                        value='',
                                                        ref='tap:seriesInfoDe'
                                                    ),
                                                    variant_text=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'text line 1  im Deutsch  / text line 2  im Deutsch  / text line 3  im Deutsch  / text line 4  im Deutsch   ',
                                                        ]
                                                    )
                                                ),
                                                DeliveryVariant(
                                                    id='tap:SeriesInfo123@en',
                                                    version='01',
                                                    type_of_delivery_variant_ref=TypeOfDeliveryVariantRef(
                                                        value='',
                                                        ref='tap:seriesInfoEn'
                                                    ),
                                                    variant_text=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'text line 1  in English / text line 2  in English/ text line 3  in English / text line 4  in English  ',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_scheduled_stop_points=FareScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point_or_fare_scheduled_stop_point=[
                                    FareScheduledStopPoint(
                                        id='tap:04711',
                                        version='01',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Forbach',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:05800',
                                        version='01',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Paris Est',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:06300',
                                        version='01',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Paris Austerlitz',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Paris Austerlitz',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:07814',
                                        version='01',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Bordeaux',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:16043',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Erfurt',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        name_on_routing=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Erfurt',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:26002',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Hof',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        name_on_routing=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Hof',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:23002',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Halle',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        name_on_routing=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Halle',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:27359',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Schwerin',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:213001',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Nurnberg',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:213002',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Berlin',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:17001',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Marktredwitz',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:17002',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Wuerrzburg',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:17043',
                                        version='01',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Hannover',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:999123',
                                        version='01',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Nurnberg',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:99234',
                                        version='01',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Berlin',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='tap:Tariff01',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Standard route based Fare table 1',
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='tap:0106'
                                        ),
                                        type_of_tariff_ref=TypeOfTariffRef(
                                            value='',
                                            version='any',
                                            ref='tap:B.1.1:01'
                                        ),
                                        tariff_basis=TariffBasisEnumeration.ROUTE,
                                        return_fare_twice_single=True,
                                        groups_of_distance_matrix_elements=GroupsOfDistanceMatrixElementsRelStructure(
                                            group_of_distance_matrix_elements_ref_or_group_of_distance_matrix_elements=[
                                                GroupOfDistanceMatrixElements(
                                                    id='tap:groupedOD_01',
                                                    version='01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Group of common routes',
                                                        ]
                                                    ),
                                                    members=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElement(
                                                                id='tap:groupedOD_01_01',
                                                                version='01',
                                                                choice=ScheduledStopPointDerivedViewStructure(
                                                                    scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                        value='',
                                                                        ref='tap:999123'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Nurnberg',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Nurnberg',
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
                                                                            'Berlin',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Berlin',
                                                                        ]
                                                                    )
                                                                )
                                                            ),
                                                            DistanceMatrixElement(
                                                                id='tap:groupedOD_01_02',
                                                                version='01',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Marktredwitz toHannover',
                                                                    ]
                                                                ),
                                                                choice=ScheduledStopPointDerivedViewStructure(
                                                                    scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                        value='',
                                                                        ref='tap:17001'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Marktredwitz',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Marktredwitz',
                                                                        ]
                                                                    )
                                                                ),
                                                                choice_1=ScheduledStopPointDerivedViewStructure(
                                                                    scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                        value='',
                                                                        ref='tap:17043'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Hannover',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Hannover',
                                                                        ]
                                                                    )
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                GroupOfDistanceMatrixElements(
                                                    id='tap:series_list',
                                                    version='01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'List of the DIstance matrix elements in the  Tariff',
                                                        ]
                                                    ),
                                                    members=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElement(
                                                                id='tap:series555',
                                                                version='01',
                                                                choice=ScheduledStopPointDerivedViewStructure(
                                                                    scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                        value='',
                                                                        version='01',
                                                                        ref='tap:999123'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Nurnberg',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Nurnberg',
                                                                        ]
                                                                    )
                                                                ),
                                                                choice_1=ScheduledStopPointDerivedViewStructure(
                                                                    scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                        value='',
                                                                        version='01',
                                                                        ref='tap:99234'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Berlin',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Berlin',
                                                                        ]
                                                                    )
                                                                ),
                                                                series_constraints=SeriesConstraintsRelStructure(
                                                                    series_constraint_ref_or_series_constraint=[
                                                                        SeriesConstraint(
                                                                            id='tap:series555',
                                                                            version='01',
                                                                            notice_assignments=NoticeAssignmentsRelStructure(
                                                                                sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                                                    NoticeAssignment(
                                                                                        id='tap:series555',
                                                                                        version='01',
                                                                                        order=1,
                                                                                        notice_ref_or_group_of_notices_ref_or_notice=NoticeRef(
                                                                                            value='',
                                                                                            version='01',
                                                                                            ref='tap:SeriesInfo123'
                                                                                        )
                                                                                    ),
                                                                                ]
                                                                            ),
                                                                            discounting_rule_ref_or_pricing_rule_ref=PricingRuleRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='tap:route'
                                                                            ),
                                                                            itinerary=MultilingualString(
                                                                                content=[
                                                                                    '(Erfurt/Hof)*Halle*Schwerin',
                                                                                ]
                                                                            ),
                                                                            series_type=SeriesTypeEnumeration.STATION_TO_STATION,
                                                                            fare_points_in_pattern=[
                                                                                FarePointsInPatternRelStructure(
                                                                                    fare_point_in_pattern_ref_or_fare_point_in_pattern=[
                                                                                        FarePointInPattern(
                                                                                            id='tap:55501',
                                                                                            version='01',
                                                                                            order=1,
                                                                                            scheduled_stop_point_view=ScheduledStopPointView(
                                                                                                scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                                                    value='',
                                                                                                    version='01',
                                                                                                    ref='tap:16043'
                                                                                                ),
                                                                                                name=MultilingualString(
                                                                                                    content=[
                                                                                                        'Erfurt',
                                                                                                    ]
                                                                                                )
                                                                                            ),
                                                                                            abridgement_ranking=2,
                                                                                            presentation_position=SeriesPresentationEnumeration.OPTIONAL_LEFT
                                                                                        ),
                                                                                        FarePointInPattern(
                                                                                            id='tap:55502',
                                                                                            version='01',
                                                                                            order=2,
                                                                                            scheduled_stop_point_view=ScheduledStopPointView(
                                                                                                scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                                                    value='',
                                                                                                    version='01',
                                                                                                    ref='tap:26002'
                                                                                                ),
                                                                                                name=MultilingualString(
                                                                                                    content=[
                                                                                                        'Hof',
                                                                                                    ]
                                                                                                )
                                                                                            ),
                                                                                            abridgement_ranking=2,
                                                                                            presentation_position=SeriesPresentationEnumeration.OPTIONAL_RIGHT
                                                                                        ),
                                                                                        FarePointInPattern(
                                                                                            id='tap:55503',
                                                                                            version='01',
                                                                                            order=3,
                                                                                            scheduled_stop_point_view=ScheduledStopPointView(
                                                                                                scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                                                    value='',
                                                                                                    version='01',
                                                                                                    ref='tap:23002'
                                                                                                ),
                                                                                                name=MultilingualString(
                                                                                                    content=[
                                                                                                        'Halle',
                                                                                                    ]
                                                                                                )
                                                                                            ),
                                                                                            presentation_position=SeriesPresentationEnumeration.REQUIRED
                                                                                        ),
                                                                                        FarePointInPattern(
                                                                                            id='tap:55504',
                                                                                            version='01',
                                                                                            order=4,
                                                                                            scheduled_stop_point_view=ScheduledStopPointView(
                                                                                                scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                                                    value='',
                                                                                                    version='01',
                                                                                                    ref='tap:27359'
                                                                                                ),
                                                                                                name=MultilingualString(
                                                                                                    content=[
                                                                                                        'Schwerin',
                                                                                                    ]
                                                                                                )
                                                                                            ),
                                                                                            abridgement_ranking=2,
                                                                                            presentation_position=SeriesPresentationEnumeration.REQUIRED
                                                                                        ),
                                                                                    ]
                                                                                ),
                                                                            ],
                                                                            order=1
                                                                        ),
                                                                    ]
                                                                ),
                                                                tariffs=TariffRefsRelStructure(
                                                                    tariff_ref=[
                                                                        TariffRef(
                                                                            value='',
                                                                            version='01',
                                                                            ref='tap:Tariff01'
                                                                        ),
                                                                    ]
                                                                ),
                                                                fare_table_ref=StandardFareTableRef(
                                                                    value='',
                                                                    version='01',
                                                                    ref='tap:FareTable_555'
                                                                )
                                                            ),
                                                            DistanceMatrixElement(
                                                                id='tap:series777',
                                                                version='01',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Marktredwitz toHannover',
                                                                    ]
                                                                ),
                                                                choice=ScheduledStopPointDerivedViewStructure(
                                                                    scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                        value='',
                                                                        version='01',
                                                                        ref='tap:17001'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Marktredwitz',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Marktredwitz',
                                                                        ]
                                                                    )
                                                                ),
                                                                choice_1=ScheduledStopPointDerivedViewStructure(
                                                                    scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                        value='',
                                                                        version='01',
                                                                        ref='tap:17043'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Hannover',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Hannover',
                                                                        ]
                                                                    )
                                                                ),
                                                                series_constraints=SeriesConstraintsRelStructure(
                                                                    series_constraint_ref_or_series_constraint=[
                                                                        SeriesConstraint(
                                                                            id='tap:series777',
                                                                            version='01',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Example or required route',
                                                                                ]
                                                                            ),
                                                                            discounting_rule_ref_or_pricing_rule_ref=PricingRuleRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='tap:route'
                                                                            ),
                                                                            itinerary=MultilingualString(
                                                                                content=[
                                                                                    '* Wuerrzburg  ',
                                                                                ]
                                                                            ),
                                                                            series_type=SeriesTypeEnumeration.STATION_TO_STATION,
                                                                            fare_points_in_pattern=[
                                                                                FarePointsInPatternRelStructure(
                                                                                    fare_point_in_pattern_ref_or_fare_point_in_pattern=[
                                                                                        FarePointInPattern(
                                                                                            id='tap:77701',
                                                                                            version='01',
                                                                                            order=1,
                                                                                            scheduled_stop_point_view=ScheduledStopPointView(
                                                                                                scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                                                    value='',
                                                                                                    version='01',
                                                                                                    ref='tap:17002'
                                                                                                ),
                                                                                                short_name=MultilingualString(
                                                                                                    content=[
                                                                                                        'Wuerrzburg',
                                                                                                    ]
                                                                                                )
                                                                                            ),
                                                                                            presentation_position=SeriesPresentationEnumeration.REQUIRED
                                                                                        ),
                                                                                    ]
                                                                                ),
                                                                            ],
                                                                            order=1
                                                                        ),
                                                                    ]
                                                                ),
                                                                tariffs=TariffRefsRelStructure(
                                                                    tariff_ref=[
                                                                        TariffRef(
                                                                            value='',
                                                                            version='01',
                                                                            ref='tap:Tariff01'
                                                                        ),
                                                                    ]
                                                                ),
                                                                fare_table_ref=StandardFareTableRef(
                                                                    value='',
                                                                    version='01',
                                                                    ref='tap:FareTable_777'
                                                                )
                                                            ),
                                                            DistanceMatrixElement(
                                                                id='tap:series1234',
                                                                version='01',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Example with onward connection code',
                                                                    ]
                                                                ),
                                                                choice=ScheduledStopPointDerivedViewStructure(
                                                                    scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                        value='',
                                                                        version='01',
                                                                        ref='tap:04711'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='fr',
                                                                        content=[
                                                                            'Forbach',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='fr',
                                                                        content=[
                                                                            'Forbach',
                                                                        ]
                                                                    )
                                                                ),
                                                                choice_1=ScheduledStopPointDerivedViewStructure(
                                                                    scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                        value='',
                                                                        version='01',
                                                                        ref='tap:05800'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='fr',
                                                                        content=[
                                                                            'Paris Est',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='fr',
                                                                        content=[
                                                                            'Paris Est',
                                                                        ]
                                                                    )
                                                                ),
                                                                series_constraints=SeriesConstraintsRelStructure(
                                                                    series_constraint_ref_or_series_constraint=[
                                                                        SeriesConstraint(
                                                                            id='tap:series1234',
                                                                            version='01',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Example with onward connection code',
                                                                                ]
                                                                            ),
                                                                            from_connection_ref=ConnectionRefStructure(
                                                                                value='',
                                                                                version='01',
                                                                                ref='tap:99'
                                                                            ),
                                                                            order=1
                                                                        ),
                                                                    ]
                                                                ),
                                                                fare_table_ref=StandardFareTableRef(
                                                                    value='',
                                                                    version='01',
                                                                    ref='tap:FareTable_555'
                                                                )
                                                            ),
                                                            DistanceMatrixElement(
                                                                id='tap:series1235',
                                                                version='01',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Example with From connection code',
                                                                    ]
                                                                ),
                                                                choice=ScheduledStopPointDerivedViewStructure(
                                                                    scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                        value='',
                                                                        version='01',
                                                                        ref='tap:06300'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='fr',
                                                                        content=[
                                                                            'Paris Austerlitz',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='fr',
                                                                        content=[
                                                                            'Paris Austerlitz',
                                                                        ]
                                                                    )
                                                                ),
                                                                choice_1=ScheduledStopPointDerivedViewStructure(
                                                                    scheduled_stop_point_ref=FareScheduledStopPointRef(
                                                                        value='',
                                                                        version='01',
                                                                        ref='tap:07814'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='fr',
                                                                        content=[
                                                                            'Bordeaux',
                                                                        ]
                                                                    ),
                                                                    short_name=MultilingualString(
                                                                        lang='fr',
                                                                        content=[
                                                                            'Bordeaux',
                                                                        ]
                                                                    )
                                                                ),
                                                                series_constraints=SeriesConstraintsRelStructure(
                                                                    series_constraint_ref_or_series_constraint=[
                                                                        SeriesConstraint(
                                                                            id='tap:series1235',
                                                                            version='01',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Example with From connection code',
                                                                                ]
                                                                            ),
                                                                            from_connection_ref=ConnectionRefStructure(
                                                                                value='',
                                                                                version='01',
                                                                                ref='tap:99'
                                                                            ),
                                                                            order=1
                                                                        ),
                                                                    ]
                                                                ),
                                                                fare_table_ref=StandardFareTableRef(
                                                                    value='',
                                                                    version='01',
                                                                    ref='tap:FareTable_777'
                                                                )
                                                            ),
                                                            DistanceMatrixElement(
                                                                id='tap:Zonal',
                                                                version='01',
                                                                choice=ZoneDerivedViewStructure(
                                                                    zone_ref_or_tariff_zone_ref_dummy=TariffZoneRef(
                                                                        value='',
                                                                        version='01',
                                                                        ref='tap:zoneA'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Zone A',
                                                                        ]
                                                                    )
                                                                ),
                                                                choice_1=ZoneDerivedViewStructure(
                                                                    zone_ref_or_tariff_zone_ref_dummy=TariffZoneRef(
                                                                        value='',
                                                                        version='01',
                                                                        ref='tap:zoneB'
                                                                    ),
                                                                    name=MultilingualString(
                                                                        lang='de',
                                                                        content=[
                                                                            'Zone B',
                                                                        ]
                                                                    )
                                                                ),
                                                                tariffs=TariffRefsRelStructure(
                                                                    tariff_ref=[
                                                                        TariffRef(
                                                                            value='',
                                                                            version='01',
                                                                            ref='tap:Tariff01'
                                                                        ),
                                                                    ]
                                                                ),
                                                                fare_table_ref=StandardFareTableRef(
                                                                    value='',
                                                                    version='01',
                                                                    ref='tap:FareTable_555'
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    Tariff(
                                        id='tap:GroupOffer01',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Fare table 2',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    id='tap:GroupOffer01@of',
                                                    version='01',
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'My  Group Fare table   description in the Offical Language',
                                                        ]
                                                    ),
                                                    order=1
                                                ),
                                                AlternativeName(
                                                    id='tap:GroupOffer01@fr',
                                                    version='01',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'My  Group Fare table description in the French',
                                                        ]
                                                    ),
                                                    order=2
                                                ),
                                                AlternativeName(
                                                    id='tap:GroupOffer01@de',
                                                    version='01',
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'My Group Fare table description in German',
                                                        ]
                                                    ),
                                                    order=3
                                                ),
                                                AlternativeName(
                                                    id='tap:GroupOffer01@en',
                                                    version='01',
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'My Group Fare table description in English',
                                                        ]
                                                    ),
                                                    order=4
                                                ),
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='tap:0106'
                                        ),
                                        type_of_tariff_ref=TypeOfTariffRef(
                                            value='',
                                            version='any',
                                            ref='tap:B.1.1:04'
                                        ),
                                        tariff_basis=TariffBasisEnumeration.GROUP,
                                        return_fare_twice_single=True,
                                        groups_of_distance_matrix_elements=GroupsOfDistanceMatrixElementsRelStructure(
                                            group_of_distance_matrix_elements_ref_or_group_of_distance_matrix_elements=[
                                                GroupOfDistanceMatrixElementsRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:series_list'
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
                                                            'Upgrade from economy first>',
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
                                        minimum_age=17,
                                        companion_profiles=CompanionProfilesRelStructure(
                                            companion_profile_ref_or_companion_profile=[
                                                CompanionProfile(
                                                    id='tap:infant',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Infants  under 5 are free max 3',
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
                                        maximum_age=16,
                                        discount_basis=DiscountBasisEnumeration.DISCOUNT
                                    ),
                                    UserProfile(
                                        id='tap:infant',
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
                                                'Registered disabled',
                                            ]
                                        ),
                                        type_of_concession_ref=TypeOfConcessionRef(
                                            value='',
                                            version='any',
                                            ref='tap:adult'
                                        ),
                                        proof_required=[
                                            ProofOfIdentityEnumeration.MEMBERSHIP_CARD,
                                        ],
                                        companion_profiles=CompanionProfilesRelStructure(
                                            companion_profile_ref_or_companion_profile=[
                                                CompanionProfile(
                                                    id='tap:disabled',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Companion at half fare',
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
                                        maximum_number_to_reserve=20,
                                        reservation_charge_type=ReservationChargeTypeEnumeration.SINGLE_FEE_FOR_RETURN_TRIP,
                                        fee_basis=PerBasisEnumeration.PER_PERSON,
                                        has_free_connecting_reservations=True,
                                        number_of_free_connecting_reservations=3,
                                        booking_arrangements_or_booking_arrangements=BookingArrangementsStructure(
                                            booking_methods=[
                                                BookingMethodEnumeration.OTHER,
                                            ],
                                            booking_url=InfoLinkStructure(
                                                value='abc.org.uk'
                                            )
                                        )
                                    ),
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
                                                    id='tap:Group_ticket',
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
                                        maximum_number_of_persons=10,
                                        maximum_persons_free=2,
                                        joint_check_in=GroupCheckInEnumeration.REQUIRED
                                    ),
                                    MinimumStay(
                                        id='tap:minimum_stay',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Need to stay over weekend',
                                            ]
                                        ),
                                        requires_nights_away=[
                                            DayOfWeekEnumeration.SATURDAY,
                                        ],
                                        minimum_number_of_nights_away=1,
                                        maximum_number_of_nights_away=7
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
                                                    amount=Decimal('5.00')
                                                ),
                                            ]
                                        ),
                                        allowed=ResellTypeEnumeration.FULL,
                                        unused_tickets_only=True,
                                        resell_when=ResellWhenEnumeration.BEFORE_FIRST_USE,
                                        exchangable_from_any_time_or_exchangable_from_duration_or_exchangable_from_percent_use=XmlDuration("P1D"),
                                        exchangable_until_any_time_or_exchangable_until_duration_or_exchangable_until_percent_use=XmlDuration("P3M"),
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
                                        resell_when=ResellWhenEnumeration.BEFORE_FIRST_USE,
                                        exchangable_from_any_time_or_exchangable_from_duration_or_exchangable_from_percent_use=XmlDuration("P1D"),
                                        exchangable_until_any_time_or_exchangable_until_duration_or_exchangable_until_percent_use=XmlDuration("P3M"),
                                        has_fee=False,
                                        refund_basis=PerBasisEnumeration.PER_PERSON
                                    ),
                                    PurchaseWindow(
                                        id='tap:buy_within',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Buy at least one day, up to three months before',
                                            ]
                                        ),
                                        minimum_period_before_departure=XmlDuration("P1D"),
                                        maximum_period_before_departure=XmlDuration("P3M")
                                    ),
                                    Transferability(
                                        id='tap:can_transfer',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can give  to someone else',
                                            ]
                                        ),
                                        can_transfer=True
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
                                            has_route_restrictions=False,
                                            train_restrictions=TrainRestrictionsEnumeration.SPECIFIED_TRAIN_ONLY,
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
                                                    ref='tap:domestic_train_ride'
                                                ),
                                                ValidableElementRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:international_train_ride'
                                                ),
                                                ValidableElementRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:upgrade@second-first'
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='tap:Nrt_Product@01',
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
                                                    id='tap:Nrt_Product@02',
                                                    version='02',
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
                            fare_tables=FareTablesInFrameRelStructure(
                                fare_table_dummy=[
                                    StandardFareTable(
                                        id='tap:FareTable_555',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Standard point to point Fares for  Series 555 ',
                                            ]
                                        ),
                                        purpose_of_grouping_ref=PurposeOfGroupingRef(
                                            value='',
                                            version='any',
                                            ref='tap:route'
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
                                                    version='01',
                                                    ref='tap:series555'
                                                ),
                                                PreassignedFareProductRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:Irt_Product'
                                                ),
                                            ]
                                        ),
                                        first_class_single=Decimal('123.40'),
                                        second_class_single=Decimal('99.40'),
                                        first_class_return=Decimal('250.40'),
                                        second_class_return=Decimal('145.00')
                                    ),
                                    StandardFareTable(
                                        id='tap:FareTable_GroupOffer_555',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Group  Standard fare for 555',
                                            ]
                                        ),
                                        purpose_of_grouping_ref=PurposeOfGroupingRef(
                                            value='',
                                            version='any',
                                            ref='tap:set'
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
                                                    version='01',
                                                    ref='tap:series1235'
                                                ),
                                                PreassignedFareProductRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:Irt_Product'
                                                ),
                                            ]
                                        ),
                                        first_class_single=Decimal('133.40'),
                                        second_class_single=Decimal('109.40'),
                                        first_class_return=Decimal('260.40'),
                                        second_class_return=Decimal('155.00')
                                    ),
                                    StandardFareTable(
                                        id='tap:FareTable_777',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Standard point to point Fares for  Series 777 ',
                                            ]
                                        ),
                                        purpose_of_grouping_ref=PurposeOfGroupingRef(
                                            value='',
                                            version='any',
                                            ref='tap:route'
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
                                                    version='01',
                                                    ref='tap:series777'
                                                ),
                                                PreassignedFareProductRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:Irt_Product'
                                                ),
                                            ]
                                        ),
                                        first_class_single=Decimal('133.40'),
                                        second_class_single=Decimal('109.40'),
                                        first_class_return=Decimal('260.40'),
                                        second_class_return=Decimal('155.00')
                                    ),
                                    StandardFareTable(
                                        id='tap:FareTable_GroupOffer_777',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Group    fare for 777',
                                            ]
                                        ),
                                        purpose_of_grouping_ref=PurposeOfGroupingRef(
                                            value='',
                                            version='any',
                                            ref='tap:set'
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
                                                    version='01',
                                                    ref='tap:series777'
                                                ),
                                                PreassignedFareProductRef(
                                                    value='',
                                                    version='01',
                                                    ref='tap:Irt_Product'
                                                ),
                                            ]
                                        ),
                                        first_class_single=Decimal('133.40'),
                                        second_class_single=Decimal('109.40'),
                                        first_class_return=Decimal('260.40'),
                                        second_class_return=Decimal('155.00')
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
                                                            'Internetverkaufen',
                                                        ]
                                                    ),
                                                    order=1
                                                ),
                                                AlternativeName(
                                                    id='tap:internet_sales@fr',
                                                    version='01',
                                                    name=MultilingualString(
                                                        lang='de',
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
                                                    includes_grouping_type=LogicalOperationEnumeration.AND,
                                                    includes=GenericParameterAssignmentsRelStructure(
                                                        generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                            GenericParameterAssignment(
                                                                id='tap:AccessRightParameterAssignment:Irt_ProductPackage@access@ice',
                                                                version='01',
                                                                order=1,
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
                                                                id='tap:AccessRightParameterAssignment:Irt_ProductPackage@access@tgv',
                                                                version='01',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Not allowed on TGV',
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
                                                                            ref='tap:tgv'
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
                                        ),
                                        sales_offer_package_substitutions=SalesOfferPackageSubstitutionsRelStructure(
                                            sales_offer_package_substitution_ref_or_sales_offer_package_substitution=[
                                                SalesOfferPackageSubstitution(
                                                    id='tap:SalesOfferPackageSubstitution:Standard_01_QuotaB',
                                                    version='01',
                                                    order=2,
                                                    with_sales_offer_package_ref=SalesOfferPackageRefStructure(
                                                        value='',
                                                        version='01',
                                                        ref='tap:QuotaB'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    SalesOfferPackage(
                                        id='tap:Group_ticket',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Group Discount ',
                                            ]
                                        ),
                                        prices=SalesOfferPackagePricesRelStructure(
                                            sales_offer_package_price_ref_or_sales_offer_package_price_or_cell_ref=[
                                                SalesOfferPackagePriceVersionedChildStructure(
                                                    id='tap:Group_ticket_01',
                                                    version='any',
                                                    discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=DiscountingRuleRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:25%'
                                                    )
                                                ),
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='tap:Group_ticket_02',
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
                                    SalesOfferPackage(
                                        id='tap:QuotaB',
                                        version='01',
                                        name=MultilingualString(
                                            content=[
                                                'Quota B Fare',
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
                                                    id='tap:sell_in_@fr',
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
                                                        ref='tap:0106'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='tap:svc01',
                            version='any',
                            connections=TransfersInFrameRelStructure(
                                transfer=[
                                    Connection(
                                        id='tap:99',
                                        version='01'
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='tap:res01',
                            version='any',
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    TypeOfFrame(
                                        id='uic:B2',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'IRT Fares',
                                            ]
                                        )
                                    ),
                                    ValueSet(
                                        id='tap:TypeOfProductCategory',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Product Category',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfProductCategory(
                                                    id='tap:tgv',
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
                                        id='tap:PurposeOfGrouping',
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
                                        id='tap:TypeOfConcession',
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
                                        id='tap:TypeOfAccessRightAssignment',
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
                                        id='tap:0106',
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
                                        id='tap:0010',
                                        version='any',
                                        public_code=PublicCodeStructure(
                                            value='VR'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Finnish State Railways',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Finnish State Railways',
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
