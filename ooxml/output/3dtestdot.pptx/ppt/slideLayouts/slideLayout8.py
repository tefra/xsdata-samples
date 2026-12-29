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
                                                    'id': '{4AE75CD4-9204-4F30-AC4B-DFE03CE4B385}',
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
                                y=457200
                            ),
                            ext=CtPositiveSize2D(
                                cx=3932237,
                                cy=1600200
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
                                    sz=3200
                                )
                            )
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
                                                    'id': '{058B18D0-B9BF-4318-B22D-282A32C07C7D}',
                                                }
                                            ),
                                        ],
                                        uri='{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}'
                                    ),
                                ]
                            ),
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
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=5183188,
                                y=987425
                            ),
                            ext=CtPositiveSize2D(
                                cx=6172200,
                                cy=4873625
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
                                                    'id': '{361E3DD5-7DAD-4674-BE9E-5DEBE89FDF41}',
                                                }
                                            ),
                                        ],
                                        uri='{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}'
                                    ),
                                ]
                            ),
                            id=4,
                            name='Text Placeholder 3'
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
                                x=839788,
                                y=2057400
                            ),
                            ext=CtPositiveSize2D(
                                cx=3932237,
                                cy=3811588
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
                                    sz=1600
                                ),
                                mar_l=0,
                                indent=0
                            ),
                            lvl2p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1400
                                ),
                                mar_l=457200,
                                indent=0
                            ),
                            lvl3p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1200
                                ),
                                mar_l=914400,
                                indent=0
                            ),
                            lvl4p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1000
                                ),
                                mar_l=1371600,
                                indent=0
                            ),
                            lvl5p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1000
                                ),
                                mar_l=1828800,
                                indent=0
                            ),
                            lvl6p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1000
                                ),
                                mar_l=2286000,
                                indent=0
                            ),
                            lvl7p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1000
                                ),
                                mar_l=2743200,
                                indent=0
                            ),
                            lvl8p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1000
                                ),
                                mar_l=3200400,
                                indent=0
                            ),
                            lvl9p_pr=CtTextParagraphProperties(
                                choice=CtTextNoBullet(

                                ),
                                def_rpr=CtTextCharacterProperties(
                                    sz=1000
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
                                                    'id': '{8E1B5BC0-2205-410A-A1C1-A99DF32F2944}',
                                                }
                                            ),
                                        ],
                                        uri='{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}'
                                    ),
                                ]
                            ),
                            id=5,
                            name='Date Placeholder 4'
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
                                                    'id': '{A2AA1423-48D9-4835-9621-D7DF32B13DAB}',
                                                }
                                            ),
                                        ],
                                        uri='{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}'
                                    ),
                                ]
                            ),
                            id=6,
                            name='Footer Placeholder 5'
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
                                                    'id': '{A3F89879-65E3-404D-8263-E2B16DC7EBE4}',
                                                }
                                            ),
                                        ],
                                        uri='{FF2B5EF4-FFF2-40B4-BE49-F238E27FC236}'
                                    ),
                                ]
                            ),
                            id=7,
                            name='Slide Number Placeholder 6'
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
                                'val': '1162329657',
                            }
                        ),
                    ],
                    uri='{BB962C8B-B14F-4D97-AF65-F5344CB8AC3E}'
                ),
            ]
        ),
        name='Content with Caption'
    ),
    clr_map_ovr=CtColorMappingOverride(
        master_clr_mapping_or_override_clr_mapping=CtEmptyElement(

        )
    ),
    type_value=StSlideLayoutType.OBJ_TX,
    preserve=True
)
