from decimal import Decimal
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.alternative_name import AlternativeName
from netex.models.alternative_names_rel_structure import AlternativeNamesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_source import DataSource
from netex.models.data_source_ref_structure import DataSourceRefStructure
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.empty_type_2 import EmptyType2
from netex.models.entity_in_version_structure import AlternativeText
from netex.models.entity_in_version_structure import AlternativeTextsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.location_structure_2 import LocationStructure2
from netex.models.multilingual_string import MultilingualString
from netex.models.network_filter_by_value_structure import NetworkFilterByValueStructure
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.network_ref import NetworkRef
from netex.models.object_by_value_group_object_references import ObjectByValueGroupObjectReferences
from netex.models.participant_ref import ParticipantRef
from netex.models.pos import Pos
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.quay import Quay
from netex.models.quay_type_enumeration import QuayTypeEnumeration
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.request_method_type_enumeration import RequestMethodTypeEnumeration
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_set_ref_structure import ResponsibilitySetRefStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_entrances_rel_structure import SiteEntrancesRelStructure
from netex.models.site_frame import SiteFrame
from netex.models.stop_area import StopArea
from netex.models.stop_area_ref_structure import StopAreaRefStructure
from netex.models.stop_area_refs_rel_structure import StopAreaRefsRelStructure
from netex.models.stop_areas_in_frame_rel_structure import StopAreasInFrameRelStructure
from netex.models.stop_place import StopPlace
from netex.models.stop_place_entrance import StopPlaceEntrance
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.timing_point_status_enumeration import TimingPointStatusEnumeration
from netex.models.topographic_place_ref import TopographicPlaceRef
from netex.models.transport_administrative_zone_ref import TransportAdministrativeZoneRef
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.type_of_zone_refs_rel_structure import TypeOfZoneRefsRelStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2017, 1, 1, 0, 0, 0, 0, 0),
        description=MultilingualString(
            content=[
                'Request for  NaPTan  data  are ',
            ]
        ),
        topics=PublicationRequestStructure.Topics(
            network_frame_topic=[
                NetworkFrameTopicStructure(
                    choice=EmptyType2.VALUE,
                    type_of_frame_ref=TypeOfFrameRef(
                        value='',
                        ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP_OFFER:EIRE_NP',
                        version_ref='any'
                    ),
                    choice_1=[
                        NetworkFilterByValueStructure(
                            object_references=ObjectByValueGroupObjectReferences(
                                choice=[
                                    TransportAdministrativeZoneRef(
                                        value='',
                                        ref='nptgAdminArea:700'
                                    ),
                                    TransportAdministrativeZoneRef(
                                        value='',
                                        ref='nptgAdminArea:086'
                                    ),
                                    TransportAdministrativeZoneRef(
                                        value='',
                                        ref='nptgAdminArea:110'
                                    ),
                                ]
                            ),
                            network_ref=NetworkRef(
                                value='',
                                ref='NAPTAN',
                                version_ref='napt:v2.4'
                            )
                        ),
                    ]
                ),
            ]
        )
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='epd:IE:NTA:CompositeFrame_IE_PI_STOP_OFFER:NAPTAN-700+086+110:napt',
                data_source_ref_attribute='napt:NTA',
                version='1',
                responsibility_set_ref_attribute='napt:stop_data',
                name=MultilingualString(
                    content=[
                        'Sample extract of NaPTAn data encoded a in NeTEx',
                    ]
                ),
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP_OFFER:EIRE_NP',
                    version_ref='eix:v1.0'
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='epd:IE:NTA:ResourceFrame_IE_PI_STOP:NAPTAN:napt',
                            data_source_ref_attribute='napt:NTA',
                            version='9.6',
                            name=MultilingualString(
                                content=[
                                    'Sample Stop and Stop Area data encoded NeTEx - Area 700',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP',
                                version_ref='eix:v1.0'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    version='napt:v2.4',
                                    ref='napt:NTA'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='nptgAdminArea:700',
                                    version_ref='nptg:v2.1'
                                )
                            ),
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='napt:NTA',
                                        version='napt:v2.4'
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='epd:IE:NTA:SiteFrame_IE_PI_STOP:NAPTAN-700:napt',
                            data_source_ref_attribute='napt:NTA',
                            version='9.6',
                            responsibility_set_ref_attribute='nptgAdminArea:700',
                            name=MultilingualString(
                                content=[
                                    'Sample Stop and Stop Area data encoded NeTEx - Area 700',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP',
                                version_ref='eix:v1.0'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    ref='napt:NTA',
                                    version_ref='napt:v2.4'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='nptgAdminArea:700',
                                    version_ref='nptg:v2.1'
                                )
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='naptStopArea:852G000052',
                                        created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 8, 18, 11, 8, 6),
                                        version='18',
                                        responsibility_set_ref_attribute='nptgAdminArea:852',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Belcoo',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Belcoo',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-7.871715806'),
                                                latitude=Decimal('54.29618952'),
                                                pos=Pos(
                                                    value=[
                                                        608351.0,
                                                        838610.0,
                                                    ],
                                                    srs_name='ITM'
                                                )
                                            )
                                        ),
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='naptStop:7000B6310001',
                                                    version='11',
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Belcoo',
                                                        ]
                                                    ),
                                                    short_name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Belcoo',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-7.87179252976785'),
                                                            latitude=Decimal('54.296216555426'),
                                                            pos=Pos(
                                                                value=[
                                                                    608346.0,
                                                                    838613.0,
                                                                ],
                                                                srs_name='ITM'
                                                            )
                                                        )
                                                    ),
                                                    alternative_names=AlternativeNamesRelStructure(
                                                        alternative_name=[
                                                            AlternativeName(
                                                                id='naptStop:260010966',
                                                                created=XmlDateTime(2019, 12, 20, 12, 48, 19, 283573600, 60),
                                                                changed=XmlDateTime(2019, 12, 20, 12, 48, 19, 283573600, 60),
                                                                version='11',
                                                                name=MultilingualString(
                                                                    lang='ga',
                                                                    content=[
                                                                        'Béal Cú',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                    public_code=PublicCodeStructure(
                                                        value='631001'
                                                    ),
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='naptStop:700000009127-GBPS',
                                        created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                        version='0',
                                        responsibility_set_ref_attribute='nptgAdminArea:700',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Dungannon',
                                            ]
                                        ),
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='naptStop:700000009127',
                                                    created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                                    version='0',
                                                    responsibility_set_ref_attribute='nptgAdminArea:700',
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Dungannon',
                                                        ]
                                                    ),
                                                    short_name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Dungannon',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-6.77414204945787'),
                                                            latitude=Decimal('-6.77414204945787'),
                                                            pos=Pos(
                                                                value=[
                                                                    679402.0,
                                                                    862088.0,
                                                                ],
                                                                srs_name='ITM'
                                                            )
                                                        )
                                                    ),
                                                    alternative_names=AlternativeNamesRelStructure(
                                                        alternative_name=[
                                                            AlternativeName(
                                                                id='naptStop:700000009127',
                                                                created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                                                changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                                                version='11',
                                                                name=MultilingualString(
                                                                    lang='ga',
                                                                    content=[
                                                                        'Dún Geanain',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                                Quay(
                                                    id='naptStop:700000009239',
                                                    created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2017, 3, 14, 16, 36, 41),
                                                    version='14',
                                                    responsibility_set_ref_attribute='nptgAdminArea:700',
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Dungannon',
                                                        ]
                                                    ),
                                                    short_name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Dungannon',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-6.77414204945787'),
                                                            latitude=Decimal('54.5010015533382'),
                                                            pos=Pos(
                                                                value=[
                                                                    679402.0,
                                                                    862088.0,
                                                                ],
                                                                srs_name='ITM'
                                                            )
                                                        )
                                                    ),
                                                    alternative_names=AlternativeNamesRelStructure(
                                                        alternative_name=[
                                                            AlternativeName(
                                                                id='naptStop:700000009239',
                                                                created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                                                changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                                                version='11',
                                                                name=MultilingualString(
                                                                    lang='ga',
                                                                    content=[
                                                                        'Dún Geanain',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='epd:IE:NTA:ServiceFrame_IE_PI_STOP:NAPTAN-700:napt',
                            data_source_ref_attribute='napt:NTA',
                            version='9.6',
                            responsibility_set_ref_attribute='nptgAdminArea:700',
                            name=MultilingualString(
                                content=[
                                    'Sample Stop and Stop Area data encoded NeTEx - Area 700',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP',
                                version_ref='eix:v1.0'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    ref='napt:NTA',
                                    version_ref='napt:v2.4'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='nptgAdminArea:700',
                                    version_ref='nptg:v2.1'
                                )
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='naptStop:7000B6310001',
                                        alternative_texts=AlternativeTextsRelStructure(
                                            alternative_text=[
                                                AlternativeText(
                                                    id='naptStop:7000B6310001',
                                                    created=XmlDateTime(2106, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                                    version='11',
                                                    text=MultilingualString(
                                                        lang='ga',
                                                        content=[
                                                            'Béal Cú',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        created=XmlDateTime(2106, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:700',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Belcoo',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('-7.87179252976785'),
                                            latitude=Decimal('54.296216555426'),
                                            pos=Pos(
                                                value=[
                                                    608346.0,
                                                    838613.0,
                                                ],
                                                srs_name='ITM'
                                            )
                                        ),
                                        stop_areas=StopAreaRefsRelStructure(
                                            stop_area_ref=[
                                                StopAreaRefStructure(
                                                    value='',
                                                    version='18',
                                                    ref='naptStopArea:852G000052'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Belcoo',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='631001'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                            value='',
                                            ref='nptgLocality:E0822013'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptStop:700000009127',
                                        alternative_texts=AlternativeTextsRelStructure(
                                            alternative_text=[
                                                AlternativeText(
                                                    id='naptStop:7000B6310001',
                                                    created=XmlDateTime(2106, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                                    version='0',
                                                    text=MultilingualString(
                                                        lang='ga',
                                                        content=[
                                                            'Dún Geanain',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        created=XmlDateTime(2106, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                        version='0',
                                        responsibility_set_ref_attribute='nptgAdminArea:700',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Dungannon',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('-6.77414204945787'),
                                            latitude=Decimal('-6.77414204945787'),
                                            pos=Pos(
                                                value=[
                                                    679402.0,
                                                    862088.0,
                                                ],
                                                srs_name='ITM'
                                            )
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.NOT_TIMING_POINT,
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        request_method_type=RequestMethodTypeEnumeration.NONE_REQUIRED,
                                        at_centre=False
                                    ),
                                    ScheduledStopPoint(
                                        id='naptStop:700000009239',
                                        alternative_texts=AlternativeTextsRelStructure(
                                            alternative_text=[
                                                AlternativeText(
                                                    id='naptStop:700000009239',
                                                    created=XmlDateTime(2106, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                                    version='11',
                                                    text=MultilingualString(
                                                        lang='ga',
                                                        content=[
                                                            'Dún Geanain',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        created=XmlDateTime(2106, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:700',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Dungannon',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('-6.77414204945787'),
                                            latitude=Decimal('54.5010015533382'),
                                            pos=Pos(
                                                value=[
                                                    679402.0,
                                                    862088.0,
                                                ],
                                                srs_name='ITM'
                                            )
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.NOT_TIMING_POINT,
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        request_method_type=RequestMethodTypeEnumeration.HAND_SIGNAL,
                                        at_centre=False
                                    ),
                                ]
                            ),
                            stop_areas=StopAreasInFrameRelStructure(
                                stop_area=[
                                    StopArea(
                                        id='naptStopArea:852G000052',
                                        created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 8, 18, 11, 8, 6),
                                        version='18',
                                        responsibility_set_ref_attribute='nptgAdminArea:852',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Belcoo',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-7.871715806'),
                                                latitude=Decimal('54.29618952'),
                                                pos=Pos(
                                                    value=[
                                                        608351.0,
                                                        838610.0,
                                                    ],
                                                    srs_name='ITM'
                                                )
                                            )
                                        ),
                                        parent_stop_area_ref=StopAreaRefStructure(
                                            value='',
                                            version='29',
                                            ref='naptStopArea:852G000056'
                                        )
                                    ),
                                    StopArea(
                                        id='naptStopArea:852G000056',
                                        created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 8, 18, 11, 8, 6),
                                        version='29',
                                        responsibility_set_ref_attribute='nptgAdminArea:852',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Blacklion',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-7.876338685'),
                                                latitude=Decimal('54.29137812'),
                                                pos=Pos(
                                                    value=[
                                                        608051.0,
                                                        838074.0,
                                                    ],
                                                    srs_name='ITM'
                                                )
                                            )
                                        )
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='epd:IE:NTA:SiteFrame_IE_PI_STOP:NAPTAN-822:napt',
                            data_source_ref_attribute='napt:NTA',
                            version='9.6',
                            responsibility_set_ref_attribute='nptgAdminArea:822',
                            name=MultilingualString(
                                content=[
                                    'Sample Stop and Stop Area data encoded NeTEx - Area 822',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP',
                                version_ref='eix:v1.0'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    ref='napt:NTA',
                                    version_ref='napt:v2.4'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='nptgAdminArea:822',
                                    version_ref='nptg:v2.1'
                                )
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='naptStopArea:822G000045',
                                        created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:822',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Sean McDermott Street\n',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-6.257016351'),
                                                latitude=Decimal('53.35278473'),
                                                pos=Pos(
                                                    value=[
                                                        716037.0,
                                                        735035.0,
                                                    ],
                                                    srs_name='ITM'
                                                )
                                            )
                                        ),
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                            value='',
                                            ref='nptgLocality:E0822013'
                                        ),
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='naptStop:8220DB007608',
                                                    created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                                    version='11',
                                                    responsibility_set_ref_attribute='nptgAdminArea:822',
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Sean MacDermott Street',
                                                        ]
                                                    ),
                                                    short_name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Sean MacDermott Street',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-6.257225072'),
                                                            latitude=Decimal('53.35282374'),
                                                            pos=Pos(
                                                                value=[
                                                                    716023.0,
                                                                    735039.0,
                                                                ],
                                                                srs_name='ITM'
                                                            )
                                                        )
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                    public_code=PublicCodeStructure(
                                                        value='7608'
                                                    ),
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                                Quay(
                                                    id='naptStop:8220DB007590',
                                                    created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                                    version='11',
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Marlborough Street',
                                                        ]
                                                    ),
                                                    short_name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Marlborough Stree',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-6.257789724'),
                                                            latitude=Decimal('53.35260728'),
                                                            pos=Pos(
                                                                value=[
                                                                    715986.0,
                                                                    735014.0,
                                                                ],
                                                                srs_name='ITM'
                                                            )
                                                        )
                                                    ),
                                                    alternative_names=AlternativeNamesRelStructure(
                                                        alternative_name=[
                                                            AlternativeName(
                                                                id='naptStop:8220DB007590',
                                                                created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                                                changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                                                version='11',
                                                                name=MultilingualString(
                                                                    lang='ga',
                                                                    content=[
                                                                        'Sráid Mhaoilbhríde',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                    public_code=PublicCodeStructure(
                                                        value='7590'
                                                    ),
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='epd:IE:NTA:ServiceFrame_IE_PI_STOP:NAPTAN-822:napt',
                            data_source_ref_attribute='napt:NTA',
                            version='9.6',
                            responsibility_set_ref_attribute='nptgAdminArea:822',
                            name=MultilingualString(
                                content=[
                                    'Sample Stop and Stop Area data encoded NeTEx - Area 822',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP',
                                version_ref='eix:v1.0'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    ref='napt:NTA',
                                    version_ref='napt:v2.4'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='nptgAdminArea:822',
                                    version_ref='nptg:v2.1'
                                )
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='naptStop:8220DB007608',
                                        created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:822',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Sean MacDermott Street',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('-6.257225072'),
                                            latitude=Decimal('53.35282374'),
                                            pos=Pos(
                                                value=[
                                                    716023.0,
                                                    735039.0,
                                                ],
                                                srs_name='ITM'
                                            )
                                        ),
                                        stop_areas=StopAreaRefsRelStructure(
                                            stop_area_ref=[
                                                StopAreaRefStructure(
                                                    value='',
                                                    version='11',
                                                    ref='naptStopArea:822G000045'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Sean MacDermott Street',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='7608'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                            value='',
                                            ref='nptgLocality:E0822013'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptStop:8220DB007590',
                                        alternative_texts=AlternativeTextsRelStructure(
                                            alternative_text=[
                                                AlternativeText(
                                                    id='naptStop:8220DB007590',
                                                    version='11',
                                                    text=MultilingualString(
                                                        lang='ga',
                                                        content=[
                                                            'Sráid Mhaoilbhríde',
                                                        ]
                                                    ),
                                                    attribute_name='Name'
                                                ),
                                            ]
                                        ),
                                        created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:822',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Marlborough Street',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('-6.257789724'),
                                            latitude=Decimal('53.35260728'),
                                            pos=Pos(
                                                value=[
                                                    715986.0,
                                                    735014.0,
                                                ],
                                                srs_name='ITM'
                                            )
                                        ),
                                        stop_areas=StopAreaRefsRelStructure(
                                            stop_area_ref=[
                                                StopAreaRefStructure(
                                                    value='',
                                                    version='11',
                                                    ref='naptStopArea:822G000045'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Marlborough Stree',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='7590'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                            value='',
                                            ref='nptgLocality:E0822013'
                                        )
                                    ),
                                ]
                            ),
                            stop_areas=StopAreasInFrameRelStructure(
                                stop_area=[
                                    StopArea(
                                        id='naptStopArea:822G000045',
                                        created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:822',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Sean McDermott Street\n',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-6.257016351'),
                                                latitude=Decimal('53.35278473'),
                                                pos=Pos(
                                                    value=[
                                                        716037.0,
                                                        735035.0,
                                                    ],
                                                    srs_name='ITM'
                                                )
                                            )
                                        )
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='epd:IE:NTA:SiteFrame_IE_PI_STOP:NAPTAN-821:napt',
                            data_source_ref_attribute='napt:NTA',
                            version='9.6',
                            responsibility_set_ref_attribute='nptgAdminArea:821',
                            name=MultilingualString(
                                content=[
                                    'Sample Stop and Stop Area data encoded NeTEx - Area 821',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP',
                                version_ref='eix:v1.0'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    ref='napt:NTA',
                                    version_ref='napt:v2.4'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='nptgAdminArea:821',
                                    version_ref='nptg:v2.1'
                                )
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='naptStop:821G000014',
                                        created=XmlDateTime(1970, 1, 1, 0, 0, 0, 0, 0),
                                        changed=XmlDateTime(2016, 3, 16, 16, 4, 53),
                                        version='8',
                                        responsibility_set_ref_attribute='nptgAdminArea:821',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow Train Station',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow',
                                            ]
                                        ),
                                        entrances=SiteEntrancesRelStructure(
                                            parking_entrance_ref_or_entrance_ref_or_entrance=[
                                                StopPlaceEntrance(
                                                    id='naptStop:260010966@entrance',
                                                    version='11',
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Carlow',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-6.92299054219178'),
                                                            latitude=Decimal('52.840739722848'),
                                                            pos=Pos(
                                                                value=[
                                                                    672559.0,
                                                                    677188.0,
                                                                ],
                                                                srs_name='ITM'
                                                            )
                                                        )
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.RAIL
                                                ),
                                            ]
                                        ),
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='epd:IE:NTA:ServiceFrame_IE_PI_STOP:NAPTAN-821:napt',
                            data_source_ref_attribute='napt:NTA',
                            version='9.6',
                            responsibility_set_ref_attribute='nptgAdminArea:821',
                            name=MultilingualString(
                                content=[
                                    'Sample Stop and Stop Area data encoded NeTEx - Area 821',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP',
                                version_ref='eix:v1.0'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    ref='napt:NTA',
                                    version_ref='napt:v2.4'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='nptgAdminArea:821',
                                    version_ref='nptg:v2.1'
                                )
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='naptStopArea:7000B6310001',
                                        created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:821',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow Train Station',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('-6.92299054219178'),
                                            latitude=Decimal('52.840739722848'),
                                            pos=Pos(
                                                value=[
                                                    672559.0,
                                                    677188.0,
                                                ],
                                                srs_name='ITM'
                                            )
                                        ),
                                        stop_areas=StopAreaRefsRelStructure(
                                            stop_area_ref=[
                                                StopAreaRefStructure(
                                                    value='',
                                                    version='11',
                                                    ref='naptStopArea:7000B6310001'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                ]
                            ),
                            stop_areas=StopAreasInFrameRelStructure(
                                stop_area=[
                                    StopArea(
                                        id='naptStopArea:7000B6310001',
                                        created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:821',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow Train Station',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow',
                                            ]
                                        ),
                                        types=TypeOfZoneRefsRelStructure(

                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-6.92299054219178'),
                                                latitude=Decimal('52.840739722848'),
                                                pos=Pos(
                                                    value=[
                                                        672559.0,
                                                        677188.0,
                                                    ],
                                                    srs_name='ITM'
                                                )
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
