from ooxml.models.ct_application_non_visual_drawing_props import CtApplicationNonVisualDrawingProps
from ooxml.models.ct_color_mapping_override import CtColorMappingOverride
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_empty_element import CtEmptyElement
from ooxml.models.ct_group_shape_3 import CtGroupShape3
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_group_transform2_d import CtGroupTransform2D
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_group_drawing_shape_props import CtNonVisualGroupDrawingShapeProps
from ooxml.models.ct_placeholder_2 import CtPlaceholder2
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_shape_5 import CtShape5
from ooxml.models.ct_shape_locking import CtShapeLocking
from ooxml.models.ct_shape_non_visual_3 import CtShapeNonVisual3
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_field_1 import CtTextField1
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_no_bullet import CtTextNoBullet
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_text_paragraph_properties import CtTextParagraphProperties
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.sld_layout import SldLayout
from ooxml.models.st_placeholder_size import StPlaceholderSize
from ooxml.models.st_placeholder_type import StPlaceholderType
from ooxml.models.st_slide_layout_type import StSlideLayoutType
from ooxml.models.st_text_align_type import StTextAlignType
from ooxml.models.st_text_anchoring_type import StTextAnchoringType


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
                            name='标题 1'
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
                                x=457200,
                                y=273050
                            ),
                            ext=CtPositiveSize2D(
                                cx=3008313,
                                cy=1162050
                            )
                        )
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            anchor=StTextAnchoringType.B
                        ),
                        lst_style=CtTextListStyle(
                            lvl1p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=2000,
                                    b=True
                                ),
                                algn=StTextAlignType.L
                            )
                        ),
                        p=[
                            CtTextParagraph(
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='zh-CN',
                                            alt_lang='en-US',
                                            smt_clean=False
                                        ),
                                        t='单击此处编辑母版标题样式'
                                    ),
                                ],
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='zh-CN',
                                    alt_lang='en-US'
                                )
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=3,
                            name='内容占位符 2'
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
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=3575050,
                                y=273050
                            ),
                            ext=CtPositiveSize2D(
                                cx=5111750,
                                cy=5853113
                            )
                        )
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(

                        ),
                        lst_style=CtTextListStyle(
                            lvl1p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=3200
                                )
                            ),
                            lvl2p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=2800
                                )
                            ),
                            lvl3p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=2400
                                )
                            ),
                            lvl4p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=2000
                                )
                            ),
                            lvl5p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=2000
                                )
                            ),
                            lvl6p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=2000
                                )
                            ),
                            lvl7p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=2000
                                )
                            ),
                            lvl8p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=2000
                                )
                            ),
                            lvl9p_pr=CtTextParagraphProperties(
                                def_rpr=CtTextCharacterProperties(
                                    sz=2000
                                )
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
                                            lang='zh-CN',
                                            alt_lang='en-US',
                                            smt_clean=False
                                        ),
                                        t='单击此处编辑母版文本样式'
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
                                            lang='zh-CN',
                                            alt_lang='en-US',
                                            smt_clean=False
                                        ),
                                        t='第二级'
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
                                            lang='zh-CN',
                                            alt_lang='en-US',
                                            smt_clean=False
                                        ),
                                        t='第三级'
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
                                            lang='zh-CN',
                                            alt_lang='en-US',
                                            smt_clean=False
                                        ),
                                        t='第四级'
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
                                            lang='zh-CN',
                                            alt_lang='en-US',
                                            smt_clean=False
                                        ),
                                        t='第五级'
                                    ),
                                ],
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='zh-CN',
                                    alt_lang='en-US'
                                )
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=4,
                            name='文本占位符 3'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True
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
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=457200,
                                y=1435100
                            ),
                            ext=CtPositiveSize2D(
                                cx=3008313,
                                cy=4691063
                            )
                        )
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(

                        ),
                        lst_style=CtTextListStyle(
                            lvl1p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1400
                                ),
                                mar_l=0,
                                indent=0
                            ),
                            lvl2p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1200
                                ),
                                mar_l=457200,
                                indent=0
                            ),
                            lvl3p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1000
                                ),
                                mar_l=914400,
                                indent=0
                            ),
                            lvl4p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=900
                                ),
                                mar_l=1371600,
                                indent=0
                            ),
                            lvl5p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=900
                                ),
                                mar_l=1828800,
                                indent=0
                            ),
                            lvl6p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=900
                                ),
                                mar_l=2286000,
                                indent=0
                            ),
                            lvl7p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=900
                                ),
                                mar_l=2743200,
                                indent=0
                            ),
                            lvl8p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=900
                                ),
                                mar_l=3200400,
                                indent=0
                            ),
                            lvl9p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=900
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
                                            lang='zh-CN',
                                            alt_lang='en-US',
                                            smt_clean=False
                                        ),
                                        t='单击此处编辑母版文本样式'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=5,
                            name='日期占位符 4'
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
                                            lang='zh-CN',
                                            alt_lang='en-US',
                                            smt_clean=False
                                        ),
                                        p_pr=CtTextParagraphProperties(

                                        ),
                                        t='2009/5/12',
                                        id='{530820CF-B880-4189-942D-D702A7CBA730}',
                                        type_value='datetimeFigureOut'
                                    ),
                                ],
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='zh-CN',
                                    alt_lang='en-US'
                                )
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=6,
                            name='页脚占位符 5'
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
                                    lang='zh-CN',
                                    alt_lang='en-US'
                                )
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=7,
                            name='灯片编号占位符 6'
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
                                            lang='zh-CN',
                                            alt_lang='en-US',
                                            smt_clean=False
                                        ),
                                        p_pr=CtTextParagraphProperties(

                                        ),
                                        t='‹#›',
                                        id='{0C913308-F349-4B6D-A68A-DD1791B4A57B}',
                                        type_value='slidenum'
                                    ),
                                ],
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='zh-CN',
                                    alt_lang='en-US'
                                )
                            ),
                        ]
                    )
                ),
            ]
        ),
        name='内容与标题'
    ),
    clr_map_ovr=CtColorMappingOverride(
        master_clr_mapping_or_override_clr_mapping=CtEmptyElement(

        )
    ),
    type_value=StSlideLayoutType.OBJ_TX,
    preserve=True
)
