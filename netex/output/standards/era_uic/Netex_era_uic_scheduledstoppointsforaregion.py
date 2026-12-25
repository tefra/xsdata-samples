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
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.locale import Locale
from netex.models.multilingual_string import MultilingualString
from netex.models.name_type_enumeration import NameTypeEnumeration
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_sets_in_frame_rel_structure import ResponsibilitySetsInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.site_frame import SiteFrame
from netex.models.stop_place import StopPlace
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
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
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='tap:2009-02-24T1632_CompositeFrame',
                                version='any',
                                from_date=XmlDateTime(2009, 2, 24, 0, 0, 0)
                            ),
                        ]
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
                        Codespace(
                            id='uic',
                            xmlns='uic',
                            xmlns_url='http://www.uic.org//',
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
                        ResourceFrame(
                            id='tap:RessourceFrame:Rf_01',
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
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='tap:2009-02-24T1632_ServiceFrame',
                                            version='any',
                                            from_date=XmlDateTime(2009, 2, 24, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='any',
                            responsibility_set_ref_attribute='tap:collects@0003',
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='tap:008710930',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='tap:1996-06-21/2099-12-31_008710930_ScheduledStopPoint',
                                                        version='any',
                                                        from_date=XmlDateTime(1996, 6, 21, 0, 0, 0),
                                                        to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 22, 990000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'LILLE CHR',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'LILLE CHR',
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
                                        id='tap:008885720',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='tap:2008-01-17/2099-12-31_008885720_ScheduledStopPoint',
                                                        version='any',
                                                        from_date=XmlDateTime(2008, 1, 17, 0, 0, 0),
                                                        to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 22, 990000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'LILLE-FLANDRES (B)',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'LILLE-FLANDRES',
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
                                        id='tap:008728600',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='tap:1999-06-09/2099-12-31_008728600_ScheduledStopPoint',
                                                        version='any',
                                                        from_date=XmlDateTime(1999, 6, 9, 0, 0, 0),
                                                        to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 22, 990000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'LILLE FLANDRES',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'LILLE FLANDRES',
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
                                        id='tap:008722326',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='tap:1997-08-23/2099-12-31_008722326_ScheduledStopPoint',
                                                        version='any',
                                                        from_date=XmlDateTime(1997, 8, 23, 0, 0, 0),
                                                        to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 22, 990000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'LILLE EUROPE',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'LILLE EUROPE',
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
                            id='tap:0003',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='tap:2009-02-24T1632_SiteFrame',
                                            version='any',
                                            from_date=XmlDateTime(2009, 2, 24, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='any',
                            responsibility_set_ref_attribute='tap:collects@0003',
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='tap:008710930',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='tap:1996-06-21/2099-12-31_008710930',
                                                        version='any',
                                                        from_date=XmlDateTime(1996, 6, 21, 0, 0, 0),
                                                        to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 52000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'LILLE CHR',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'LILLE CHR',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    name_type=NameTypeEnumeration.ALIAS,
                                                    name=MultilingualString(
                                                        content=[
                                                            'LILLE CHR',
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
                                        id='tap:008885720',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='tap:2008-01-17/2099-12-31_008885720',
                                                        version='any',
                                                        from_date=XmlDateTime(2008, 1, 17, 0, 0, 0),
                                                        to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 52000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'LILLE-FLANDRES (B)',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'LILLE-FLANDRES',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    name_type=NameTypeEnumeration.ALIAS,
                                                    name=MultilingualString(
                                                        content=[
                                                            'LILLE-FLANDRES',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceView(
                                            country_ref=CountryRef(
                                                value='',
                                                ref=IanaCountryTldEnumeration.BE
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
                                        id='tap:008728600',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='tap:1999-06-09/2099-12-31_008728600',
                                                        version='any',
                                                        from_date=XmlDateTime(1999, 6, 9, 0, 0, 0),
                                                        to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 52000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'LILLE FLANDRES',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'LILLE FLANDRES',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    name_type=NameTypeEnumeration.ALIAS,
                                                    name=MultilingualString(
                                                        content=[
                                                            'LILLE FLANDRES',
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
                                        id='tap:008722326',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='tap:1997-08-23/2099-12-31_008722326',
                                                        version='any',
                                                        from_date=XmlDateTime(1997, 8, 23, 0, 0, 0),
                                                        to_date=XmlDateTime(2099, 12, 31, 23, 59, 59)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        created=XmlDateTime(2011, 8, 8, 11, 10, 23, 52000000, 120),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'LILLE EUROPE',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'LILLE EUROPE',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    name_type=NameTypeEnumeration.ALIAS,
                                                    name=MultilingualString(
                                                        content=[
                                                            'LILLE EUROPE',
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
                                        other_transport_modes=[
                                            AllPublicTransportModesEnumeration.METRO,
                                        ],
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
