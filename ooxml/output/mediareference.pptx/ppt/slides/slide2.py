from ooxml.models.ct_application_non_visual_drawing_props import CtApplicationNonVisualDrawingProps
from ooxml.models.ct_audio_file import CtAudioFile
from ooxml.models.ct_blip import CtBlip
from ooxml.models.ct_blip import CtBlipFillProperties
from ooxml.models.ct_color_mapping_override import CtColorMappingOverride
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_empty_2 import CtEmpty2
from ooxml.models.ct_empty_element import CtEmptyElement
from ooxml.models.ct_extension_2 import CtExtension2
from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_group_shape_3 import CtGroupShape3
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_group_transform2_d import CtGroupTransform2D
from ooxml.models.ct_hyperlink_1 import CtHyperlink1
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_group_drawing_shape_props import CtNonVisualGroupDrawingShapeProps
from ooxml.models.ct_non_visual_picture_properties import CtNonVisualPictureProperties
from ooxml.models.ct_picture_5 import CtPicture5
from ooxml.models.ct_picture_locking import CtPictureLocking
from ooxml.models.ct_picture_non_visual_4 import CtPictureNonVisual4
from ooxml.models.ct_placeholder_2 import CtPlaceholder2
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_preset_geometry2_d import CtPresetGeometry2D
from ooxml.models.ct_relative_rect import CtRelativeRect
from ooxml.models.ct_shape_5 import CtShape5
from ooxml.models.ct_shape_locking import CtShapeLocking
from ooxml.models.ct_shape_non_visual_3 import CtShapeNonVisual3
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_slide_timing import CtSlideTiming
from ooxml.models.ct_stretch_info_properties import CtStretchInfoProperties
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_time_node_list import CtTimeNodeList
from ooxml.models.ct_time_node_list import CtTlcommandBehavior
from ooxml.models.ct_time_node_list import CtTlcommonBehaviorData
from ooxml.models.ct_time_node_list import CtTlcommonMediaNodeData
from ooxml.models.ct_time_node_list import CtTlcommonTimeNodeData
from ooxml.models.ct_time_node_list import CtTlmediaNodeAudio
from ooxml.models.ct_time_node_list import CtTltimeNodeParallel
from ooxml.models.ct_time_node_list import CtTltimeNodeSequence
from ooxml.models.ct_tlshape_target_element import CtTlshapeTargetElement
from ooxml.models.ct_tltime_condition import CtTltimeCondition
from ooxml.models.ct_tltime_condition_list import CtTltimeConditionList
from ooxml.models.ct_tltime_target_element import CtTltimeTargetElement
from ooxml.models.ct_tltrigger_runtime_node import CtTltriggerRuntimeNode
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.sld import Sld
from ooxml.models.st_placeholder_type import StPlaceholderType
from ooxml.models.st_shape_type import StShapeType
from ooxml.models.st_tlcommand_type import StTlcommandType
from ooxml.models.st_tlnext_action_type import StTlnextActionType
from ooxml.models.st_tltime_indefinite import StTltimeIndefinite
from ooxml.models.st_tltime_node_fill_type import StTltimeNodeFillType
from ooxml.models.st_tltime_node_preset_class_type import StTltimeNodePresetClassType
from ooxml.models.st_tltime_node_restart_type import StTltimeNodeRestartType
from ooxml.models.st_tltime_node_type import StTltimeNodeType
from ooxml.models.st_tltrigger_event import StTltriggerEvent
from ooxml.models.st_tltrigger_runtime_node import StTltriggerRuntimeNode
from xsdata.formats.dataclass.models.generics import AnyElement


