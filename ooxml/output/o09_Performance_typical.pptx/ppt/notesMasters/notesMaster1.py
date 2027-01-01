from ooxml.models.ct_application_non_visual_drawing_props import CtApplicationNonVisualDrawingProps
from ooxml.models.ct_background_2 import CtBackground2
from ooxml.models.ct_background_properties import CtBackgroundProperties
from ooxml.models.ct_color_mapping import CtColorMapping
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_group_shape_3 import CtGroupShape3
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_group_transform2_d import CtGroupTransform2D
from ooxml.models.ct_line_end_properties import CtLineEndProperties
from ooxml.models.ct_line_join_miter_properties import CtLineJoinMiterProperties
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_no_fill_properties import CtNoFillProperties
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_group_drawing_shape_props import CtNonVisualGroupDrawingShapeProps
from ooxml.models.ct_placeholder_2 import CtPlaceholder2
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_preset_geometry2_d import CtPresetGeometry2D
from ooxml.models.ct_preset_text_shape import CtPresetTextShape
from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_shape_5 import CtShape5
from ooxml.models.ct_shape_locking import CtShapeLocking
from ooxml.models.ct_shape_non_visual_3 import CtShapeNonVisual3
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_solid_color_fill_properties import CtSolidColorFillProperties
from ooxml.models.ct_srgb_color import CtSrgbColor
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_field_1 import CtTextField1
from ooxml.models.ct_text_font import CtTextFont
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_text_paragraph_properties import CtTextParagraphProperties
from ooxml.models.ct_text_spacing import CtTextSpacing
from ooxml.models.ct_text_spacing_percent import CtTextSpacingPercent
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.notes_master import NotesMaster
from ooxml.models.st_black_white_mode import StBlackWhiteMode
from ooxml.models.st_color_scheme_index import StColorSchemeIndex
from ooxml.models.st_pitch_family import StPitchFamily
from ooxml.models.st_placeholder_size import StPlaceholderSize
from ooxml.models.st_placeholder_type import StPlaceholderType
from ooxml.models.st_scheme_color_val import StSchemeColorVal
from ooxml.models.st_shape_type import StShapeType
from ooxml.models.st_text_align_type import StTextAlignType
from ooxml.models.st_text_anchoring_type import StTextAnchoringType
from ooxml.models.st_text_font_align_type import StTextFontAlignType
from ooxml.models.st_text_shape_type import StTextShapeType
from ooxml.models.st_text_vertical_type import StTextVerticalType
from ooxml.models.st_text_wrapping_type import StTextWrappingType


