from decimal import Decimal
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.alternative_name import AlternativeName
from netex.models.alternative_names_rel_structure import AlternativeNamesRelStructure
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
from netex.models.locale import Locale
from netex.models.multilingual_string import MultilingualString
from netex.models.name_type_enumeration import NameTypeEnumeration
from netex.models.participant_ref import ParticipantRef
from netex.models.place_ref_structure import PlaceRefStructure
from netex.models.point_of_interest import PointOfInterest
from netex.models.points_of_interest_in_frame_rel_structure import PointsOfInterestInFrameRelStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_sets_in_frame_rel_structure import ResponsibilitySetsInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.site_frame import SiteFrame
from netex.models.site_frame_ref import SiteFrameRef
from netex.models.site_path_link import SitePathLink
from netex.models.site_path_link_end_structure import SitePathLinkEndStructure
from netex.models.site_path_links_in_frame_rel_structure import SitePathLinksInFrameRelStructure
from netex.models.stop_place import StopPlace
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.topographic_place_view import TopographicPlaceView
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.version_frame_refs_rel_structure import VersionFrameRefsRelStructure
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2009, 2, 24, 16, 32, 0),
    participant_ref=ParticipantRef(
        value='TAP'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='tap:Sv_0003',
                validity_conditions_or_valid_between=[
                    ValidBetween(
                        id='tap:Sv_0003@Composite_Frame',
                        version='any',
                        from_date=XmlDateTime(2009, 2, 24, 0, 0, 0)
                    ),
                ],
                version='1.0',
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
                        Codespace(
                            id='uic',
                            xmlns='uic',
                            xmlns_url='http://www.uic.org/',
                            description=MultilingualString(
                                content=[
                                    'UIC data',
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
                        ServiceFrame(
                            id='tap:Sv_0003',
                            validity_conditions_or_valid_between=[
                                ValidBetween(
                                    id='tap:Sv_0003@Service_Frame',
                                    version='any',
                                    from_date=XmlDateTime(2009, 2, 24, 0, 0, 0)
                                ),
                            ],
                            version='1.0',
                            responsibility_set_ref_attribute='tap:collects@0003',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    SiteFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='tap:Sv_0003'
                                    ),
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='tap:008711184',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                id='tap:008711184@Stop_point',
                                                version='any',
                                                from_date=XmlDateTime(1994, 1, 1, 0, 0, 0),
                                                to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 22, 990000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'MARNE LA VALLEE CHESSY',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'MARNE LA VAL CHES',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        request_stop=False,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceView(
                                            country_ref=CountryRef(
                                                value='',
                                                ref=IanaCountryTldEnumeration.FR
                                            )
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008738264',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                id='tap:008738264@Stop_point',
                                                version='any',
                                                from_date=XmlDateTime(2002, 7, 3, 0, 0, 0),
                                                to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 22, 990000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'MARNE LA VALLEE CHESSY SNCF',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'MARNE',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        request_stop=False,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceView(
                                            country_ref=CountryRef(
                                                value='',
                                                ref=IanaCountryTldEnumeration.FR
                                            )
                                        )
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='tap:Sv_0003',
                            validity_conditions_or_valid_between=[
                                ValidBetween(
                                    id='tap:Sv_0003@SiteFrame',
                                    version='any',
                                    from_date=XmlDateTime(2009, 2, 24, 0, 0, 0)
                                ),
                            ],
                            version='1.0',
                            responsibility_set_ref_attribute='tap:collects@0003',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='tap:Sv_0003'
                                    ),
                                ]
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='tap:008711184',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                id='tap:1008711184@Stop_place',
                                                version='any',
                                                from_date=XmlDateTime(1994, 1, 1, 0, 0, 0),
                                                to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 52000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'MARNE LA VALLEE CHESSY',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'MARNE LA VAL CHES',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    name_type=NameTypeEnumeration.ALIAS,
                                                    name=MultilingualString(
                                                        content=[
                                                            'MARNE LA VAL CHES',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceView(
                                            country_ref=CountryRef(
                                                value='',
                                                ref=IanaCountryTldEnumeration.FR
                                            )
                                        ),
                                        locale=Locale(
                                            time_zone_offset=Decimal(1),
                                            time_zone='CET'
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        stop_place_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    StopPlace(
                                        id='tap:008738264',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                id='tap:008738264@Stop_place',
                                                version='any',
                                                from_date=XmlDateTime(2002, 7, 3, 0, 0, 0),
                                                to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 52000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'MARNE LA VALLEE CHESSY SNCF',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'MARNE',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    name_type=NameTypeEnumeration.ALIAS,
                                                    name=MultilingualString(
                                                        content=[
                                                            'MARNE',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceView(
                                            country_ref=CountryRef(
                                                value='',
                                                ref=IanaCountryTldEnumeration.FR
                                            )
                                        ),
                                        locale=Locale(
                                            time_zone_offset=Decimal(1),
                                            time_zone='CET'
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        stop_place_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                ]
                            ),
                            points_of_interest=PointsOfInterestInFrameRelStructure(
                                point_of_interest=[
                                    PointOfInterest(
                                        id='tap:008738264@Disney',
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 52000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'DISNEYLAND MARNE-LA-VALLEE',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'EURODISNEY',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            path_links=SitePathLinksInFrameRelStructure(
                                site_path_link_or_off_site_path_link_or_path_link=[
                                    SitePathLink(
                                        id='tap:008738264@Disney+008738264',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EURODISNEY to MARNE LA VALLEE CHESSY SNCF',
                                            ]
                                        ),
                                        distance=Decimal(500),
                                        from_value=SitePathLinkEndStructure(
                                            choice=PlaceRefStructure(
                                                value='',
                                                ref='tap:008738264@Disney'
                                            )
                                        ),
                                        to=SitePathLinkEndStructure(
                                            choice=PlaceRefStructure(
                                                value='',
                                                ref='tap:008738264'
                                            )
                                        )
                                    ),
                                    SitePathLink(
                                        id='tap:008738264@Disney+008711184',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EURODISNEY to MARNE LA VALLEE CHESSY',
                                            ]
                                        ),
                                        distance=Decimal(500),
                                        from_value=SitePathLinkEndStructure(
                                            choice=PlaceRefStructure(
                                                value='',
                                                ref='tap:008738264@Disney'
                                            )
                                        ),
                                        to=SitePathLinkEndStructure(
                                            choice=PlaceRefStructure(
                                                value='',
                                                ref='tap:008711184'
                                            )
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='tap:Sv_0003',
                            version='1.0',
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
                    ]
                )
            ),
        ]
    )
)
