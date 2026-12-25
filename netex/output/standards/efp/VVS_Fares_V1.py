from decimal import Decimal
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.bus_submode import BusSubmode
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.direction import Direction
from netex.models.direction_type import DirectionType
from netex.models.direction_type_enumeration import DirectionTypeEnumeration
from netex.models.directions_in_frame_rel_structure import DirectionsInFrameRelStructure
from netex.models.distance_matrix_element import DistanceMatrixElement
from netex.models.distance_matrix_elements_rel_structure import DistanceMatrixElementsRelStructure
from netex.models.distribution_assignment import DistributionAssignment
from netex.models.distribution_assignments_rel_structure import DistributionAssignmentsRelStructure
from netex.models.distribution_channel_ref import DistributionChannelRef
from netex.models.distribution_channel_type_enumeration import DistributionChannelTypeEnumeration
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_frame import FareFrame
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_structure_element import FareStructureElement
from netex.models.fare_structure_element_ref import FareStructureElementRef
from netex.models.fare_structure_element_refs_rel_structure import FareStructureElementRefsRelStructure
from netex.models.fare_structure_elements_in_frame_rel_structure import FareStructureElementsInFrameRelStructure
from netex.models.fare_tables_in_frame_rel_structure import FareTablesInFrameRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.geographical_interval import GeographicalInterval
from netex.models.geographical_interval_price import GeographicalIntervalPrice
from netex.models.geographical_interval_ref import GeographicalIntervalRef
from netex.models.geographical_intervals_rel_structure import GeographicalIntervalsRelStructure
from netex.models.geographical_unit import GeographicalUnit
from netex.models.geographical_unit_ref import GeographicalUnitRef
from netex.models.geographical_units_rel_structure import GeographicalUnitsRelStructure
from netex.models.group_of_distance_matrix_elements import GroupOfDistanceMatrixElements
from netex.models.interval_type_enumeration import IntervalTypeEnumeration
from netex.models.line import Line
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.machine_readable_enumeration import MachineReadableEnumeration
from netex.models.media_type_enumeration import MediaTypeEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.operational_context import OperationalContext
from netex.models.operational_context_ref import OperationalContextRef
from netex.models.operational_contexts_in_frame_rel_structure import OperationalContextsInFrameRelStructure
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_ref_structure import OrganisationRefStructure
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.payment_method_enumeration import PaymentMethodEnumeration
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.preassigned_fare_product_ref import PreassignedFareProductRef
from netex.models.priceable_object_refs_rel_structure import PriceableObjectRefsRelStructure
from netex.models.priceable_object_version_structure import CellsRelStructure
from netex.models.priceable_object_version_structure import FareTable
from netex.models.private_code import PrivateCode
from netex.models.private_codes import PrivateCodes
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_sets_in_frame_rel_structure import ResponsibilitySetsInFrameRelStructure
from netex.models.sales_offer_package import SalesOfferPackage
from netex.models.sales_offer_package_element import SalesOfferPackageElement
from netex.models.sales_offer_package_elements_rel_structure import SalesOfferPackageElementsRelStructure
from netex.models.sales_offer_package_ref import SalesOfferPackageRef
from netex.models.sales_offer_packages_in_frame_rel_structure import SalesOfferPackagesInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.stakeholder_role_type_enumeration import StakeholderRoleTypeEnumeration
from netex.models.tariff import Tariff
from netex.models.tariff_ref import TariffRef
from netex.models.tariff_zone import TariffZone
from netex.models.tariff_zone_ref_structure import TariffZoneRefStructure
from netex.models.tariff_zones_in_frame_rel_structure import TariffZonesInFrameRelStructure
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.ticketing_service_facility_enumeration import TicketingServiceFacilityEnumeration
from netex.models.ticketing_service_facility_list import TicketingServiceFacilityList
from netex.models.transport_submode import TransportSubmode
from netex.models.type_of_travel_document import TypeOfTravelDocument
from netex.models.type_of_travel_document_ref import TypeOfTravelDocumentRef
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.used_in_refs_rel_structure import UsedInRefsRelStructure
from netex.models.validable_element import ValidableElement
from netex.models.validable_elements_rel_structure import ValidableElementsRelStructure
from netex.models.value_set import ValueSet
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2023, 10, 4, 18, 1, 32, 0, 0),
    participant_ref=ParticipantRef(
        value='MENTZ'
    ),
    description=MultilingualString(
        content=[
            'NeTEx Export, Version: 19.18.0.0',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='de:vvs:compositeFrame:1',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            ValidBetween(
                                from_date=XmlDateTime(2023, 1, 1, 0, 0, 0, 0, 0),
                                to_date=XmlDateTime(2023, 12, 31, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                ],
                version='1',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='vvs',
                            xmlns='vvs',
                            xmlns_url='http://www.vvs.de',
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
                        ref='vvs'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceFrame(
                            id='de:vvs:ServiceFrame:vvs',
                            version='any',
                            directions=DirectionsInFrameRelStructure(
                                direction=[
                                    Direction(
                                        id='de:vvs:Direction:H',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Hin',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'H',
                                            ]
                                        ),
                                        direction_type=DirectionType(

                                        )
                                    ),
                                    Direction(
                                        id='de:vvs:Direction:R',
                                        version='any',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Rück',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'R',
                                            ]
                                        ),
                                        direction_type=DirectionType(
                                            value=DirectionTypeEnumeration.INBOUND
                                        )
                                    ),
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='de:vvs:Line:31102_.j23',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2022, 12, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2023, 9, 8, 23, 59, 59)
                                            ),
                                        ],
                                        version='1',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='102'
                                                ),
                                            ]
                                        ),
                                        responsibility_set_ref_attribute='de:vvs:ResponsibilitySet:SVE_SVE',
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                '102',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                '102',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Zell - Esslingen (N) ZOB - Weil - Mettingen Mettingen - Weil - Esslingen (N) ZOB - Zell',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        transport_submode=TransportSubmode(
                                            choice=BusSubmode(

                                            )
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='102'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='de:vvs:Operator:69'
                                        ),
                                        operational_context_ref=OperationalContextRef(
                                            value='',
                                            version='any',
                                            ref='de:vvs:OperationalContext:31'
                                        )
                                    ),
                                ]
                            ),
                            tariff_zones=TariffZonesInFrameRelStructure(
                                tariff_zone_dummy=[
                                    TariffZone(
                                        id='de:vvs:TariffZone:1',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='1'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                '1',
                                            ]
                                        )
                                    ),
                                    TariffZone(
                                        id='de:vvs:TariffZone:2',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='2'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                '2',
                                            ]
                                        )
                                    ),
                                    TariffZone(
                                        id='de:vvs:TariffZone:3',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='3'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                '3',
                                            ]
                                        )
                                    ),
                                    TariffZone(
                                        id='de:vvs:TariffZone:4',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='4'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                '4',
                                            ]
                                        )
                                    ),
                                    TariffZone(
                                        id='de:vvs:TariffZone:5',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='5'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                '5',
                                            ]
                                        )
                                    ),
                                    TariffZone(
                                        id='de:vvs:TariffZone:6o',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='6'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                '6 (orange)',
                                            ]
                                        )
                                    ),
                                    TariffZone(
                                        id='de:vvs:TariffZone:6g',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='6'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                '6 (gray)',
                                            ]
                                        )
                                    ),
                                    TariffZone(
                                        id='de:vvs:TariffZone:7o',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='7'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                '7 (orange)',
                                            ]
                                        )
                                    ),
                                    TariffZone(
                                        id='de:vvs:TariffZone:7g',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='7'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                '7 (gray)',
                                            ]
                                        )
                                    ),
                                    TariffZone(
                                        id='de:vvs:TariffZone:8g',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='8'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                '8 (gray)',
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='de:vvs:FareFrame:vvs',
                            version='1',
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_currency='EUR'
                            ),
                            geographical_units=GeographicalUnitsRelStructure(
                                geographical_unit_ref_or_geographical_unit=[
                                    GeographicalUnit(
                                        id='de:vvs:GeographicalUni:tariff_zone',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'One zone',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            geographical_intervals=GeographicalIntervalsRelStructure(
                                geographical_interval_ref_or_geographical_interval=[
                                    GeographicalInterval(
                                        id='de:vvs:GeographicalInterval:1_zone',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '1 zone',
                                            ]
                                        ),
                                        number_of_units=1,
                                        interval_type=IntervalTypeEnumeration.TARIFF_ZONE,
                                        geographical_unit_ref=GeographicalUnitRef(
                                            value='',
                                            version='any',
                                            ref='de:vvs:GeographicalUni:tariff_zone'
                                        )
                                    ),
                                    GeographicalInterval(
                                        id='de:vvs:GeographicalInterval:2_zones',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '2 zones',
                                            ]
                                        ),
                                        number_of_units=2,
                                        interval_type=IntervalTypeEnumeration.TARIFF_ZONE,
                                        geographical_unit_ref=GeographicalUnitRef(
                                            value='',
                                            version='any',
                                            ref='de:vvs:GeographicalUni:tariff_zone'
                                        )
                                    ),
                                    GeographicalInterval(
                                        id='de:vvs:GeographicalInterval:3_zones',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '3 zones',
                                            ]
                                        ),
                                        number_of_units=3,
                                        interval_type=IntervalTypeEnumeration.TARIFF_ZONE,
                                        geographical_unit_ref=GeographicalUnitRef(
                                            value='',
                                            version='any',
                                            ref='de:vvs:GeographicalUni:tariff_zone'
                                        )
                                    ),
                                    GeographicalInterval(
                                        id='de:vvs:GeographicalInterval:4_zones',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '4 zones',
                                            ]
                                        ),
                                        number_of_units=4,
                                        interval_type=IntervalTypeEnumeration.TARIFF_ZONE,
                                        geographical_unit_ref=GeographicalUnitRef(
                                            value='',
                                            version='any',
                                            ref='de:vvs:GeographicalUni:tariff_zone'
                                        )
                                    ),
                                    GeographicalInterval(
                                        id='de:vvs:GeographicalInterval:5_zones',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '5 zones',
                                            ]
                                        ),
                                        number_of_units=5,
                                        interval_type=IntervalTypeEnumeration.TARIFF_ZONE,
                                        geographical_unit_ref=GeographicalUnitRef(
                                            value='',
                                            version='any',
                                            ref='de:vvs:GeographicalUni:tariff_zone'
                                        )
                                    ),
                                    GeographicalInterval(
                                        id='de:vvs:GeographicalInterval:6_zones',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '6 zones',
                                            ]
                                        ),
                                        number_of_units=7,
                                        interval_type=IntervalTypeEnumeration.TARIFF_ZONE,
                                        geographical_unit_ref=GeographicalUnitRef(
                                            value='',
                                            version='any',
                                            ref='de:vvs:GeographicalUni:tariff_zone'
                                        )
                                    ),
                                    GeographicalInterval(
                                        id='de:vvs:GeographicalInterval:7_zones',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '7 zones',
                                            ]
                                        ),
                                        number_of_units=7,
                                        interval_type=IntervalTypeEnumeration.TARIFF_ZONE,
                                        geographical_unit_ref=GeographicalUnitRef(
                                            value='',
                                            version='any',
                                            ref='de:vvs:GeographicalUni:tariff_zone'
                                        )
                                    ),
                                    GeographicalInterval(
                                        id='de:vvs:GeographicalInterval:8_zones',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '8 zones',
                                            ]
                                        ),
                                        number_of_units=8,
                                        interval_type=IntervalTypeEnumeration.TARIFF_ZONE,
                                        geographical_unit_ref=GeographicalUnitRef(
                                            value='',
                                            version='any',
                                            ref='de:vvs:GeographicalUni:tariff_zone'
                                        )
                                    ),
                                ]
                            ),
                            fare_structure_elements=FareStructureElementsInFrameRelStructure(
                                fare_structure_element=[
                                    FareStructureElement(
                                        id='de:vvs:FareStructureElement:1_zone',
                                        version='any',
                                        geographical_interval_ref_or_geographical_intervals_or_geographical_structure_factors=GeographicalIntervalRef(
                                            value='',
                                            version='any',
                                            ref='de:vvs:GeographicalInterval:1_zone'
                                        )
                                    ),
                                    FareStructureElement(
                                        id='de:vvs:FareStructureElement:2_zones',
                                        version='any',
                                        geographical_interval_ref_or_geographical_intervals_or_geographical_structure_factors=GeographicalIntervalRef(
                                            value='',
                                            version='any',
                                            ref='de:vvs:GeographicalInterval:2_zones'
                                        )
                                    ),
                                    FareStructureElement(
                                        id='de:vvs:FareStructureElement:forbidden_zones',
                                        version='any',
                                        choice_1=GroupOfDistanceMatrixElements(
                                            id='de:vvs:GroupOfDistanceMatrixElements:1',
                                            version='any',
                                            use_to_exclude=True,
                                            members=DistanceMatrixElementsRelStructure(
                                                distance_matrix_element_ref_or_distance_matrix_element=[
                                                    DistanceMatrixElement(
                                                        id='de:vvs:DistanceMatrixElement:1',
                                                        version='any',
                                                        choice=TariffZoneRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='de:vvs:TariffZone:6g'
                                                        ),
                                                        choice_1=TariffZoneRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='de:vvs:TariffZone:6g'
                                                        )
                                                    ),
                                                    DistanceMatrixElement(
                                                        id='de:vvs:DistanceMatrixElement:2',
                                                        version='any',
                                                        choice=TariffZoneRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='de:vvs:TariffZone:7g'
                                                        ),
                                                        choice_1=TariffZoneRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='de:vvs:TariffZone:7g'
                                                        )
                                                    ),
                                                    DistanceMatrixElement(
                                                        id='de:vvs:DistanceMatrixElement:3',
                                                        version='any',
                                                        choice=TariffZoneRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='de:vvs:TariffZone:8g'
                                                        ),
                                                        choice_1=TariffZoneRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='de:vvs:TariffZone:8g'
                                                        )
                                                    ),
                                                    DistanceMatrixElement(
                                                        id='de:vvs:DistanceMatrixElement:4',
                                                        version='any',
                                                        choice=TariffZoneRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='de:vvs:TariffZone:6g'
                                                        ),
                                                        choice_1=TariffZoneRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='de:vvs:TariffZone:7g'
                                                        )
                                                    ),
                                                    DistanceMatrixElement(
                                                        id='de:vvs:DistanceMatrixElement:5',
                                                        version='any',
                                                        choice=TariffZoneRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='de:vvs:TariffZone:6g'
                                                        ),
                                                        choice_1=TariffZoneRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='de:vvs:TariffZone:8g'
                                                        )
                                                    ),
                                                    DistanceMatrixElement(
                                                        id='de:vvs:DistanceMatrixElement:6',
                                                        version='any',
                                                        choice=TariffZoneRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='de:vvs:TariffZone:7g'
                                                        ),
                                                        choice_1=TariffZoneRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='de:vvs:TariffZone:8g'
                                                        )
                                                    ),
                                                ]
                                            )
                                        )
                                    ),
                                ]
                            ),
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='de:vvs:Tariff:1',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'VVS Verbundtarif',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_products=FareProductsInFrameRelStructure(
                                fare_product_dummy=[
                                    PreassignedFareProduct(
                                        id='de:vvs:PreassignedFareProduct:02011',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Einzelticket Erwachsene',
                                            ]
                                        ),
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='de:vvs:ValidableElement:1',
                                                    version='any',
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='de:vvs:FareStructureElement:forbidden_zones'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    PreassignedFareProduct(
                                        id='de:vvs:PreassignedFareProduct:02021',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Einzelticket Kind',
                                            ]
                                        ),
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='de:vvs:ValidableElement:2',
                                                    version='any',
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='de:vvs:FareStructureElement:forbidden_zones'
                                                            ),
                                                        ]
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
                                        id='de:vvs:FareTable:1',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Prices single tickets  for adults',
                                            ]
                                        ),
                                        prices_for=PriceableObjectRefsRelStructure(
                                            choice=[
                                                SalesOfferPackageRef(
                                                    value='',
                                                    version='any',
                                                    ref='de:vvs:SalesOfferPackage:1'
                                                ),
                                                PreassignedFareProductRef(
                                                    value='',
                                                    ref='de:vvs:PreassignedFareProduct:02011'
                                                ),
                                            ]
                                        ),
                                        used_in=UsedInRefsRelStructure(
                                            choice=[
                                                TariffRef(
                                                    value='',
                                                    version='any',
                                                    ref='de:vvs:Tariff:1'
                                                ),
                                            ]
                                        ),
                                        cells=CellsRelStructure(
                                            choice=[
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:1',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 1 zone',
                                                        ]
                                                    ),
                                                    amount=Decimal('2.90'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:1_zone'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:2',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 2 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('3.70'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:2_zones'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:3',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 3 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('4.80'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:3_zones'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:4',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 4 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('5.90'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:4_zones'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:5',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 5 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('7.20'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:5_zones'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:6',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 6 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('8.40'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:6_zones'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:7',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 7 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('9.30'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:7_zones'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:8',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 8 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('9.30'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:8_zones'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    FareTable(
                                        id='de:vvs:FareTable:2',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Prices single tickets  for children',
                                            ]
                                        ),
                                        prices_for=PriceableObjectRefsRelStructure(
                                            choice=[
                                                SalesOfferPackageRef(
                                                    value='',
                                                    version='any',
                                                    ref='de:vvs:SalesOfferPackage:1'
                                                ),
                                                PreassignedFareProductRef(
                                                    value='',
                                                    ref='de:vvs:PreassignedFareProduct:02021'
                                                ),
                                            ]
                                        ),
                                        used_in=UsedInRefsRelStructure(
                                            choice=[
                                                TariffRef(
                                                    value='',
                                                    version='any',
                                                    ref='de:vvs:Tariff:1'
                                                ),
                                            ]
                                        ),
                                        cells=CellsRelStructure(
                                            choice=[
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:11',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 1 zone',
                                                        ]
                                                    ),
                                                    amount=Decimal('1.40'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:1_zone'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:12',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 2 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('1.70'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:2_zones'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:13',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 3 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('2.30'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:3_zones'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:14',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 4 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('2.90'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:4_zones'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:15',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 5 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('3.50'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:5_zones'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:16',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 6 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('4.00'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:6_zones'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:17',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 7 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('4.50'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:7_zones'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='de:vvs:GeographicalIntervalPrice:18',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Price for 8 zones',
                                                        ]
                                                    ),
                                                    amount=Decimal('4.50'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:GeographicalInterval:8_zones'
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
                                        id='de:vvs:SalesOfferPackage:1',
                                        version='any',
                                        name=MultilingualString(

                                        ),
                                        distribution_assignments=DistributionAssignmentsRelStructure(
                                            distribution_assignment_ref_or_distribution_assignment=[
                                                DistributionAssignment(
                                                    id='de:vvs:DistributionAssignment:1',
                                                    version='any',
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
                                                    all_distribution_channels_ref_or_group_of_distribution_channels_ref_or_distribution_channel_ref=DistributionChannelRef(
                                                        value='',
                                                        ref='ntx:on_board',
                                                        version_ref='ntx:v1.0'
                                                    ),
                                                    distribution_channel_type=DistributionChannelTypeEnumeration.ON_BOARD,
                                                    ticketing_service_facility_list=TicketingServiceFacilityList(
                                                        value=[
                                                            TicketingServiceFacilityEnumeration.PURCHASE,
                                                        ]
                                                    ),
                                                    payment_methods=[
                                                        PaymentMethodEnumeration.CASH_AND_CARD,
                                                    ]
                                                ),
                                                DistributionAssignment(
                                                    id='de:vvs:DistributionAssignment:2',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'TicketMachinr',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'buy ticket at vending machine at stop',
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
                                                    ]
                                                ),
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='de:vvs:SalesOfferPackageElement:1',
                                                    version='any',
                                                    type_of_travel_document_ref=TypeOfTravelDocumentRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:paper_ticket'
                                                    ),
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:PreassignedFareProduct:02011'
                                                    ),
                                                    order=1
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='de:vvs:ResourceFrame:vvs',
                            version='any',
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='de:vvs:ResponsibilitySet:SVE_SVE',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='SVE'
                                                ),
                                            ]
                                        ),
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Städtischer Verkehrsbetrieb Esslingen (SVE)',
                                            ]
                                        ),
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='de:vvs:ResponsibilityRoleAssignment:SVE_SVE:1',
                                                    version='any',
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.ENTITY_LEGAL_OWNERSHIP,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:Operator:69'
                                                    )
                                                ),
                                                ResponsibilityRoleAssignment(
                                                    id='de:vvs:ResponsibilityRoleAssignment:SVE_SVE:2',
                                                    version='any',
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.OPERATION,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='de:vvs:Operator:69'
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
                                        id='de:vvs:Types_of_Travel_Document',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Travel Document',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfTravelDocument(
                                                    id='de:vvs:paper_ticket',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Ticket on paper',
                                                        ]
                                                    ),
                                                    media_type=MediaTypeEnumeration.PAPER_TICKET,
                                                    machine_readable=[
                                                        MachineReadableEnumeration.MAGNETIC_STRIP,
                                                    ]
                                                ),
                                                TypeOfTravelDocument(
                                                    id='de:vvs:mobile_ticket',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Ticket on mobile phone',
                                                        ]
                                                    ),
                                                    media_type=MediaTypeEnumeration.MOBILE_APP,
                                                    machine_readable=[
                                                        MachineReadableEnumeration.BAR_CODE,
                                                    ]
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_TRAVEL_DOCUMENT
                                    ),
                                ]
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='de:vvs:Operator:69',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='69'
                                                ),
                                            ]
                                        ),
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Städtischer Verkehrsbetrieb Esslingen (SVE)',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'SVE',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Städtischer Verkehrsbetrieb Esslingen (SVE)',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            operational_contexts=OperationalContextsInFrameRelStructure(
                                operational_context=[
                                    OperationalContext(
                                        id='de:vvs:OperationalContext:31',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='31'
                                                ),
                                            ]
                                        ),
                                        name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'Bus (Region)',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='de',
                                            content=[
                                                'BusP',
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
