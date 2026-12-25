from decimal import Decimal
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.crossing_equipment import CrossingEquipment
from netex.models.crossing_type_enumeration import CrossingTypeEnumeration
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_source import DataSource
from netex.models.data_source_ref_structure import DataSourceRefStructure
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.direction_of_use_enumeration import DirectionOfUseEnumeration
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.equipments_in_frame_rel_structure import EquipmentsInFrameRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.locale_structure import LocaleStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.tactile_warning_strip_enumeration import TactileWarningStripEnumeration
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2022, 1, 10, 17, 10, 54, 42491100, 60),
    participant_ref=ParticipantRef(
        value='MENTZ'
    ),
    description=MultilingualString(
        content=[
            'EPIAP minimal level conform delivery of the station of Chur. PathLinks/PathJunctions available, all relevant equipment modeled.',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='ch:1:CompositeFrame:j21',
                validity_conditions_or_valid_between=[
                    ValidBetween(
                        from_date=XmlDateTime(2021, 1, 1, 0, 0, 0),
                        to_date=XmlDateTime(2021, 12, 11, 23, 59, 59)
                    ),
                ],
                version='epiap:1.0',
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='sbbinfoplus'
                    ),
                    default_data_source_ref=DataSourceRefStructure(
                        value='',
                        version='1',
                        ref='sbbinfoplus:DataSource_E01'
                    ),
                    default_locale=LocaleStructure(
                        time_zone_offset=Decimal(1),
                        summer_time_zone_offset=Decimal(2),
                        default_language='de'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='ch:1:ResourceFrame:j21',
                            version='1',
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='sbbinfoplus',
                                        xmlns='www.sbb.ch'
                                    ),
                                ]
                            ),
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='sbbinfoplus:DataSource_E01',
                                        version='1',
                                        name=MultilingualString(
                                            content=[
                                                'SBB',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            equipments=EquipmentsInFrameRelStructure(
                                choice=[
                                    CrossingEquipment(
                                        id='ch:1:CrossingEquipment:850771:2',
                                        version='1',
                                        description=MultilingualString(
                                            content=[
                                                'Example of a crossing equipment.',
                                            ]
                                        ),
                                        width=Decimal(2),
                                        direction_of_use=DirectionOfUseEnumeration.BOTH,
                                        safe_for_guide_dog=True,
                                        crossing_type=CrossingTypeEnumeration.LEVEL_CROSSING,
                                        pedestrian_lights=False,
                                        acoustic_device_sensors=True,
                                        tactile_guidance_strips=False,
                                        tactile_warning_strip=TactileWarningStripEnumeration.TACTILE_STRIP_AT_END,
                                        visual_guidance_bands=True,
                                        dropped_kerb=True,
                                        suitable_for_cycles=True
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    ),
    version='1.10'
)
