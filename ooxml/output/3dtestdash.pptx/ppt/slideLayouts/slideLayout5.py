from ooxml.models.ct_application_non_visual_drawing_props import CtApplicationNonVisualDrawingProps
from ooxml.models.ct_color_mapping_override import CtColorMappingOverride
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_empty_element import CtEmptyElement
from ooxml.models.ct_extension_2 import CtExtension2
from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_group_shape_3 import CtGroupShape3
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_group_transform2_d import CtGroupTransform2D
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_group_drawing_shape_props import CtNonVisualGroupDrawingShapeProps
from ooxml.models.ct_office_art_extension import CtOfficeArtExtension
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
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
from ooxml.models.st_text_anchoring_type import StTextAnchoringType
from xsdata.formats.dataclass.models.generics import AnyElement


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
                            ext_lst=CtOfficeArtExtensionList(
                                ext=[
                                    CtOfficeArtExtension(
                                        any_element=[
                                            AnyElement(
                                                qname='{http://schemas.microsoft.com/office/drawing/2014/main}creationId',
                                                text='',
                                                attributes={
                                                    'id': '{883D87AE-7E1A-4308-ADD8-B2FC7835A47F}',
                                                }
                                            ),
                                        ],
                                        uri='{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}'
                                    ),
                                ]
                            ),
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
                                x=839788,
                                y=365125
                            ),
                            ext=CtPositiveSize2D(
                                cx=10515600,
                                cy=1325563
                            )
                        )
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
                                        t='Click to edit Master title style'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            ext_lst=CtOfficeArtExtensionList(
                                ext=[
                                    CtOfficeArtExtension(
                                        any_element=[
                                            AnyElement(
                                                qname='{http://schemas.microsoft.com/office/drawing/2014/main}creationId',
                                                text='',
                                                attributes={
                                                    'id': '{181021D1-5794-4C82-B2A2-E0E13E5EF03A}',
                                                }
                                            ),
                                        ],
                                        uri='{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}'
                                    ),
                                ]
                            ),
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
                                x=839788,
                                y=1681163
                            ),
                            ext=CtPositiveSize2D(
                                cx=5157787,
                                cy=823912
                            )
                        )
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            anchor=StTextAnchoringType.B
                        ),
                        lst_style=CtTextListStyle(
                            lvl1p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=2400,
                                    b=True
                                ),
                                mar_l=0,
                                indent=0
                            ),
                            lvl2p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=2000,
                                    b=True
                                ),
                                mar_l=457200,
                                indent=0
                            ),
                            lvl3p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1800,
                                    b=True
                                ),
                                mar_l=914400,
                                indent=0
                            ),
                            lvl4p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1600,
                                    b=True
                                ),
                                mar_l=1371600,
                                indent=0
                            ),
                            lvl5p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1600,
                                    b=True
                                ),
                                mar_l=1828800,
                                indent=0
                            ),
                            lvl6p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1600,
                                    b=True
                                ),
                                mar_l=2286000,
                                indent=0
                            ),
                            lvl7p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1600,
                                    b=True
                                ),
                                mar_l=2743200,
                                indent=0
                            ),
                            lvl8p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1600,
                                    b=True
                                ),
                                mar_l=3200400,
                                indent=0
                            ),
                            lvl9p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1600,
                                    b=True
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
                                            lang='en-US'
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
                            ext_lst=CtOfficeArtExtensionList(
                                ext=[
                                    CtOfficeArtExtension(
                                        any_element=[
                                            AnyElement(
                                                qname='{http://schemas.microsoft.com/office/drawing/2014/main}creationId',
                                                text='',
                                                attributes={
                                                    'id': '{EB725ECD-ECF1-4E70-B1FB-4BD011456EA6}',
                                                }
                                            ),
                                        ],
                                        uri='{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}'
                                    ),
                                ]
                            ),
                            id=4,
                            name='Content Placeholder 3'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                sz=StPlaceholderSize.HALF,
                                idx=2
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=839788,
                                y=2505075
                            ),
                            ext=CtPositiveSize2D(
                                cx=5157787,
                                cy=3684588
                            )
                        )
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(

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
                                            lang='en-US'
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
                                            lang='en-US'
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
                                            lang='en-US'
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
                                            lang='en-US'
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
                                            lang='en-US'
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
                            ext_lst=CtOfficeArtExtensionList(
                                ext=[
                                    CtOfficeArtExtension(
                                        any_element=[
                                            AnyElement(
                                                qname='{http://schemas.microsoft.com/office/drawing/2014/main}creationId',
                                                text='',
                                                attributes={
                                                    'id': '{21DCF243-70D5-4175-AFD0-2AC8881BFB5C}',
                                                }
                                            ),
                                        ],
                                        uri='{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}'
                                    ),
                                ]
                            ),
                            id=5,
                            name='Text Placeholder 4'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True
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
                                x=6172200,
                                y=1681163
                            ),
                            ext=CtPositiveSize2D(
                                cx=5183188,
                                cy=823912
                            )
                        )
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            anchor=StTextAnchoringType.B
                        ),
                        lst_style=CtTextListStyle(
                            lvl1p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=2400,
                                    b=True
                                ),
                                mar_l=0,
                                indent=0
                            ),
                            lvl2p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=2000,
                                    b=True
                                ),
                                mar_l=457200,
                                indent=0
                            ),
                            lvl3p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1800,
                                    b=True
                                ),
                                mar_l=914400,
                                indent=0
                            ),
                            lvl4p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1600,
                                    b=True
                                ),
                                mar_l=1371600,
                                indent=0
                            ),
                            lvl5p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1600,
                                    b=True
                                ),
                                mar_l=1828800,
                                indent=0
                            ),
                            lvl6p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1600,
                                    b=True
                                ),
                                mar_l=2286000,
                                indent=0
                            ),
                            lvl7p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1600,
                                    b=True
                                ),
                                mar_l=2743200,
                                indent=0
                            ),
                            lvl8p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1600,
                                    b=True
                                ),
                                mar_l=3200400,
                                indent=0
                            ),
                            lvl9p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1600,
                                    b=True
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
                                            lang='en-US'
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
                            ext_lst=CtOfficeArtExtensionList(
                                ext=[
                                    CtOfficeArtExtension(
                                        any_element=[
                                            AnyElement(
                                                qname='{http://schemas.microsoft.com/office/drawing/2014/main}creationId',
                                                text='',
                                                attributes={
                                                    'id': '{34EA8B24-18FC-44D5-92FC-E0C6DE7C78AA}',
                                                }
                                            ),
                                        ],
                                        uri='{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}'
                                    ),
                                ]
                            ),
                            id=6,
                            name='Content Placeholder 5'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                sz=StPlaceholderSize.QUARTER,
                                idx=4
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=6172200,
                                y=2505075
                            ),
                            ext=CtPositiveSize2D(
                                cx=5183188,
                                cy=3684588
                            )
                        )
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(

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
                                            lang='en-US'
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
                                            lang='en-US'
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
                                            lang='en-US'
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
                                            lang='en-US'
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
                                            lang='en-US'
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
                            ext_lst=CtOfficeArtExtensionList(
                                ext=[
                                    CtOfficeArtExtension(
                                        any_element=[
                                            AnyElement(
                                                qname='{http://schemas.microsoft.com/office/drawing/2014/main}creationId',
                                                text='',
                                                attributes={
                                                    'id': '{5F51F266-4496-4974-8698-FC5F7FE36044}',
                                                }
                                            ),
                                        ],
                                        uri='{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}'
                                    ),
                                ]
                            ),
                            id=7,
                            name='Date Placeholder 6'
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
                                            smt_clean=False
                                        ),
                                        t='11/24/2021',
                                        id='{E0E0A6C7-AA99-40A6-95EC-4B81CA828637}',
                                        type_value='datetimeFigureOut'
                                    ),
                                ],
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
                            ext_lst=CtOfficeArtExtensionList(
                                ext=[
                                    CtOfficeArtExtension(
                                        any_element=[
                                            AnyElement(
                                                qname='{http://schemas.microsoft.com/office/drawing/2014/main}creationId',
                                                text='',
                                                attributes={
                                                    'id': '{67CB6AC0-37B4-4679-8141-AB9AECBA465A}',
                                                }
                                            ),
                                        ],
                                        uri='{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}'
                                    ),
                                ]
                            ),
                            id=8,
                            name='Footer Placeholder 7'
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
                                    lang='en-US'
                                )
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            ext_lst=CtOfficeArtExtensionList(
                                ext=[
                                    CtOfficeArtExtension(
                                        any_element=[
                                            AnyElement(
                                                qname='{http://schemas.microsoft.com/office/drawing/2014/main}creationId',
                                                text='',
                                                attributes={
                                                    'id': '{F1EE098E-299C-43FE-B033-9B1F146FB781}',
                                                }
                                            ),
                                        ],
                                        uri='{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}'
                                    ),
                                ]
                            ),
                            id=9,
                            name='Slide Number Placeholder 8'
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
                                            smt_clean=False
                                        ),
                                        t='‹#›',
                                        id='{5B1EAC8D-24BE-4C81-8BF2-AFD089CC320E}',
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
        ),
        ext_lst=CtExtensionList2(
            ext=[
                CtExtension2(
                    any_element=[
                        AnyElement(
                            qname='{http://schemas.microsoft.com/office/powerpoint/2010/main}creationId',
                            text='',
                            attributes={
                                'val': '3824967828',
                            }
                        ),
                    ],
                    uri='{BB962C8B-B14F-4D97-AF65-F5344CB8AC3E}'
                ),
            ]
        ),
        name='Comparison'
    ),
    clr_map_ovr=CtColorMappingOverride(
        master_clr_mapping_or_override_clr_mapping=CtEmptyElement(

        )
    ),
    type_value=StSlideLayoutType.TWO_TX_TWO_OBJ,
    preserve=True
)
