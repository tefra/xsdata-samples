from ooxml.models.ct_application_non_visual_drawing_props import CtApplicationNonVisualDrawingProps
from ooxml.models.ct_color_mapping_override import CtColorMappingOverride
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_connector_3 import CtConnector3
from ooxml.models.ct_connector_non_visual_3 import CtConnectorNonVisual3
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_empty_element import CtEmptyElement
from ooxml.models.ct_font_reference import CtFontReference
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_group_shape_3 import CtGroupShape3
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_group_transform2_d import CtGroupTransform2D
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_non_visual_connector_properties import CtNonVisualConnectorProperties
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_group_drawing_shape_props import CtNonVisualGroupDrawingShapeProps
from ooxml.models.ct_placeholder_2 import CtPlaceholder2
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_preset_geometry2_d import CtPresetGeometry2D
from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_shape_5 import CtShape5
from ooxml.models.ct_shape_locking import CtShapeLocking
from ooxml.models.ct_shape_non_visual_3 import CtShapeNonVisual3
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_shape_style import CtShapeStyle
from ooxml.models.ct_solid_color_fill_properties import CtSolidColorFillProperties
from ooxml.models.ct_style_matrix_reference import CtStyleMatrixReference
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_field_1 import CtTextField1
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_no_autofit import CtTextNoAutofit
from ooxml.models.ct_text_no_bullet import CtTextNoBullet
from ooxml.models.ct_text_normal_autofit import CtTextNormalAutofit
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_text_paragraph_properties import CtTextParagraphProperties
from ooxml.models.ct_text_spacing import CtTextSpacing
from ooxml.models.ct_text_spacing_point import CtTextSpacingPoint
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.sld_layout import SldLayout
from ooxml.models.st_font_collection_index import StFontCollectionIndex
from ooxml.models.st_placeholder_size import StPlaceholderSize
from ooxml.models.st_placeholder_type import StPlaceholderType
from ooxml.models.st_scheme_color_val import StSchemeColorVal
from ooxml.models.st_shape_type import StShapeType
from ooxml.models.st_text_align_type import StTextAlignType
from ooxml.models.st_text_anchoring_type import StTextAnchoringType
from ooxml.models.st_text_vertical_type import StTextVerticalType


