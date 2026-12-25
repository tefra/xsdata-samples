from decimal import Decimal
from netex.models.access import Access
from netex.models.access_end_structure import AccessEndStructure
from netex.models.accesses_rel_structure import AccessesRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.covered_enumeration import CoveredEnumeration
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.destination_display_view import DestinationDisplayView
from netex.models.destination_display_views_rel_structure import DestinationDisplayViewsRelStructure
from netex.models.empty_type_2 import EmptyType2
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import DayTypesRelStructure
from netex.models.entity_in_version_structure import TimebandVersionedChildStructure
from netex.models.entity_in_version_structure import TimebandsRelStructure
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.entrance_enumeration import EntranceEnumeration
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.interchange_weighting_enumeration import InterchangeWeightingEnumeration
from netex.models.location_structure_2 import LocationStructure2
from netex.models.multilingual_string import MultilingualString
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_stop_assignment import PassengerStopAssignment
from netex.models.path_direction_enumeration import PathDirectionEnumeration
from netex.models.private_code import PrivateCode
from netex.models.private_codes import PrivateCodes
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.quay import Quay
from netex.models.quay_ref import QuayRef
from netex.models.quay_ref_structure import QuayRefStructure
from netex.models.quay_type_enumeration import QuayTypeEnumeration
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.responsibility_set_ref_structure import ResponsibilitySetRefStructure
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.service_frame import ServiceFrame
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_entrances_rel_structure import SiteEntrancesRelStructure
from netex.models.site_frame import SiteFrame
from netex.models.site_frame_ref import SiteFrameRef
from netex.models.site_path_link import SitePathLink
from netex.models.site_path_link_end_structure import SitePathLinkEndStructure
from netex.models.site_path_links_rel_structure import SitePathLinksRelStructure
from netex.models.stop_assignments_in_frame_rel_structure import StopAssignmentsInFrameRelStructure
from netex.models.stop_place import StopPlace
from netex.models.stop_place_entrance import StopPlaceEntrance
from netex.models.stop_place_entrance_ref_structure import StopPlaceEntranceRefStructure
from netex.models.stop_place_ref import StopPlaceRef
from netex.models.stop_place_ref_structure import StopPlaceRefStructure
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.tariff_zone_ref import TariffZoneRef
from netex.models.tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from netex.models.topographic_place_ref import TopographicPlaceRef
from netex.models.topographic_place_view import TopographicPlaceView
from netex.models.transfer_duration_structure import TransferDurationStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        ),
        topics=PublicationRequestStructure.Topics(
            network_frame_topic=[
                NetworkFrameTopicStructure(
                    choice=EmptyType2.VALUE,
                    choice_1=[
                        SiteFrameRef(
                            value='REQUEST',
                            ref='noptis:9010001000000000:StopPlaceTEH'
                        ),
                    ]
                ),
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P3M"),
    description=MultilingualString(
        content=[
            'Simple NOPTIS Stop  Place examople',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='noptis:9010001000000000:StopPlaceTEH',
                version='1',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='noptis',
                            xmlns='noptis',
                            xmlns_url=' http://www.noptis.org/noptis',
                            description=MultilingualString(
                                content=[
                                    'Noptis codespace',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='noptis'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        SiteFrame(
                            id='noptis:9010001000000000:StopPlaceTEH',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='noptis:9010001000000000',
                                            version='any',
                                            from_date=XmlDateTime(2011, 1, 1, 0, 0, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='any',
                            responsibility_set_ref_attribute='noptis:9010001000000000',
                            name=MultilingualString(
                                content=[
                                    'Base',
                                ]
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='noptis:9010001000000000'
                                )
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='noptis:9091001000009204',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tekniska högskolan',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'TEH',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('18.0717945909683'),
                                                latitude=Decimal('59.3454833520777'),
                                                srs_name='WGS84'
                                            )
                                        )
                                    ),
                                    StopPlace(
                                        id='noptis:9021001002221000',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='22210'
                                                ),
                                            ]
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Tekniska högskolan',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'TEH',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('18.0717945909683'),
                                                latitude=Decimal('59.3454833520777'),
                                                srs_name='WGS84'
                                            )
                                        ),
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceView(
                                            topographic_place_ref=TopographicPlaceRef(
                                                value='',
                                                ref='noptis:9081001110000017 '
                                            )
                                        ),
                                        entrances=SiteEntrancesRelStructure(
                                            parking_entrance_ref_or_entrance_ref_or_entrance=[
                                                StopPlaceEntrance(
                                                    id='noptis:9023001002221001',
                                                    validity_conditions_or_valid_between=[
                                                        ValidityConditionsRelStructure(
                                                            choice=[
                                                                AvailabilityCondition(
                                                                    id='noptis:9023001002221001',
                                                                    version='any',
                                                                    day_types=DayTypesRelStructure(
                                                                        day_type_ref_or_day_type_dummy=[
                                                                            DayTypeRef(
                                                                                value='',
                                                                                ref='noptis:DayType:AllDays'
                                                                            ),
                                                                        ]
                                                                    ),
                                                                    timebands=TimebandsRelStructure(
                                                                        timeband_ref_or_timeband=[
                                                                            TimebandVersionedChildStructure(
                                                                                id='noptis:9023001002221001',
                                                                                version='any',
                                                                                start_time_or_start_event=XmlTime(5, 40, 0, 0),
                                                                                choice=[
                                                                                    XmlTime(0, 59, 0, 0),
                                                                                ]
                                                                            ),
                                                                        ]
                                                                    )
                                                                ),
                                                            ]
                                                        ),
                                                    ],
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Odengatan',
                                                        ]
                                                    ),
                                                    entrance_type=EntranceEnumeration.DOOR,
                                                    is_external=True,
                                                    is_entry=True,
                                                    is_exit=True
                                                ),
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='TEH'
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.METRO,
                                        stop_place_type=StopTypeEnumeration.METRO_STATION,
                                        weighting=InterchangeWeightingEnumeration.INTERCHANGE_ALLOWED,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='noptis:9025001000002221',
                                                    validity_conditions_or_valid_between=[
                                                        ValidityConditionsRelStructure(
                                                            choice=[
                                                                AvailabilityCondition(
                                                                    id='noptis:9025001000002221',
                                                                    version='any',
                                                                    from_date=XmlDateTime(2010, 5, 7, 0, 0, 0, 0, 0),
                                                                    to_date=XmlDateTime(2011, 1, 1, 0, 0, 0, 0, 0)
                                                                ),
                                                            ]
                                                        ),
                                                    ],
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            '1',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('18.0717945909683'),
                                                            latitude=Decimal('59.3454833520777'),
                                                            srs_name='WGS84'
                                                        )
                                                    ),
                                                    covered=CoveredEnumeration.INDOORS,
                                                    tariff_zones=TariffZoneRefsRelStructure(
                                                        tariff_zone_ref_dummy=[
                                                            TariffZoneRef(
                                                                value='',
                                                                ref='noptis:9081001210000034'
                                                            ),
                                                        ]
                                                    ),
                                                    boarding_use=True,
                                                    alighting_use=True,
                                                    destinations=DestinationDisplayViewsRelStructure(
                                                        destination_display_ref_or_destination_display_view=[
                                                            DestinationDisplayView(
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'T-Centralen',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    compass_bearing=270.0,
                                                    quay_type=QuayTypeEnumeration.METRO_PLATFORM
                                                ),
                                                Quay(
                                                    id='noptis:9025001000002221-2',
                                                    validity_conditions_or_valid_between=[
                                                        ValidityConditionsRelStructure(
                                                            choice=[
                                                                AvailabilityCondition(
                                                                    id='noptis:9025001000002221-2',
                                                                    version='any',
                                                                    from_date=XmlDateTime(2011, 1, 1, 0, 0, 0, 0, 0)
                                                                ),
                                                            ]
                                                        ),
                                                    ],
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'A',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('18.0717945909683'),
                                                            latitude=Decimal('59.3454833520777'),
                                                            srs_name='WGS84'
                                                        )
                                                    ),
                                                    covered=CoveredEnumeration.INDOORS,
                                                    tariff_zones=TariffZoneRefsRelStructure(
                                                        tariff_zone_ref_dummy=[
                                                            TariffZoneRef(
                                                                value='',
                                                                ref='noptis:9081001210000034'
                                                            ),
                                                        ]
                                                    ),
                                                    boarding_use=True,
                                                    alighting_use=True,
                                                    destinations=DestinationDisplayViewsRelStructure(
                                                        destination_display_ref_or_destination_display_view=[
                                                            DestinationDisplayView(
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'T-Centralen',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    compass_bearing=270.0,
                                                    quay_type=QuayTypeEnumeration.METRO_PLATFORM
                                                ),
                                                Quay(
                                                    id='noptis:9025001000002222',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            '2',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('18.0717945909683'),
                                                            latitude=Decimal('59.3454833520777'),
                                                            srs_name='WGS84'
                                                        )
                                                    ),
                                                    covered=CoveredEnumeration.INDOORS,
                                                    tariff_zones=TariffZoneRefsRelStructure(
                                                        tariff_zone_ref_dummy=[
                                                            TariffZoneRef(
                                                                value='',
                                                                ref='noptis:9081001210000034'
                                                            ),
                                                        ]
                                                    ),
                                                    boarding_use=True,
                                                    alighting_use=True,
                                                    destinations=DestinationDisplayViewsRelStructure(
                                                        destination_display_ref_or_destination_display_view=[
                                                            DestinationDisplayView(
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Mörby',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    compass_bearing=90.0,
                                                    quay_type=QuayTypeEnumeration.METRO_PLATFORM
                                                ),
                                            ]
                                        ),
                                        path_links=SitePathLinksRelStructure(
                                            site_path_link_ref_or_site_path_link=[
                                                SitePathLink(
                                                    id='noptis:9025001000002222-9025001000002221',
                                                    version='any',
                                                    distance=Decimal(150),
                                                    from_value=SitePathLinkEndStructure(
                                                        choice=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000002222'
                                                        )
                                                    ),
                                                    to=SitePathLinkEndStructure(
                                                        choice=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000002221'
                                                        )
                                                    ),
                                                    allowed_use=PathDirectionEnumeration.ONE_WAY,
                                                    transfer_duration=TransferDurationStructure(
                                                        default_duration=XmlDuration("PT120S")
                                                    )
                                                ),
                                                SitePathLink(
                                                    id='noptis:9025001000002221-9025001000002222',
                                                    version='any',
                                                    distance=Decimal(150),
                                                    from_value=SitePathLinkEndStructure(
                                                        choice=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000002221'
                                                        )
                                                    ),
                                                    to=SitePathLinkEndStructure(
                                                        choice=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000002222'
                                                        )
                                                    ),
                                                    allowed_use=PathDirectionEnumeration.ONE_WAY,
                                                    transfer_duration=TransferDurationStructure(
                                                        default_duration=XmlDuration("PT120S")
                                                    )
                                                ),
                                            ]
                                        ),
                                        accesses=AccessesRelStructure(
                                            access_ref_or_access=[
                                                Access(
                                                    id='noptis:9025001000002221-9023001002221001',
                                                    version='any',
                                                    distance=Decimal(210),
                                                    transfer_duration=TransferDurationStructure(
                                                        default_duration=XmlDuration("PT180S")
                                                    ),
                                                    both_ways=True,
                                                    from_value=AccessEndStructure(
                                                        place_ref=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000002221'
                                                        )
                                                    ),
                                                    to=AccessEndStructure(
                                                        place_ref=StopPlaceEntranceRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9023001002221001'
                                                        )
                                                    )
                                                ),
                                                Access(
                                                    id='noptis:9023001002221001-9025001000002221',
                                                    version='any',
                                                    distance=Decimal(210),
                                                    transfer_duration=TransferDurationStructure(
                                                        default_duration=XmlDuration("PT180S")
                                                    ),
                                                    both_ways=True,
                                                    from_value=AccessEndStructure(
                                                        place_ref=StopPlaceEntranceRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9023001002221001'
                                                        )
                                                    ),
                                                    to=AccessEndStructure(
                                                        place_ref=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000002221'
                                                        )
                                                    )
                                                ),
                                                Access(
                                                    id='noptis:9025001000002222-9023001002221001',
                                                    version='any',
                                                    distance=Decimal(290),
                                                    transfer_duration=TransferDurationStructure(
                                                        default_duration=XmlDuration("PT240S")
                                                    ),
                                                    both_ways=True,
                                                    from_value=AccessEndStructure(
                                                        place_ref=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000002222'
                                                        )
                                                    ),
                                                    to=AccessEndStructure(
                                                        place_ref=StopPlaceEntranceRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9023001002221001'
                                                        )
                                                    )
                                                ),
                                                Access(
                                                    id='noptis:9023001002221001-9025001000002222',
                                                    version='any',
                                                    transfer_duration=TransferDurationStructure(
                                                        default_duration=XmlDuration("PT240S")
                                                    ),
                                                    from_value=AccessEndStructure(
                                                        place_ref=StopPlaceEntranceRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9023001002221001'
                                                        )
                                                    ),
                                                    to=AccessEndStructure(
                                                        place_ref=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000002222'
                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='noptis:9021001060080000',
                                        version='any',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='22210-2'
                                                ),
                                            ]
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Tekniska högskolan',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'TEH',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('18.0693156587631'),
                                                latitude=Decimal('59.3465411448283'),
                                                srs_name='WGS84'
                                            )
                                        ),
                                        parent_site_ref=StopPlaceRefStructure(
                                            value='',
                                            ref='noptis:9091001000009204'
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='TEH'
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        stop_place_type=StopTypeEnumeration.COACH_STATION,
                                        weighting=InterchangeWeightingEnumeration.INTERCHANGE_ALLOWED,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='noptis:9025001000060080',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            '1',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('18.0693156587631'),
                                                            latitude=Decimal('59.3465411448283'),
                                                            srs_name='WGS84'
                                                        )
                                                    ),
                                                    covered=CoveredEnumeration.OUTDOORS,
                                                    boarding_use=True,
                                                    alighting_use=True,
                                                    compass_bearing=230.0,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                                Quay(
                                                    id='noptis:9025001000060081',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            '2',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('18.0693156587631'),
                                                            latitude=Decimal('59.3465411448283'),
                                                            srs_name='WGS84'
                                                        )
                                                    ),
                                                    covered=CoveredEnumeration.OUTDOORS,
                                                    tariff_zones=TariffZoneRefsRelStructure(
                                                        tariff_zone_ref_dummy=[
                                                            TariffZoneRef(
                                                                value='',
                                                                ref='noptis:9081001210000034'
                                                            ),
                                                        ]
                                                    ),
                                                    boarding_use=True,
                                                    alighting_use=True,
                                                    compass_bearing=50.0,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                            ]
                                        ),
                                        path_links=SitePathLinksRelStructure(
                                            site_path_link_ref_or_site_path_link=[
                                                SitePathLink(
                                                    id='noptis:9025001000060081-9025001000060080',
                                                    version='any',
                                                    distance=Decimal(150),
                                                    from_value=SitePathLinkEndStructure(
                                                        choice=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000060081'
                                                        )
                                                    ),
                                                    to=SitePathLinkEndStructure(
                                                        choice=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000060080'
                                                        )
                                                    ),
                                                    allowed_use=PathDirectionEnumeration.ONE_WAY,
                                                    transfer_duration=TransferDurationStructure(
                                                        default_duration=XmlDuration("PT120S")
                                                    )
                                                ),
                                                SitePathLink(
                                                    id='noptis:9025001000060080-9025001000060081',
                                                    version='any',
                                                    distance=Decimal(150),
                                                    from_value=SitePathLinkEndStructure(
                                                        choice=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000060080'
                                                        )
                                                    ),
                                                    to=SitePathLinkEndStructure(
                                                        choice=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000060081'
                                                        )
                                                    ),
                                                    allowed_use=PathDirectionEnumeration.ONE_WAY,
                                                    transfer_duration=TransferDurationStructure(
                                                        default_duration=XmlDuration("PT120S")
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='SV01',
                            version='any',
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='noptis:9010001000000000'
                                )
                            ),
                            stop_assignments=StopAssignmentsInFrameRelStructure(
                                stop_assignment_or_passenger_boarding_position_assignment_dummy=[
                                    PassengerStopAssignment(
                                        id='noptis:9021001002221000',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            ref='noptis:9022001002221001'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            ref='noptis:9021001002221000'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='noptis:9025001000002221'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='noptis:9021001002221000-02',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            ref='noptis:9022001002221002'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            ref='noptis:9021001002221000'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='noptis:9025001000002222'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='noptis:9021001060080000',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            ref='noptis:9022001060080001'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='noptis:9021001060080000'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='noptis:9025001000060080'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='noptis:9021001060080000-02',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            ref='noptis:9022001060080002'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='noptis:9021001060080000'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='noptis:9025001000060081'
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
