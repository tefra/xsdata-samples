from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.branding import Branding
from netex.models.branding_ref import BrandingRef
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.covered_enumeration import CoveredEnumeration
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_source import DataSource
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.day_of_week_enumeration import DayOfWeekEnumeration
from netex.models.distribution_assignment import DistributionAssignment
from netex.models.distribution_assignments_rel_structure import DistributionAssignmentsRelStructure
from netex.models.distribution_channel_type_enumeration import DistributionChannelTypeEnumeration
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import DayType
from netex.models.entity_in_version_structure import DayTypesRelStructure
from netex.models.entity_in_version_structure import TimebandVersionedChildStructure
from netex.models.entity_in_version_structure import TimebandsRelStructure
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.external_object_ref_structure import ExternalObjectRefStructure
from netex.models.fare_frame import FareFrame
from netex.models.fare_product_price import FareProductPrice
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_structure_element import FareStructureElement
from netex.models.fare_structure_element_ref import FareStructureElementRef
from netex.models.fare_structure_element_refs_rel_structure import FareStructureElementRefsRelStructure
from netex.models.fare_structure_elements_rel_structure import FareStructureElementsRelStructure
from netex.models.fare_tables_in_frame_rel_structure import FareTablesInFrameRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.geographical_interval import GeographicalInterval
from netex.models.geographical_interval_price import GeographicalIntervalPrice
from netex.models.geographical_interval_ref import GeographicalIntervalRef
from netex.models.geographical_intervals_rel_structure import GeographicalIntervalsRelStructure
from netex.models.info_link import InfoLink
from netex.models.info_links_rel_structure import InfoLinksRelStructure
from netex.models.interior import Interior
from netex.models.linear_ring import LinearRing
from netex.models.location_structure_2 import LocationStructure2
from netex.models.mobility_service_constraint_zone import MobilityServiceConstraintZone
from netex.models.mobility_service_constraint_zones_in_frame_rel_structure import MobilityServiceConstraintZonesInFrameRelStructure
from netex.models.mobility_service_frame import MobilityServiceFrame
from netex.models.mobility_services_rel_structure import MobilityServicesRelStructure
from netex.models.modes_of_operation_rel_structure import ModesOfOperationRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.name import Name
from netex.models.operator import Operator
from netex.models.organisation_type_enumeration import OrganisationTypeEnumeration
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.parking import Parking
from netex.models.parking_areas_rel_structure import ParkingAreasRelStructure
from netex.models.parking_properties import ParkingProperties
from netex.models.parking_properties_rel_structure import ParkingPropertiesRelStructure
from netex.models.parking_user_enumeration import ParkingUserEnumeration
from netex.models.parking_vehicle_enumeration import ParkingVehicleEnumeration
from netex.models.parking_visibility_enumeration import ParkingVisibilityEnumeration
from netex.models.parkings_in_frame_rel_structure import ParkingsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.payment_method_enumeration import PaymentMethodEnumeration
from netex.models.polygon import Polygon
from netex.models.pos import Pos
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.preassigned_fare_product_enumeration import PreassignedFareProductEnumeration
from netex.models.preassigned_fare_product_ref import PreassignedFareProductRef
from netex.models.priceable_object_refs_rel_structure import PriceableObjectRefsRelStructure
from netex.models.priceable_object_version_structure import FarePricesRelStructure
from netex.models.priceable_object_version_structure import FareTable
from netex.models.properties_of_day_rel_structure import PropertiesOfDayRelStructure
from netex.models.property_of_day import PropertyOfDay
from netex.models.propulsion_type_enumeration import PropulsionTypeEnumeration
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.sales_offer_package import SalesOfferPackage
from netex.models.sales_offer_package_element import SalesOfferPackageElement
from netex.models.sales_offer_package_elements_rel_structure import SalesOfferPackageElementsRelStructure
from netex.models.sales_offer_packages_in_frame_rel_structure import SalesOfferPackagesInFrameRelStructure
from netex.models.service_calendar import ServiceCalendar
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.simple_vehicle_category_enumeration import SimpleVehicleCategoryEnumeration
from netex.models.simple_vehicle_type import SimpleVehicleType
from netex.models.simple_vehicle_type_ref import SimpleVehicleTypeRef
from netex.models.site_facility_set import SiteFacilitySet
from netex.models.site_facility_sets_rel_structure import SiteFacilitySetsRelStructure
from netex.models.site_frame import SiteFrame
from netex.models.staffing import Staffing
from netex.models.staffing_enumeration import StaffingEnumeration
from netex.models.tariff import Tariff
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.ticketing_service_facility_enumeration import TicketingServiceFacilityEnumeration
from netex.models.ticketing_service_facility_list import TicketingServiceFacilityList
from netex.models.transport_type_refs_rel_structure import TransportTypeRefsRelStructure
from netex.models.transport_zone_use_enumeration import TransportZoneUseEnumeration
from netex.models.type_of_fare_structure_element_ref import TypeOfFareStructureElementRef
from netex.models.type_of_info_link_enumeration import TypeOfInfoLinkEnumeration
from netex.models.type_of_travel_document_ref import TypeOfTravelDocumentRef
from netex.models.type_of_zone_ref import TypeOfZoneRef
from netex.models.type_of_zone_refs_rel_structure import TypeOfZoneRefsRelStructure
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.validable_element import ValidableElement
from netex.models.validable_element_ref import ValidableElementRef
from netex.models.validable_elements_rel_structure import ValidableElementsRelStructure
from netex.models.vehicle_sharing import VehicleSharing
from netex.models.vehicle_sharing_parking_area import VehicleSharingParkingArea
from netex.models.vehicle_sharing_ref import VehicleSharingRef
from netex.models.vehicle_sharing_service import VehicleSharingService
from netex.models.vehicle_sharing_service_ref import VehicleSharingServiceRef
from netex.models.vehicle_sharing_type_enumeration import VehicleSharingTypeEnumeration
from netex.models.vehicle_type_zone_restriction import VehicleTypeZoneRestriction
from netex.models.vehicle_type_zone_restrictions_rel_structure import VehicleTypeZoneRestrictionsRelStructure
from netex.models.vehicle_types_in_frame_rel_structure import VehicleTypesInFrameRelStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.version_frame_refs_rel_structure import VersionFrameRefsRelStructure
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_refresh_interval=XmlDuration("P3M"),
    description=MultilingualString(
        content=[
            'Example of GBFS   data',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='EXM01',
                version='any',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='mygtfsxm',
                            xmlns='mygtfsxm_cs',
                            xmlns_url='http://www.demoagency.com/',
                            description=MultilingualString(
                                content=[
                                    'Demo Agency',
                                ]
                            )
                        ),
                        Codespace(
                            id='gbfs',
                            xmlns='gbfs_cs',
                            xmlns_url='http://www.gbfs.org/',
                            description=MultilingualString(
                                content=[
                                    'GBFS metadatay',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='mygtfsxm'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='EXM01',
                            version='any',
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='EXM01',
                                        version='any',
                                        email='datafeed@exampleride.org',
                                        data_licence_code=ExternalObjectRefStructure(
                                            value='',
                                            type_value='SPX',
                                            ref='GSCYQ'
                                        ),
                                        data_licence_url='https://exampleride.org/data-license.html'
                                    ),
                                ]
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    Branding(
                                        id='EXM01',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'feed licence attribution organization name',
                                            ]
                                        ),
                                        url='https://exampleride.org/data-license-attribution.html'
                                    ),
                                ]
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='EXM01',
                                        version='any',
                                        branding_ref=BrandingRef(
                                            value='',
                                            version='any',
                                            ref='EXM01'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Example Sharing, Inc',
                                            ]
                                        ),
                                        contact_details=ContactStructure(
                                            email='customerservice@exampleride.org',
                                            phone='1-800-555-1234',
                                            url='http://www.exampleride.org'
                                        ),
                                        organisation_type=[
                                            OrganisationTypeEnumeration.OPERATOR,
                                        ]
                                    ),
                                ]
                            ),
                            modes_of_operation=ModesOfOperationRelStructure(
                                mode_of_operation_dummy_or_alternative_mode_of_operation_dummy_or_conventional_mode_of_operation_dummy=[
                                    VehicleSharing(
                                        id='EXM01',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Example Ride',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Vehicle sharing',
                                            ]
                                        ),
                                        vehicle_sharing_type=VehicleSharingTypeEnumeration.VEHICLE_SHARING
                                    ),
                                ]
                            ),
                            vehicle_types=VehicleTypesInFrameRelStructure(
                                transport_type_dummy_or_train_dummy=[
                                    SimpleVehicleType(
                                        id='abc123',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Example Basic Bike',
                                            ]
                                        ),
                                        propulsion_types=[
                                            PropulsionTypeEnumeration.HUMAN,
                                        ],
                                        vehicle_category=SimpleVehicleCategoryEnumeration.CYCLE
                                    ),
                                    SimpleVehicleType(
                                        id='def456',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'E-scooter',
                                            ]
                                        ),
                                        propulsion_types=[
                                            PropulsionTypeEnumeration.ELECTRIC,
                                        ],
                                        maximum_range=Decimal(12345),
                                        maximum_velocity=Decimal(14),
                                        vehicle_category=SimpleVehicleCategoryEnumeration.SCOOTER,
                                        number_of_wheels=2
                                    ),
                                    SimpleVehicleType(
                                        id='cargo2',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Cargo bike',
                                            ]
                                        ),
                                        propulsion_types=[
                                            PropulsionTypeEnumeration.ELECTRIC,
                                        ],
                                        maximum_range=Decimal(12345),
                                        maximum_velocity=Decimal(30),
                                        vehicle_category=SimpleVehicleCategoryEnumeration.CARGO_CYCLE,
                                        number_of_wheels=2
                                    ),
                                    SimpleVehicleType(
                                        id='car1',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Foor-door Sedan',
                                            ]
                                        ),
                                        propulsion_types=[
                                            PropulsionTypeEnumeration.COMBUSTION,
                                        ],
                                        maximum_range=Decimal(523992),
                                        vehicle_category=SimpleVehicleCategoryEnumeration.CAR
                                    ),
                                ]
                            )
                        ),
                        MobilityServiceFrame(
                            id='EXM01',
                            version='any',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='',
                                        version='any',
                                        ref='EXM01'
                                    ),
                                ]
                            ),
                            mobility_services=MobilityServicesRelStructure(
                                mobility_service_dummy_or_common_vehicle_service_dummy_or_vehicle_pooling_service_dummy=[
                                    VehicleSharingService(
                                        id='EXM01',
                                        version='any',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Example Ride',
                                            ]
                                        ),
                                        info_links=InfoLinksRelStructure(
                                            info_link=[
                                                InfoLink(
                                                    value='coma.bcrent.android//',
                                                    type_of_info_link=[
                                                        TypeOfInfoLinkEnumeration.INFO,
                                                    ]
                                                ),
                                                InfoLink(
                                                    value='coma.bcrent.ios',
                                                    type_of_info_link=[
                                                        TypeOfInfoLinkEnumeration.INFO,
                                                    ],
                                                    target_platform='ios'
                                                ),
                                                InfoLink(
                                                    value='https://apps.apple.com/apps/apple-stire/id123456',
                                                    type_of_info_link=[
                                                        TypeOfInfoLinkEnumeration.MOBILE_APP_DOWNLOAD,
                                                    ],
                                                    target_platform='ios'
                                                ),
                                                InfoLink(
                                                    value='https://play.google.com/store/apps/details?id=com.abcrent.ios',
                                                    type_of_info_link=[
                                                        TypeOfInfoLinkEnumeration.INFO,
                                                    ],
                                                    target_platform='android'
                                                ),
                                                InfoLink(
                                                    value='coma.bcrent.android',
                                                    type_of_info_link=[
                                                        TypeOfInfoLinkEnumeration.MOBILE_APP_DOWNLOAD,
                                                    ],
                                                    target_platform='android'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Example ride',
                                            ]
                                        ),
                                        start_date=XmlDate(2010, 6, 10),
                                        vehicle_sharing_ref=VehicleSharingRef(
                                            value='',
                                            version='any',
                                            ref='EXM01'
                                        )
                                    ),
                                ]
                            ),
                            mobility_service_constraint_zones=MobilityServiceConstraintZonesInFrameRelStructure(
                                mobility_service_constraint_zone=[
                                    MobilityServiceConstraintZone(
                                        id='mscz_01',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='mscz_01',
                                                        version='any',
                                                        name=MultilingualString(
                                                            content=[
                                                                'NE 24th/NE Knott',
                                                            ]
                                                        ),
                                                        from_date=XmlDateTime(2020, 1, 1, 0, 0, 0, 0, 0),
                                                        to_date=XmlDateTime(2021, 1, 1, 0, 0, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Use of zone',
                                            ]
                                        ),
                                        types=TypeOfZoneRefsRelStructure(
                                            type_of_zone_ref=[
                                                TypeOfZoneRef(
                                                    value='',
                                                    ref='tzr_FeatureCollection'
                                                ),
                                            ]
                                        ),
                                        polygon_or_multi_surface=Polygon(
                                            name=[
                                                Name(
                                                    value='Polygon1'
                                                ),
                                            ],
                                            id='mscz_01',
                                            interior=[
                                                Interior(
                                                    linear_ring=LinearRing(
                                                        pos_or_point_property_or_pos_list=[
                                                            Pos(
                                                                value=[
                                                                    -122.578067,
                                                                    45.562982,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                            Pos(
                                                                value=[
                                                                    -122.661838,
                                                                    45.562741,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                            Pos(
                                                                value=[
                                                                    -122.661151,
                                                                    45.504542,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                            Pos(
                                                                value=[
                                                                    -122.578926,
                                                                    45.5046625,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                            Pos(
                                                                value=[
                                                                    -122.578067,
                                                                    45.562982,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                Interior(
                                                    linear_ring=LinearRing(
                                                        pos_or_point_property_or_pos_list=[
                                                            Pos(
                                                                value=[
                                                                    -122.65068,
                                                                    45.548197,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                            Pos(
                                                                value=[
                                                                    -122.650852,
                                                                    45.534731,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                            Pos(
                                                                value=[
                                                                    -122.630939,
                                                                    45.504542,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                            Pos(
                                                                value=[
                                                                    -122.630424,
                                                                    45.548197,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                            Pos(
                                                                value=[
                                                                    -122.65068,
                                                                    45.548197,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        vehicle_restrictions=VehicleTypeZoneRestrictionsRelStructure(
                                            vehicle_type_zone_restriction=[
                                                VehicleTypeZoneRestriction(
                                                    id='1',
                                                    zone_use=TransportZoneUseEnumeration.FORBIDDEN_ZONE
                                                ),
                                                VehicleTypeZoneRestriction(
                                                    id='2',
                                                    zone_use=TransportZoneUseEnumeration.ALL_USES_ALLOWED
                                                ),
                                                VehicleTypeZoneRestriction(
                                                    id='3',
                                                    maximum_speed=Decimal(10)
                                                ),
                                                VehicleTypeZoneRestriction(
                                                    id='4',
                                                    transport_type_ref_or_vehicle_type_ref_or_train_ref=SimpleVehicleTypeRef(
                                                        value='',
                                                        ref='moped1'
                                                    )
                                                ),
                                                VehicleTypeZoneRestriction(
                                                    id='5',
                                                    transport_type_ref_or_vehicle_type_ref_or_train_ref=SimpleVehicleTypeRef(
                                                        value='',
                                                        ref='car1'
                                                    )
                                                ),
                                                VehicleTypeZoneRestriction(
                                                    id='6',
                                                    zone_use=TransportZoneUseEnumeration.MUST_PICK_UP_AND_DROP_OFF_AT_SAME_STOP,
                                                    floating_vehicles=True
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='sf_01',
                            version='1.0',
                            parkings=ParkingsInFrameRelStructure(
                                parking_dummy=[
                                    Parking(
                                        id='pga',
                                        version='any',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Parking garage A',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Physical station',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('12.345678'),
                                                latitude=Decimal('45.678901'),
                                                id='l_01'
                                            )
                                        ),
                                        parking_properties=ParkingPropertiesRelStructure(
                                            parking_properties=[
                                                ParkingProperties(
                                                    id='pga',
                                                    version='any',
                                                    parking_vehicle_types=[
                                                        ParkingVehicleEnumeration.CYCLE,
                                                        ParkingVehicleEnumeration.MOTOR_SCOOTER,
                                                    ]
                                                ),
                                                ParkingProperties(
                                                    id='pga_avail_01',
                                                    validity_conditions_or_valid_between=[
                                                        ValidityConditionsRelStructure(
                                                            choice=[
                                                                AvailabilityCondition(
                                                                    id='pga_avail_01',
                                                                    version='any',
                                                                    day_types=DayTypesRelStructure(
                                                                        day_type_ref_or_day_type_dummy=[
                                                                            DayType(
                                                                                id='dt_01',
                                                                                version='any',
                                                                                properties=PropertiesOfDayRelStructure(
                                                                                    property_of_day=[
                                                                                        PropertyOfDay(
                                                                                            days_of_week=[
                                                                                                DayOfWeekEnumeration.SATURDAY,
                                                                                                DayOfWeekEnumeration.SUNDAY,
                                                                                            ]
                                                                                        ),
                                                                                    ]
                                                                                )
                                                                            ),
                                                                        ]
                                                                    ),
                                                                    timebands=TimebandsRelStructure(
                                                                        timeband_ref_or_timeband=[
                                                                            TimebandVersionedChildStructure(
                                                                                id='tb_01',
                                                                                version='any',
                                                                                start_time_or_start_event=XmlTime(0, 0, 0, 0),
                                                                                choice=[
                                                                                    XmlTime(23, 59, 59, 0),
                                                                                ]
                                                                            ),
                                                                        ]
                                                                    )
                                                                ),
                                                            ]
                                                        ),
                                                    ],
                                                    version='any',
                                                    parking_user_types=[
                                                        ParkingUserEnumeration.REGISTERED,
                                                    ]
                                                ),
                                                ParkingProperties(
                                                    id='pga_avail_02',
                                                    validity_conditions_or_valid_between=[
                                                        ValidityConditionsRelStructure(
                                                            choice=[
                                                                AvailabilityCondition(
                                                                    id='pga_avail_22',
                                                                    version='any',
                                                                    day_types=DayTypesRelStructure(
                                                                        day_type_ref_or_day_type_dummy=[
                                                                            DayType(
                                                                                id='dt_02',
                                                                                version='any',
                                                                                properties=PropertiesOfDayRelStructure(
                                                                                    property_of_day=[
                                                                                        PropertyOfDay(
                                                                                            days_of_week=[
                                                                                                DayOfWeekEnumeration.SATURDAY,
                                                                                                DayOfWeekEnumeration.SUNDAY,
                                                                                            ]
                                                                                        ),
                                                                                    ]
                                                                                )
                                                                            ),
                                                                        ]
                                                                    ),
                                                                    timebands=TimebandsRelStructure(
                                                                        timeband_ref_or_timeband=[
                                                                            TimebandVersionedChildStructure(
                                                                                id='tb_02',
                                                                                version='any',
                                                                                start_time_or_start_event=XmlTime(5, 0, 0, 0),
                                                                                choice=[
                                                                                    XmlTime(23, 59, 59, 0),
                                                                                ]
                                                                            ),
                                                                        ]
                                                                    )
                                                                ),
                                                            ]
                                                        ),
                                                    ],
                                                    version='any',
                                                    parking_user_types=[
                                                        ParkingUserEnumeration.OTHER,
                                                    ]
                                                ),
                                                ParkingProperties(
                                                    id='pga_avail_03',
                                                    validity_conditions_or_valid_between=[
                                                        ValidityConditionsRelStructure(
                                                            choice=[
                                                                AvailabilityCondition(
                                                                    id='pga_avail_03',
                                                                    version='any',
                                                                    day_types=DayTypesRelStructure(
                                                                        day_type_ref_or_day_type_dummy=[
                                                                            DayType(
                                                                                id='dt_03',
                                                                                version='any',
                                                                                properties=PropertiesOfDayRelStructure(
                                                                                    property_of_day=[
                                                                                        PropertyOfDay(
                                                                                            days_of_week=[
                                                                                                DayOfWeekEnumeration.MONDAY,
                                                                                                DayOfWeekEnumeration.TUESDAY,
                                                                                                DayOfWeekEnumeration.WEDNESDAY,
                                                                                                DayOfWeekEnumeration.THURSDAY,
                                                                                                DayOfWeekEnumeration.FRIDAY,
                                                                                            ]
                                                                                        ),
                                                                                    ]
                                                                                )
                                                                            ),
                                                                        ]
                                                                    ),
                                                                    timebands=TimebandsRelStructure(
                                                                        timeband_ref_or_timeband=[
                                                                            TimebandVersionedChildStructure(
                                                                                id='tb_03',
                                                                                version='any',
                                                                                start_time_or_start_event=XmlTime(0, 0, 0, 0),
                                                                                choice=[
                                                                                    XmlTime(23, 59, 59, 0),
                                                                                ]
                                                                            ),
                                                                        ]
                                                                    )
                                                                ),
                                                            ]
                                                        ),
                                                    ],
                                                    version='any',
                                                    parking_user_types=[
                                                        ParkingUserEnumeration.ALL_USERS,
                                                    ]
                                                ),
                                            ]
                                        ),
                                        parking_areas=ParkingAreasRelStructure(
                                            parking_area_ref_or_parking_area_dummy=[
                                                VehicleSharingParkingArea(
                                                    id='pga_01',
                                                    version='any',
                                                    total_capacity=7,
                                                    parking_properties_or_parking_properties=ParkingProperties(
                                                        id='pga_01',
                                                        version='any',
                                                        vehicle_types=TransportTypeRefsRelStructure(
                                                            transport_type_ref_or_vehicle_type_ref_or_train_ref=[
                                                                SimpleVehicleTypeRef(
                                                                    value='',
                                                                    ref='abc123'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                VehicleSharingParkingArea(
                                                    id='pga_02',
                                                    version='any',
                                                    total_capacity=9,
                                                    parking_properties_or_parking_properties=ParkingProperties(
                                                        id='pga_02',
                                                        version='any',
                                                        vehicle_types=TransportTypeRefsRelStructure(
                                                            transport_type_ref_or_vehicle_type_ref_or_train_ref=[
                                                                SimpleVehicleTypeRef(
                                                                    value='',
                                                                    ref='def456'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    Parking(
                                        id='station12',
                                        version='any',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'SE Belmont and SE 10 th',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Virtual station',
                                            ]
                                        ),
                                        polygon_or_multi_surface=Polygon(
                                            name=[
                                                Name(
                                                    value='MultiPolygon'
                                                ),
                                            ],
                                            id='polygon_01',
                                            interior=[
                                                Interior(
                                                    linear_ring=LinearRing(
                                                        pos_or_point_property_or_pos_list=[
                                                            Pos(
                                                                value=[
                                                                    -122.578067,
                                                                    45.562982,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                            Pos(
                                                                value=[
                                                                    -122.661838,
                                                                    45.562741,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                            Pos(
                                                                value=[
                                                                    -122.661151,
                                                                    45.504542,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                            Pos(
                                                                value=[
                                                                    -122.578926,
                                                                    45.504662,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                            Pos(
                                                                value=[
                                                                    -122.578067,
                                                                    45.562982,
                                                                ],
                                                                srs_name='wgs84',
                                                                srs_dimension=2
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        covered=CoveredEnumeration.OUTDOORS,
                                        facilities=SiteFacilitySetsRelStructure(
                                            site_facility_set_ref_or_site_facility_set=[
                                                SiteFacilitySet(
                                                    id='station12',
                                                    version='any',
                                                    staffing=Staffing(
                                                        value=StaffingEnumeration.UNMANNED
                                                    )
                                                ),
                                            ]
                                        ),
                                        total_capacity=16,
                                        parking_properties=ParkingPropertiesRelStructure(
                                            parking_properties=[
                                                ParkingProperties(
                                                    id='station12',
                                                    version='any',
                                                    parking_vehicle_types=[
                                                        ParkingVehicleEnumeration.CYCLE,
                                                        ParkingVehicleEnumeration.MOTOR_SCOOTER,
                                                        ParkingVehicleEnumeration.CAR,
                                                    ],
                                                    parking_visibility=ParkingVisibilityEnumeration.UNMARKED
                                                ),
                                            ]
                                        ),
                                        parking_areas=ParkingAreasRelStructure(
                                            parking_area_ref_or_parking_area_dummy=[
                                                VehicleSharingParkingArea(
                                                    id='station12_01',
                                                    version='any',
                                                    total_capacity=8,
                                                    parking_properties_or_parking_properties=ParkingProperties(
                                                        id='station12_01',
                                                        version='any',
                                                        vehicle_types=TransportTypeRefsRelStructure(
                                                            transport_type_ref_or_vehicle_type_ref_or_train_ref=[
                                                                SimpleVehicleTypeRef(
                                                                    value='',
                                                                    ref='abc123'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                VehicleSharingParkingArea(
                                                    id='station12_02',
                                                    version='any',
                                                    total_capacity=8,
                                                    parking_properties_or_parking_properties=ParkingProperties(
                                                        id='station12_02',
                                                        version='any',
                                                        vehicle_types=TransportTypeRefsRelStructure(
                                                            transport_type_ref_or_vehicle_type_ref_or_train_ref=[
                                                                SimpleVehicleTypeRef(
                                                                    value='',
                                                                    ref='def456'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                VehicleSharingParkingArea(
                                                    id='station12_03',
                                                    version='any',
                                                    total_capacity=16,
                                                    parking_properties_or_parking_properties=ParkingProperties(
                                                        id='station12_03',
                                                        version='any',
                                                        vehicle_types=TransportTypeRefsRelStructure(
                                                            transport_type_ref_or_vehicle_type_ref_or_train_ref=[
                                                                SimpleVehicleTypeRef(
                                                                    value='',
                                                                    ref='ghi789'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceCalendarFrame(
                            id='EXM01',
                            version='1.0',
                            service_calendar=ServiceCalendar(
                                id='EXM01',
                                version='any',
                                from_date=XmlDate(2021, 1, 1),
                                to_date=XmlDate(2021, 12, 31)
                            )
                        ),
                        FareFrame(
                            id='plan2',
                            version='any',
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='plan2',
                                        version='any',
                                        choice_1=VehicleSharingServiceRef(
                                            value='',
                                            version='any',
                                            ref='EXM01'
                                        ),
                                        geographical_intervals=GeographicalIntervalsRelStructure(
                                            geographical_interval_ref_or_geographical_interval=[
                                                GeographicalInterval(
                                                    id='gi_01',
                                                    version='any',
                                                    start_geographical_value=Decimal(10),
                                                    end_geographical_value=Decimal(25),
                                                    number_of_units=1
                                                ),
                                                GeographicalInterval(
                                                    id='gi_02',
                                                    version='any',
                                                    start_geographical_value=Decimal(25),
                                                    number_of_units=1
                                                ),
                                                GeographicalInterval(
                                                    id='gi_03',
                                                    version='any',
                                                    start_geographical_value=Decimal(25),
                                                    number_of_units=5
                                                ),
                                            ]
                                        ),
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='plan2_access',
                                                    version='any',
                                                    type_of_fare_structure_element_ref=TypeOfFareStructureElementRef(
                                                        value='',
                                                        ref='fxc:access'
                                                    ),
                                                    geographical_interval_ref_or_geographical_intervals_or_geographical_structure_factors=GeographicalIntervalsRelStructure(
                                                        geographical_interval_ref_or_geographical_interval=[
                                                            GeographicalIntervalRef(
                                                                value='',
                                                                version='any',
                                                                ref='gi_01'
                                                            ),
                                                            GeographicalIntervalRef(
                                                                value='',
                                                                version='any',
                                                                ref='gi_02'
                                                            ),
                                                            GeographicalIntervalRef(
                                                                value='',
                                                                version='any',
                                                                ref='gi_03'
                                                            ),
                                                        ]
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
                                        id='plan2',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'One-Way',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Includes 10km, overage fees apply after 10km.',
                                            ]
                                        ),
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='plan2_travel',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Single ride',
                                                        ]
                                                    ),
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='plan2_access'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='plan2',
                                                    version='any',
                                                    order=1,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='plan2_travel'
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
                                        id='plan2',
                                        version='any',
                                        branding_ref=BrandingRef(
                                            value='',
                                            version='any',
                                            ref='EXM01'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'One-Way',
                                            ]
                                        ),
                                        distribution_assignments=DistributionAssignmentsRelStructure(
                                            distribution_assignment_ref_or_distribution_assignment=[
                                                DistributionAssignment(
                                                    id='plan2',
                                                    version='any',
                                                    order=1,
                                                    distribution_channel_type=DistributionChannelTypeEnumeration.AT_STOP,
                                                    ticketing_service_facility_list=TicketingServiceFacilityList(
                                                        value=[
                                                            TicketingServiceFacilityEnumeration.PURCHASE,
                                                        ]
                                                    ),
                                                    payment_methods=[
                                                        PaymentMethodEnumeration.DEBIT_CARD,
                                                        PaymentMethodEnumeration.CREDIT_CARD,
                                                        PaymentMethodEnumeration.EPAY_DEVICE,
                                                    ]
                                                ),
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='plan2',
                                                    version='any',
                                                    type_of_travel_document_ref=TypeOfTravelDocumentRef(
                                                        value='',
                                                        ref='etoken'
                                                    ),
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='any',
                                                        ref='plan2'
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
                            id='plan2_prices',
                            version='any',
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_currency='EUR'
                            ),
                            fare_tables=FareTablesInFrameRelStructure(
                                fare_table_dummy=[
                                    FareTable(
                                        id='plan2',
                                        version='any',
                                        prices_for=PriceableObjectRefsRelStructure(
                                            choice=[
                                                PreassignedFareProductRef(
                                                    value='',
                                                    version='any',
                                                    ref='plan2'
                                                ),
                                            ]
                                        ),
                                        prices=FarePricesRelStructure(
                                            fare_price_ref_or_cell_ref_dummy_or_fare_price_dummy=[
                                                GeographicalIntervalPrice(
                                                    id='gi_01',
                                                    version='any',
                                                    amount=Decimal('1.00'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='gi_01'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='gi_02',
                                                    version='any',
                                                    amount=Decimal('0.50'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='gi_02'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='gi_03',
                                                    version='any',
                                                    amount=Decimal('3.00'),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='any',
                                                        ref='gi_03'
                                                    )
                                                ),
                                                FareProductPrice(
                                                    id='plan2_01',
                                                    version='any',
                                                    amount=Decimal('2.00'),
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='any',
                                                        ref='plan2'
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
)