obj = NotesMaster(
    c_sld=CtCommonSlideData(
        bg=CtBackground2(
            bg_pr_or_bg_ref=CtBackgroundProperties(
                choice=CtSolidColorFillProperties(
                    choice=CtSchemeColor(
                        val=StSchemeColorVal.BG1
                    )
                ),
                effect_lst_or_effect_dag=CtEffectList(

                )
            )
        ),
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
                            id=3074,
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
                                type_value=StPlaceholderType.HDR,
                                sz=StPlaceholderSize.QUARTER
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=0,
                                y=0
                            ),
                            ext=CtPositiveSize2D(
                                cx=2971800,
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
                            w=9525
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            prst_tx_warp=CtPresetTextShape(
                                av_lst=CtGeomGuideList(

                                ),
                                prst=StTextShapeType.TEXT_NO_SHAPE
                            ),
                            vert=StTextVerticalType.HORZ,
                            wrap=StTextWrappingType.SQUARE,
                            l_ins=91440,
                            t_ins=45720,
                            r_ins=91440,
                            b_ins=45720,
                            num_col=1,
                            anchor=StTextAnchoringType.T,
                            anchor_ctr=False,
                            compat_ln_spc=True
                        ),
                        lst_style=CtTextListStyle(
                            lvl1p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=1200
                                )
                            )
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
                            id=3075,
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
                                type_value=StPlaceholderType.DT,
                                idx=1
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=3886200,
                                y=0
                            ),
                            ext=CtPositiveSize2D(
                                cx=2971800,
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
                            w=9525
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            prst_tx_warp=CtPresetTextShape(
                                av_lst=CtGeomGuideList(

                                ),
                                prst=StTextShapeType.TEXT_NO_SHAPE
                            ),
                            vert=StTextVerticalType.HORZ,
                            wrap=StTextWrappingType.SQUARE,
                            l_ins=91440,
                            t_ins=45720,
                            r_ins=91440,
                            b_ins=45720,
                            num_col=1,
                            anchor=StTextAnchoringType.T,
                            anchor_ctr=False,
                            compat_ln_spc=True
                        ),
                        lst_style=CtTextListStyle(
                            lvl1p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=1200
                                ),
                                algn=StTextAlignType.R
                            )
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
                            id=3076,
                            name='Rectangle 4'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True,
                                no_text_edit=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.SLD_IMG,
                                idx=2
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1143000,
                                y=685800
                            ),
                            ext=CtPositiveSize2D(
                                cx=4572000,
                                cy=3429000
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
                                choice=CtSrgbColor(
                                    val=b'\x00\x00\x00'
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

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=3077,
                            name='Rectangle 5'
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
                                sz=StPlaceholderSize.QUARTER,
                                idx=3
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=914400,
                                y=4343400
                            ),
                            ext=CtPositiveSize2D(
                                cx=5029200,
                                cy=4114800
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
                            prst_tx_warp=CtPresetTextShape(
                                av_lst=CtGeomGuideList(

                                ),
                                prst=StTextShapeType.TEXT_NO_SHAPE
                            ),
                            vert=StTextVerticalType.HORZ,
                            wrap=StTextWrappingType.SQUARE,
                            l_ins=91440,
                            t_ins=45720,
                            r_ins=91440,
                            b_ins=45720,
                            num_col=1,
                            anchor=StTextAnchoringType.T,
                            anchor_ctr=False,
                            compat_ln_spc=True
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    lvl=0
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            smt_clean=False
                                        ),
                                        t='Click to edit Master text styles'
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
                                            smt_clean=False
                                        ),
                                        t='Second level'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    lvl=2
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            smt_clean=False
                                        ),
                                        t='Third level'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    lvl=3
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            smt_clean=False
                                        ),
                                        t='Fourth level'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    lvl=4
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            smt_clean=False
                                        ),
                                        t='Fifth level'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=3078,
                            name='Rectangle 6'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True,
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.FTR,
                                sz=StPlaceholderSize.QUARTER,
                                idx=4
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=0,
                                y=8686800
                            ),
                            ext=CtPositiveSize2D(
                                cx=2971800,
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
                            w=9525
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            prst_tx_warp=CtPresetTextShape(
                                av_lst=CtGeomGuideList(

                                ),
                                prst=StTextShapeType.TEXT_NO_SHAPE
                            ),
                            vert=StTextVerticalType.HORZ,
                            wrap=StTextWrappingType.SQUARE,
                            l_ins=91440,
                            t_ins=45720,
                            r_ins=91440,
                            b_ins=45720,
                            num_col=1,
                            anchor=StTextAnchoringType.B,
                            anchor_ctr=False,
                            compat_ln_spc=True
                        ),
                        lst_style=CtTextListStyle(
                            lvl1p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=1200
                                )
                            )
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
                            id=3079,
                            name='Rectangle 7'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True,
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.SLD_NUM,
                                sz=StPlaceholderSize.QUARTER,
                                idx=5
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=3886200,
                                y=8686800
                            ),
                            ext=CtPositiveSize2D(
                                cx=2971800,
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
                            w=9525
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            prst_tx_warp=CtPresetTextShape(
                                av_lst=CtGeomGuideList(

                                ),
                                prst=StTextShapeType.TEXT_NO_SHAPE
                            ),
                            vert=StTextVerticalType.HORZ,
                            wrap=StTextWrappingType.SQUARE,
                            l_ins=91440,
                            t_ins=45720,
                            r_ins=91440,
                            b_ins=45720,
                            num_col=1,
                            anchor=StTextAnchoringType.B,
                            anchor_ctr=False,
                            compat_ln_spc=True
                        ),
                        lst_style=CtTextListStyle(
                            lvl1p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=1200
                                ),
                                algn=StTextAlignType.R
                            )
                        ),
                        p=[
                            CtTextParagraph(
                                r_or_br_or_fld=[
                                    CtTextField1(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US'
                                        ),
                                        p_pr=CtTextParagraphProperties(

                                        ),
                                        t='‹#›',
                                        id='{1A706C8F-A7E0-41D5-84B0-E6C47DDF2EA2}',
                                        type_value='slidenum'
                                    ),
                                ],
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='en-US'
                                )
                            ),
                        ]
                    )
                ),
            ]
        )
    ),
    clr_map=CtColorMapping(
        bg1=StColorSchemeIndex.LT1,
        tx1=StColorSchemeIndex.DK1,
        bg2=StColorSchemeIndex.LT2,
        tx2=StColorSchemeIndex.DK2,
        accent1=StColorSchemeIndex.ACCENT1,
        accent2=StColorSchemeIndex.ACCENT2,
        accent3=StColorSchemeIndex.ACCENT3,
        accent4=StColorSchemeIndex.ACCENT4,
        accent5=StColorSchemeIndex.ACCENT5,
        accent6=StColorSchemeIndex.ACCENT6,
        hlink=StColorSchemeIndex.HLINK,
        fol_hlink=StColorSchemeIndex.FOL_HLINK
    ),
    notes_style=CtTextListStyle(
        lvl1p_pr=CtTextParagraphProperties(
            spc_bef=CtTextSpacing(
                spc_pct_or_spc_pts=CtTextSpacingPercent(
                    val=30000
                )
            ),
            spc_aft=CtTextSpacing(
                spc_pct_or_spc_pts=CtTextSpacingPercent(
                    val=0
                )
            ),
            def_rpr=CtTextCharacterProperties(
                choice=CtSolidColorFillProperties(
                    choice=CtSchemeColor(
                        val=StSchemeColorVal.TX1
                    )
                ),
                latin=CtTextFont(
                    typeface='Times New Roman',
                    pitch_family=StPitchFamily.VALUE_18,
                    charset=0
                ),
                ea=CtTextFont(
                    typeface='+mn-ea'
                ),
                cs=CtTextFont(
                    typeface='+mn-cs'
                ),
                sz=1200,
                kern=1200
            ),
            algn=StTextAlignType.L,
            rtl=False,
            font_algn=StTextFontAlignType.BASE
        ),
        lvl2p_pr=CtTextParagraphProperties(
            spc_bef=CtTextSpacing(
                spc_pct_or_spc_pts=CtTextSpacingPercent(
                    val=30000
                )
            ),
            spc_aft=CtTextSpacing(
                spc_pct_or_spc_pts=CtTextSpacingPercent(
                    val=0
                )
            ),
            def_rpr=CtTextCharacterProperties(
                choice=CtSolidColorFillProperties(
                    choice=CtSchemeColor(
                        val=StSchemeColorVal.TX1
                    )
                ),
                latin=CtTextFont(
                    typeface='Times New Roman',
                    pitch_family=StPitchFamily.VALUE_18,
                    charset=0
                ),
                ea=CtTextFont(
                    typeface='+mn-ea'
                ),
                cs=CtTextFont(
                    typeface='+mn-cs'
                ),
                sz=1200,
                kern=1200
            ),
            mar_l=457200,
            algn=StTextAlignType.L,
            rtl=False,
            font_algn=StTextFontAlignType.BASE
        ),
        lvl3p_pr=CtTextParagraphProperties(
            spc_bef=CtTextSpacing(
                spc_pct_or_spc_pts=CtTextSpacingPercent(
                    val=30000
                )
            ),
            spc_aft=CtTextSpacing(
                spc_pct_or_spc_pts=CtTextSpacingPercent(
                    val=0
                )
            ),
            def_rpr=CtTextCharacterProperties(
                choice=CtSolidColorFillProperties(
                    choice=CtSchemeColor(
                        val=StSchemeColorVal.TX1
                    )
                ),
                latin=CtTextFont(
                    typeface='Times New Roman',
                    pitch_family=StPitchFamily.VALUE_18,
                    charset=0
                ),
                ea=CtTextFont(
                    typeface='+mn-ea'
                ),
                cs=CtTextFont(
                    typeface='+mn-cs'
                ),
                sz=1200,
                kern=1200
            ),
            mar_l=914400,
            algn=StTextAlignType.L,
            rtl=False,
            font_algn=StTextFontAlignType.BASE
        ),
        lvl4p_pr=CtTextParagraphProperties(
            spc_bef=CtTextSpacing(
                spc_pct_or_spc_pts=CtTextSpacingPercent(
                    val=30000
                )
            ),
            spc_aft=CtTextSpacing(
                spc_pct_or_spc_pts=CtTextSpacingPercent(
                    val=0
                )
            ),
            def_rpr=CtTextCharacterProperties(
                choice=CtSolidColorFillProperties(
                    choice=CtSchemeColor(
                        val=StSchemeColorVal.TX1
                    )
                ),
                latin=CtTextFont(
                    typeface='Times New Roman',
                    pitch_family=StPitchFamily.VALUE_18,
                    charset=0
                ),
                ea=CtTextFont(
                    typeface='+mn-ea'
                ),
                cs=CtTextFont(
                    typeface='+mn-cs'
                ),
                sz=1200,
                kern=1200
            ),
            mar_l=1371600,
            algn=StTextAlignType.L,
            rtl=False,
            font_algn=StTextFontAlignType.BASE
        ),
        lvl5p_pr=CtTextParagraphProperties(
            spc_bef=CtTextSpacing(
                spc_pct_or_spc_pts=CtTextSpacingPercent(
                    val=30000
                )
            ),
            spc_aft=CtTextSpacing(
                spc_pct_or_spc_pts=CtTextSpacingPercent(
                    val=0
                )
            ),
            def_rpr=CtTextCharacterProperties(
                choice=CtSolidColorFillProperties(
                    choice=CtSchemeColor(
                        val=StSchemeColorVal.TX1
                    )
                ),
                latin=CtTextFont(
                    typeface='Times New Roman',
                    pitch_family=StPitchFamily.VALUE_18,
                    charset=0
                ),
                ea=CtTextFont(
                    typeface='+mn-ea'
                ),
                cs=CtTextFont(
                    typeface='+mn-cs'
                ),
                sz=1200,
                kern=1200
            ),
            mar_l=1828800,
            algn=StTextAlignType.L,
            rtl=False,
            font_algn=StTextFontAlignType.BASE
        ),
        lvl6p_pr=CtTextParagraphProperties(
            def_rpr=CtTextCharacterProperties(
                choice=CtSolidColorFillProperties(
                    choice=CtSchemeColor(
                        val=StSchemeColorVal.TX1
                    )
                ),
                latin=CtTextFont(
                    typeface='+mn-lt'
                ),
                ea=CtTextFont(
                    typeface='+mn-ea'
                ),
                cs=CtTextFont(
                    typeface='+mn-cs'
                ),
                sz=1200,
                kern=1200
            ),
            mar_l=2286000,
            algn=StTextAlignType.L,
            def_tab_sz=914400,
            rtl=False,
            ea_ln_brk=True,
            latin_ln_brk=False,
            hanging_punct=True
        ),
        lvl7p_pr=CtTextParagraphProperties(
            def_rpr=CtTextCharacterProperties(
                choice=CtSolidColorFillProperties(
                    choice=CtSchemeColor(
                        val=StSchemeColorVal.TX1
                    )
                ),
                latin=CtTextFont(
                    typeface='+mn-lt'
                ),
                ea=CtTextFont(
                    typeface='+mn-ea'
                ),
                cs=CtTextFont(
                    typeface='+mn-cs'
                ),
                sz=1200,
                kern=1200
            ),
            mar_l=2743200,
            algn=StTextAlignType.L,
            def_tab_sz=914400,
            rtl=False,
            ea_ln_brk=True,
            latin_ln_brk=False,
            hanging_punct=True
        ),
        lvl8p_pr=CtTextParagraphProperties(
            def_rpr=CtTextCharacterProperties(
                choice=CtSolidColorFillProperties(
                    choice=CtSchemeColor(
                        val=StSchemeColorVal.TX1
                    )
                ),
                latin=CtTextFont(
                    typeface='+mn-lt'
                ),
                ea=CtTextFont(
                    typeface='+mn-ea'
                ),
                cs=CtTextFont(
                    typeface='+mn-cs'
                ),
                sz=1200,
                kern=1200
            ),
            mar_l=3200400,
            algn=StTextAlignType.L,
            def_tab_sz=914400,
            rtl=False,
            ea_ln_brk=True,
            latin_ln_brk=False,
            hanging_punct=True
        ),
        lvl9p_pr=CtTextParagraphProperties(
            def_rpr=CtTextCharacterProperties(
                choice=CtSolidColorFillProperties(
                    choice=CtSchemeColor(
                        val=StSchemeColorVal.TX1
                    )
                ),
                latin=CtTextFont(
                    typeface='+mn-lt'
                ),
                ea=CtTextFont(
                    typeface='+mn-ea'
                ),
                cs=CtTextFont(
                    typeface='+mn-cs'
                ),
                sz=1200,
                kern=1200
            ),
            mar_l=3657600,
            algn=StTextAlignType.L,
            def_tab_sz=914400,
            rtl=False,
            ea_ln_brk=True,
            latin_ln_brk=False,
            hanging_punct=True
        )
    )
)
