from ooxml.models.ct_application_non_visual_drawing_props import CtApplicationNonVisualDrawingProps
from ooxml.models.ct_color_mapping_override import CtColorMappingOverride
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_empty_element import CtEmptyElement
from ooxml.models.ct_gamma_transform import CtGammaTransform
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_gradient_fill_properties import CtGradientFillProperties
from ooxml.models.ct_gradient_stop_1 import CtGradientStop1
from ooxml.models.ct_gradient_stop_list import CtGradientStopList
from ooxml.models.ct_group_locking import CtGroupLocking
from ooxml.models.ct_group_shape_3 import CtGroupShape3
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_group_transform2_d import CtGroupTransform2D
from ooxml.models.ct_inverse_gamma_transform import CtInverseGammaTransform
from ooxml.models.ct_line_end_properties import CtLineEndProperties
from ooxml.models.ct_line_join_miter_properties import CtLineJoinMiterProperties
from ooxml.models.ct_line_join_round import CtLineJoinRound
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_linear_shade_properties import CtLinearShadeProperties
from ooxml.models.ct_no_fill_properties import CtNoFillProperties
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_group_drawing_shape_props import CtNonVisualGroupDrawingShapeProps
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_preset_geometry2_d import CtPresetGeometry2D
from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_shape_5 import CtShape5
from ooxml.models.ct_shape_locking import CtShapeLocking
from ooxml.models.ct_shape_non_visual_3 import CtShapeNonVisual3
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_slide_transition import CtSlideTransition
from ooxml.models.ct_solid_color_fill_properties import CtSolidColorFillProperties
from ooxml.models.ct_srgb_color import CtSrgbColor
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_font import CtTextFont
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_text_paragraph_properties import CtTextParagraphProperties
from ooxml.models.ct_text_shape_autofit import CtTextShapeAutofit
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.sld import Sld
from ooxml.models.st_black_white_mode import StBlackWhiteMode
from ooxml.models.st_line_end_length import StLineEndLength
from ooxml.models.st_line_end_type import StLineEndType
from ooxml.models.st_line_end_width import StLineEndWidth
from ooxml.models.st_pitch_family import StPitchFamily
from ooxml.models.st_scheme_color_val import StSchemeColorVal
from ooxml.models.st_shape_type import StShapeType
from ooxml.models.st_text_align_type import StTextAlignType
from ooxml.models.st_text_anchoring_type import StTextAnchoringType
from ooxml.models.st_text_wrapping_type import StTextWrappingType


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
                            id=22531,
                            name='Rectangle 3'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=28575,
                                y=2963863
                            ),
                            ext=CtPositiveSize2D(
                                cx=8763000,
                                cy=541337
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtGradientFillProperties(
                            gs_lst=CtGradientStopList(
                                gs=[
                                    CtGradientStop1(
                                        choice=CtSrgbColor(
                                            val=b'33\x99'
                                        ),
                                        pos=0
                                    ),
                                    CtGradientStop1(
                                        choice=CtSrgbColor(
                                            choice=[
                                                CtGammaTransform(

                                                ),
                                                CtSrgbColor.Tint(
                                                    val=0
                                                ),
                                                CtInverseGammaTransform(

                                                ),
                                            ],
                                            val=b'33\x99'
                                        ),
                                        pos=100000
                                    ),
                                ]
                            ),
                            lin_or_path=CtLinearShadeProperties(
                                ang=0,
                                scaled=True
                            ),
                            rot_with_shape=False
                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22532,
                            name='Line 4'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_shape_type=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=714375,
                                y=2354263
                            ),
                            ext=CtPositiveSize2D(
                                cx=1588,
                                cy=3051175
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.LINE
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinRound(

                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(
                                type_value=StLineEndType.TRIANGLE,
                                w=StLineEndWidth.MED,
                                len=StLineEndLength.MED
                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22533,
                            name='Line 5'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_shape_type=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1552575,
                                y=1554163
                            ),
                            ext=CtPositiveSize2D(
                                cx=7183438,
                                cy=1587
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.LINE
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinRound(

                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(
                                type_value=StLineEndType.TRIANGLE,
                                w=StLineEndWidth.MED,
                                len=StLineEndLength.MED
                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22534,
                            name='Rectangle 6'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1555750,
                                y=1897063
                            ),
                            ext=CtPositiveSize2D(
                                cx=1077913,
                                cy=541337
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22535,
                            name='Rectangle 7'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=2865438,
                                y=1897063
                            ),
                            ext=CtPositiveSize2D(
                                cx=1079500,
                                cy=541337
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22536,
                            name='Rectangle 8'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=4175125,
                                y=1897063
                            ),
                            ext=CtPositiveSize2D(
                                cx=1077913,
                                cy=541337
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22537,
                            name='Text Box 9'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1558925,
                                y=2117725
                            ),
                            ext=CtPositiveSize2D(
                                cx=1063625,
                                cy=304800
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='Technology'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22538,
                            name='Text Box 10'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=2981325,
                                y=1974850
                            ),
                            ext=CtPositiveSize2D(
                                cx=838200,
                                cy=517525
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='Business'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='Services'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22539,
                            name='Text Box 11'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=4225925,
                                y=2117725
                            ),
                            ext=CtPositiveSize2D(
                                cx=974725,
                                cy=304800
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='Consumer'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtGroupShape3(
                    nv_grp_sp_pr=CtGroupShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22540,
                            name='Group 12'
                        ),
                        c_nv_grp_sp_pr=CtNonVisualGroupDrawingShapeProps(
                            grp_sp_locks=CtGroupLocking(

                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    grp_sp_pr=CtGroupShapeProperties(
                        xfrm=CtGroupTransform2D(
                            off=CtPoint2D(
                                x=4448175,
                                y=1309688
                            ),
                            ext=CtPositiveSize2D(
                                cx=1722438,
                                cy=336550
                            ),
                            ch_off=CtPoint2D(
                                x=2976,
                                y=907
                            ),
                            ch_ext=CtPositiveSize2D(
                                cx=1151,
                                cy=329
                            )
                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    choice=[
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22541,
                                    name='Rectangle 13'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=2976,
                                        y=960
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=1151,
                                        cy=240
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtSolidColorFillProperties(
                                    choice=CtSrgbColor(
                                        val=b'\xdd\xdd\xdd'
                                    )
                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22542,
                                    name='Text Box 14'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=3031,
                                        y=907
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=1042,
                                        cy=329
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1600,
                                                    b=True,
                                                    i=True
                                                ),
                                                t='Industry Sectors'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                    ]
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22543,
                            name='Rectangle 15'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=28575,
                                y=1897063
                            ),
                            ext=CtPositiveSize2D(
                                cx=1365250,
                                cy=541337
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtSolidColorFillProperties(
                            choice=CtSrgbColor(
                                val=b'\xdd\xdd\xdd'
                            )
                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22544,
                            name='Text Box 16'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=153988,
                                y=1733550
                            ),
                            ext=CtPositiveSize2D(
                                cx=1112837,
                                cy=825500
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1600,
                                            b=True,
                                            i=True
                                        ),
                                        t='Tailwind'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1600,
                                            b=True,
                                            i=True
                                        ),
                                        t='Investment'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1600,
                                            b=True,
                                            i=True
                                        ),
                                        t='Themes'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22545,
                            name='Text Box 17'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=285750,
                                y=3132138
                            ),
                            ext=CtPositiveSize2D(
                                cx=863600,
                                cy=336550
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG2
                                                )
                                            ),
                                            lang='en-US',
                                            sz=1600,
                                            b=True,
                                            i=True
                                        ),
                                        t='Internet'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22546,
                            name='Rectangle 18'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1565275,
                                y=3040063
                            ),
                            ext=CtPositiveSize2D(
                                cx=1076325,
                                cy=442912
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22547,
                            name='Rectangle 19'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=2873375,
                                y=3040063
                            ),
                            ext=CtPositiveSize2D(
                                cx=1076325,
                                cy=442912
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22548,
                            name='Rectangle 20'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=4170363,
                                y=3035300
                            ),
                            ext=CtPositiveSize2D(
                                cx=1076325,
                                cy=442913
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22549,
                            name='Text Box 21'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1546225,
                                y=3065463
                            ),
                            ext=CtPositiveSize2D(
                                cx=1111250,
                                cy=457200
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG2
                                                )
                                            ),
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Web Software'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG2
                                                )
                                            ),
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Applications'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22550,
                            name='Text Box 22'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=2960688,
                                y=2943225
                            ),
                            ext=CtPositiveSize2D(
                                cx=893762,
                                cy=639763
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Web'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Consulting'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Services'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22551,
                            name='Text Box 23'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=4071938,
                                y=3003550
                            ),
                            ext=CtPositiveSize2D(
                                cx=1260475,
                                cy=482600
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='E-Retailing'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='and Consumer Services'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22552,
                            name='Rectangle 24'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=28575,
                                y=3979863
                            ),
                            ext=CtPositiveSize2D(
                                cx=8763000,
                                cy=541337
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtGradientFillProperties(
                            gs_lst=CtGradientStopList(
                                gs=[
                                    CtGradientStop1(
                                        choice=CtSrgbColor(
                                            val=b'\x00U('
                                        ),
                                        pos=0
                                    ),
                                    CtGradientStop1(
                                        choice=CtSrgbColor(
                                            choice=[
                                                CtGammaTransform(

                                                ),
                                                CtSrgbColor.Tint(
                                                    val=0
                                                ),
                                                CtInverseGammaTransform(

                                                ),
                                            ],
                                            val=b'\x00U('
                                        ),
                                        pos=100000
                                    ),
                                ]
                            ),
                            lin_or_path=CtLinearShadeProperties(
                                ang=0,
                                scaled=True
                            ),
                            rot_with_shape=False
                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22553,
                            name='Text Box 25'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=88900,
                                y=4198938
                            ),
                            ext=CtPositiveSize2D(
                                cx=1235075,
                                cy=336550
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG2
                                                )
                                            ),
                                            lang='en-US',
                                            sz=1600,
                                            b=True,
                                            i=True
                                        ),
                                        t='Outsourcing'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22554,
                            name='Rectangle 26'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1565275,
                                y=4030663
                            ),
                            ext=CtPositiveSize2D(
                                cx=1076325,
                                cy=442912
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22555,
                            name='Rectangle 27'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=2873375,
                                y=4030663
                            ),
                            ext=CtPositiveSize2D(
                                cx=1076325,
                                cy=442912
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22556,
                            name='Rectangle 28'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=4184650,
                                y=4030663
                            ),
                            ext=CtPositiveSize2D(
                                cx=1076325,
                                cy=442912
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22557,
                            name='Text Box 29'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=2032000,
                                y=4179888
                            ),
                            ext=CtPositiveSize2D(
                                cx=184150,
                                cy=274637
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='en-US',
                                    sz=1200,
                                    b=True
                                )
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22558,
                            name='Text Box 30'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=3055938,
                                y=4057650
                            ),
                            ext=CtPositiveSize2D(
                                cx=719137,
                                cy=457200
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Staffing'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Services'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22559,
                            name='Text Box 31'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=4203700,
                                y=4056063
                            ),
                            ext=CtPositiveSize2D(
                                cx=1039813,
                                cy=457200
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Sales'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Management'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22560,
                            name='Rectangle 32'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=28575,
                                y=4995863
                            ),
                            ext=CtPositiveSize2D(
                                cx=8763000,
                                cy=541337
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtGradientFillProperties(
                            gs_lst=CtGradientStopList(
                                gs=[
                                    CtGradientStop1(
                                        choice=CtSrgbColor(
                                            val=b'\x80\x00\x00'
                                        ),
                                        pos=0
                                    ),
                                    CtGradientStop1(
                                        choice=CtSrgbColor(
                                            choice=[
                                                CtGammaTransform(

                                                ),
                                                CtSrgbColor.Tint(
                                                    val=0
                                                ),
                                                CtInverseGammaTransform(

                                                ),
                                            ],
                                            val=b'\x80\x00\x00'
                                        ),
                                        pos=100000
                                    ),
                                ]
                            ),
                            lin_or_path=CtLinearShadeProperties(
                                ang=0,
                                scaled=True
                            ),
                            rot_with_shape=False
                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22561,
                            name='Text Box 33'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=23813,
                                y=5189538
                            ),
                            ext=CtPositiveSize2D(
                                cx=1360487,
                                cy=336550
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG2
                                                )
                                            ),
                                            lang='en-US',
                                            sz=1600,
                                            b=True,
                                            i=True
                                        ),
                                        t='Consolidation'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22562,
                            name='Rectangle 34'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1565275,
                                y=5068888
                            ),
                            ext=CtPositiveSize2D(
                                cx=1076325,
                                cy=442912
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22563,
                            name='Rectangle 35'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=2873375,
                                y=5068888
                            ),
                            ext=CtPositiveSize2D(
                                cx=1076325,
                                cy=442912
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22564,
                            name='Rectangle 36'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=4184650,
                                y=5068888
                            ),
                            ext=CtPositiveSize2D(
                                cx=1076325,
                                cy=442912
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22565,
                            name='Text Box 37'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1649413,
                                y=5094288
                            ),
                            ext=CtPositiveSize2D(
                                cx=920750,
                                cy=457200
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG2
                                                )
                                            ),
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Voice/Data'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG2
                                                )
                                            ),
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Integration'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22566,
                            name='Text Box 38'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=3040063,
                                y=4973638
                            ),
                            ext=CtPositiveSize2D(
                                cx=762000,
                                cy=639762
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Service'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Provider'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Roll-Ups'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22567,
                            name='Text Box 39'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=4649788,
                                y=5218113
                            ),
                            ext=CtPositiveSize2D(
                                cx=184150,
                                cy=274637
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='en-US',
                                    sz=1200,
                                    b=True
                                )
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22568,
                            name='Rectangle 40'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=28575,
                                y=6011863
                            ),
                            ext=CtPositiveSize2D(
                                cx=8763000,
                                cy=541337
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtGradientFillProperties(
                            gs_lst=CtGradientStopList(
                                gs=[
                                    CtGradientStop1(
                                        choice=CtSrgbColor(
                                            val=b'\x80\x00\x80'
                                        ),
                                        pos=0
                                    ),
                                    CtGradientStop1(
                                        choice=CtSrgbColor(
                                            choice=[
                                                CtGammaTransform(

                                                ),
                                                CtSrgbColor.Tint(
                                                    val=0
                                                ),
                                                CtInverseGammaTransform(

                                                ),
                                            ],
                                            val=b'\x80\x00\x80'
                                        ),
                                        pos=100000
                                    ),
                                ]
                            ),
                            lin_or_path=CtLinearShadeProperties(
                                ang=0,
                                scaled=True
                            ),
                            rot_with_shape=False
                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22569,
                            name='Text Box 41'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=0,
                                y=6180138
                            ),
                            ext=CtPositiveSize2D(
                                cx=1404938,
                                cy=336550
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG2
                                                )
                                            ),
                                            lang='en-US',
                                            sz=1600,
                                            b=True,
                                            i=True
                                        ),
                                        t='Demographics'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22570,
                            name='Rectangle 42'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1565275,
                                y=6088063
                            ),
                            ext=CtPositiveSize2D(
                                cx=1076325,
                                cy=442912
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22571,
                            name='Rectangle 43'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=2873375,
                                y=6088063
                            ),
                            ext=CtPositiveSize2D(
                                cx=1076325,
                                cy=442912
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22572,
                            name='Rectangle 44'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=4184650,
                                y=6088063
                            ),
                            ext=CtPositiveSize2D(
                                cx=1076325,
                                cy=442912
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22573,
                            name='Text Box 45'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1646238,
                                y=6113463
                            ),
                            ext=CtPositiveSize2D(
                                cx=928687,
                                cy=457200
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG2
                                                )
                                            ),
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Web-Based'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG2
                                                )
                                            ),
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Services'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22574,
                            name='Text Box 46'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=2986088,
                                y=6238875
                            ),
                            ext=CtPositiveSize2D(
                                cx=852487,
                                cy=274638
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Education'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22575,
                            name='Text Box 47'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=4276725,
                                y=6113463
                            ),
                            ext=CtPositiveSize2D(
                                cx=904875,
                                cy=457200
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Travel &'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Hospitality'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22576,
                            name='Text Box 48'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1527175,
                                y=4025900
                            ),
                            ext=CtPositiveSize2D(
                                cx=1174750,
                                cy=457200
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG2
                                                )
                                            ),
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Contract'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG2
                                                )
                                            ),
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Manufacturing'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22577,
                            name='Text Box 49'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=4157663,
                                y=5092700
                            ),
                            ext=CtPositiveSize2D(
                                cx=1147762,
                                cy=457200
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=12700
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Brand'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    algn=StTextAlignType.CTR,
                                    ea_ln_brk=False,
                                    hanging_punct=False
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=1200,
                                            b=True
                                        ),
                                        t='Consolidations'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtGroupShape3(
                    nv_grp_sp_pr=CtGroupShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22578,
                            name='Group 50'
                        ),
                        c_nv_grp_sp_pr=CtNonVisualGroupDrawingShapeProps(
                            grp_sp_locks=CtGroupLocking(

                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    grp_sp_pr=CtGroupShapeProperties(
                        xfrm=CtGroupTransform2D(
                            off=CtPoint2D(
                                x=8027988,
                                y=1897063
                            ),
                            ext=CtPositiveSize2D(
                                cx=1079500,
                                cy=3149600
                            ),
                            ch_off=CtPoint2D(
                                x=3632,
                                y=1296
                            ),
                            ch_ext=CtPositiveSize2D(
                                cx=721,
                                cy=3072
                            )
                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    choice=[
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22579,
                                    name='Rectangle 51'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=3632,
                                        y=1296
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=721,
                                        cy=528
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22580,
                                    name='Text Box 52'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=3705,
                                        y=1313
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=575,
                                        cy=505
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1400,
                                                    b=True
                                                ),
                                                t='Media &'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1400,
                                                    b=True
                                                ),
                                                t='Telecom'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22581,
                                    name='Rectangle 53'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=3633,
                                        y=2016
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=719,
                                        cy=432
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22582,
                                    name='Text Box 54'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=3666,
                                        y=2078
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=654,
                                        cy=308
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='New Media and Broadband'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22583,
                                    name='Rectangle 55'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=3633,
                                        y=2640
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=719,
                                        cy=432
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22584,
                                    name='Text Box 56'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=3646,
                                        y=2628
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=694,
                                        cy=446
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Tower'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Management'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22585,
                                    name='Rectangle 57'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=3633,
                                        y=3294
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=719,
                                        cy=432
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22586,
                                    name='Text Box 58'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=3770,
                                        y=3371
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=444,
                                        cy=268
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='CLECs'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22587,
                                    name='Rectangle 59'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=3633,
                                        y=3936
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=719,
                                        cy=432
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22588,
                                    name='Text Box 60'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=3675,
                                        y=4012
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=635,
                                        cy=268
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='PCS ESMR'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                    ]
                ),
                CtGroupShape3(
                    nv_grp_sp_pr=CtGroupShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22589,
                            name='Group 61'
                        ),
                        c_nv_grp_sp_pr=CtNonVisualGroupDrawingShapeProps(
                            grp_sp_locks=CtGroupLocking(

                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    grp_sp_pr=CtGroupShapeProperties(
                        xfrm=CtGroupTransform2D(
                            off=CtPoint2D(
                                x=5461000,
                                y=1897063
                            ),
                            ext=CtPositiveSize2D(
                                cx=2320925,
                                cy=3151187
                            ),
                            ch_off=CtPoint2D(
                                x=4454,
                                y=1296
                            ),
                            ch_ext=CtPositiveSize2D(
                                cx=1551,
                                cy=3074
                            )
                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    choice=[
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22590,
                                    name='Rectangle 62'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=4454,
                                        y=1296
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=720,
                                        cy=528
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22591,
                                    name='Rectangle 63'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=5280,
                                        y=1296
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=720,
                                        cy=528
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22592,
                                    name='Text Box 64'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=4510,
                                        y=1313
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=597,
                                        cy=505
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1400,
                                                    b=True
                                                ),
                                                t='Financial'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1400,
                                                    b=True
                                                ),
                                                t='Services'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22593,
                                    name='Text Box 65'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=5402,
                                        y=1313
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=466,
                                        cy=505
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1400,
                                                    b=True
                                                ),
                                                t='Health'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1400,
                                                    b=True
                                                ),
                                                t='Care'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22594,
                                    name='Rectangle 66'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=4460,
                                        y=2016
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=719,
                                        cy=432
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22595,
                                    name='Rectangle 67'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=5285,
                                        y=2016
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=720,
                                        cy=432
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22596,
                                    name='Text Box 68'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=4549,
                                        y=1915
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=532,
                                        cy=625
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Online'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Financial'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Services'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22597,
                                    name='Text Box 69'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=5332,
                                        y=2004
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=621,
                                        cy=446
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Web-Based'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Diagnostics'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22598,
                                    name='Rectangle 70'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=4460,
                                        y=2640
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=719,
                                        cy=432
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22599,
                                    name='Rectangle 71'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=5285,
                                        y=2640
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=720,
                                        cy=432
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22600,
                                    name='Text Box 72'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=4493,
                                        y=2628
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=650,
                                        cy=446
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Transaction'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Processing'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22601,
                                    name='Text Box 73'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=5380,
                                        y=2540
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=525,
                                        cy=624
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Clinical'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Research'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Labs'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22602,
                                    name='Rectangle 74'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=4460,
                                        y=3294
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=719,
                                        cy=432
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22603,
                                    name='Rectangle 75'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=5285,
                                        y=3294
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=720,
                                        cy=432
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22604,
                                    name='Text Box 76'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=5360,
                                        y=3281
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=571,
                                        cy=446
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Pharmacy'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Benefits'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22605,
                                    name='Rectangle 77'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=4460,
                                        y=3936
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=719,
                                        cy=432
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22606,
                                    name='Rectangle 78'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    )
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=5285,
                                        y=3936
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=720,
                                        cy=432
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    anchor=StTextAnchoringType.CTR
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
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22607,
                                    name='Text Box 79'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=4470,
                                        y=3924
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=695,
                                        cy=446
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Asset'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Management'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22608,
                                    name='Text Box 80'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=5460,
                                        y=3924
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=367,
                                        cy=446
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Elder'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Care'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                        CtShape5(
                            nv_sp_pr=CtShapeNonVisual3(
                                c_nv_pr=CtNonVisualDrawingProps(
                                    id=22609,
                                    name='Text Box 81'
                                ),
                                c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                                    sp_locks=CtShapeLocking(
                                        no_change_arrowheads=True
                                    ),
                                    tx_box=True
                                ),
                                nv_pr=CtApplicationNonVisualDrawingProps(

                                )
                            ),
                            sp_pr=CtShapeProperties(
                                xfrm=CtTransform2D(
                                    off=CtPoint2D(
                                        x=4501,
                                        y=3281
                                    ),
                                    ext=CtPositiveSize2D(
                                        cx=593,
                                        cy=446
                                    )
                                ),
                                cust_geom_or_prst_geom=CtPresetGeometry2D(
                                    av_lst=CtGeomGuideList(

                                    ),
                                    prst=StShapeType.RECT
                                ),
                                choice=CtNoFillProperties(

                                ),
                                ln=CtLineProperties(
                                    choice=CtNoFillProperties(

                                    ),
                                    round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                        lim=800000
                                    ),
                                    head_end=CtLineEndProperties(

                                    ),
                                    tail_end=CtLineEndProperties(

                                    ),
                                    w=12700
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                bw_mode=StBlackWhiteMode.AUTO
                            ),
                            tx_body=CtTextBody(
                                body_pr=CtTextBodyProperties(
                                    no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                                    ),
                                    wrap=StTextWrappingType.NONE,
                                    anchor=StTextAnchoringType.CTR
                                ),
                                lst_style=CtTextListStyle(

                                ),
                                p=[
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Sub-Prime'
                                            ),
                                        ]
                                    ),
                                    CtTextParagraph(
                                        p_pr=CtTextParagraphProperties(
                                            algn=StTextAlignType.CTR,
                                            ea_ln_brk=False,
                                            hanging_punct=False
                                        ),
                                        r_or_br_or_fld=[
                                            CtRegularTextRun(
                                                r_pr=CtTextCharacterProperties(
                                                    lang='en-US',
                                                    sz=1200,
                                                    b=True
                                                ),
                                                t='Lending'
                                            ),
                                        ]
                                    ),
                                ]
                            )
                        ),
                    ]
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=22610,
                            name='Rectangle 82'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1095375,
                                y=228600
                            ),
                            ext=CtPositiveSize2D(
                                cx=7793038,
                                cy=1143000
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=9525
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            anchor=StTextAnchoringType.B
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.TX2
                                                )
                                            ),
                                            latin=CtTextFont(
                                                typeface='Tahoma',
                                                pitch_family=StPitchFamily.VALUE_34,
                                                charset=0
                                            ),
                                            lang='en-US',
                                            sz=4400
                                        ),
                                        t='Often Slides Have Lots of Little Textboxes'
                                    ),
                                ],
                                end_para_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX2
                                        )
                                    ),
                                    lang='en-US',
                                    sz=4400
                                )
                            ),
                        ]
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
        adv_tm=2048
    )
)
