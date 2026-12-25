from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.country_ref import CountryRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_role_type_enumeration import DataRoleTypeEnumeration
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.participant_ref import ParticipantRef
from netex.models.point_refs_rel_structure import PointRefsRelStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_set_ref_structure import ResponsibilitySetRefStructure
from netex.models.responsibility_sets_in_frame_rel_structure import ResponsibilitySetsInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.site_frame import SiteFrame
from netex.models.stop_place import StopPlace
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.tariff_zone import TariffZone
from netex.models.tariff_zone_ref import TariffZoneRef
from netex.models.tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from netex.models.tariff_zones_in_frame_rel_structure import TariffZonesInFrameRelStructure
from netex.models.topographic_place_view import TopographicPlaceView
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2009, 2, 24, 16, 32, 0),
    participant_ref=ParticipantRef(
        value='TAP'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='tap:Cf_01',
                validity_conditions_or_valid_between=[
                    ValidBetween(
                        id='tap:2009-02-24T1632_CompositeFrame',
                        version='any',
                        from_date=XmlDateTime(2009, 2, 24, 0, 0, 0)
                    ),
                ],
                version='any',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='tap',
                            xmlns='tap',
                            xmlns_url='http://www.era.eu/codes',
                            description=MultilingualString(
                                content=[
                                    'European Rail Authority',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='tap'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='tap:Rf_01',
                            version='any',
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='tap:collects@0003',
                                        version='any',
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='tap:collects@0003',
                                                    version='any',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.COLLECTS,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    ResponsibilitySet(
                                        id='tap:distributes@0003',
                                        version='any',
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='tap:distributes@0003',
                                                    version='any',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.DISTRIBUTES,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='Sv01',
                            validity_conditions_or_valid_between=[
                                ValidBetween(
                                    id='tap:2009-02-24T1632_ServiceFrame',
                                    version='any',
                                    from_date=XmlDateTime(2009, 2, 24, 0, 0, 0)
                                ),
                            ],
                            version='any',
                            responsibility_set_ref_attribute='tap:collects@0003',
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    version='any',
                                    ref='tap:collects@0003'
                                )
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='tap:008813086',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                id='tap:008813086@Scheduled_stop_point',
                                                version='any',
                                                from_date=XmlDateTime(2008, 12, 10, 0, 0, 0),
                                                to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 5000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES AGGLO/BRUSSEL AGGLO',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'BRUXELLES',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        request_stop=False,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceView(
                                            country_ref=CountryRef(
                                                value='',
                                                ref=IanaCountryTldEnumeration.BE
                                            )
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008814002',
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 5000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES MIDI EUROSTAR',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        request_stop=False,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceView(
                                            country_ref=CountryRef(
                                                value='',
                                                ref=IanaCountryTldEnumeration.BE
                                            )
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008814001',
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 5000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES-MIDI',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        request_stop=False,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceView(
                                            country_ref=CountryRef(
                                                value='',
                                                ref=IanaCountryTldEnumeration.BE
                                            )
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008811916',
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 5000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES-SCHUMAN',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        request_stop=False,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceView(
                                            country_ref=CountryRef(
                                                value='',
                                                ref=IanaCountryTldEnumeration.BE
                                            )
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008813003',
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 5000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES-CENTRAL',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        request_stop=False,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceView(
                                            country_ref=CountryRef(
                                                value='',
                                                ref=IanaCountryTldEnumeration.BE
                                            )
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008811304',
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 5000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES-LUXEMBOURG',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        request_stop=False,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceView(
                                            country_ref=CountryRef(
                                                value='',
                                                ref=IanaCountryTldEnumeration.BE
                                            )
                                        )
                                    ),
                                ]
                            ),
                            tariff_zones=TariffZonesInFrameRelStructure(
                                tariff_zone_dummy=[
                                    TariffZone(
                                        id='tap:008813086',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES AGGLO/BRUSSEL AGGLO',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'BRUXELLES AGGLO/BRUSSEL AGGLO',
                                            ]
                                        ),
                                        members=PointRefsRelStructure(
                                            choice=[
                                                ScheduledStopPointRef(
                                                    value='',
                                                    ref='tap:008814002'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='',
                                                    ref='tap:008814001'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='',
                                                    ref='tap:008811916'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='',
                                                    ref='tap:008813003'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='',
                                                    ref='tap:008811304'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='tap:0003',
                            version='any',
                            responsibility_set_ref_attribute='tap:collects@0003',
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    version='any',
                                    ref='tap:collects@0003'
                                )
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='tap:008813086@Stop_Place',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                id='tap:Stop_Place@008813086',
                                                version='any',
                                                from_date=XmlDateTime(2008, 12, 10, 0, 0, 0),
                                                to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 52000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES AGGLO/BRUSSEL AGGLO',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'BRUXELLES',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    ref='tap:008813086'
                                                ),
                                            ]
                                        ),
                                        stop_place_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    StopPlace(
                                        id='tap:008814002',
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 52000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES MIDI EUROSTAR',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    ref='tap:008813086'
                                                ),
                                            ]
                                        ),
                                        stop_place_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    StopPlace(
                                        id='tap:008814001',
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 52000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES-MIDI',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    ref='tap:008813086'
                                                ),
                                            ]
                                        ),
                                        stop_place_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    StopPlace(
                                        id='tap:008811916',
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 52000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES-SCHUMAN',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    ref='tap:008813086'
                                                ),
                                            ]
                                        ),
                                        stop_place_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    StopPlace(
                                        id='tap:008813003',
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 52000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES-CENTRAL',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    ref='tap:008813086'
                                                ),
                                            ]
                                        ),
                                        stop_place_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    StopPlace(
                                        id='tap:008811304',
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 52000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BRUXELLES-LUXEMBOURG',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    ref='tap:008813086'
                                                ),
                                            ]
                                        ),
                                        stop_place_type=StopTypeEnumeration.RAIL_STATION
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
