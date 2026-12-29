from ooxml.models.ct_anchor_client_data import CtAnchorClientData
from ooxml.models.ct_blip import CtBlip
from ooxml.models.ct_blip import CtBlipFillProperties
from ooxml.models.ct_duotone_effect import CtDuotoneEffect
from ooxml.models.ct_font_reference import CtFontReference
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_graphical_object_data import CtGraphicalObjectData
from ooxml.models.ct_graphical_object_frame_1 import CtGraphicalObjectFrame1
from ooxml.models.ct_graphical_object_frame_non_visual_1 import CtGraphicalObjectFrameNonVisual1
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_marker_3 import CtMarker3
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_graphic_frame_properties import CtNonVisualGraphicFrameProperties
from ooxml.models.ct_non_visual_picture_properties import CtNonVisualPictureProperties
from ooxml.models.ct_office_art_extension import CtOfficeArtExtension
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_picture_3 import CtPicture3
from ooxml.models.ct_picture_locking import CtPictureLocking
from ooxml.models.ct_picture_non_visual_3 import CtPictureNonVisual3
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_preset_color import CtPresetColor
from ooxml.models.ct_preset_geometry2_d import CtPresetGeometry2D
from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_relative_rect import CtRelativeRect
from ooxml.models.ct_sc_rgb_color import CtScRgbColor
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_shape_4 import CtShape4
from ooxml.models.ct_shape_non_visual_2 import CtShapeNonVisual2
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_shape_style import CtShapeStyle
from ooxml.models.ct_solid_color_fill_properties import CtSolidColorFillProperties
from ooxml.models.ct_stretch_info_properties import CtStretchInfoProperties
from ooxml.models.ct_style_matrix_reference import CtStyleMatrixReference
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_text_paragraph_properties import CtTextParagraphProperties
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.ct_two_cell_anchor import CtTwoCellAnchor
from ooxml.models.graphic import Graphic
from ooxml.models.rel_ids import RelIds
from ooxml.models.st_compound_line import StCompoundLine
from ooxml.models.st_edit_as_1 import StEditAs1
from ooxml.models.st_font_collection_index import StFontCollectionIndex
from ooxml.models.st_preset_color_val import StPresetColorVal
from ooxml.models.st_scheme_color_val import StSchemeColorVal
from ooxml.models.st_shape_type import StShapeType
from ooxml.models.st_text_align_type import StTextAlignType
from ooxml.models.st_text_anchoring_type import StTextAnchoringType
from ooxml.models.st_text_horz_overflow_type import StTextHorzOverflowType
from ooxml.models.st_text_vert_overflow_type import StTextVertOverflowType
from ooxml.models.st_text_wrapping_type import StTextWrappingType
from ooxml.models.ws_dr import WsDr
from xsdata.formats.dataclass.models.generics import AnyElement


