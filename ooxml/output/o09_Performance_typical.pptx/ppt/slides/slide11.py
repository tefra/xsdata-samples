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
from ooxml.models.ct_group_shape_3 import CtGroupShape3
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_group_transform2_d import CtGroupTransform2D
from ooxml.models.ct_inverse_gamma_transform import CtInverseGammaTransform
from ooxml.models.ct_line_end_properties import CtLineEndProperties
from ooxml.models.ct_line_join_miter_properties import CtLineJoinMiterProperties
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_linear_shade_properties import CtLinearShadeProperties
from ooxml.models.ct_no_fill_properties import CtNoFillProperties
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_group_drawing_shape_props import CtNonVisualGroupDrawingShapeProps
from ooxml.models.ct_outer_shadow_effect import CtOuterShadowEffect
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
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.sld import Sld
from ooxml.models.st_black_white_mode import StBlackWhiteMode
from ooxml.models.st_line_end_length import StLineEndLength
from ooxml.models.st_line_end_type import StLineEndType
from ooxml.models.st_line_end_width import StLineEndWidth
from ooxml.models.st_pitch_family import StPitchFamily
from ooxml.models.st_rect_alignment import StRectAlignment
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
                            id=24578,
                            name='Rectangle 2'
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
                                x=1150938,
                                y=617538
                            ),
                            ext=CtPositiveSize2D(
                                cx=7793037,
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
                                            sz=4000
                                        ),
                                        t='Another Common Type of Slide'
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
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=24579,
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
                                x=838200,
                                y=2514600
                            ),
                            ext=CtPositiveSize2D(
                                cx=3276600,
                                cy=1752600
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
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.BG2
                                        ),
                                        pos=0
                                    ),
                                    CtGradientStop1(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtGammaTransform(

                                                ),
                                                CtSchemeColor.Shade(
                                                    val=46275
                                                ),
                                                CtInverseGammaTransform(

                                                ),
                                            ],
                                            val=StSchemeColorVal.BG2
                                        ),
                                        pos=100000
                                    ),
                                ]
                            ),
                            lin_or_path=CtLinearShadeProperties(
                                ang=5400000,
                                scaled=True
                            ),
                            rot_with_shape=False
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
                            w=9525
                        ),
                        effect_lst_or_effect_dag=CtEffectList(
                            outer_shdw=CtOuterShadowEffect(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                ),
                                dist=107763,
                                dir=2700000,
                                algn=StRectAlignment.CTR,
                                rot_with_shape=False
                            )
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
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG1
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectList(
                                                outer_shdw=CtOuterShadowEffect(
                                                    choice=CtSrgbColor(
                                                        val=b'\x00\x00\x00'
                                                    ),
                                                    blur_rad=38100,
                                                    dist=38100,
                                                    dir=2700000,
                                                    algn=StRectAlignment.TL
                                                )
                                            ),
                                            latin=CtTextFont(
                                                typeface='Arial',
                                                charset=0
                                            ),
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='Executive Information System,'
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
                                                    val=StSchemeColorVal.BG1
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectList(
                                                outer_shdw=CtOuterShadowEffect(
                                                    choice=CtSrgbColor(
                                                        val=b'\x00\x00\x00'
                                                    ),
                                                    blur_rad=38100,
                                                    dist=38100,
                                                    dir=2700000,
                                                    algn=StRectAlignment.TL
                                                )
                                            ),
                                            latin=CtTextFont(
                                                typeface='Arial',
                                                charset=0
                                            ),
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='Business Management Systems,'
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
                                                    val=StSchemeColorVal.BG1
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectList(
                                                outer_shdw=CtOuterShadowEffect(
                                                    choice=CtSrgbColor(
                                                        val=b'\x00\x00\x00'
                                                    ),
                                                    blur_rad=38100,
                                                    dist=38100,
                                                    dir=2700000,
                                                    algn=StRectAlignment.TL
                                                )
                                            ),
                                            latin=CtTextFont(
                                                typeface='Arial',
                                                charset=0
                                            ),
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='Accounts Payable, Accounts Receivable,'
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
                                                    val=StSchemeColorVal.BG1
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectList(
                                                outer_shdw=CtOuterShadowEffect(
                                                    choice=CtSrgbColor(
                                                        val=b'\x00\x00\x00'
                                                    ),
                                                    blur_rad=38100,
                                                    dist=38100,
                                                    dir=2700000,
                                                    algn=StRectAlignment.TL
                                                )
                                            ),
                                            latin=CtTextFont(
                                                typeface='Arial',
                                                charset=0
                                            ),
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='HR Management,  Image Analysis,'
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
                                                    val=StSchemeColorVal.BG1
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectList(
                                                outer_shdw=CtOuterShadowEffect(
                                                    choice=CtSrgbColor(
                                                        val=b'\x00\x00\x00'
                                                    ),
                                                    blur_rad=38100,
                                                    dist=38100,
                                                    dir=2700000,
                                                    algn=StRectAlignment.TL
                                                )
                                            ),
                                            latin=CtTextFont(
                                                typeface='Arial',
                                                charset=0
                                            ),
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='Retail Management, Electronic Mail,'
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
                                                    val=StSchemeColorVal.BG1
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectList(
                                                outer_shdw=CtOuterShadowEffect(
                                                    choice=CtSrgbColor(
                                                        val=b'\x00\x00\x00'
                                                    ),
                                                    blur_rad=38100,
                                                    dist=38100,
                                                    dir=2700000,
                                                    algn=StRectAlignment.TL
                                                )
                                            ),
                                            latin=CtTextFont(
                                                typeface='Arial',
                                                charset=0
                                            ),
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='Constructional Loan Application,'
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
                                                    val=StSchemeColorVal.BG1
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectList(
                                                outer_shdw=CtOuterShadowEffect(
                                                    choice=CtSrgbColor(
                                                        val=b'\x00\x00\x00'
                                                    ),
                                                    blur_rad=38100,
                                                    dist=38100,
                                                    dir=2700000,
                                                    algn=StRectAlignment.TL
                                                )
                                            ),
                                            latin=CtTextFont(
                                                typeface='Arial',
                                                charset=0
                                            ),
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='Property Management'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=24580,
                            name='Rectangle 4'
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
                                x=4724400,
                                y=2514600
                            ),
                            ext=CtPositiveSize2D(
                                cx=3276600,
                                cy=1752600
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
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.BG2
                                        ),
                                        pos=0
                                    ),
                                    CtGradientStop1(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtGammaTransform(

                                                ),
                                                CtSchemeColor.Shade(
                                                    val=46275
                                                ),
                                                CtInverseGammaTransform(

                                                ),
                                            ],
                                            val=StSchemeColorVal.BG2
                                        ),
                                        pos=100000
                                    ),
                                ]
                            ),
                            lin_or_path=CtLinearShadeProperties(
                                ang=5400000,
                                scaled=True
                            ),
                            rot_with_shape=False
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
                            w=9525
                        ),
                        effect_lst_or_effect_dag=CtEffectList(
                            outer_shdw=CtOuterShadowEffect(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                ),
                                dist=107763,
                                dir=2700000,
                                algn=StRectAlignment.CTR,
                                rot_with_shape=False
                            )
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
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG1
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectList(
                                                outer_shdw=CtOuterShadowEffect(
                                                    choice=CtSrgbColor(
                                                        val=b'\x00\x00\x00'
                                                    ),
                                                    blur_rad=38100,
                                                    dist=38100,
                                                    dir=2700000,
                                                    algn=StRectAlignment.TL
                                                )
                                            ),
                                            latin=CtTextFont(
                                                typeface='Arial',
                                                charset=0
                                            ),
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='Portfolio Management, Foreign Exchange,  Systems Management, Statistical Analysis, Financial Consolidation, General Ledger, CIM, Plant Control,  Billing and Collection Management'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=24581,
                            name='Rectangle 5'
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
                                x=4724400,
                                y=4724400
                            ),
                            ext=CtPositiveSize2D(
                                cx=3276600,
                                cy=1752600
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
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.BG2
                                        ),
                                        pos=0
                                    ),
                                    CtGradientStop1(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtGammaTransform(

                                                ),
                                                CtSchemeColor.Shade(
                                                    val=46275
                                                ),
                                                CtInverseGammaTransform(

                                                ),
                                            ],
                                            val=StSchemeColorVal.BG2
                                        ),
                                        pos=100000
                                    ),
                                ]
                            ),
                            lin_or_path=CtLinearShadeProperties(
                                ang=5400000,
                                scaled=True
                            ),
                            rot_with_shape=False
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
                            w=9525
                        ),
                        effect_lst_or_effect_dag=CtEffectList(
                            outer_shdw=CtOuterShadowEffect(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                ),
                                dist=107763,
                                dir=2700000,
                                algn=StRectAlignment.CTR,
                                rot_with_shape=False
                            )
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
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG1
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectList(
                                                outer_shdw=CtOuterShadowEffect(
                                                    choice=CtSrgbColor(
                                                        val=b'\x00\x00\x00'
                                                    ),
                                                    blur_rad=38100,
                                                    dist=38100,
                                                    dir=2700000,
                                                    algn=StRectAlignment.TL
                                                )
                                            ),
                                            latin=CtTextFont(
                                                typeface='Arial',
                                                charset=0
                                            ),
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='Traders Workstation, Branch Automation , Transaction Monitors, Account Entry Reconciliation, Inventory Management, Maintenance Support, MRP, Sales Force Automation, Point of Sale'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=24582,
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
                                x=838200,
                                y=4724400
                            ),
                            ext=CtPositiveSize2D(
                                cx=3276600,
                                cy=1752600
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
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.BG2
                                        ),
                                        pos=0
                                    ),
                                    CtGradientStop1(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtGammaTransform(

                                                ),
                                                CtSchemeColor.Shade(
                                                    val=46275
                                                ),
                                                CtInverseGammaTransform(

                                                ),
                                            ],
                                            val=StSchemeColorVal.BG2
                                        ),
                                        pos=100000
                                    ),
                                ]
                            ),
                            lin_or_path=CtLinearShadeProperties(
                                ang=5400000,
                                scaled=True
                            ),
                            rot_with_shape=False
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
                            w=9525
                        ),
                        effect_lst_or_effect_dag=CtEffectList(
                            outer_shdw=CtOuterShadowEffect(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                ),
                                dist=107763,
                                dir=2700000,
                                algn=StRectAlignment.CTR,
                                rot_with_shape=False
                            )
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
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.BG1
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectList(
                                                outer_shdw=CtOuterShadowEffect(
                                                    choice=CtSrgbColor(
                                                        val=b'\x00\x00\x00'
                                                    ),
                                                    blur_rad=38100,
                                                    dist=38100,
                                                    dir=2700000,
                                                    algn=StRectAlignment.TL
                                                )
                                            ),
                                            latin=CtTextFont(
                                                typeface='Arial',
                                                charset=0
                                            ),
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t='Legal Workstation, Single station accounting, Stock Management, Dental Patient tracking,,  Real Estate Office,  Mail Merge, Contact Management, Utility Billing,  Appointment Scheduling, '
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
                                                    val=StSchemeColorVal.BG1
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectList(
                                                outer_shdw=CtOuterShadowEffect(
                                                    choice=CtSrgbColor(
                                                        val=b'\x00\x00\x00'
                                                    ),
                                                    blur_rad=38100,
                                                    dist=38100,
                                                    dir=2700000,
                                                    algn=StRectAlignment.TL
                                                )
                                            ),
                                            latin=CtTextFont(
                                                typeface='Arial',
                                                charset=0
                                            ),
                                            lang='en-US',
                                            sz=1400,
                                            b=True
                                        ),
                                        t=' '
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=24583,
                            name='Line 7'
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
                                x=838200,
                                y=4495800
                            ),
                            ext=CtPositiveSize2D(
                                cx=7239000,
                                cy=0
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
                                choice=CtSrgbColor(
                                    val=b'\x80\x80\x80'
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=76200
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            wrap=StTextWrappingType.NONE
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
                            id=24584,
                            name='Line 8'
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
                                x=4419600,
                                y=2514600
                            ),
                            ext=CtPositiveSize2D(
                                cx=0,
                                cy=4114800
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
                                choice=CtSrgbColor(
                                    val=b'\x80\x80\x80'
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=76200
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            wrap=StTextWrappingType.NONE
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
                            id=24585,
                            name='Line 9'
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
                                x=762000,
                                y=2362200
                            ),
                            ext=CtPositiveSize2D(
                                cx=7467600,
                                cy=4191000
                            ),
                            flip_v=True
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
                                    val=StSchemeColorVal.TX2
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(
                                type_value=StLineEndType.TRIANGLE,
                                w=StLineEndWidth.MED,
                                len=StLineEndLength.MED
                            ),
                            tail_end=CtLineEndProperties(
                                type_value=StLineEndType.TRIANGLE,
                                w=StLineEndWidth.MED,
                                len=StLineEndLength.MED
                            ),
                            w=76200
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            wrap=StTextWrappingType.NONE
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
                            id=24586,
                            name='Rectangle 10'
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
                                x=685800,
                                y=6248400
                            ),
                            ext=CtPositiveSize2D(
                                cx=1295400,
                                cy=381000
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.ACCENT2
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
                            w=9525
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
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
                                            latin=CtTextFont(
                                                typeface='Tahoma',
                                                pitch_family=StPitchFamily.VALUE_34,
                                                charset=0
                                            ),
                                            lang='en-US'
                                        ),
                                        t='Small'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=24587,
                            name='Rectangle 11'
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
                                x=3810000,
                                y=4267200
                            ),
                            ext=CtPositiveSize2D(
                                cx=1295400,
                                cy=381000
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.ACCENT2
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
                            w=9525
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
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
                                            latin=CtTextFont(
                                                typeface='Tahoma',
                                                pitch_family=StPitchFamily.VALUE_34,
                                                charset=0
                                            ),
                                            lang='en-US'
                                        ),
                                        t='Medium'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=24588,
                            name='Rectangle 12'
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
                                x=7239000,
                                y=2286000
                            ),
                            ext=CtPositiveSize2D(
                                cx=1295400,
                                cy=381000
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.ACCENT2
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
                            w=9525
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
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
                                            latin=CtTextFont(
                                                typeface='Tahoma',
                                                pitch_family=StPitchFamily.VALUE_34,
                                                charset=0
                                            ),
                                            lang='en-US'
                                        ),
                                        t='Large'
                                    ),
                                ]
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
        adv_tm=1184
    )
)
