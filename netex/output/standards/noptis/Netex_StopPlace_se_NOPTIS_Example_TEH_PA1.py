from decimal import Decimal
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.availability_condition_ref import AvailabilityConditionRef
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
from netex.models.projections_rel_structure import ProjectionsRelStructure
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.quay import Quay
from netex.models.quay_ref import QuayRef
from netex.models.quay_ref_structure import QuayRefStructure
from netex.models.quay_type_enumeration import QuayTypeEnumeration
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_set_ref_structure import ResponsibilitySetRefStructure
from netex.models.responsibility_sets_in_frame_rel_structure import ResponsibilitySetsInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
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
from netex.models.tariff_zone import TariffZone
from netex.models.tariff_zone_ref import TariffZoneRef
from netex.models.tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from netex.models.tariff_zones_in_frame_rel_structure import TariffZonesInFrameRelStructure
from netex.models.topographic_place import TopographicPlace
from netex.models.topographic_place_descriptor_versioned_child_structure import TopographicPlaceDescriptorVersionedChildStructure
from netex.models.topographic_places_in_frame_rel_structure import TopographicPlacesInFrameRelStructure
from netex.models.transfer_duration_structure import TransferDurationStructure
from netex.models.type_of_place import TypeOfPlace
from netex.models.type_of_place_ref import TypeOfPlaceRef
from netex.models.type_of_place_refs_rel_structure import TypeOfPlaceRefsRelStructure
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.value_set import ValueSet
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.zone_projection import ZoneProjection
from netex.models.zone_ref_structure import ZoneRefStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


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
                    choice=EmptyType2.VALUE,
                    choice_1=[
                        SiteFrameRef(
                            value='',
                            ref='noptis:SiteFrame:9010001000000000:StopPlaceTEH'
                        ),
                    ]
                ),
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P3M"),
    description=MultilingualString(
        content=[
            'Simple NOPTIS example ',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='noptis:9010001000000000:StopPlaceTEH',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='noptis:AllDays_0540To0059',
                                version='any',
                                day_types=DayTypesRelStructure(
                                    day_type_ref_or_day_type_dummy=[
                                        DayTypeRef(
                                            value='',
                                            ref='AllDays'
                                        ),
                                    ]
                                ),
                                timebands=TimebandsRelStructure(
                                    timeband_ref_or_timeband=[
                                        TimebandVersionedChildStructure(
                                            id='Timeband:AllDays_0540To0059',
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
                            id='SF01',
                            version='any',
                            topographic_places=TopographicPlacesInFrameRelStructure(
                                topographic_place=[
                                    TopographicPlace(
                                        id='noptis:9081001110000017',
                                        version='any',
                                        place_types=TypeOfPlaceRefsRelStructure(
                                            type_of_place_ref=[
                                                TypeOfPlaceRef(
                                                    value='',
                                                    version='any',
                                                    ref='noptis:TypeOfPlaceRef:MUNICIPALITY'
                                                ),
                                            ]
                                        ),
                                        descriptor=TopographicPlaceDescriptorVersionedChildStructure(
                                            name=MultilingualString(
                                                content=[
                                                    'A MUNICIPALITY',
                                                ]
                                            )
                                        )
                                    ),
                                ]
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='noptis:9091001000009204',
                                        version='any',
                                        responsibility_set_ref_attribute='noptis:9010001000000000',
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
                                        responsibility_set_ref_attribute='noptis:9010001000000000',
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
                                        parent_site_ref=StopPlaceRefStructure(
                                            value='',
                                            version='any',
                                            ref='noptis:9091001000009204'
                                        ),
                                        entrances=SiteEntrancesRelStructure(
                                            parking_entrance_ref_or_entrance_ref_or_entrance=[
                                                StopPlaceEntrance(
                                                    id='noptis:9023001002221001',
                                                    validity_conditions_or_valid_between=[
                                                        ValidityConditionsRelStructure(
                                                            choice=[
                                                                AvailabilityConditionRef(
                                                                    value='',
                                                                    ref='AllDays_0540To0059'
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
                                                    projections=ProjectionsRelStructure(
                                                        projection_ref_or_projection=[
                                                            ZoneProjection(
                                                                id='noptis:9025001000002221-01',
                                                                version='any',
                                                                projected_zone_ref=ZoneRefStructure(
                                                                    value='',
                                                                    ref='noptis:9081001110000017'
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    covered=CoveredEnumeration.INDOORS,
                                                    tariff_zones=TariffZoneRefsRelStructure(
                                                        tariff_zone_ref_dummy=[
                                                            TariffZoneRef(
                                                                value='',
                                                                version='any',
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
                                                    projections=ProjectionsRelStructure(
                                                        projection_ref_or_projection=[
                                                            ZoneProjection(
                                                                id='noptis:9025001000002222-01',
                                                                version='any',
                                                                projected_zone_ref=ZoneRefStructure(
                                                                    value='',
                                                                    ref='noptis:9081001110000017'
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    covered=CoveredEnumeration.INDOORS,
                                                    tariff_zones=TariffZoneRefsRelStructure(
                                                        tariff_zone_ref_dummy=[
                                                            TariffZoneRef(
                                                                value='',
                                                                version='any',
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
                                                    id='noptis:9025001000002221-9023001002221001',
                                                    version='any',
                                                    distance=Decimal(210),
                                                    from_value=SitePathLinkEndStructure(
                                                        choice=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000002221'
                                                        )
                                                    ),
                                                    to=SitePathLinkEndStructure(
                                                        choice=StopPlaceEntranceRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9023001002221001'
                                                        )
                                                    ),
                                                    allowed_use=PathDirectionEnumeration.ONE_WAY,
                                                    transfer_duration=TransferDurationStructure(
                                                        default_duration=XmlDuration("PT180S")
                                                    )
                                                ),
                                                SitePathLink(
                                                    id='noptis:9023001002221001-9025001000002221',
                                                    version='any',
                                                    distance=Decimal(210),
                                                    from_value=SitePathLinkEndStructure(
                                                        choice=StopPlaceEntranceRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9023001002221001'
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
                                                        default_duration=XmlDuration("PT180S")
                                                    )
                                                ),
                                                SitePathLink(
                                                    id='noptis:9025001000002222-9023001002221001',
                                                    version='any',
                                                    distance=Decimal(290),
                                                    from_value=SitePathLinkEndStructure(
                                                        choice=QuayRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9025001000002222'
                                                        )
                                                    ),
                                                    to=SitePathLinkEndStructure(
                                                        choice=StopPlaceEntranceRefStructure(
                                                            value='',
                                                            ref='noptis:9023001002221001',
                                                            version_ref='any'
                                                        )
                                                    ),
                                                    allowed_use=PathDirectionEnumeration.ONE_WAY,
                                                    transfer_duration=TransferDurationStructure(
                                                        default_duration=XmlDuration("PT240S")
                                                    )
                                                ),
                                                SitePathLink(
                                                    id='noptis:9023001002221001-9025001000002222',
                                                    version='any',
                                                    distance=Decimal(290),
                                                    from_value=SitePathLinkEndStructure(
                                                        choice=StopPlaceEntranceRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='noptis:9023001002221001'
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
                                                        default_duration=XmlDuration("PT240S")
                                                    )
                                                ),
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
                                        responsibility_set_ref_attribute='noptis:9010001000000000',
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
                                                    projections=ProjectionsRelStructure(
                                                        projection_ref_or_projection=[
                                                            ZoneProjection(
                                                                id='noptis:9025001000060080-01',
                                                                version='any',
                                                                projected_zone_ref=ZoneRefStructure(
                                                                    value='',
                                                                    ref='noptis:9081001110000017'
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    covered=CoveredEnumeration.OUTDOORS,
                                                    tariff_zones=TariffZoneRefsRelStructure(
                                                        tariff_zone_ref_dummy=[
                                                            TariffZoneRef(
                                                                value='',
                                                                version='any',
                                                                ref='noptis:9081001210000034'
                                                            ),
                                                        ]
                                                    ),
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
                                                    projections=ProjectionsRelStructure(
                                                        projection_ref_or_projection=[
                                                            ZoneProjection(
                                                                id='noptis:9025001000060081-01',
                                                                version='any',
                                                                projected_zone_ref=ZoneRefStructure(
                                                                    value='',
                                                                    ref='noptis:9081001110000017'
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    covered=CoveredEnumeration.OUTDOORS,
                                                    tariff_zones=TariffZoneRefsRelStructure(
                                                        tariff_zone_ref_dummy=[
                                                            TariffZoneRef(
                                                                value='',
                                                                version='any',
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
                            id='noptis:9010001000000000',
                            version='any',
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='noptis:9010001000000000'
                                )
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='noptis:9022001002221001',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                ' 9022001002221001',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='noptis:9022001002221002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                ' 9022001002221002',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='noptis:9022001060080001',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                ' 9022001002221001',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='noptis:9022001060080002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                ' 9022001060080002',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            tariff_zones=TariffZonesInFrameRelStructure(
                                tariff_zone_dummy=[
                                    TariffZone(
                                        id='noptis:9081001210000034',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'TARIFF',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            stop_assignments=StopAssignmentsInFrameRelStructure(
                                stop_assignment_or_passenger_boarding_position_assignment_dummy=[
                                    PassengerStopAssignment(
                                        id='noptis:9021001002221000',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='noptis:9022001002221001'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='noptis:9021001002221000'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='noptis:9025001000002221'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='noptis:9010001000000000-01',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='noptis:9022001002221002'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='noptis:9021001002221000'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='noptis:9025001000002222'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='noptis:9010001000000000-02',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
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
                                        id='noptis:9010001000000000-03',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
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
                        ResourceFrame(
                            id='tbd:SVC01',
                            version='any',
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='noptis:9010001000000000',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Noptis data manager',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    ValueSet(
                                        id='noptis:ValueSet:TypeOfPlaceRef',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Noptis Zone types',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfPlace(
                                                    id='noptis:TypeOfPlaceRef:MUNICIPALITY',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Municipality',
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
        ]
    )
)