obj = WsDr(
    two_cell_anchor_or_one_cell_anchor_or_absolute_anchor=[
        CtTwoCellAnchor(
            from_value=CtMarker3(
                col=11,
                col_off=47625,
                row=12,
                row_off=157162
            ),
            to=CtMarker3(
                col=18,
                col_off=352425,
                row=27,
                row_off=42862
            ),
            choice=CtGraphicalObjectFrame1(
                nv_graphic_frame_pr=CtGraphicalObjectFrameNonVisual1(
                    c_nv_pr=CtNonVisualDrawingProps(
                        id=2,
                        name='Diagram 1'
                    ),
                    c_nv_graphic_frame_pr=CtNonVisualGraphicFrameProperties(

                    )
                ),
                xfrm=CtTransform2D(
                    off=CtPoint2D(
                        x=0,
                        y=0
                    ),
                    ext=CtPositiveSize2D(
                        cx=0,
                        cy=0
                    )
                ),
                graphic=Graphic(
                    graphic_data=CtGraphicalObjectData(
                        any_element=[
                            RelIds(
                                dm='rId1',
                                lo='rId2',
                                qs='rId3',
                                cs='rId4'
                            ),
                        ],
                        uri='http://schemas.openxmlformats.org/drawingml/2006/diagram'
                    )
                ),
                macro=''
            ),
            client_data=CtAnchorClientData(

            )
        ),
        CtTwoCellAnchor(
            from_value=CtMarker3(
                col=3,
                col_off=523875,
                row=5,
                row_off=171450
            ),
            to=CtMarker3(
                col=6,
                col_off=57150,
                row=11,
                row_off=142875
            ),
            choice=CtShape4(
                nv_sp_pr=CtShapeNonVisual2(
                    c_nv_pr=CtNonVisualDrawingProps(
                        id=3,
                        name='Rectangle 2'
                    ),
                    c_nv_sp_pr=CtNonVisualDrawingShapeProps(

                    )
                ),
                sp_pr=CtShapeProperties(
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=2352675,
                            y=1123950
                        ),
                        ext=CtPositiveSize2D(
                            cx=1362075,
                            cy=1114425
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
                        vert_overflow=StTextVertOverflowType.CLIP,
                        horz_overflow=StTextHorzOverflowType.CLIP,
                        rtl_col=False,
                        anchor=StTextAnchoringType.T
                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            p_pr=CtTextParagraphProperties(
                                algn=StTextAlignType.L
                            ),
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US',
                                sz=1100
                            )
                        ),
                    ]
                ),
                macro='',
                textlink=''
            ),
            client_data=CtAnchorClientData(

            )
        ),
        CtTwoCellAnchor(
            from_value=CtMarker3(
                col=7,
                col_off=285750,
                row=2,
                row_off=9525
            ),
            to=CtMarker3(
                col=12,
                col_off=161925,
                row=10,
                row_off=152400
            ),
            choice=CtShape4(
                nv_sp_pr=CtShapeNonVisual2(
                    c_nv_pr=CtNonVisualDrawingProps(
                        id=4,
                        name='TextBox 3'
                    ),
                    c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                        tx_box=True
                    )
                ),
                sp_pr=CtShapeProperties(
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=4552950,
                            y=390525
                        ),
                        ext=CtPositiveSize2D(
                            cx=2924175,
                            cy=1666875
                        )
                    ),
                    cust_geom_or_prst_geom=CtPresetGeometry2D(
                        av_lst=CtGeomGuideList(

                        ),
                        prst=StShapeType.RECT
                    ),
                    choice=CtSolidColorFillProperties(
                        choice=CtSchemeColor(
                            val=StSchemeColorVal.LT1
                        )
                    ),
                    ln=CtLineProperties(
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                choice=[
                                    CtSchemeColor.Shade(
                                        val=50000
                                    ),
                                ],
                                val=StSchemeColorVal.LT1
                            )
                        ),
                        w=9525,
                        cmpd=StCompoundLine.SNG
                    )
                ),
                style=CtShapeStyle(
                    ln_ref=CtStyleMatrixReference(
                        choice=CtScRgbColor(
                            r=0,
                            g=0,
                            b=0
                        ),
                        idx=0
                    ),
                    fill_ref=CtStyleMatrixReference(
                        choice=CtScRgbColor(
                            r=0,
                            g=0,
                            b=0
                        ),
                        idx=0
                    ),
                    effect_ref=CtStyleMatrixReference(
                        choice=CtScRgbColor(
                            r=0,
                            g=0,
                            b=0
                        ),
                        idx=0
                    ),
                    font_ref=CtFontReference(
                        choice=CtSchemeColor(
                            val=StSchemeColorVal.DK1
                        ),
                        idx=StFontCollectionIndex.MINOR
                    )
                ),
                tx_body=CtTextBody(
                    body_pr=CtTextBodyProperties(
                        vert_overflow=StTextVertOverflowType.CLIP,
                        horz_overflow=StTextHorzOverflowType.CLIP,
                        wrap=StTextWrappingType.SQUARE,
                        rtl_col=False,
                        anchor=StTextAnchoringType.T
                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            r_or_br_or_fld=[
                                CtRegularTextRun(
                                    r_pr=CtTextCharacterProperties(
                                        lang='en-US',
                                        sz=1100
                                    ),
                                    t='Text box'
                                ),
                            ]
                        ),
                    ]
                ),
                macro='',
                textlink=''
            ),
            client_data=CtAnchorClientData(

            )
        ),
        CtTwoCellAnchor(
            from_value=CtMarker3(
                col=19,
                col_off=561975,
                row=3,
                row_off=95250
            ),
            to=CtMarker3(
                col=24,
                col_off=19400,
                row=30,
                row_off=86442
            ),
            choice=CtPicture3(
                nv_pic_pr=CtPictureNonVisual3(
                    c_nv_pr=CtNonVisualDrawingProps(
                        id=7,
                        name='Picture 6',
                        descr='Screen Clipping'
                    ),
                    c_nv_pic_pr=CtNonVisualPictureProperties(
                        pic_locks=CtPictureLocking(
                            no_change_aspect=True
                        )
                    )
                ),
                blip_fill=CtBlipFillProperties(
                    blip=CtBlip(
                        choice=[
                            CtDuotoneEffect(
                                choice=[
                                    CtPresetColor(
                                        val=StPresetColorVal.BLACK
                                    ),
                                    CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Tint(
                                                val=45000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=400000
                                            ),
                                        ],
                                        val=StSchemeColorVal.ACCENT2
                                    ),
                                ]
                            ),
                        ],
                        ext_lst=CtOfficeArtExtensionList(
                            ext=[
                                CtOfficeArtExtension(
                                    any_element=[
                                        AnyElement(
                                            qname='{http://schemas.microsoft.com/office/drawing/2010/main}imgProps',
                                            text='',
                                            children=[
                                                AnyElement(
                                                    qname='{http://schemas.microsoft.com/office/drawing/2010/main}imgLayer',
                                                    text='',
                                                    children=[
                                                        AnyElement(
                                                            qname='{http://schemas.microsoft.com/office/drawing/2010/main}imgEffect',
                                                            text='',
                                                            children=[
                                                                AnyElement(
                                                                    qname='{http://schemas.microsoft.com/office/drawing/2010/main}backgroundRemoval',
                                                                    text='',
                                                                    attributes={
                                                                        't': '10000',
                                                                        'b': '90000',
                                                                        'l': '10000',
                                                                        'r': '90000',
                                                                    }
                                                                ),
                                                            ]
                                                        ),
                                                        AnyElement(
                                                            qname='{http://schemas.microsoft.com/office/drawing/2010/main}imgEffect',
                                                            text='',
                                                            children=[
                                                                AnyElement(
                                                                    qname='{http://schemas.microsoft.com/office/drawing/2010/main}artisticFilmGrain',
                                                                    text=''
                                                                ),
                                                            ]
                                                        ),
                                                    ],
                                                    attributes={
                                                        '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed': 'rId7',
                                                    }
                                                ),
                                            ]
                                        ),
                                    ],
                                    uri='{BEBA8EAE-BF5A-486C-A8C5-ECC9F3942E4B}'
                                ),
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
                        embed='rId6'
                    ),
                    tile_or_stretch=CtStretchInfoProperties(
                        fill_rect=CtRelativeRect(

                        )
                    )
                ),
                sp_pr=CtShapeProperties(
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=12144375,
                            y=666750
                        ),
                        ext=CtPositiveSize2D(
                            cx=2505425,
                            cy=5134692
                        )
                    ),
                    cust_geom_or_prst_geom=CtPresetGeometry2D(
                        av_lst=CtGeomGuideList(

                        ),
                        prst=StShapeType.RECT
                    )
                )
            ),
            client_data=CtAnchorClientData(

            ),
            edit_as=StEditAs1.ONE_CELL
        ),
    ]
)
