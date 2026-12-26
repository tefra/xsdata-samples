from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.alternative_name import AlternativeName
from netex.models.alternative_names_rel_structure import AlternativeNamesRelStructure
from netex.models.booking_arrangements_structure import BookingArrangementsStructure
from netex.models.booking_method_enumeration import BookingMethodEnumeration
from netex.models.branding_ref import BrandingRef
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.condition_summary import ConditionSummary
from netex.models.country_ref import CountryRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_of_week_enumeration import DayOfWeekEnumeration
from netex.models.distance_matrix_element import DistanceMatrixElement
from netex.models.distance_matrix_element_price import DistanceMatrixElementPrice
from netex.models.distance_matrix_element_price_ref import DistanceMatrixElementPriceRef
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
from netex.models.entity_in_version_structure import ValidDuring
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.exchanging import Exchanging
from netex.models.exchanging_ref import ExchangingRef
from netex.models.fare_class import FareClass
from netex.models.fare_class_enumeration import FareClassEnumeration
from netex.models.fare_frame import FareFrame
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_scheduled_stop_point import FareScheduledStopPoint
from netex.models.fare_scheduled_stop_point_ref import FareScheduledStopPointRef
from netex.models.fare_scheduled_stop_points_in_frame_rel_structure import FareScheduledStopPointsInFrameRelStructure
from netex.models.fare_structure_element import FareStructureElement
from netex.models.fare_structure_elements_rel_structure import FareStructureElementsRelStructure
from netex.models.fulfilment_method import FulfilmentMethod
from netex.models.fulfilment_method_type_enumeration import FulfilmentMethodTypeEnumeration
from netex.models.fulfilment_methods_in_frame_rel_structure import FulfilmentMethodsInFrameRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignmentsRelStructure
from netex.models.group_of_distance_matrix_elements import GroupOfDistanceMatrixElements
from netex.models.group_of_sales_offer_packages import GroupOfSalesOfferPackages
from netex.models.group_of_sales_offer_packages_ref import GroupOfSalesOfferPackagesRef
from netex.models.group_ticket import GroupTicket
from netex.models.groups_of_distance_matrix_elements_rel_structure import GroupsOfDistanceMatrixElementsRelStructure
from netex.models.groups_of_sales_offer_packages_in_frame_rel_structure import GroupsOfSalesOfferPackagesInFrameRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.info_link_structure import InfoLinkStructure
from netex.models.interchanging import Interchanging
from netex.models.interchanging_ref import InterchangingRef
from netex.models.minimum_stay import MinimumStay
from netex.models.minimum_stay_ref import MinimumStayRef
from netex.models.modification_enumeration import ModificationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_version_structure import OrganisationVersionStructure
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.per_basis_enumeration import PerBasisEnumeration
from netex.models.point_refs_rel_structure import PointRefsRelStructure
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.pricing_parameter_set import PricingParameterSet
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
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.round_trip import RoundTrip
from netex.models.round_trip_type_enumeration import RoundTripTypeEnumeration
from netex.models.rounding import Rounding
from netex.models.rounding_method_enumeration import RoundingMethodEnumeration
from netex.models.rounding_ref import RoundingRef
from netex.models.roundings_rel_structure import RoundingsRelStructure
from netex.models.routing import Routing
from netex.models.routing_ref import RoutingRef
from netex.models.sales_offer_package import SalesOfferPackage
from netex.models.sales_offer_package_ref import SalesOfferPackageRef
from netex.models.sales_offer_package_refs_rel_structure import SalesOfferPackageRefsRelStructure
from netex.models.sales_offer_packages_in_frame_rel_structure import SalesOfferPackagesInFrameRelStructure
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.service_frame import ServiceFrame
from netex.models.service_frame_ref import ServiceFrameRef
from netex.models.tariff import Tariff
from netex.models.tariff_basis_enumeration import TariffBasisEnumeration
from netex.models.tariff_zone import TariffZone
from netex.models.tariff_zone_ref_structure import TariffZoneRefStructure
from netex.models.tariff_zones_in_frame_rel_structure import TariffZonesInFrameRelStructure
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.train_restrictions_enumeration import TrainRestrictionsEnumeration
from netex.models.transferability import Transferability
from netex.models.transferability_ref import TransferabilityRef
from netex.models.type_of_access_right_assignment import TypeOfAccessRightAssignment
from netex.models.type_of_access_right_assignment_ref import TypeOfAccessRightAssignmentRef
from netex.models.type_of_concession import TypeOfConcession
from netex.models.type_of_concession_ref import TypeOfConcessionRef
from netex.models.type_of_product_category import TypeOfProductCategory
from netex.models.type_of_tariff import TypeOfTariff
from netex.models.type_of_travel_document import TypeOfTravelDocument
from netex.models.type_of_travel_document_ref import TypeOfTravelDocumentRef
from netex.models.type_of_travel_document_refs_rel_structure import TypeOfTravelDocumentRefsRelStructure
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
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
from netex.models.version_frame_refs_rel_structure import VersionFrameRefsRelStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2013, 6, 24, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    description=MultilingualString(
        content=[
            'Simple B.2 example',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='tap:CF001',
                version='1',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='tap',
                            xmlns='http://www.era.europa.eu/schemes/TAPTSI',
                            xmlns_url='http://www.era.europa.eu/schemes/TAPTSI',
                            description=MultilingualString(
                                content=[
                                    'TAP TSI location',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='tap'
                    ),
                    default_currency='EUR'
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceFrame(
                            id='tap:Special_Fare_Example',
                            modification=ModificationEnumeration.REVISE,
                            version='1.0',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='tap:Resources01'
                                    ),
                                ]
                            ),
                            tariff_zones=TariffZonesInFrameRelStructure(
                                tariff_zone_dummy=[
                                    TariffZone(
                                        id='tap:zone_Brussels_Agglo',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Zone for Brussels',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'List of stations eligible for the tariff "Any Belgium station" (Only excerpt)',
                                            ]
                                        ),
                                        members=PointRefsRelStructure(
                                            choice=[
                                                FareScheduledStopPointRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:008814001'
                                                ),
                                                FareScheduledStopPointRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:008812005'
                                                ),
                                            ]
                                        )
                                    ),
                                    TariffZone(
                                        id='tap:zone_TGB',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Zone for tariff "All Belgian stations"',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'List of stations eligible for the tariff "Any Belgium station" (Only excerpt)',
                                            ]
                                        ),
                                        members=PointRefsRelStructure(
                                            choice=[
                                                FareScheduledStopPointRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:008814001'
                                                ),
                                                FareScheduledStopPointRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:008812005'
                                                ),
                                                FareScheduledStopPointRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:008844644'
                                                ),
                                                FareScheduledStopPointRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:008841004'
                                                ),
                                                FareScheduledStopPointRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:008884335'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='tap:Integrated_Reservation_Example_2',
                            version='1.0',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ServiceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='tap:Special_Fare_Example'
                                    ),
                                ]
                            ),
                            pricing_parameter_set=PricingParameterSet(
                                id='tap:Integrated_Reservation_Example_2',
                                version='any',
                                rounding_ref=RoundingRef(
                                    value='',
                                    version='any',
                                    ref='tap:split'
                                ),
                                roundings=RoundingsRelStructure(
                                    rounding=[
                                        Rounding(
                                            id='tap:split',
                                            version='any',
                                            rounding_method=RoundingMethodEnumeration.SPLIT,
                                            rounding_modulus=Decimal('0.50')
                                        ),
                                    ]
                                )
                            ),
                            fare_scheduled_stop_points=FareScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point_or_fare_scheduled_stop_point=[
                                    FareScheduledStopPoint(
                                        id='tap:008814001',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Bruxelles Midi',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:008812005',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Bruxelles-Nord',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:008015750',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Köln Hbf',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:008065464',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Düren',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:008015327',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Horrem',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:008015537',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'AACHEN',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:008015372',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'AACHEN SUED(GR)',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:008844644',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'HERGENRATH',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:008841004',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'LIEGE-GUILLEMINS',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:008884335',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'QUIEVRAIN',
                                            ]
                                        )
                                    ),
                                    FareScheduledStopPoint(
                                        id='tap:008727100',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'PARIS NORD',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='tap:Flex',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Flex',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Flex tariff',
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='tap:0019'
                                        ),
                                        tariff_basis=TariffBasisEnumeration.ROUTE,
                                        return_fare_twice_single=False,
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='tap:Flex',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'Flex',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignmentsRelStructure(
                                                        generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                            GenericParameterAssignment(
                                                                id='tap:Adult:CF1',
                                                                version='1.0',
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
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        groups_of_distance_matrix_elements=GroupsOfDistanceMatrixElementsRelStructure(
                                            group_of_distance_matrix_elements_ref_or_group_of_distance_matrix_elements=[
                                                GroupOfDistanceMatrixElements(
                                                    id='tap:Flex',
                                                    version='1.0',
                                                    members=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElement(
                                                                id='tap:Flex@008814001+008015750',
                                                                version='1.0',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Brussels - Köln',
                                                                    ]
                                                                ),
                                                                choice=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008814001'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008015750'
                                                                ),
                                                                prices=DistanceMatrixElementPricesRelStructure(
                                                                    distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:Flex@008814001+008015750',
                                                                            version='1.0',
                                                                            amount=Decimal(79)
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                            DistanceMatrixElement(
                                                                id='tap:Flex@008727100+008015750',
                                                                version='1.0',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Paris - Köln',
                                                                    ]
                                                                ),
                                                                choice=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008727100'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008015750'
                                                                ),
                                                                prices=DistanceMatrixElementPricesRelStructure(
                                                                    distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:Flex@008727100+008015750',
                                                                            version='1.0',
                                                                            amount=Decimal(169)
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                GroupOfDistanceMatrixElements(
                                                    id='tap:FlexB',
                                                    version='1.0',
                                                    members=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElement(
                                                                id='tap:FlexB@008814001+008015750',
                                                                version='1.0',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Brussels - Köln',
                                                                    ]
                                                                ),
                                                                choice=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008814001'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008015750'
                                                                ),
                                                                prices=DistanceMatrixElementPricesRelStructure(
                                                                    distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:FlexB@008814001+008015750',
                                                                            version='1.0',
                                                                            amount=Decimal(79)
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                            DistanceMatrixElement(
                                                                id='tap:FlexB@008727100+008015750',
                                                                version='1.0',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Paris - Köln',
                                                                    ]
                                                                ),
                                                                choice=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008727100'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008015750'
                                                                ),
                                                                prices=DistanceMatrixElementPricesRelStructure(
                                                                    distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:FlexB@008727100+008015750',
                                                                            version='1.0',
                                                                            amount=Decimal(169)
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                GroupOfDistanceMatrixElements(
                                                    id='tap:FlexC',
                                                    version='1.0',
                                                    members=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElement(
                                                                id='tap:FlexC@008814001+008015750',
                                                                version='1.0',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Brussels - Köln',
                                                                    ]
                                                                ),
                                                                choice=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008814001'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008015750'
                                                                ),
                                                                prices=DistanceMatrixElementPricesRelStructure(
                                                                    distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                                        DistanceMatrixElementPriceRef(
                                                                            value='',
                                                                            version='1.0',
                                                                            ref='tap:Flex@008814001+008015750'
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                            DistanceMatrixElement(
                                                                id='tap:FlexC@008727100+008015750',
                                                                version='1.0',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Paris - Köln',
                                                                    ]
                                                                ),
                                                                choice=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008727100'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008015750'
                                                                ),
                                                                prices=DistanceMatrixElementPricesRelStructure(
                                                                    distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                                        DistanceMatrixElementPriceRef(
                                                                            value='',
                                                                            version='1.0',
                                                                            ref='tap:Flex@008814001+008015750'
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
                                    Tariff(
                                        id='tap:FlexTGB',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Flex',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Flex tariff "Toutes gares belges"',
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='tap:0019'
                                        ),
                                        tariff_basis=TariffBasisEnumeration.ROUTE,
                                        return_fare_twice_single=False,
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='tap:FlexTGB',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'Flex',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignmentsRelStructure(
                                                        generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                            GenericParameterAssignment(
                                                                id='tap:FlexTGB',
                                                                version='1.0',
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
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        groups_of_distance_matrix_elements=GroupsOfDistanceMatrixElementsRelStructure(
                                            group_of_distance_matrix_elements_ref_or_group_of_distance_matrix_elements=[
                                                GroupOfDistanceMatrixElements(
                                                    id='tap:FlexTGB',
                                                    version='1.0',
                                                    members=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElement(
                                                                id='tap:Flex@zone_TGB+008015750',
                                                                version='1.0',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Brussels - Köln',
                                                                    ]
                                                                ),
                                                                choice=TariffZoneRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:zone_TGB'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008015750'
                                                                ),
                                                                prices=DistanceMatrixElementPricesRelStructure(
                                                                    distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:Flex@zone_TGB+008015750',
                                                                            version='1.0',
                                                                            amount=Decimal(89)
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
                                    Tariff(
                                        id='tap:Kid@CF1',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Kid',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Tarif enfants',
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='tap:0019'
                                        ),
                                        tariff_basis=TariffBasisEnumeration.ROUTE,
                                        return_fare_twice_single=False,
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='tap:Kid@CF1',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'Kid CF1',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignmentsRelStructure(
                                                        generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                            GenericParameterAssignment(
                                                                id='tap:Kid@CF1',
                                                                version='1.0',
                                                                order=1,
                                                                limitations=UsageParametersRelStructure(
                                                                    choice=[
                                                                        UserProfileRef(
                                                                            value='',
                                                                            ref='tap:child'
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
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        groups_of_distance_matrix_elements=GroupsOfDistanceMatrixElementsRelStructure(
                                            group_of_distance_matrix_elements_ref_or_group_of_distance_matrix_elements=[
                                                GroupOfDistanceMatrixElements(
                                                    id='tap:Kid',
                                                    version='1.0',
                                                    members=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElement(
                                                                id='tap:Kid@CF1@008814001+008015750',
                                                                version='1.0',
                                                                choice=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008814001'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008015750'
                                                                ),
                                                                prices=DistanceMatrixElementPricesRelStructure(
                                                                    distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:Kid@CF1@008814001+008015750:1',
                                                                            version='1.0',
                                                                            amount=Decimal(15)
                                                                        ),
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:Kid@CF1@008814001+008015750:2',
                                                                            version='1.0',
                                                                            amount=Decimal(25)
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
                                    Tariff(
                                        id='tap:Kid@CF1@zone_TGB',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Kid',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Tarif enfants "Toute gares belges"',
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='tap:0019'
                                        ),
                                        tariff_basis=TariffBasisEnumeration.ROUTE,
                                        return_fare_twice_single=False,
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='tap:Kid@CF1@zone_TGB',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'Kid CF1',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignmentsRelStructure(
                                                        generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                            GenericParameterAssignment(
                                                                id='tap:Kid@CF1@zone_TGB',
                                                                version='1.0',
                                                                order=1,
                                                                limitations=UsageParametersRelStructure(
                                                                    choice=[
                                                                        UserProfileRef(
                                                                            value='',
                                                                            ref='tap:child'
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
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        groups_of_distance_matrix_elements=GroupsOfDistanceMatrixElementsRelStructure(
                                            group_of_distance_matrix_elements_ref_or_group_of_distance_matrix_elements=[
                                                GroupOfDistanceMatrixElements(
                                                    id='tap:Kid@CF1@zone_TGB',
                                                    version='1.0',
                                                    members=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElement(
                                                                id='tap:Kid@CF1@zone_TGB+008015750',
                                                                version='1.0',
                                                                choice=TariffZoneRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:zone_TGB'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008814001'
                                                                ),
                                                                prices=DistanceMatrixElementPricesRelStructure(
                                                                    distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:Kid@CF1@zone_TGB+008015750:1',
                                                                            version='1.0',
                                                                            amount=Decimal(15)
                                                                        ),
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:Kid@CF1@zone_TGB+008015750:2',
                                                                            version='1.0',
                                                                            amount=Decimal(25)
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
                                    Tariff(
                                        id='tap:Kid@CF2',
                                        version='1.0',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Kid',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Tarif enfants',
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='tap:0019'
                                        ),
                                        tariff_basis=TariffBasisEnumeration.ROUTE,
                                        return_fare_twice_single=False,
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='tap:Kid@CF2',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'Kid CF2',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignmentsRelStructure(
                                                        generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                            GenericParameterAssignment(
                                                                id='tap:Kid@CF2',
                                                                version='1.0',
                                                                order=1,
                                                                limitations=UsageParametersRelStructure(
                                                                    choice=[
                                                                        UserProfileRef(
                                                                            value='',
                                                                            ref='tap:child'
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
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        groups_of_distance_matrix_elements=GroupsOfDistanceMatrixElementsRelStructure(
                                            group_of_distance_matrix_elements_ref_or_group_of_distance_matrix_elements=[
                                                GroupOfDistanceMatrixElements(
                                                    id='tap:Kid@CF2',
                                                    version='1.0',
                                                    members=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElement(
                                                                id='tap:Kid@CF2@008814001+008015750',
                                                                version='1.0',
                                                                choice=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008814001'
                                                                ),
                                                                choice_1=ScheduledStopPointRefStructure(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='tap:008015750'
                                                                ),
                                                                prices=DistanceMatrixElementPricesRelStructure(
                                                                    distance_matrix_element_price_ref_or_distance_matrix_element_price_or_cell_ref=[
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:Kid@CF2@008814001+008015750:1',
                                                                            version='1.0',
                                                                            amount=Decimal(20)
                                                                        ),
                                                                        DistanceMatrixElementPrice(
                                                                            id='tap:Kid@CF2@008814001+008015750:2',
                                                                            version='1.0',
                                                                            amount=Decimal(10)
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
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'trainRide',
                                            ]
                                        ),
                                        validity_parameter_assignments=ValidityParameterAssignmentsRelStructure(
                                            access_right_parameter_assignment_dummy=[
                                                GenericParameterAssignment(
                                                    id='tap:domestic_train_ride',
                                                    version='1.0',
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
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'trainRide',
                                            ]
                                        ),
                                        validity_parameter_assignments=ValidityParameterAssignmentsRelStructure(
                                            access_right_parameter_assignment_dummy=[
                                                GenericParameterAssignment(
                                                    id='tap:international_train_ride',
                                                    version='1.0',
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
                                ]
                            ),
                            usage_parameters=UsageParametersInFrameRelStructure(
                                usage_parameter_dummy=[
                                    UserProfile(
                                        id='tap:adult',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Adult Fare - 16 or over',
                                            ]
                                        ),
                                        type_of_concession_ref=TypeOfConcessionRef(
                                            value='',
                                            version='any',
                                            ref='tap:adult'
                                        ),
                                        minimum_age=16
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
                                        minimum_age=4,
                                        maximum_age=11
                                    ),
                                    UserProfile(
                                        id='tap:youth',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Youth Fare',
                                            ]
                                        ),
                                        type_of_concession_ref=TypeOfConcessionRef(
                                            value='',
                                            version='any',
                                            ref='tap:Youth'
                                        ),
                                        minimum_age=12,
                                        maximum_age=25
                                    ),
                                    GroupTicket(
                                        id='tap:group',
                                        version='any',
                                        minimum_number_of_persons=1,
                                        maximum_number_of_persons=30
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
                                        minimum_number_to_reserve=10,
                                        maximum_number_to_reserve=25,
                                        reservation_charge_type=ReservationChargeTypeEnumeration.SINGLE_FEE_FOR_RETURN_TRIP,
                                        fee_basis=PerBasisEnumeration.PER_PERSON,
                                        has_free_connecting_reservations=True,
                                        number_of_free_connecting_reservations=0,
                                        booking_arrangements_or_booking_arrangements=BookingArrangementsStructure(
                                            booking_methods=[
                                                BookingMethodEnumeration.OTHER,
                                            ],
                                            booking_url=InfoLinkStructure(
                                                value='www.thalys.com'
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
                                        allowed=ResellTypeEnumeration.FULL,
                                        unused_tickets_only=True,
                                        resell_when=ResellWhenEnumeration.BEFORE_START_OF_VALIDITY,
                                        exchangable_from_any_time_or_exchangable_from_duration_or_exchangable_from_percent_use=XmlDuration("-P91D"),
                                        exchangable_until_any_time_or_exchangable_until_duration_or_exchangable_until_percent_use=XmlDuration("PT1H"),
                                        has_fee=False,
                                        refund_basis=PerBasisEnumeration.PER_OFFER,
                                        number_of_exchanges_allowed=99
                                    ),
                                    Exchanging(
                                        id='tap:can_exchangeYouth',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can Exchange',
                                            ]
                                        ),
                                        allowed=ResellTypeEnumeration.FULL,
                                        unused_tickets_only=True,
                                        resell_when=ResellWhenEnumeration.BEFORE_START_OF_VALIDITY,
                                        exchangable_from_any_time_or_exchangable_from_duration_or_exchangable_from_percent_use=XmlDuration("-P91D"),
                                        exchangable_until_any_time_or_exchangable_until_duration_or_exchangable_until_percent_use=XmlDuration("PT1H"),
                                        has_fee=False,
                                        refund_basis=PerBasisEnumeration.PER_OFFER,
                                        number_of_exchanges_allowed=1
                                    ),
                                    Refunding(
                                        id='tap:can_refund',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can Refund',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                '100% refunding until 1 hour after train departure at the station indicated on the ticket',
                                            ]
                                        ),
                                        allowed=ResellTypeEnumeration.FULL,
                                        unused_tickets_only=True,
                                        resell_when=ResellWhenEnumeration.BEFORE_START_OF_VALIDITY,
                                        exchangable_from_any_time_or_exchangable_from_duration_or_exchangable_from_percent_use=XmlDuration("-P91D"),
                                        exchangable_until_any_time_or_exchangable_until_duration_or_exchangable_until_percent_use=XmlDuration("PT1H"),
                                        has_fee=False,
                                        refund_basis=PerBasisEnumeration.PER_OFFER
                                    ),
                                    Refunding(
                                        id='tap:can_refund_50_percent',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Can Refund',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                '50% refunding after 1 hour after train departure at the station indicated on the ticket',
                                            ]
                                        ),
                                        allowed=ResellTypeEnumeration.FULL,
                                        unused_tickets_only=True,
                                        resell_when=ResellWhenEnumeration.BEFORE_START_OF_VALIDITY,
                                        exchangable_from_any_time_or_exchangable_from_duration_or_exchangable_from_percent_use=XmlDuration("PT1H"),
                                        has_fee=False,
                                        refund_basis=PerBasisEnumeration.PER_OFFER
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
                                    MinimumStay(
                                        id='tap:2-4',
                                        version='any',
                                        requires_nights_away=[
                                            DayOfWeekEnumeration.SATURDAY,
                                            DayOfWeekEnumeration.SUNDAY,
                                        ],
                                        minimum_number_of_nights_away=2,
                                        maximum_number_of_nights_away=4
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
                                    UsageValidityPeriod(
                                        id='tap:timebanded',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    ValidDuring(
                                                        id='tap:MF',
                                                        version='any',
                                                        choice=[
                                                            DayOfWeekEnumeration.MONDAY,
                                                            DayOfWeekEnumeration.TUESDAY,
                                                        ]
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        validity_period_type=UsageValidityTypeEnumeration.SINGLE_TRIP,
                                        start_time=XmlTime(8, 0, 0, 0),
                                        end_time=XmlTime(9, 30, 0, 0)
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
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Standard',
                                            ]
                                        ),
                                        condition_summary=ConditionSummary(
                                            provides_card=True,
                                            has_travel_time_restrictions=True,
                                            has_route_restrictions=True,
                                            train_restrictions=TrainRestrictionsEnumeration.RESTRICTED,
                                            can_break_journey=False,
                                            night_train=True,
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
                                                    version='1.0',
                                                    ref='tap:international_train_ride'
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='tap:Irt_Product@domestic_train_ride',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Product covers domestic trips',
                                                        ]
                                                    ),
                                                    order=1,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='tap:domestic_train_ride'
                                                    )
                                                ),
                                                AccessRightInProduct(
                                                    id='tap:Irt_Product@international_train_ride',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Product covers international trips',
                                                        ]
                                                    ),
                                                    order=2,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='1.0',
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
                                        version='1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'Internet sales',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    id='tap:internet_sales@de',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Internetverkauf',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    id='tap:internet_sales@fr',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            "A vendre par l'internet",
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        is_obligatory=False
                                    ),
                                    DistributionChannel(
                                        id='tap:ticket_counter',
                                        version='1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'Ticket counter sale',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    id='tap:ticket_counter@de',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Schalter',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    id='tap:ticket_counter@fr',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'A vendre par le guichet',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        is_obligatory=False
                                    ),
                                ]
                            ),
                            fulfilment_methods=FulfilmentMethodsInFrameRelStructure(
                                fulfilment_method=[
                                    FulfilmentMethod(
                                        id='tap:ticket_office',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Ticket-office',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.TICKET_OFFICE,
                                        requires_card=False,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:B.6'
                                                ),
                                            ]
                                        )
                                    ),
                                    FulfilmentMethod(
                                        id='tap:vending_machine',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'vending machine',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.TICKET_MACHINE,
                                        requires_card=False,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:B.6'
                                                ),
                                            ]
                                        )
                                    ),
                                    FulfilmentMethod(
                                        id='tap:self_print',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Home printed A4-ticket',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.SELFPRINT,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:B.7'
                                                ),
                                            ]
                                        )
                                    ),
                                    FulfilmentMethod(
                                        id='tap:mobile_app',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Mobile app for the booking reference',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.MOBILE_APP,
                                        requires_card=True,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:manifest_on_list'
                                                ),
                                            ]
                                        )
                                    ),
                                    FulfilmentMethod(
                                        id='tap:manifest_on_list',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'ManifestOnList',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.OTHER,
                                        requires_card=True,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='tap:manifest_on_list'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            sales_offer_packages=SalesOfferPackagesInFrameRelStructure(
                                sales_offer_package=[
                                    SalesOfferPackage(
                                        id='tap:Irt_Product-SOP@Flex',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='tap:Standard_IRT',
                                                        version='1.0',
                                                        day_types=DayTypesRelStructure(
                                                            day_type_ref_or_day_type_dummy=[
                                                                DayType(
                                                                    id='tap:Standard_IRT',
                                                                    version='1.0',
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
                                        version='1.0',
                                        branding_ref=BrandingRef(
                                            value='',
                                            ref='VEAVE'
                                        ),
                                        responsibility_set_ref_attribute='0123',
                                        name=MultilingualString(
                                            content=[
                                                'Standard IRT for Thalys',
                                            ]
                                        ),
                                        condition_summary=ConditionSummary(
                                            has_notices=True,
                                            is_refundable=True,
                                            is_exchangable=True
                                        ),
                                        validity_parameter_assignments=GenericParameterAssignmentsRelStructure(
                                            generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                GenericParameterAssignment(
                                                    id='tap:Irt_Product-SOP@Flex@eligible',
                                                    version='1.0',
                                                    order=1,
                                                    includes=GenericParameterAssignmentsRelStructure(
                                                        generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                            GenericParameterAssignment(
                                                                id='tap:Irt_Product-SOP@Flex@eligible@adult',
                                                                version='1.0',
                                                                order=1,
                                                                limitations=UsageParametersRelStructure(
                                                                    choice=[
                                                                        UserProfileRef(
                                                                            value='',
                                                                            version='any',
                                                                            ref='tap:adult'
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                GenericParameterAssignment(
                                                    id='tap:Irt_Product-SOP@Flex@conditions',
                                                    version='1.0',
                                                    order=2,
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
                                            ]
                                        ),
                                        group_of_sales_offer_packages_ref_or_groups_of_sale_offer_packages=GroupOfSalesOfferPackagesRef(
                                            value='',
                                            version='1.0',
                                            ref='tap:B2_Tariff_Range_Public-GSOP'
                                        )
                                    ),
                                ]
                            ),
                            groups_of_sales_offer_packages=GroupsOfSalesOfferPackagesInFrameRelStructure(
                                group_of_sales_offer_packages=[
                                    GroupOfSalesOfferPackages(
                                        id='tap:B2_Tariff_Range_Public-GSOP',
                                        version='1.0',
                                        distribution_assignments=DistributionAssignmentsRelStructure(
                                            distribution_assignment_ref_or_distribution_assignment=[
                                                DistributionAssignment(
                                                    id='tap:sell_in_@fr',
                                                    version='1.0',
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
                                                        version='1.0',
                                                        ref='tap:internet_sales'
                                                    ),
                                                    distribution_channel_type=DistributionChannelTypeEnumeration.ONLINE,
                                                    allowed_in_channel=True,
                                                    choice_1=OperatorRef(
                                                        value='',
                                                        version='any',
                                                        ref='tap:0019'
                                                    )
                                                ),
                                            ]
                                        ),
                                        members=SalesOfferPackageRefsRelStructure(
                                            sales_offer_package_ref=[
                                                SalesOfferPackageRef(
                                                    value='',
                                                    ref='tap:Irt_Product-SOP@Flex'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='tap:Resources01',
                            version='1.0',
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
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
                                                    id='tap:Youth',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Youth',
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
                                        id='tap:Types_of_TravelDocument',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of concession',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfTravelDocument(
                                                    id='tap:B.6',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Security ticket',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Fulfilment on classic paper ticket according to TAP TSI B.6',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTravelDocument(
                                                    id='tap:B.7',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Home-printed ticket',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Fulfilment on home printed paper ticket according to TAP TSI B.7',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTravelDocument(
                                                    id='tap:manifest_on_list',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Ticket on ',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Fulfilment on classic paper ticket according to TAP TSI B.6',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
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
                                            value='Thalys'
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
                                                'French Railways',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'French Railways',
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