obj = SldLayout(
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
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1446213,
                                y=982132
                            ),
                            ext=CtPositiveSize2D(
                                cx=9296398,
                                cy=2243668
                            )
                        )
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextNormalAutofit(

                            ),
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(
                            lvl1p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=3200,
                                    b=False
                                ),
                                algn=StTextAlignType.CTR
                            )
                        ),
                        p=[
                            CtTextParagraph(
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            smt_clean=False
                                        ),
                                        t='Click to edit Master title style'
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
                            id=23,
                            name='Text Placeholder 2'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.BODY,
                                idx=13
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1295401,
                                y=3639312
                            ),
                            ext=CtPositiveSize2D(
                                cx=9609668,
                                cy=886968
                            )
                        )
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextNormalAutofit(

                            ),
                            anchor=StTextAnchoringType.B
                        ),
                        lst_style=CtTextListStyle(
                            lvl1p_pr=CtTextParagraphProperties(
                                spc_bef=CtTextSpacing(
                                    spc_pct_or_spc_pts=CtTextSpacingPoint(
                                        val=0
                                    )
                                ),
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=2400
                                ),
                                mar_l=0,
                                indent=0,
                                algn=StTextAlignType.L
                            ),
                            lvl2p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1800
                                ),
                                mar_l=457200,
                                indent=0
                            ),
                            lvl3p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1600
                                ),
                                mar_l=914400,
                                indent=0
                            ),
                            lvl4p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1400
                                ),
                                mar_l=1371600,
                                indent=0
                            ),
                            lvl5p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1400
                                ),
                                mar_l=1828800,
                                indent=0
                            ),
                            lvl6p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1400
                                ),
                                mar_l=2286000,
                                indent=0
                            ),
                            lvl7p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1400
                                ),
                                mar_l=2743200,
                                indent=0
                            ),
                            lvl8p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1400
                                ),
                                mar_l=3200400,
                                indent=0
                            ),
                            lvl9p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1400
                                ),
                                mar_l=3657600,
                                indent=0
                            )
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
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=3,
                            name='Text Placeholder 2'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.BODY,
                                idx=1
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1295401,
                                y=4529667
                            ),
                            ext=CtPositiveSize2D(
                                cx=9609668,
                                cy=1346200
                            )
                        )
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextNormalAutofit(

                            ),
                            anchor=StTextAnchoringType.T
                        ),
                        lst_style=CtTextListStyle(
                            lvl1p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1800
                                ),
                                mar_l=0,
                                indent=0,
                                algn=StTextAlignType.L
                            ),
                            lvl2p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1800
                                ),
                                mar_l=457200,
                                indent=0
                            ),
                            lvl3p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1600
                                ),
                                mar_l=914400,
                                indent=0
                            ),
                            lvl4p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1400
                                ),
                                mar_l=1371600,
                                indent=0
                            ),
                            lvl5p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1400
                                ),
                                mar_l=1828800,
                                indent=0
                            ),
                            lvl6p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1400
                                ),
                                mar_l=2286000,
                                indent=0
                            ),
                            lvl7p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1400
                                ),
                                mar_l=2743200,
                                indent=0
                            ),
                            lvl8p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1400
                                ),
                                mar_l=3200400,
                                indent=0
                            ),
                            lvl9p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=75000
                                                ),
                                            ],
                                            val=StSchemeColorVal.TX1
                                        )
                                    ),
                                    sz=1400
                                ),
                                mar_l=3657600,
                                indent=0
                            )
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
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=4,
                            name='Date Placeholder 3'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.DT,
                                sz=StPlaceholderSize.HALF,
                                idx=10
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
                                    CtTextField1(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            dirty=False
                                        ),
                                        p_pr=CtTextParagraphProperties(

                                        ),
                                        t='7/4/2015',
                                        id='{B61BEF0D-F0BB-DE4B-95CE-6DB70DBA9567}',
                                        type_value='datetimeFigureOut'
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
                            id=5,
                            name='Footer Placeholder 4'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.FTR,
                                sz=StPlaceholderSize.QUARTER,
                                idx=11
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
                            id=6,
                            name='Slide Number Placeholder 5'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.SLD_NUM,
                                sz=StPlaceholderSize.QUARTER,
                                idx=12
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
                                    CtTextField1(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            dirty=False
                                        ),
                                        p_pr=CtTextParagraphProperties(

                                        ),
                                        t='‹#›',
                                        id='{D57F1E4F-1CFF-5643-939E-217C01CDF565}',
                                        type_value='slidenum'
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
                            id=12,
                            name='TextBox 11'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=862013,
                                y=879961
                            ),
                            ext=CtPositiveSize2D(
                                cx=609600,
                                cy=584776
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        )
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextNoAutofit(

                            ),
                            vert=StTextVerticalType.HORZ,
                            l_ins=91440,
                            t_ins=45720,
                            r_ins=91440,
                            b_ins=45720,
                            rtl_col=False,
                            anchor=StTextAnchoringType.CTR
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
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.TX1
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectList(

                                            ),
                                            lang='en-US',
                                            sz=8000,
                                            dirty=False
                                        ),
                                        t='“'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=13,
                            name='TextBox 12'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=10600267,
                                y=2599261
                            ),
                            ext=CtPositiveSize2D(
                                cx=609600,
                                cy=584776
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        )
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextNoAutofit(

                            ),
                            vert=StTextVerticalType.HORZ,
                            l_ins=91440,
                            t_ins=45720,
                            r_ins=91440,
                            b_ins=45720,
                            rtl_col=False,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    lvl=0,
                                    algn=StTextAlignType.R
                                ),
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.TX1
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectList(

                                            ),
                                            lang='en-US',
                                            sz=8000,
                                            dirty=False
                                        ),
                                        t='”'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtConnector3(
                    nv_cxn_sp_pr=CtConnectorNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=26,
                            name='Straight Connector 25'
                        ),
                        c_nv_cxn_sp_pr=CtNonVisualConnectorProperties(

                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1396169,
                                y=3429000
                            ),
                            ext=CtPositiveSize2D(
                                cx=9407298,
                                cy=0
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.LINE
                        ),
                        ln=CtLineProperties(
                            w=15875
                        )
                    ),
                    style=CtShapeStyle(
                        ln_ref=CtStyleMatrixReference(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.ACCENT1
                            ),
                            idx=2
                        ),
                        fill_ref=CtStyleMatrixReference(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.ACCENT1
                            ),
                            idx=0
                        ),
                        effect_ref=CtStyleMatrixReference(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.ACCENT1
                            ),
                            idx=1
                        ),
                        font_ref=CtFontReference(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.TX1
                            ),
                            idx=StFontCollectionIndex.MINOR
                        )
                    )
                ),
            ]
        ),
        name='Quote Name Card'
    ),
    clr_map_ovr=CtColorMappingOverride(
        master_clr_mapping_or_override_clr_mapping=CtEmptyElement(

        )
    ),
    preserve=True
)
