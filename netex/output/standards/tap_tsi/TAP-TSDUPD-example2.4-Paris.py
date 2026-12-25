from netex.models.codespace import Codespace
from netex.models.codespace_ref import CodespaceRef
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.country_ref import CountryRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.operator import Operator
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.point_refs_rel_structure import PointRefsRelStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.site_frame import SiteFrame
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.tariff_zone import TariffZone
from netex.models.tariff_zone_ref import TariffZoneRef
from netex.models.tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from netex.models.tariff_zones_in_frame_rel_structure import TariffZonesInFrameRelStructure
from netex.models.topographic_place import TopographicPlace
from netex.models.topographic_place_descriptor_versioned_child_structure import TopographicPlaceDescriptorVersionedChildStructure
from netex.models.topographic_places_in_frame_rel_structure import TopographicPlacesInFrameRelStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2022, 1, 17, 9, 30, 46, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2022, 12, 17, 9, 30, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        )
    ),
    description=MultilingualString(
        content=[
            'UIC Location data example',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            ResourceFrame(
                id='TSDUPD-example_UIC- Operators)',
                version='1',
                name=MultilingualString(
                    content=[
                        'Operators referenced in this data set.  NOte this could be dropped an external references used',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='uic_cs',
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
                        ref='uic_cs'
                    )
                ),
                organisations=OrganisationsInFrameRelStructure(
                    organisation_dummy_or_transport_organisation_dummy=[
                        Operator(
                            id='uic:0087',
                            version='any'
                        ),
                    ]
                )
            ),
            CompositeFrame(
                id='TSDUPD-example_PARIS',
                version='1',
                description=MultilingualString(
                    content=[
                        'Draft example to map a TSDUPD location PARIS EXAMPLE into NeTEx.',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='op5_cs',
                            xmlns='op5',
                            xmlns_url='http://www.operator.fr/',
                            description=MultilingualString(
                                content=[
                                    'Operator data',
                                ]
                            )
                        ),
                        CodespaceRef(
                            value='',
                            ref='uic_cs'
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='op5_cs'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        SiteFrame(
                            id='TSDUPD-example_PARIS',
                            version='any',
                            responsibility_set_ref_attribute='0087',
                            topographic_places=TopographicPlacesInFrameRelStructure(
                                topographic_place=[
                                    TopographicPlace(
                                        id='Paris',
                                        version='any',
                                        descriptor=TopographicPlaceDescriptorVersionedChildStructure(
                                            name=MultilingualString(
                                                content=[
                                                    'Paris',
                                                ]
                                            )
                                        ),
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='TSDUPD-example_PARIS',
                            version='any',
                            responsibility_set_ref_attribute='0087',
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='uic:008711300',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 2, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'PARIS EST',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008724855'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008727100',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 2, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'PARIS NORD',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008724855'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008727102',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 2, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'GARE DU NORD',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008724855'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008727103',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 2, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'GARE DU NORD SURFACE',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008724855'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008738400',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 2, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'PARIS ST LAZARE',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008724855'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008739100',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 2, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'PARIS MONTPARNASSE 1 ET 2',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008724855'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008739110',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 2, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'PARIS MONTPARNASSE 3 VAURIGARD',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008724855'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008754700',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 2, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'PARIS AUSTERLITZ',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008724855'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008754702',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 2, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'PARIS AUSTERLITZ RER C',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008724855'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008768600',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 2, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'PARIS GARE DE LYON',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008724855'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008768603',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 2, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'GARE DE LYON BANLIEU',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008724855'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008768666',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 2, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'PARIS BERCY',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008724855'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008775858',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 2, 11, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'PARIS GARE DE LYON RER',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008724855'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.FR
                                        )
                                    ),
                                ]
                            ),
                            tariff_zones=TariffZonesInFrameRelStructure(
                                tariff_zone_dummy=[
                                    TariffZone(
                                        id='uic:008724855',
                                        version='any',
                                        responsibility_set_ref_attribute='0087',
                                        name=MultilingualString(
                                            lang='fr',
                                            content=[
                                                'Paris',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Paris AGglomeration of stations',
                                            ]
                                        ),
                                        members=PointRefsRelStructure(
                                            choice=[
                                                ScheduledStopPointRef(
                                                    value='PARIS EST',
                                                    version='any',
                                                    ref='uic:008711300'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='PARIS NORD',
                                                    version='any',
                                                    ref='uic:008727100'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='GARE DU NORD',
                                                    version='any',
                                                    ref='uic:008727103'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='GARE DU NORD SURFACE',
                                                    version='any',
                                                    ref='uic:008738400'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='PARIS ST LAZARE',
                                                    version='any',
                                                    ref='uic:008738400'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='PARIS MONTPARNASSE 1 ET 2',
                                                    version='any',
                                                    ref='uic:008739100'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='PARIS MONTPARNASSE 3 VAURIGARD',
                                                    version='any',
                                                    ref='uic:008739110'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='PARIS AUSTERLITZ',
                                                    version='any',
                                                    ref='uic:008754700'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='PARIS AUSTERLITZ RER C',
                                                    version='any',
                                                    ref='uic:008754702'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='PARIS GARE DE LYON',
                                                    version='any',
                                                    ref='uic:008768600'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='GARE DE LYON BANLIEU',
                                                    version='any',
                                                    ref='uic:008768603'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='PARIS BERCY',
                                                    version='any',
                                                    ref='uic:008768666'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='PARIS GARE DE LYON RER',
                                                    version='any',
                                                    ref='uic:008775858'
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
