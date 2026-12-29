from ooxml.models.ct_application_non_visual_drawing_props import CtApplicationNonVisualDrawingProps
from ooxml.models.ct_blip import CtBlip
from ooxml.models.ct_blip import CtBlipFillProperties
from ooxml.models.ct_build_list import CtBuildList
from ooxml.models.ct_color_mapping_override import CtColorMappingOverride
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_empty_2 import CtEmpty2
from ooxml.models.ct_empty_element import CtEmptyElement
from ooxml.models.ct_group_shape_3 import CtGroupShape3
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_group_transform2_d import CtGroupTransform2D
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
from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_relative_rect import CtRelativeRect
from ooxml.models.ct_shape_5 import CtShape5
from ooxml.models.ct_shape_locking import CtShapeLocking
from ooxml.models.ct_shape_non_visual_3 import CtShapeNonVisual3
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_slide_timing import CtSlideTiming
from ooxml.models.ct_slide_transition import CtSlideTransition
from ooxml.models.ct_stretch_info_properties import CtStretchInfoProperties
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_text_paragraph_properties import CtTextParagraphProperties
from ooxml.models.ct_time_node_list import CtTimeNodeList
from ooxml.models.ct_time_node_list import CtTlanimateBehavior
from ooxml.models.ct_time_node_list import CtTlcommonBehaviorData
from ooxml.models.ct_time_node_list import CtTlcommonTimeNodeData
from ooxml.models.ct_time_node_list import CtTlsetBehavior
from ooxml.models.ct_time_node_list import CtTltimeNodeParallel
from ooxml.models.ct_time_node_list import CtTltimeNodeSequence
from ooxml.models.ct_tlanim_variant import CtTlanimVariant
from ooxml.models.ct_tlanim_variant_string_val import CtTlanimVariantStringVal
from ooxml.models.ct_tlbehavior_attribute_name_list import CtTlbehaviorAttributeNameList
from ooxml.models.ct_tlbuild_paragraph import CtTlbuildParagraph
from ooxml.models.ct_tliterate_data import CtTliterateData
from ooxml.models.ct_tliterate_interval_percentage import CtTliterateIntervalPercentage
from ooxml.models.ct_tlshape_target_element import CtTlshapeTargetElement
from ooxml.models.ct_tltext_target_element import CtTltextTargetElement
from ooxml.models.ct_tltime_animate_value import CtTltimeAnimateValue
from ooxml.models.ct_tltime_animate_value_list import CtTltimeAnimateValueList
from ooxml.models.ct_tltime_condition import CtTltimeCondition
from ooxml.models.ct_tltime_condition_list import CtTltimeConditionList
from ooxml.models.ct_tltime_target_element import CtTltimeTargetElement
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.sld import Sld
from ooxml.models.st_iterate_type import StIterateType
from ooxml.models.st_placeholder_size import StPlaceholderSize
from ooxml.models.st_placeholder_type import StPlaceholderType
from ooxml.models.st_tlanimate_behavior_calc_mode import StTlanimateBehaviorCalcMode
from ooxml.models.st_tlanimate_behavior_value_type import StTlanimateBehaviorValueType
from ooxml.models.st_tlbehavior_additive_type import StTlbehaviorAdditiveType
from ooxml.models.st_tlnext_action_type import StTlnextActionType
from ooxml.models.st_tlpara_build_type import StTlparaBuildType
from ooxml.models.st_tltime_indefinite import StTltimeIndefinite
from ooxml.models.st_tltime_node_fill_type import StTltimeNodeFillType
from ooxml.models.st_tltime_node_preset_class_type import StTltimeNodePresetClassType
from ooxml.models.st_tltime_node_restart_type import StTltimeNodeRestartType
from ooxml.models.st_tltime_node_type import StTltimeNodeType
from ooxml.models.st_tltrigger_event import StTltriggerEvent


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
                            id=13314,
                            name='Rectangle 2'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True,
                                no_change_arrowheads=True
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
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US'
                                        ),
                                        t='Clipart & Text Placeholder'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=13315,
                            name='Rectangle 3'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True,
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.BODY,
                                sz=StPlaceholderSize.HALF,
                                idx=2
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
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=2800
                                        ),
                                        t='Cag object inserted thru Placeholder'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    lvl=1
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=2400
                                        ),
                                        t='No formatting straight insertion'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtPicture5(
                    nv_pic_pr=CtPictureNonVisual4(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=13317,
                            name='Picture 5',
                            descr='C:\\Program Files\\Microsoft Office\\Clipart\\standard\\stddir1\\AN02131_.wmf'
                        ),
                        c_nv_pic_pr=CtNonVisualPictureProperties(
                            pic_locks=CtPictureLocking(
                                no_grp=True,
                                no_change_aspect=True,
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.CLIP_ART,
                                sz=StPlaceholderSize.HALF,
                                idx=1
                            )
                        )
                    ),
                    blip_fill=CtBlipFillProperties(
                        blip=CtBlip(
                            embed='rId2'
                        ),
                        src_rect=CtRelativeRect(

                        ),
                        tile_or_stretch=CtStretchInfoProperties(
                            fill_rect=CtRelativeRect(

                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1417638,
                                y=1981200
                            ),
                            ext=CtPositiveSize2D(
                                cx=3319462,
                                cy=4114800
                            )
                        )
                    )
                ),
            ]
        )
    ),
    clr_map_ovr=CtColorMappingOverride(
        master_clr_mapping_or_override_clr_mapping=CtEmptyElement(

        )
    ),
    transition=CtSlideTransition(
        adv_tm=3552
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
                                        child_tn_lst=CtTimeNodeList(
                                            choice=[
                                                CtTltimeNodeParallel(
                                                    c_tn=CtTlcommonTimeNodeData(
                                                        st_cond_lst=CtTltimeConditionList(
                                                            cond=[
                                                                CtTltimeCondition(
                                                                    delay=StTltimeIndefinite.INDEFINITE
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
                                                                                        iterate=CtTliterateData(
                                                                                            tm_abs_or_tm_pct=CtTliterateIntervalPercentage(
                                                                                                val=100000
                                                                                            ),
                                                                                            type_value=StIterateType.LT
                                                                                        ),
                                                                                        child_tn_lst=CtTimeNodeList(
                                                                                            choice=[
                                                                                                CtTlsetBehavior(
                                                                                                    c_bhvr=CtTlcommonBehaviorData(
                                                                                                        c_tn=CtTlcommonTimeNodeData(
                                                                                                            st_cond_lst=CtTltimeConditionList(
                                                                                                                cond=[
                                                                                                                    CtTltimeCondition(
                                                                                                                        delay=0
                                                                                                                    ),
                                                                                                                ]
                                                                                                            ),
                                                                                                            id=6,
                                                                                                            dur=1,
                                                                                                            fill=StTltimeNodeFillType.HOLD
                                                                                                        ),
                                                                                                        tgt_el=CtTltimeTargetElement(
                                                                                                            choice=CtTlshapeTargetElement(
                                                                                                                choice=CtTltextTargetElement(
                                                                                                                    char_rg_or_p_rg=CtTltextTargetElement.PRg(
                                                                                                                        st=1,
                                                                                                                        end=1
                                                                                                                    )
                                                                                                                ),
                                                                                                                spid=13315
                                                                                                            )
                                                                                                        ),
                                                                                                        attr_name_lst=CtTlbehaviorAttributeNameList(
                                                                                                            attr_name=[
                                                                                                                'style.visibility',
                                                                                                            ]
                                                                                                        )
                                                                                                    ),
                                                                                                    to=CtTlanimVariant(
                                                                                                        choice=CtTlanimVariantStringVal(
                                                                                                            val='visible'
                                                                                                        )
                                                                                                    )
                                                                                                ),
                                                                                                CtTlanimateBehavior(
                                                                                                    c_bhvr=CtTlcommonBehaviorData(
                                                                                                        c_tn=CtTlcommonTimeNodeData(
                                                                                                            id=7,
                                                                                                            dur=750,
                                                                                                            fill=StTltimeNodeFillType.HOLD
                                                                                                        ),
                                                                                                        tgt_el=CtTltimeTargetElement(
                                                                                                            choice=CtTlshapeTargetElement(
                                                                                                                choice=CtTltextTargetElement(
                                                                                                                    char_rg_or_p_rg=CtTltextTargetElement.PRg(
                                                                                                                        st=1,
                                                                                                                        end=1
                                                                                                                    )
                                                                                                                ),
                                                                                                                spid=13315
                                                                                                            )
                                                                                                        ),
                                                                                                        attr_name_lst=CtTlbehaviorAttributeNameList(
                                                                                                            attr_name=[
                                                                                                                'ppt_x',
                                                                                                            ]
                                                                                                        ),
                                                                                                        additive=StTlbehaviorAdditiveType.BASE
                                                                                                    ),
                                                                                                    tav_lst=CtTltimeAnimateValueList(
                                                                                                        tav=[
                                                                                                            CtTltimeAnimateValue(
                                                                                                                val=CtTlanimVariant(
                                                                                                                    choice=CtTlanimVariantStringVal(
                                                                                                                        val='#ppt_x'
                                                                                                                    )
                                                                                                                ),
                                                                                                                tm=0
                                                                                                            ),
                                                                                                            CtTltimeAnimateValue(
                                                                                                                val=CtTlanimVariant(
                                                                                                                    choice=CtTlanimVariantStringVal(
                                                                                                                        val='#ppt_x'
                                                                                                                    )
                                                                                                                ),
                                                                                                                tm=100000
                                                                                                            ),
                                                                                                        ]
                                                                                                    ),
                                                                                                    calcmode=StTlanimateBehaviorCalcMode.LIN,
                                                                                                    value_type=StTlanimateBehaviorValueType.NUM
                                                                                                ),
                                                                                                CtTlanimateBehavior(
                                                                                                    c_bhvr=CtTlcommonBehaviorData(
                                                                                                        c_tn=CtTlcommonTimeNodeData(
                                                                                                            id=8,
                                                                                                            dur=750,
                                                                                                            fill=StTltimeNodeFillType.HOLD
                                                                                                        ),
                                                                                                        tgt_el=CtTltimeTargetElement(
                                                                                                            choice=CtTlshapeTargetElement(
                                                                                                                choice=CtTltextTargetElement(
                                                                                                                    char_rg_or_p_rg=CtTltextTargetElement.PRg(
                                                                                                                        st=1,
                                                                                                                        end=1
                                                                                                                    )
                                                                                                                ),
                                                                                                                spid=13315
                                                                                                            )
                                                                                                        ),
                                                                                                        attr_name_lst=CtTlbehaviorAttributeNameList(
                                                                                                            attr_name=[
                                                                                                                'ppt_y',
                                                                                                            ]
                                                                                                        ),
                                                                                                        additive=StTlbehaviorAdditiveType.BASE
                                                                                                    ),
                                                                                                    tav_lst=CtTltimeAnimateValueList(
                                                                                                        tav=[
                                                                                                            CtTltimeAnimateValue(
                                                                                                                val=CtTlanimVariant(
                                                                                                                    choice=CtTlanimVariantStringVal(
                                                                                                                        val='1+#ppt_h/2'
                                                                                                                    )
                                                                                                                ),
                                                                                                                tm=0
                                                                                                            ),
                                                                                                            CtTltimeAnimateValue(
                                                                                                                val=CtTlanimVariant(
                                                                                                                    choice=CtTlanimVariantStringVal(
                                                                                                                        val='#ppt_y'
                                                                                                                    )
                                                                                                                ),
                                                                                                                tm=100000
                                                                                                            ),
                                                                                                        ]
                                                                                                    ),
                                                                                                    calcmode=StTlanimateBehaviorCalcMode.LIN,
                                                                                                    value_type=StTlanimateBehaviorValueType.NUM
                                                                                                ),
                                                                                            ]
                                                                                        ),
                                                                                        id=5,
                                                                                        preset_id=7,
                                                                                        preset_class=StTltimeNodePresetClassType.ENTR,
                                                                                        preset_subtype=4,
                                                                                        fill=StTltimeNodeFillType.HOLD,
                                                                                        grp_id=0,
                                                                                        node_type=StTltimeNodeType.CLICK_EFFECT
                                                                                    )
                                                                                ),
                                                                                CtTltimeNodeParallel(
                                                                                    c_tn=CtTlcommonTimeNodeData(
                                                                                        st_cond_lst=CtTltimeConditionList(
                                                                                            cond=[
                                                                                                CtTltimeCondition(
                                                                                                    delay=0
                                                                                                ),
                                                                                            ]
                                                                                        ),
                                                                                        iterate=CtTliterateData(
                                                                                            tm_abs_or_tm_pct=CtTliterateIntervalPercentage(
                                                                                                val=100000
                                                                                            ),
                                                                                            type_value=StIterateType.LT
                                                                                        ),
                                                                                        child_tn_lst=CtTimeNodeList(
                                                                                            choice=[
                                                                                                CtTlsetBehavior(
                                                                                                    c_bhvr=CtTlcommonBehaviorData(
                                                                                                        c_tn=CtTlcommonTimeNodeData(
                                                                                                            st_cond_lst=CtTltimeConditionList(
                                                                                                                cond=[
                                                                                                                    CtTltimeCondition(
                                                                                                                        delay=0
                                                                                                                    ),
                                                                                                                ]
                                                                                                            ),
                                                                                                            id=10,
                                                                                                            dur=1,
                                                                                                            fill=StTltimeNodeFillType.HOLD
                                                                                                        ),
                                                                                                        tgt_el=CtTltimeTargetElement(
                                                                                                            choice=CtTlshapeTargetElement(
                                                                                                                choice=CtTltextTargetElement(
                                                                                                                    char_rg_or_p_rg=CtTltextTargetElement.PRg(
                                                                                                                        st=0,
                                                                                                                        end=0
                                                                                                                    )
                                                                                                                ),
                                                                                                                spid=13315
                                                                                                            )
                                                                                                        ),
                                                                                                        attr_name_lst=CtTlbehaviorAttributeNameList(
                                                                                                            attr_name=[
                                                                                                                'style.visibility',
                                                                                                            ]
                                                                                                        )
                                                                                                    ),
                                                                                                    to=CtTlanimVariant(
                                                                                                        choice=CtTlanimVariantStringVal(
                                                                                                            val='visible'
                                                                                                        )
                                                                                                    )
                                                                                                ),
                                                                                                CtTlanimateBehavior(
                                                                                                    c_bhvr=CtTlcommonBehaviorData(
                                                                                                        c_tn=CtTlcommonTimeNodeData(
                                                                                                            id=11,
                                                                                                            dur=750,
                                                                                                            fill=StTltimeNodeFillType.HOLD
                                                                                                        ),
                                                                                                        tgt_el=CtTltimeTargetElement(
                                                                                                            choice=CtTlshapeTargetElement(
                                                                                                                choice=CtTltextTargetElement(
                                                                                                                    char_rg_or_p_rg=CtTltextTargetElement.PRg(
                                                                                                                        st=0,
                                                                                                                        end=0
                                                                                                                    )
                                                                                                                ),
                                                                                                                spid=13315
                                                                                                            )
                                                                                                        ),
                                                                                                        attr_name_lst=CtTlbehaviorAttributeNameList(
                                                                                                            attr_name=[
                                                                                                                'ppt_x',
                                                                                                            ]
                                                                                                        ),
                                                                                                        additive=StTlbehaviorAdditiveType.BASE
                                                                                                    ),
                                                                                                    tav_lst=CtTltimeAnimateValueList(
                                                                                                        tav=[
                                                                                                            CtTltimeAnimateValue(
                                                                                                                val=CtTlanimVariant(
                                                                                                                    choice=CtTlanimVariantStringVal(
                                                                                                                        val='#ppt_x'
                                                                                                                    )
                                                                                                                ),
                                                                                                                tm=0
                                                                                                            ),
                                                                                                            CtTltimeAnimateValue(
                                                                                                                val=CtTlanimVariant(
                                                                                                                    choice=CtTlanimVariantStringVal(
                                                                                                                        val='#ppt_x'
                                                                                                                    )
                                                                                                                ),
                                                                                                                tm=100000
                                                                                                            ),
                                                                                                        ]
                                                                                                    ),
                                                                                                    calcmode=StTlanimateBehaviorCalcMode.LIN,
                                                                                                    value_type=StTlanimateBehaviorValueType.NUM
                                                                                                ),
                                                                                                CtTlanimateBehavior(
                                                                                                    c_bhvr=CtTlcommonBehaviorData(
                                                                                                        c_tn=CtTlcommonTimeNodeData(
                                                                                                            id=12,
                                                                                                            dur=750,
                                                                                                            fill=StTltimeNodeFillType.HOLD
                                                                                                        ),
                                                                                                        tgt_el=CtTltimeTargetElement(
                                                                                                            choice=CtTlshapeTargetElement(
                                                                                                                choice=CtTltextTargetElement(
                                                                                                                    char_rg_or_p_rg=CtTltextTargetElement.PRg(
                                                                                                                        st=0,
                                                                                                                        end=0
                                                                                                                    )
                                                                                                                ),
                                                                                                                spid=13315
                                                                                                            )
                                                                                                        ),
                                                                                                        attr_name_lst=CtTlbehaviorAttributeNameList(
                                                                                                            attr_name=[
                                                                                                                'ppt_y',
                                                                                                            ]
                                                                                                        ),
                                                                                                        additive=StTlbehaviorAdditiveType.BASE
                                                                                                    ),
                                                                                                    tav_lst=CtTltimeAnimateValueList(
                                                                                                        tav=[
                                                                                                            CtTltimeAnimateValue(
                                                                                                                val=CtTlanimVariant(
                                                                                                                    choice=CtTlanimVariantStringVal(
                                                                                                                        val='1+#ppt_h/2'
                                                                                                                    )
                                                                                                                ),
                                                                                                                tm=0
                                                                                                            ),
                                                                                                            CtTltimeAnimateValue(
                                                                                                                val=CtTlanimVariant(
                                                                                                                    choice=CtTlanimVariantStringVal(
                                                                                                                        val='#ppt_y'
                                                                                                                    )
                                                                                                                ),
                                                                                                                tm=100000
                                                                                                            ),
                                                                                                        ]
                                                                                                    ),
                                                                                                    calcmode=StTlanimateBehaviorCalcMode.LIN,
                                                                                                    value_type=StTlanimateBehaviorValueType.NUM
                                                                                                ),
                                                                                            ]
                                                                                        ),
                                                                                        id=9,
                                                                                        preset_id=7,
                                                                                        preset_class=StTltimeNodePresetClassType.ENTR,
                                                                                        preset_subtype=4,
                                                                                        fill=StTltimeNodeFillType.HOLD,
                                                                                        grp_id=0,
                                                                                        node_type=StTltimeNodeType.WITH_EFFECT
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
                                        dur=StTltimeIndefinite.INDEFINITE,
                                        node_type=StTltimeNodeType.MAIN_SEQ
                                    ),
                                    prev_cond_lst=CtTltimeConditionList(
                                        cond=[
                                            CtTltimeCondition(
                                                tgt_el_or_tn_or_rtn=CtTltimeTargetElement(
                                                    choice=CtEmpty2(

                                                    )
                                                ),
                                                evt=StTltriggerEvent.ON_PREV,
                                                delay=0
                                            ),
                                        ]
                                    ),
                                    next_cond_lst=CtTltimeConditionList(
                                        cond=[
                                            CtTltimeCondition(
                                                tgt_el_or_tn_or_rtn=CtTltimeTargetElement(
                                                    choice=CtEmpty2(

                                                    )
                                                ),
                                                evt=StTltriggerEvent.ON_NEXT,
                                                delay=0
                                            ),
                                        ]
                                    ),
                                    concurrent=True,
                                    next_ac=StTlnextActionType.SEEK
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
        ),
        bld_lst=CtBuildList(
            choice=[
                CtTlbuildParagraph(
                    spid=13315,
                    grp_id=0,
                    build=StTlparaBuildType.P,
                    auto_update_anim_bg=False,
                    rev=True
                ),
            ]
        )
    ),
    show_master_ph_anim=False
)
