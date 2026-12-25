from decimal import Decimal
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.compass_bearing16_enumeration import CompassBearing16Enumeration
from netex.models.country_ref import CountryRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.location_structure_2 import LocationStructure2
from netex.models.modification_enumeration import ModificationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_stop_assignment import PassengerStopAssignment
from netex.models.pos import Pos
from netex.models.postal_address import PostalAddress
from netex.models.private_code_structure import PrivateCodeStructure
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.quay import Quay
from netex.models.quay_type_enumeration import QuayTypeEnumeration
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.responsibility_set_ref_structure import ResponsibilitySetRefStructure
from netex.models.road_address import RoadAddress
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.service_frame import ServiceFrame
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_entrances_rel_structure import SiteEntrancesRelStructure
from netex.models.stop_area import StopArea
from netex.models.stop_area_ref_structure import StopAreaRefStructure
from netex.models.stop_area_refs_rel_structure import StopAreaRefsRelStructure
from netex.models.stop_areas_in_frame_rel_structure import StopAreasInFrameRelStructure
from netex.models.stop_assignments_in_frame_rel_structure import StopAssignmentsInFrameRelStructure
from netex.models.stop_place import StopPlace
from netex.models.stop_place_entrance import StopPlaceEntrance
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.tariff_zone_ref import TariffZoneRef
from netex.models.tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from netex.models.timing_point_status_enumeration import TimingPointStatusEnumeration
from netex.models.topographic_place_ref import TopographicPlaceRef
from netex.models.topographic_place_ref_structure import TopographicPlaceRefStructure
from netex.models.topographic_place_refs_rel_structure import TopographicPlaceRefsRelStructure
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.type_of_place_ref import TypeOfPlaceRef
from netex.models.type_of_place_refs_rel_structure import TypeOfPlaceRefsRelStructure
from netex.models.type_of_zone_ref import TypeOfZoneRef
from netex.models.type_of_zone_refs_rel_structure import TypeOfZoneRefsRelStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='napt:SampleData_02',
                version='1',
                name=MultilingualString(
                    content=[
                        'Sample extract of NaPTAn data encoded a in NeTEx ',
                    ]
                ),
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    ref='fxc:UK:DFT:TypeOfFrame_UK_PI_NETWORK_OFFER:FXCP',
                    version_ref='fxcp:1.0'
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='nptgAdminArea',
                            xmlns='nptgAdminArea_data',
                            xmlns_url='http://www.nptg.org.uk/adminAreas',
                            description=MultilingualString(
                                content=[
                                    'UK National Public Transport gazetteer.  Codes of administrative areas,  are unique within the UK.',
                                ]
                            )
                        ),
                        Codespace(
                            id='nptg_metadata',
                            xmlns='nptg',
                            xmlns_url='http://www.nptg.org.uk/nptg',
                            description=MultilingualString(
                                content=[
                                    'UK National Public Transport gazetteer and NPTG codes.   .',
                                ]
                            )
                        ),
                        Codespace(
                            id='napt_metadata',
                            xmlns='napt',
                            xmlns_url='http://www.naptan.org.uk/',
                            description=MultilingualString(
                                content=[
                                    'UK Natptan metadata   .',
                                ]
                            )
                        ),
                        Codespace(
                            id='naptStop_data',
                            xmlns='naptStop',
                            xmlns_url='http://www.naptan.org.uk/stops',
                            description=MultilingualString(
                                content=[
                                    'UK National stops   .',
                                ]
                            )
                        ),
                    ]
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceFrame(
                            id='epd:UK:NaPTAN:ServiceFrame_UK_PI_NETWORK:910:napt',
                            version='2.4',
                            name=MultilingualString(
                                content=[
                                    'Stample STop and Stop Area data encoded NeTEx',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='fxc:UK:DFT:TypeOfFrame_UK_PI_NETWORK:FXCP',
                                version_ref='fxcp:1.0'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='naptStop_data'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='napt:stop_data'
                                ),
                                default_location_system='UKOS'
                            ),
                            stop_areas=StopAreasInFrameRelStructure(
                                stop_area=[
                                    StopArea(
                                        id='naptStop:060G000001',
                                        created=XmlDateTime(2010, 6, 29, 9, 41, 0),
                                        changed=XmlDateTime(2010, 6, 29, 9, 41, 0),
                                        version='0',
                                        responsibility_set_ref_attribute='nptgAdminArea:086',
                                        name=MultilingualString(
                                            content=[
                                                'Longfield Academy',
                                            ]
                                        ),
                                        types=TypeOfZoneRefsRelStructure(
                                            type_of_zone_ref=[
                                                TypeOfZoneRef(
                                                    value='',
                                                    ref='napt:StopAreaType@GCLS'
                                                ),
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('0.3061188404'),
                                                latitude=Decimal('51.3970678664'),
                                                pos=Pos(
                                                    value=[
                                                        560525.0,
                                                        168971.0,
                                                    ],
                                                    srs_name='UKOS'
                                                )
                                            )
                                        )
                                    ),
                                    StopArea(
                                        id='naptStop:910GABDARE',
                                        created=XmlDateTime(2006, 9, 11, 15, 42, 0),
                                        changed=XmlDateTime(2006, 9, 11, 0, 0, 0),
                                        version='0',
                                        responsibility_set_ref_attribute='nptgAdminArea:110',
                                        name=MultilingualString(
                                            content=[
                                                'Aberdare Rail Station',
                                            ]
                                        ),
                                        types=TypeOfZoneRefsRelStructure(
                                            type_of_zone_ref=[
                                                TypeOfZoneRef(
                                                    value='',
                                                    ref='napt:StopAreaType@GRLS'
                                                ),
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-3.4430991465'),
                                                latitude=Decimal('51.715057473'),
                                                pos=Pos(
                                                    value=[
                                                        300400.0,
                                                        202800.0,
                                                    ],
                                                    srs_name='UKOS'
                                                )
                                            )
                                        )
                                    ),
                                    StopArea(
                                        id='naptStop:910GABDO',
                                        created=XmlDateTime(2006, 9, 11, 15, 42, 0),
                                        changed=XmlDateTime(2006, 9, 11, 0, 0, 0),
                                        version='0',
                                        responsibility_set_ref_attribute='nptgAdminArea:110',
                                        name=MultilingualString(
                                            content=[
                                                'Aberdour Rail Station',
                                            ]
                                        ),
                                        types=TypeOfZoneRefsRelStructure(
                                            type_of_zone_ref=[
                                                TypeOfZoneRef(
                                                    value='',
                                                    ref='napt:StopAreaType@GRLS'
                                                ),
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-3.30056001734'),
                                                latitude=Decimal('56.05459191149'),
                                                pos=Pos(
                                                    value=[
                                                        319100.0,
                                                        685400.0,
                                                    ],
                                                    srs_name='UKOS'
                                                )
                                            )
                                        )
                                    ),
                                ]
                            ),
                            stop_assignments=StopAssignmentsInFrameRelStructure(
                                stop_assignment_or_passenger_boarding_position_assignment_dummy=[
                                    PassengerStopAssignment(
                                        id='naptStop:260010966',
                                        created=XmlDateTime(2004, 6, 9, 14, 20, 0, 0, -300),
                                        version='any',
                                        responsibility_set_ref_attribute='nptgAdminArea:060',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPoint(
                                            id='naptStop:260010966',
                                            created=XmlDateTime(2004, 6, 9, 14, 20, 0, 0, -300),
                                            version='any',
                                            responsibility_set_ref_attribute='nptgAdminArea:060',
                                            name=MultilingualString(
                                                content=[
                                                    'Netherley Road',
                                                ]
                                            ),
                                            timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                            allowed_for_wait_time=XmlDuration("PT0M"),
                                            stop_areas=StopAreaRefsRelStructure(
                                                stop_area_ref=[
                                                    StopAreaRefStructure(
                                                        value='',
                                                        version='0',
                                                        ref='naptStop:060G000001'
                                                    ),
                                                ]
                                            ),
                                            stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                            vehicle_modes=[
                                                AllPublicTransportModesEnumeration.BUS,
                                            ],
                                            topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                                value='',
                                                ref='nptgLocality:E0000004'
                                            )
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlace(
                                            id='naptStop:260010966',
                                            version='any',
                                            responsibility_set_ref_attribute='nptgAdminArea:060',
                                            name=MultilingualString(
                                                content=[
                                                    'Netherley Road',
                                                ]
                                            ),
                                            quays=QuaysRelStructure(
                                                taxi_stand_ref_or_quay_ref_or_quay=[
                                                    Quay(
                                                        id='naptStop:260010966',
                                                        version='1',
                                                        centroid=SimplePointVersionStructure(
                                                            location=LocationStructure2(
                                                                pos=Pos(
                                                                    value=[
                                                                        442914.0,
                                                                    ],
                                                                    srs_name='UKOS'
                                                                )
                                                            )
                                                        ),
                                                        place_types=TypeOfPlaceRefsRelStructure(
                                                            type_of_place_ref=[
                                                                TypeOfPlaceRef(
                                                                    value='',
                                                                    ref='napt:StopType@BCT'
                                                                ),
                                                                TypeOfPlaceRef(
                                                                    value='',
                                                                    ref='napt:StopType@MKD'
                                                                ),
                                                            ]
                                                        ),
                                                        road_address=RoadAddress(
                                                            id='naptStop:260010966@address',
                                                            version='any',
                                                            road_name=MultilingualString(
                                                                content=[
                                                                    'Netherley Road',
                                                                ]
                                                            ),
                                                            bearing_compass=CompassBearing16Enumeration.N
                                                        ),
                                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                        quay_type=QuayTypeEnumeration.BUS_STOP
                                                    ),
                                                ]
                                            )
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='naptStop:2400100348',
                                        version='any',
                                        responsibility_set_ref_attribute='nptgAdminArea:086',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPoint(
                                            id='naptStop:2400100348',
                                            created=XmlDateTime(2008, 3, 10, 15, 20, 0),
                                            changed=XmlDateTime(2008, 12, 9, 15, 29, 0),
                                            modification=ModificationEnumeration.REVISE,
                                            version='1',
                                            responsibility_set_ref_attribute='nptgAdminArea:086',
                                            name=MultilingualString(
                                                content=[
                                                    'White Deer Park Nursing Home',
                                                ]
                                            ),
                                            timing_point_status=TimingPointStatusEnumeration.NOT_TIMING_POINT,
                                            short_stop_code=PrivateCodeStructure(
                                                value='kntgwjdg',
                                                type_value='napt:NaptanCode'
                                            )
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlace(
                                            id='naptStop:2400100348@Place',
                                            version='1',
                                            responsibility_set_ref_attribute='nptgAdminArea:086',
                                            name=MultilingualString(
                                                content=[
                                                    'White Deer Park Nursing Home',
                                                ]
                                            ),
                                            topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                                value='',
                                                ref='nptgLocality:E0015410'
                                            ),
                                            at_centre=False,
                                            transport_mode=AllPublicTransportModesEnumeration.BUS,
                                            tariff_zones=TariffZoneRefsRelStructure(
                                                tariff_zone_ref_dummy=[
                                                    TariffZoneRef(
                                                        value='',
                                                        created=XmlDateTime(2010, 10, 7, 14, 27, 15),
                                                        changed=XmlDateTime(2010, 10, 7, 14, 27, 15),
                                                        modification=ModificationEnumeration.NEW,
                                                        ref='THANET'
                                                    ),
                                                ]
                                            ),
                                            stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
                                            quays=QuaysRelStructure(
                                                taxi_stand_ref_or_quay_ref_or_quay=[
                                                    Quay(
                                                        id='naptStop:2400100348',
                                                        version='1',
                                                        centroid=SimplePointVersionStructure(
                                                            location=LocationStructure2(
                                                                longitude=Decimal('1.4324975357'),
                                                                latitude=Decimal('51.3469852361'),
                                                                pos=Pos(
                                                                    value=[
                                                                        639127.0,
                                                                        166471.0,
                                                                    ],
                                                                    srs_name='UKOS'
                                                                )
                                                            )
                                                        ),
                                                        place_types=TypeOfPlaceRefsRelStructure(
                                                            type_of_place_ref=[
                                                                TypeOfPlaceRef(
                                                                    value='',
                                                                    ref='napt:StopType@BCT'
                                                                ),
                                                                TypeOfPlaceRef(
                                                                    value='',
                                                                    ref='napt:StopType@MKD'
                                                                ),
                                                            ]
                                                        ),
                                                        road_address=RoadAddress(
                                                            id='naptStop:2400100348@address',
                                                            version='any',
                                                            road_name=MultilingualString(
                                                                content=[
                                                                    'Detling Avenue',
                                                                ]
                                                            ),
                                                            bearing_compass=CompassBearing16Enumeration.SE
                                                        ),
                                                        name_suffix=MultilingualString(
                                                            content=[
                                                                'opp',
                                                            ]
                                                        ),
                                                        landmark=MultilingualString(
                                                            content=[
                                                                'White Deer Park Nursing Home',
                                                            ]
                                                        ),
                                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                        public_code=PublicCodeStructure(
                                                            value='kntgwjdg'
                                                        ),
                                                        quay_type=QuayTypeEnumeration.BUS_STOP
                                                    ),
                                                ]
                                            )
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='naptStop:9100ABDARE',
                                        version='1',
                                        responsibility_set_ref_attribute='nptgAdminArea:110',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPoint(
                                            id='naptStop:9100ABDARE',
                                            created=XmlDateTime(2006, 9, 8, 14, 30, 0),
                                            changed=XmlDateTime(2007, 9, 26, 13, 0, 0),
                                            modification=ModificationEnumeration.REVISE,
                                            version='1',
                                            responsibility_set_ref_attribute='nptgAdminArea:110',
                                            name=MultilingualString(
                                                content=[
                                                    'Aberdare Rail Station',
                                                ]
                                            ),
                                            stop_areas=StopAreaRefsRelStructure(
                                                stop_area_ref=[
                                                    StopAreaRefStructure(
                                                        value='',
                                                        created=XmlDateTime(2006, 12, 8, 0, 0, 0),
                                                        changed=XmlDateTime(2006, 12, 8, 0, 0, 0),
                                                        version='0',
                                                        modification=ModificationEnumeration.NEW,
                                                        ref='naptStop:910GABDARE'
                                                    ),
                                                ]
                                            ),
                                            short_stop_code=PrivateCodeStructure(
                                                value='ABA'
                                            ),
                                            public_code=PublicCodeStructure(
                                                value='ABDARE',
                                                type_value='napt:TIPLOC'
                                            )
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlace(
                                            id='naptStop:9100ABDARE',
                                            version='1',
                                            responsibility_set_ref_attribute='nptgAdminArea:110',
                                            name=MultilingualString(
                                                content=[
                                                    'Aberdare Rail Station',
                                                ]
                                            ),
                                            centroid=SimplePointVersionStructure(
                                                location=LocationStructure2(
                                                    longitude=Decimal('-3.4430991465'),
                                                    latitude=Decimal('51.715057473'),
                                                    pos=Pos(
                                                        value=[
                                                            300400.0,
                                                            202800.0,
                                                        ],
                                                        srs_name='UKOS'
                                                    )
                                                )
                                            ),
                                            place_types=TypeOfPlaceRefsRelStructure(
                                                type_of_place_ref=[
                                                    TypeOfPlaceRef(
                                                        value='',
                                                        ref='napt:StopType@RLY'
                                                    ),
                                                ]
                                            ),
                                            postal_address=PostalAddress(
                                                id='naptStop:9100ABDARE@address',
                                                version='1',
                                                country_ref=CountryRef(
                                                    value='',
                                                    ref=IanaCountryTldEnumeration.UK,
                                                    ref_principality='iso3166-2:GB-WLS'
                                                ),
                                                building_name=MultilingualString(
                                                    content=[
                                                        'Aberdare station',
                                                    ]
                                                ),
                                                street=MultilingualString(
                                                    content=[
                                                        'Abernant Road',
                                                    ]
                                                ),
                                                town=MultilingualString(
                                                    content=[
                                                        'Aberdare',
                                                    ]
                                                ),
                                                post_code='CF44 0PU',
                                                province=MultilingualString(
                                                    content=[
                                                        'Mid Glamorgan',
                                                    ]
                                                )
                                            ),
                                            topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                                value='Aberdare',
                                                ref='nptgLocality:E0054662',
                                                version_ref='1'
                                            ),
                                            at_centre=True,
                                            entrances=SiteEntrancesRelStructure(
                                                parking_entrance_ref_or_entrance_ref_or_entrance=[
                                                    StopPlaceEntrance(
                                                        id='naptStop:9100ABDARE0A',
                                                        version='1',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Aberdare Rail Station - Main Entrance',
                                                            ]
                                                        ),
                                                        centroid=SimplePointVersionStructure(
                                                            location=LocationStructure2(
                                                                longitude=Decimal('-3.4430991462'),
                                                                latitude=Decimal('51.715057474'),
                                                                pos=Pos(
                                                                    value=[
                                                                        300400.0,
                                                                        202800.0,
                                                                    ],
                                                                    srs_name='UKOS'
                                                                )
                                                            )
                                                        ),
                                                        place_types=TypeOfPlaceRefsRelStructure(
                                                            type_of_place_ref=[
                                                                TypeOfPlaceRef(
                                                                    value='',
                                                                    ref='napt:StopType@RSE'
                                                                ),
                                                            ]
                                                        ),
                                                        road_address=RoadAddress(
                                                            id='naptStop:9100ABDARE0A',
                                                            version='any',
                                                            road_name=MultilingualString(
                                                                content=[
                                                                    'Station Road  Avenue',
                                                                ]
                                                            ),
                                                            bearing_compass=CompassBearing16Enumeration.SE
                                                        )
                                                    ),
                                                ]
                                            ),
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                            tariff_zones=TariffZoneRefsRelStructure(
                                                tariff_zone_ref_dummy=[
                                                    TariffZoneRef(
                                                        value='',
                                                        created=XmlDateTime(2009, 10, 29, 16, 30, 45),
                                                        changed=XmlDateTime(2009, 10, 29, 16, 30, 45),
                                                        modification=ModificationEnumeration.NEW,
                                                        ref='nptg:TariffZone:ABDARE'
                                                    ),
                                                ]
                                            ),
                                            stop_place_type=StopTypeEnumeration.RAIL_STATION,
                                            quays=QuaysRelStructure(
                                                taxi_stand_ref_or_quay_ref_or_quay=[
                                                    Quay(
                                                        id='naptStop:9100ABDARE01',
                                                        version='1',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Platform 1',
                                                            ]
                                                        ),
                                                        centroid=SimplePointVersionStructure(
                                                            location=LocationStructure2(
                                                                longitude=Decimal('-3.4430991462'),
                                                                latitude=Decimal('51.715057474'),
                                                                pos=Pos(
                                                                    value=[
                                                                        300400.0,
                                                                        202800.0,
                                                                    ],
                                                                    srs_name='UKOS'
                                                                )
                                                            )
                                                        ),
                                                        place_types=TypeOfPlaceRefsRelStructure(
                                                            type_of_place_ref=[
                                                                TypeOfPlaceRef(
                                                                    value='',
                                                                    ref='napt:StopType@PLT'
                                                                ),
                                                            ]
                                                        ),
                                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                                        quay_type=QuayTypeEnumeration.RAIL_PLATFORM
                                                    ),
                                                    Quay(
                                                        id='naptStop:9100ABDARE02',
                                                        version='1',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Platform 2',
                                                            ]
                                                        ),
                                                        centroid=SimplePointVersionStructure(
                                                            location=LocationStructure2(
                                                                longitude=Decimal('-3.4430991462'),
                                                                latitude=Decimal('51.715057474'),
                                                                pos=Pos(
                                                                    value=[
                                                                        300400.0,
                                                                        202800.0,
                                                                    ],
                                                                    srs_name='UKOS'
                                                                )
                                                            )
                                                        ),
                                                        place_types=TypeOfPlaceRefsRelStructure(
                                                            type_of_place_ref=[
                                                                TypeOfPlaceRef(
                                                                    value='',
                                                                    ref='napt:StopType@PLT'
                                                                ),
                                                            ]
                                                        ),
                                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                                        quay_type=QuayTypeEnumeration.RAIL_PLATFORM
                                                    ),
                                                ]
                                            )
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='naptStop:9100ABDO',
                                        version='1',
                                        responsibility_set_ref_attribute='nptgAdminArea:110',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPoint(
                                            id='naptStop:9100ABDO',
                                            created=XmlDateTime(2006, 9, 8, 14, 30, 0),
                                            changed=XmlDateTime(2007, 9, 26, 13, 0, 0),
                                            modification=ModificationEnumeration.REVISE,
                                            version='1',
                                            responsibility_set_ref_attribute='nptgAdminArea:110',
                                            name=MultilingualString(
                                                content=[
                                                    'Aberdour Rail Station',
                                                ]
                                            ),
                                            stop_areas=StopAreaRefsRelStructure(
                                                stop_area_ref=[
                                                    StopAreaRefStructure(
                                                        value='',
                                                        created=XmlDateTime(2006, 12, 8, 0, 0, 0),
                                                        changed=XmlDateTime(2006, 12, 8, 0, 0, 0),
                                                        version='0',
                                                        modification=ModificationEnumeration.NEW,
                                                        ref='naptStop:910GABDO'
                                                    ),
                                                ]
                                            ),
                                            short_stop_code=PrivateCodeStructure(
                                                value='AUR'
                                            ),
                                            public_code=PublicCodeStructure(
                                                value='ABDO',
                                                type_value='napt:TIPLOC'
                                            )
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlace(
                                            id='naptStop:9100ABDO',
                                            version='1',
                                            responsibility_set_ref_attribute='nptgAdminArea:110',
                                            name=MultilingualString(
                                                content=[
                                                    'Aberdour Rail Station',
                                                ]
                                            ),
                                            centroid=SimplePointVersionStructure(
                                                location=LocationStructure2(
                                                    longitude=Decimal('-3.30056001734'),
                                                    latitude=Decimal('56.05459191149'),
                                                    pos=Pos(
                                                        value=[
                                                            319100.0,
                                                            685400.0,
                                                        ],
                                                        srs_name='UKOS'
                                                    )
                                                )
                                            ),
                                            place_types=TypeOfPlaceRefsRelStructure(
                                                type_of_place_ref=[
                                                    TypeOfPlaceRef(
                                                        value='',
                                                        ref='napt:StopType@RLY'
                                                    ),
                                                ]
                                            ),
                                            postal_address=PostalAddress(
                                                id='naptStop:9100ABDO@address',
                                                version='1',
                                                country_ref=CountryRef(
                                                    value='',
                                                    ref=IanaCountryTldEnumeration.UK,
                                                    ref_principality='iso3166-2:GB-SCT'
                                                ),
                                                building_name=MultilingualString(
                                                    content=[
                                                        'Aberdour station',
                                                    ]
                                                ),
                                                street=MultilingualString(
                                                    content=[
                                                        'Station Place',
                                                    ]
                                                ),
                                                town=MultilingualString(
                                                    content=[
                                                        'Aberdour',
                                                    ]
                                                ),
                                                post_code=' KY3 0SN',
                                                province=MultilingualString(
                                                    content=[
                                                        'Fife,',
                                                    ]
                                                )
                                            ),
                                            topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                                value='Aberdour',
                                                ref='nptgLocality:ES000016',
                                                version_ref='EXTERNAL'
                                            ),
                                            at_centre=True,
                                            entrances=SiteEntrancesRelStructure(
                                                parking_entrance_ref_or_entrance_ref_or_entrance=[
                                                    StopPlaceEntrance(
                                                        id='naptStop:9100ABDO0A',
                                                        version='1',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Aberdour Rail Station - Main Entrance',
                                                            ]
                                                        ),
                                                        centroid=SimplePointVersionStructure(
                                                            location=LocationStructure2(
                                                                longitude=Decimal('-3.4430991462'),
                                                                latitude=Decimal('51.715057474'),
                                                                pos=Pos(
                                                                    value=[
                                                                        300400.0,
                                                                        202800.0,
                                                                    ],
                                                                    srs_name='UKOS'
                                                                )
                                                            )
                                                        ),
                                                        place_types=TypeOfPlaceRefsRelStructure(
                                                            type_of_place_ref=[
                                                                TypeOfPlaceRef(
                                                                    value='',
                                                                    ref='napt:StopType@RSE',
                                                                    version_ref='EXTERNAL'
                                                                ),
                                                            ]
                                                        ),
                                                        road_address=RoadAddress(
                                                            id='naptStop:9100ABDO0A',
                                                            version='any',
                                                            road_name=MultilingualString(
                                                                content=[
                                                                    'Station Road  Avenue',
                                                                ]
                                                            ),
                                                            bearing_compass=CompassBearing16Enumeration.SE
                                                        )
                                                    ),
                                                ]
                                            ),
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                            tariff_zones=TariffZoneRefsRelStructure(
                                                tariff_zone_ref_dummy=[
                                                    TariffZoneRef(
                                                        value='',
                                                        created=XmlDateTime(2009, 10, 29, 16, 30, 45),
                                                        changed=XmlDateTime(2009, 10, 29, 16, 30, 45),
                                                        modification=ModificationEnumeration.NEW,
                                                        ref='nptg:TariffZone:ABDO',
                                                        version_ref='0'
                                                    ),
                                                ]
                                            ),
                                            stop_place_type=StopTypeEnumeration.RAIL_STATION,
                                            main_terminus_for_places=TopographicPlaceRefsRelStructure(
                                                topographic_place_ref=[
                                                    TopographicPlaceRefStructure(
                                                        value='',
                                                        created=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        changed=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        ref='ES000016',
                                                        version_ref='0'
                                                    ),
                                                    TopographicPlaceRefStructure(
                                                        value='',
                                                        created=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        changed=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        ref='ES000892',
                                                        version_ref='0'
                                                    ),
                                                    TopographicPlaceRefStructure(
                                                        value='',
                                                        created=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        changed=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        ref='N0067072',
                                                        version_ref='0'
                                                    ),
                                                    TopographicPlaceRefStructure(
                                                        value='',
                                                        created=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        changed=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        ref='N0071887',
                                                        version_ref='0'
                                                    ),
                                                    TopographicPlaceRefStructure(
                                                        value='',
                                                        created=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        changed=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        ref='N0071892',
                                                        version_ref='0'
                                                    ),
                                                    TopographicPlaceRefStructure(
                                                        value='',
                                                        created=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        changed=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        ref='N0071897',
                                                        version_ref='0'
                                                    ),
                                                    TopographicPlaceRefStructure(
                                                        value='',
                                                        created=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        changed=XmlDateTime(2004, 1, 13, 0, 0, 0),
                                                        ref='N0071898',
                                                        version_ref='0'
                                                    ),
                                                ]
                                            ),
                                            quays=QuaysRelStructure(
                                                taxi_stand_ref_or_quay_ref_or_quay=[
                                                    Quay(
                                                        id='naptStop:9100ABDO01',
                                                        version='1',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Platform 1',
                                                            ]
                                                        ),
                                                        centroid=SimplePointVersionStructure(
                                                            location=LocationStructure2(
                                                                longitude=Decimal('-3.4430991462'),
                                                                latitude=Decimal('51.715057474'),
                                                                pos=Pos(
                                                                    value=[
                                                                        300400.0,
                                                                        202800.0,
                                                                    ],
                                                                    srs_name='UKOS'
                                                                )
                                                            )
                                                        ),
                                                        place_types=TypeOfPlaceRefsRelStructure(
                                                            type_of_place_ref=[
                                                                TypeOfPlaceRef(
                                                                    value='',
                                                                    ref='napt:StopType@PLT'
                                                                ),
                                                            ]
                                                        ),
                                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                                        quay_type=QuayTypeEnumeration.RAIL_PLATFORM
                                                    ),
                                                    Quay(
                                                        id='naptStop:9100ABDO02',
                                                        version='1',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Platform 2',
                                                            ]
                                                        ),
                                                        centroid=SimplePointVersionStructure(
                                                            location=LocationStructure2(
                                                                longitude=Decimal('-3.4430991462'),
                                                                latitude=Decimal('51.715057474'),
                                                                pos=Pos(
                                                                    value=[
                                                                        300400.0,
                                                                        202800.0,
                                                                    ],
                                                                    srs_name='UKOS'
                                                                )
                                                            )
                                                        ),
                                                        place_types=TypeOfPlaceRefsRelStructure(
                                                            type_of_place_ref=[
                                                                TypeOfPlaceRef(
                                                                    value='',
                                                                    ref='napt:StopType@PLT'
                                                                ),
                                                            ]
                                                        ),
                                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                                        quay_type=QuayTypeEnumeration.RAIL_PLATFORM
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
        ]
    ),
    version='1.1'
)
