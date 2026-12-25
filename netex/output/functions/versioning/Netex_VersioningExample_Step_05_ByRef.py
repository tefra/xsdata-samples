from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import DayTypesRelStructure
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_frame_member import GeneralFrameMember
from netex.models.general_version_frame_structure import GeneralFrame
from netex.models.general_version_frame_structure import GeneralFrameMembersRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.responsibility_set_ref_structure import ResponsibilitySetRefStructure
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.service_link_ref import ServiceLinkRef
from netex.models.service_pattern_ref import ServicePatternRef
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2010, 8, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2010, 8, 17, 9, 30, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        )
    ),
    publication_refresh_interval=XmlDuration("P7D"),
    description=MultilingualString(
        content=[
            'Netex basic Versioning Example Step 05 Variant using GENERAL FRAME references.',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            GeneralFrame(
                id='mybus:ntwkf001',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='mybus:VC002_mf',
                                created=XmlDateTime(2010, 5, 18, 10, 30, 47, 0, 0),
                                version='003',
                                description=MultilingualString(
                                    content=[
                                        'Use when no ice',
                                    ]
                                ),
                                from_date=XmlDateTime(2010, 5, 17, 0, 0, 0, 0, 0),
                                to_date=XmlDateTime(2011, 5, 17, 0, 0, 0, 0, 0),
                                day_types=DayTypesRelStructure(
                                    day_type_ref_or_day_type_dummy=[
                                        DayTypeRef(
                                            value='',
                                            ref='mybus:DT001_MF'
                                        ),
                                    ]
                                )
                            ),
                        ]
                    ),
                ],
                created=XmlDateTime(2010, 5, 17, 9, 30, 47, 0, 0),
                changed=XmlDateTime(2010, 5, 22, 10, 30, 51, 0, 0),
                version='005',
                derived_from_version_ref_attribute='004',
                responsibility_set_ref_attribute='mybus:RS_10',
                name=MultilingualString(
                    content=[
                        'My Network  Version 4 One link has been removed. Baseline is version 3 as Links  needs exist',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='mybus',
                            xmlns='mybus',
                            xmlns_url='http://www.mybuses.eu/stuff',
                            description=MultilingualString(
                                content=[
                                    'My buses',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='mybus'
                    ),
                    default_responsibility_set_ref=ResponsibilitySetRefStructure(
                        value='',
                        ref='mybus:RS_10'
                    )
                ),
                members=GeneralFrameMembersRelStructure(
                    choice=[
                        GeneralFrameMember(
                            id='mybus:ntwkf001_01',
                            version='001',
                            choice=ScheduledStopPointRef(
                                value='',
                                ref='mybus:SSP0001A'
                            )
                        ),
                        GeneralFrameMember(
                            id='mybus:ntwkf001_02',
                            version='001',
                            choice=ScheduledStopPointRef(
                                value='',
                                ref='mybus:SSP0001B'
                            )
                        ),
                        GeneralFrameMember(
                            id='mybus:ntwkf001_05',
                            version='001',
                            choice=ScheduledStopPointRef(
                                value='',
                                ref='mybus:SSP0001C'
                            )
                        ),
                        GeneralFrameMember(
                            id='mybus:ntwkf001_03',
                            version='001',
                            choice=DayTypeRef(
                                value='',
                                ref='mybus:DT001_MF'
                            )
                        ),
                        GeneralFrameMember(
                            id='mybus:ntwkf001_04',
                            version='001',
                            choice=ServiceLinkRef(
                                value='',
                                ref='mybu:SL_AtoB01'
                            )
                        ),
                        GeneralFrameMember(
                            id='mybus:ntwkf001_06',
                            version='001',
                            choice=ServiceLinkRef(
                                value='',
                                ref='mybu:SL_BtoC01'
                            )
                        ),
                        GeneralFrameMember(
                            id='mybus:ntwkf001_07',
                            version='001',
                            choice=ServicePatternRef(
                                value='',
                                ref='mybus:SP001'
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
