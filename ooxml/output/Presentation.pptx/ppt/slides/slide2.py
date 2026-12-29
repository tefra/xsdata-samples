from ooxml.models.ct_application_non_visual_drawing_props import CtApplicationNonVisualDrawingProps
from ooxml.models.ct_blip import CtBlip
from ooxml.models.ct_blip import CtBlipFillProperties
from ooxml.models.ct_build_list import CtBuildList
from ooxml.models.ct_color_mapping_override import CtColorMappingOverride
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_empty_2 import CtEmpty2
from ooxml.models.ct_empty_element import CtEmptyElement
from ooxml.models.ct_extension_2 import CtExtension2
from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_font_reference import CtFontReference
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_graphical_object_data import CtGraphicalObjectData
from ooxml.models.ct_graphical_object_frame_2 import CtGraphicalObjectFrame2
from ooxml.models.ct_graphical_object_frame_non_visual_2 import CtGraphicalObjectFrameNonVisual2
from ooxml.models.ct_group_shape_3 import CtGroupShape3
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_group_transform2_d import CtGroupTransform2D
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_graphic_frame_properties import CtNonVisualGraphicFrameProperties
from ooxml.models.ct_non_visual_group_drawing_shape_props import CtNonVisualGroupDrawingShapeProps
from ooxml.models.ct_non_visual_picture_properties import CtNonVisualPictureProperties
from ooxml.models.ct_office_art_extension import CtOfficeArtExtension
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_picture_5 import CtPicture5
from ooxml.models.ct_picture_locking import CtPictureLocking
from ooxml.models.ct_picture_non_visual_4 import CtPictureNonVisual4
from ooxml.models.ct_placeholder_2 import CtPlaceholder2
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_preset_geometry2_d import CtPresetGeometry2D
from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_relative_rect import CtRelativeRect
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_shape_5 import CtShape5
from ooxml.models.ct_shape_locking import CtShapeLocking
from ooxml.models.ct_shape_non_visual_3 import CtShapeNonVisual3
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_shape_style import CtShapeStyle
from ooxml.models.ct_slide_timing import CtSlideTiming
from ooxml.models.ct_slide_transition import CtSlideTransition
from ooxml.models.ct_stretch_info_properties import CtStretchInfoProperties
from ooxml.models.ct_style_matrix_reference import CtStyleMatrixReference
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_text_paragraph_properties import CtTextParagraphProperties
from ooxml.models.ct_time_node_list import CtTimeNodeList
from ooxml.models.ct_time_node_list import CtTlanimateEffectBehavior
from ooxml.models.ct_time_node_list import CtTlcommonBehaviorData
from ooxml.models.ct_time_node_list import CtTlcommonTimeNodeData
from ooxml.models.ct_time_node_list import CtTlsetBehavior
from ooxml.models.ct_time_node_list import CtTltimeNodeParallel
from ooxml.models.ct_time_node_list import CtTltimeNodeSequence
from ooxml.models.ct_tlanim_variant import CtTlanimVariant
from ooxml.models.ct_tlanim_variant_string_val import CtTlanimVariantStringVal
from ooxml.models.ct_tlbehavior_attribute_name_list import CtTlbehaviorAttributeNameList
from ooxml.models.ct_tlbuild_paragraph import CtTlbuildParagraph
from ooxml.models.ct_tlshape_target_element import CtTlshapeTargetElement
from ooxml.models.ct_tltext_target_element import CtTltextTargetElement
from ooxml.models.ct_tltime_condition import CtTltimeCondition
from ooxml.models.ct_tltime_condition_list import CtTltimeConditionList
from ooxml.models.ct_tltime_target_element import CtTltimeTargetElement
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.graphic import Graphic
from ooxml.models.rel_ids import RelIds
from ooxml.models.sld import Sld
from ooxml.models.st_font_collection_index import StFontCollectionIndex
from ooxml.models.st_placeholder_type import StPlaceholderType
from ooxml.models.st_scheme_color_val import StSchemeColorVal
from ooxml.models.st_shape_type import StShapeType
from ooxml.models.st_text_align_type import StTextAlignType
from ooxml.models.st_text_anchoring_type import StTextAnchoringType
from ooxml.models.st_tlnext_action_type import StTlnextActionType
from ooxml.models.st_tlpara_build_type import StTlparaBuildType
from ooxml.models.st_tltime_indefinite import StTltimeIndefinite
from ooxml.models.st_tltime_node_fill_type import StTltimeNodeFillType
from ooxml.models.st_tltime_node_preset_class_type import StTltimeNodePresetClassType
from ooxml.models.st_tltime_node_restart_type import StTltimeNodeRestartType
from ooxml.models.st_tltime_node_type import StTltimeNodeType
from ooxml.models.st_tltrigger_event import StTltriggerEvent
from ooxml.models.st_transition_speed import StTransitionSpeed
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
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            dirty=False,
                                            smt_clean=False
                                        ),
                                        t='Different Layout'
                                    ),
                                ],
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='en-US',
                                    dirty=False
                                )
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=3,
                            name='Content Placeholder 2'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                idx=1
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
                                            dirty=False,
                                            smt_clean=False
                                        ),
                                        t='Bullet List'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            dirty=False,
                                            smt_clean=False
                                        ),
                                        t='More'
                                    ),
                                ],
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='en-US',
                                    dirty=False
                                )
                            ),
                        ]
                    )
                ),
                CtPicture5(
                    nv_pic_pr=CtPictureNonVisual4(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=4,
                            name='Picture 3'
                        ),
                        c_nv_pic_pr=CtNonVisualPictureProperties(
                            pic_locks=CtPictureLocking(
                                no_change_aspect=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    blip_fill=CtBlipFillProperties(
                        blip=CtBlip(
                            ext_lst=CtOfficeArtExtensionList(
                                ext=[
                                    CtOfficeArtExtension(
                                        any_element=[
                                            AnyElement(
                                                qname='{http://schemas.microsoft.com/office/drawing/2010/main}useLocalDpi',
                                                text='',
                                                attributes={
                                                    'val': '0',
                                                }
                                            ),
                                        ],
                                        uri='{28A0092B-C50C-407E-A947-70E740481C1C}'
                                    ),
                                ]
                            ),
                            embed='rId2'
                        ),
                        tile_or_stretch=CtStretchInfoProperties(
                            fill_rect=CtRelativeRect(

                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=9189618,
                                y=1104405
                            ),
                            ext=CtPositiveSize2D(
                                cx=1706979,
                                cy=1634342
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        )
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=5,
                            name='Rectangle 4'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(

                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1151906,
                                y=1371600
                            ),
                            ext=CtPositiveSize2D(
                                cx=866899,
                                cy=712519
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        )
                    ),
                    style=CtShapeStyle(
                        ln_ref=CtStyleMatrixReference(
                            choice=CtSchemeColor(
                                choice=[
                                    CtSchemeColor.Shade(
                                        val=50000
                                    ),
                                ],
                                val=StSchemeColorVal.ACCENT1
                            ),
                            idx=2
                        ),
                        fill_ref=CtStyleMatrixReference(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.ACCENT1
                            ),
                            idx=1
                        ),
                        effect_ref=CtStyleMatrixReference(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.ACCENT1
                            ),
                            idx=0
                        ),
                        font_ref=CtFontReference(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.LT1
                            ),
                            idx=StFontCollectionIndex.MINOR
                        )
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            rtl_col=False,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR
                                ),
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='en-US'
                                )
                            ),
                        ]
                    )
                ),
                CtGraphicalObjectFrame2(
                    nv_graphic_frame_pr=CtGraphicalObjectFrameNonVisual2(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=6,
                            name='Diagram 5'
                        ),
                        c_nv_graphic_frame_pr=CtNonVisualGraphicFrameProperties(

                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ext_lst=CtExtensionList2(
                                ext=[
                                    CtExtension2(
                                        any_element=[
                                            AnyElement(
                                                qname='{http://schemas.microsoft.com/office/powerpoint/2010/main}modId',
                                                text='',
                                                attributes={
                                                    'val': '2591195934',
                                                }
                                            ),
                                        ],
                                        uri='{D42A27DB-BD31-4B8C-83A1-F6EECF244321}'
                                    ),
                                ]
                            )
                        )
                    ),
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=6163294,
                            y=4773881
                        ),
                        ext=CtPositiveSize2D(
                            cx=3996706,
                            cy=1364452
                        )
                    ),
                    graphic=Graphic(
                        graphic_data=CtGraphicalObjectData(
                            any_element=[
                                RelIds(
                                    dm='rId3',
                                    lo='rId4',
                                    qs='rId5',
                                    cs='rId6'
                                ),
                            ],
                            uri='http://schemas.openxmlformats.org/drawingml/2006/diagram'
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
                                'val': '140267121',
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
    transition=CtSlideTransition(
        choice=CtSlideTransition.Wipe(

        ),
        spd=StTransitionSpeed.SLOW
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
                                                                                                                        st=0,
                                                                                                                        end=0
                                                                                                                    )
                                                                                                                ),
                                                                                                                spid=3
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
                                                                                                CtTlanimateEffectBehavior(
                                                                                                    c_bhvr=CtTlcommonBehaviorData(
                                                                                                        c_tn=CtTlcommonTimeNodeData(
                                                                                                            id=7,
                                                                                                            dur=500
                                                                                                        ),
                                                                                                        tgt_el=CtTltimeTargetElement(
                                                                                                            choice=CtTlshapeTargetElement(
                                                                                                                choice=CtTltextTargetElement(
                                                                                                                    char_rg_or_p_rg=CtTltextTargetElement.PRg(
                                                                                                                        st=0,
                                                                                                                        end=0
                                                                                                                    )
                                                                                                                ),
                                                                                                                spid=3
                                                                                                            )
                                                                                                        )
                                                                                                    ),
                                                                                                    filter='fade'
                                                                                                ),
                                                                                            ]
                                                                                        ),
                                                                                        id=5,
                                                                                        preset_id=10,
                                                                                        preset_class=StTltimeNodePresetClassType.ENTR,
                                                                                        preset_subtype=0,
                                                                                        fill=StTltimeNodeFillType.HOLD,
                                                                                        grp_id=0,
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
                                                                                                            id=11,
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
                                                                                                                spid=3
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
                                                                                                CtTlanimateEffectBehavior(
                                                                                                    c_bhvr=CtTlcommonBehaviorData(
                                                                                                        c_tn=CtTlcommonTimeNodeData(
                                                                                                            id=12,
                                                                                                            dur=500
                                                                                                        ),
                                                                                                        tgt_el=CtTltimeTargetElement(
                                                                                                            choice=CtTlshapeTargetElement(
                                                                                                                choice=CtTltextTargetElement(
                                                                                                                    char_rg_or_p_rg=CtTltextTargetElement.PRg(
                                                                                                                        st=1,
                                                                                                                        end=1
                                                                                                                    )
                                                                                                                ),
                                                                                                                spid=3
                                                                                                            )
                                                                                                        )
                                                                                                    ),
                                                                                                    filter='fade'
                                                                                                ),
                                                                                            ]
                                                                                        ),
                                                                                        id=10,
                                                                                        preset_id=10,
                                                                                        preset_class=StTltimeNodePresetClassType.ENTR,
                                                                                        preset_subtype=0,
                                                                                        fill=StTltimeNodeFillType.HOLD,
                                                                                        grp_id=0,
                                                                                        node_type=StTltimeNodeType.CLICK_EFFECT
                                                                                    )
                                                                                ),
                                                                            ]
                                                                        ),
                                                                        id=9,
                                                                        fill=StTltimeNodeFillType.HOLD
                                                                    )
                                                                ),
                                                            ]
                                                        ),
                                                        id=8,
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
                    spid=3,
                    grp_id=0,
                    build=StTlparaBuildType.P
                ),
            ]
        )
    )
)