obj = Sld(
    c_sld=CtCommonSlideData(
        sp_tree=CtGroupShape3(
            nv_grp_sp_pr=CtGroupShapeNonVisual3(
                c_nv_pr=CtNonVisualDrawingProps(
                    id=1,
                    name=''
                ),
                c_nv_grp_sp_pr=CtNonVisualGroupDrawingShapeProps(

                ),
                nv_pr=CtApplicationNonVisualDrawingProps(

                )
            ),
            grp_sp_pr=CtGroupShapeProperties(
                xfrm=CtGroupTransform2D(
                    off=CtPoint2D(
                        x=0,
                        y=0
                    ),
                    ext=CtPositiveSize2D(
                        cx=0,
                        cy=0
                    ),
                    ch_off=CtPoint2D(
                        x=0,
                        y=0
                    ),
                    ch_ext=CtPositiveSize2D(
                        cx=0,
                        cy=0
                    )
                )
            ),
            choice=[
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=2,
                            name='Title 1'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.TITLE
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(

                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(

                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='en-US'
                                )
                            ),
                        ]
                    )
                ),
                CtPicture5(
                    nv_pic_pr=CtPictureNonVisual4(
                        c_nv_pr=CtNonVisualDrawingProps(
                            hlink_click=CtHyperlink1(
                                id='',
                                action='ppaction://media'
                            ),
                            id=4,
                            name='Windows Navigation Start.wav'
                        ),
                        c_nv_pic_pr=CtNonVisualPictureProperties(
                            pic_locks=CtPictureLocking(
                                no_change_aspect=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            choice=CtAudioFile(
                                link='rId1'
                            ),
                            ext_lst=CtExtensionList2(
                                ext=[
                                    CtExtension2(
                                        any_element=[
                                            AnyElement(
                                                qname='{http://schemas.microsoft.com/office/powerpoint/2010/main}media',
                                                text='',
                                                children=[
                                                    AnyElement(
                                                        qname='{http://schemas.microsoft.com/office/powerpoint/2010/main}trim',
                                                        text='',
                                                        attributes={
                                                            'end': '113.45',
                                                        }
                                                    ),
                                                ],
                                                attributes={
                                                    '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed': 'rId2',
                                                }
                                            ),
                                        ],
                                        uri='{DAA4B4D4-6D71-4841-9C94-3DE7FCFB9230}'
                                    ),
                                ]
                            )
                        )
                    ),
                    blip_fill=CtBlipFillProperties(
                        blip=CtBlip(
                            embed='rId4'
                        ),
                        tile_or_stretch=CtStretchInfoProperties(
                            fill_rect=CtRelativeRect(

                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=4267200,
                                y=3124200
                            ),
                            ext=CtPositiveSize2D(
                                cx=609600,
                                cy=609600
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        )
                    )
                ),
            ]
        ),
        ext_lst=CtExtensionList2(
            ext=[
                CtExtension2(
                    any_element=[
                        AnyElement(
                            qname='{http://schemas.microsoft.com/office/powerpoint/2010/main}creationId',
                            text='',
                            attributes={
                                'val': '2017400289',
                            }
                        ),
                    ],
                    uri='{BB962C8B-B14F-4D97-AF65-F5344CB8AC3E}'
                ),
            ]
        )
    ),
    clr_map_ovr=CtColorMappingOverride(
        master_clr_mapping_or_override_clr_mapping=CtEmptyElement(

        )
    ),
    timing=CtSlideTiming(
        tn_lst=CtTimeNodeList(
            choice=[
                CtTltimeNodeParallel(
                    c_tn=CtTlcommonTimeNodeData(
                        child_tn_lst=CtTimeNodeList(
                            choice=[
                                CtTltimeNodeSequence(
                                    c_tn=CtTlcommonTimeNodeData(
                                        st_cond_lst=CtTltimeConditionList(
                                            cond=[
                                                CtTltimeCondition(
                                                    tgt_el_or_tn_or_rtn=CtTltimeTargetElement(
                                                        choice=CtTlshapeTargetElement(
                                                            spid=4
                                                        )
                                                    ),
                                                    evt=StTltriggerEvent.ON_CLICK,
                                                    delay=0
                                                ),
                                            ]
                                        ),
                                        end_sync=CtTltimeCondition(
                                            tgt_el_or_tn_or_rtn=CtTltriggerRuntimeNode(
                                                val=StTltriggerRuntimeNode.ALL
                                            ),
                                            evt=StTltriggerEvent.END,
                                            delay=0
                                        ),
                                        child_tn_lst=CtTimeNodeList(
                                            choice=[
                                                CtTltimeNodeParallel(
                                                    c_tn=CtTlcommonTimeNodeData(
                                                        st_cond_lst=CtTltimeConditionList(
                                                            cond=[
                                                                CtTltimeCondition(
                                                                    delay=0
                                                                ),
                                                            ]
                                                        ),
                                                        child_tn_lst=CtTimeNodeList(
                                                            choice=[
                                                                CtTltimeNodeParallel(
                                                                    c_tn=CtTlcommonTimeNodeData(
                                                                        st_cond_lst=CtTltimeConditionList(
                                                                            cond=[
                                                                                CtTltimeCondition(
                                                                                    delay=0
                                                                                ),
                                                                            ]
                                                                        ),
                                                                        child_tn_lst=CtTimeNodeList(
                                                                            choice=[
                                                                                CtTltimeNodeParallel(
                                                                                    c_tn=CtTlcommonTimeNodeData(
                                                                                        st_cond_lst=CtTltimeConditionList(
                                                                                            cond=[
                                                                                                CtTltimeCondition(
                                                                                                    delay=0
                                                                                                ),
                                                                                            ]
                                                                                        ),
                                                                                        child_tn_lst=CtTimeNodeList(
                                                                                            choice=[
                                                                                                CtTlcommandBehavior(
                                                                                                    c_bhvr=CtTlcommonBehaviorData(
                                                                                                        c_tn=CtTlcommonTimeNodeData(
                                                                                                            id=6,
                                                                                                            dur=200,
                                                                                                            fill=StTltimeNodeFillType.HOLD
                                                                                                        ),
                                                                                                        tgt_el=CtTltimeTargetElement(
                                                                                                            choice=CtTlshapeTargetElement(
                                                                                                                spid=4
                                                                                                            )
                                                                                                        )
                                                                                                    ),
                                                                                                    type_value=StTlcommandType.CALL,
                                                                                                    cmd='playFrom(0.0)'
                                                                                                ),
                                                                                            ]
                                                                                        ),
                                                                                        id=5,
                                                                                        preset_id=1,
                                                                                        preset_class=StTltimeNodePresetClassType.MEDIACALL,
                                                                                        preset_subtype=0,
                                                                                        fill=StTltimeNodeFillType.HOLD,
                                                                                        node_type=StTltimeNodeType.CLICK_EFFECT
                                                                                    )
                                                                                ),
                                                                            ]
                                                                        ),
                                                                        id=4,
                                                                        fill=StTltimeNodeFillType.HOLD
                                                                    )
                                                                ),
                                                            ]
                                                        ),
                                                        id=3,
                                                        fill=StTltimeNodeFillType.HOLD
                                                    )
                                                ),
                                            ]
                                        ),
                                        id=2,
                                        restart=StTltimeNodeRestartType.WHEN_NOT_ACTIVE,
                                        fill=StTltimeNodeFillType.HOLD,
                                        evt_filter='cancelBubble',
                                        node_type=StTltimeNodeType.INTERACTIVE_SEQ
                                    ),
                                    next_cond_lst=CtTltimeConditionList(
                                        cond=[
                                            CtTltimeCondition(
                                                tgt_el_or_tn_or_rtn=CtTltimeTargetElement(
                                                    choice=CtTlshapeTargetElement(
                                                        spid=4
                                                    )
                                                ),
                                                evt=StTltriggerEvent.ON_CLICK,
                                                delay=0
                                            ),
                                        ]
                                    ),
                                    concurrent=True,
                                    next_ac=StTlnextActionType.SEEK
                                ),
                                CtTlmediaNodeAudio(
                                    c_media_node=CtTlcommonMediaNodeData(
                                        c_tn=CtTlcommonTimeNodeData(
                                            st_cond_lst=CtTltimeConditionList(
                                                cond=[
                                                    CtTltimeCondition(
                                                        delay=StTltimeIndefinite.INDEFINITE
                                                    ),
                                                ]
                                            ),
                                            end_cond_lst=CtTltimeConditionList(
                                                cond=[
                                                    CtTltimeCondition(
                                                        tgt_el_or_tn_or_rtn=CtTltimeTargetElement(
                                                            choice=CtEmpty2(

                                                            )
                                                        ),
                                                        evt=StTltriggerEvent.ON_STOP_AUDIO,
                                                        delay=0
                                                    ),
                                                ]
                                            ),
                                            id=7,
                                            fill=StTltimeNodeFillType.HOLD,
                                            display=False
                                        ),
                                        tgt_el=CtTltimeTargetElement(
                                            choice=CtTlshapeTargetElement(
                                                spid=4
                                            )
                                        ),
                                        vol=80000
                                    )
                                ),
                            ]
                        ),
                        id=1,
                        dur=StTltimeIndefinite.INDEFINITE,
                        restart=StTltimeNodeRestartType.NEVER,
                        node_type=StTltimeNodeType.TM_ROOT
                    )
                ),
            ]
        )
    )
)
