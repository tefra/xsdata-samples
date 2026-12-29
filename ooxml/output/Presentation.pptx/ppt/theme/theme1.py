from ooxml.models.ct_background_fill_style_list import CtBackgroundFillStyleList
from ooxml.models.ct_base_styles import CtBaseStyles
from ooxml.models.ct_blip import CtBlip
from ooxml.models.ct_blip import CtBlipFillProperties
from ooxml.models.ct_color_1 import CtColor1
from ooxml.models.ct_color_scheme import CtColorScheme
from ooxml.models.ct_color_scheme_list import CtColorSchemeList
from ooxml.models.ct_duotone_effect import CtDuotoneEffect
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_effect_style_item import CtEffectStyleItem
from ooxml.models.ct_effect_style_list import CtEffectStyleList
from ooxml.models.ct_fill_style_list import CtFillStyleList
from ooxml.models.ct_font_collection import CtFontCollection
from ooxml.models.ct_font_scheme_1 import CtFontScheme1
from ooxml.models.ct_gradient_fill_properties import CtGradientFillProperties
from ooxml.models.ct_gradient_stop_1 import CtGradientStop1
from ooxml.models.ct_gradient_stop_list import CtGradientStopList
from ooxml.models.ct_inner_shadow_effect import CtInnerShadowEffect
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_line_style_list import CtLineStyleList
from ooxml.models.ct_linear_shade_properties import CtLinearShadeProperties
from ooxml.models.ct_object_style_defaults import CtObjectStyleDefaults
from ooxml.models.ct_office_art_extension import CtOfficeArtExtension
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_outer_shadow_effect import CtOuterShadowEffect
from ooxml.models.ct_preset_line_dash_properties import CtPresetLineDashProperties
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_solid_color_fill_properties import CtSolidColorFillProperties
from ooxml.models.ct_srgb_color import CtSrgbColor
from ooxml.models.ct_stretch_info_properties import CtStretchInfoProperties
from ooxml.models.ct_style_matrix import CtStyleMatrix
from ooxml.models.ct_supplemental_font import CtSupplementalFont
from ooxml.models.ct_system_color import CtSystemColor
from ooxml.models.ct_text_font import CtTextFont
from ooxml.models.ct_tile_info_properties import CtTileInfoProperties
from ooxml.models.st_compound_line import StCompoundLine
from ooxml.models.st_line_cap import StLineCap
from ooxml.models.st_pen_alignment import StPenAlignment
from ooxml.models.st_preset_line_dash_val import StPresetLineDashVal
from ooxml.models.st_rect_alignment import StRectAlignment
from ooxml.models.st_scheme_color_val import StSchemeColorVal
from ooxml.models.st_system_color_val import StSystemColorVal
from ooxml.models.theme import Theme
from xsdata.formats.dataclass.models.generics import AnyElement


obj = Theme(
    theme_elements=CtBaseStyles(
        clr_scheme=CtColorScheme(
            dk1=CtColor1(
                choice=CtSystemColor(
                    val=StSystemColorVal.WINDOW_TEXT,
                    last_clr=b'\x00\x00\x00'
                )
            ),
            lt1=CtColor1(
                choice=CtSystemColor(
                    val=StSystemColorVal.WINDOW,
                    last_clr=b'\xff\xff\xff'
                )
            ),
            dk2=CtColor1(
                choice=CtSrgbColor(
                    val=b'!!!'
                )
            ),
            lt2=CtColor1(
                choice=CtSrgbColor(
                    val=b'\xda\xda\xda'
                )
            ),
            accent1=CtColor1(
                choice=CtSrgbColor(
                    val=b'\x83\x99*'
                )
            ),
            accent2=CtColor1(
                choice=CtSrgbColor(
                    val=b'<\x97p'
                )
            ),
            accent3=CtColor1(
                choice=CtSrgbColor(
                    val=b'Dp\x9d'
                )
            ),
            accent4=CtColor1(
                choice=CtSrgbColor(
                    val=b'\xa2<3'
                )
            ),
            accent5=CtColor1(
                choice=CtSrgbColor(
                    val=b'\xd9x('
                )
            ),
            accent6=CtColor1(
                choice=CtSrgbColor(
                    val=b'\xde\xb3@'
                )
            ),
            hlink=CtColor1(
                choice=CtSrgbColor(
                    val=b'\xa8\xbfM'
                )
            ),
            fol_hlink=CtColor1(
                choice=CtSrgbColor(
                    val=b'\xb4\xca\x80'
                )
            ),
            name='Organic'
        ),
        font_scheme=CtFontScheme1(
            major_font=CtFontCollection(
                latin=CtTextFont(
                    typeface='Garamond',
                    panose=b'\x02\x02\x04\x04\x03\x03\x01\x01\x08\x03'
                ),
                ea=CtTextFont(
                    typeface=''
                ),
                cs=CtTextFont(
                    typeface=''
                ),
                font=[
                    CtSupplementalFont(
                        script='Jpan',
                        typeface='ＭＳ Ｐゴシック'
                    ),
                    CtSupplementalFont(
                        script='Hang',
                        typeface='돋움'
                    ),
                    CtSupplementalFont(
                        script='Hans',
                        typeface='方正舒体'
                    ),
                    CtSupplementalFont(
                        script='Hant',
                        typeface='微軟正黑體'
                    ),
                    CtSupplementalFont(
                        script='Arab',
                        typeface='Arial'
                    ),
                    CtSupplementalFont(
                        script='Hebr',
                        typeface='Arial'
                    ),
                    CtSupplementalFont(
                        script='Thai',
                        typeface='Cordia New'
                    ),
                    CtSupplementalFont(
                        script='Ethi',
                        typeface='Nyala'
                    ),
                    CtSupplementalFont(
                        script='Beng',
                        typeface='Vrinda'
                    ),
                    CtSupplementalFont(
                        script='Gujr',
                        typeface='Shruti'
                    ),
                    CtSupplementalFont(
                        script='Khmr',
                        typeface='DaunPenh'
                    ),
                    CtSupplementalFont(
                        script='Knda',
                        typeface='Tunga'
                    ),
                    CtSupplementalFont(
                        script='Guru',
                        typeface='Raavi'
                    ),
                    CtSupplementalFont(
                        script='Cans',
                        typeface='Euphemia'
                    ),
                    CtSupplementalFont(
                        script='Cher',
                        typeface='Plantagenet Cherokee'
                    ),
                    CtSupplementalFont(
                        script='Yiii',
                        typeface='Microsoft Yi Baiti'
                    ),
                    CtSupplementalFont(
                        script='Tibt',
                        typeface='Microsoft Himalaya'
                    ),
                    CtSupplementalFont(
                        script='Thaa',
                        typeface='MV Boli'
                    ),
                    CtSupplementalFont(
                        script='Deva',
                        typeface='Mangal'
                    ),
                    CtSupplementalFont(
                        script='Telu',
                        typeface='Gautami'
                    ),
                    CtSupplementalFont(
                        script='Taml',
                        typeface='Latha'
                    ),
                    CtSupplementalFont(
                        script='Syrc',
                        typeface='Estrangelo Edessa'
                    ),
                    CtSupplementalFont(
                        script='Orya',
                        typeface='Kalinga'
                    ),
                    CtSupplementalFont(
                        script='Mlym',
                        typeface='Kartika'
                    ),
                    CtSupplementalFont(
                        script='Laoo',
                        typeface='DokChampa'
                    ),
                    CtSupplementalFont(
                        script='Sinh',
                        typeface='Iskoola Pota'
                    ),
                    CtSupplementalFont(
                        script='Mong',
                        typeface='Mongolian Baiti'
                    ),
                    CtSupplementalFont(
                        script='Viet',
                        typeface='Arial'
                    ),
                    CtSupplementalFont(
                        script='Uigh',
                        typeface='Microsoft Uighur'
                    ),
                    CtSupplementalFont(
                        script='Geor',
                        typeface='Sylfaen'
                    ),
                ]
            ),
            minor_font=CtFontCollection(
                latin=CtTextFont(
                    typeface='Garamond',
                    panose=b'\x02\x02\x04\x04\x03\x03\x01\x01\x08\x03'
                ),
                ea=CtTextFont(
                    typeface=''
                ),
                cs=CtTextFont(
                    typeface=''
                ),
                font=[
                    CtSupplementalFont(
                        script='Jpan',
                        typeface='ＭＳ Ｐ明朝'
                    ),
                    CtSupplementalFont(
                        script='Hang',
                        typeface='바탕'
                    ),
                    CtSupplementalFont(
                        script='Hans',
                        typeface='方正舒体'
                    ),
                    CtSupplementalFont(
                        script='Hant',
                        typeface='新細明體'
                    ),
                    CtSupplementalFont(
                        script='Arab',
                        typeface='Times New Roman'
                    ),
                    CtSupplementalFont(
                        script='Hebr',
                        typeface='Times New Roman'
                    ),
                    CtSupplementalFont(
                        script='Thai',
                        typeface='Angsana New'
                    ),
                    CtSupplementalFont(
                        script='Ethi',
                        typeface='Nyala'
                    ),
                    CtSupplementalFont(
                        script='Beng',
                        typeface='Vrinda'
                    ),
                    CtSupplementalFont(
                        script='Gujr',
                        typeface='Shruti'
                    ),
                    CtSupplementalFont(
                        script='Khmr',
                        typeface='MoolBoran'
                    ),
                    CtSupplementalFont(
                        script='Knda',
                        typeface='Tunga'
                    ),
                    CtSupplementalFont(
                        script='Guru',
                        typeface='Raavi'
                    ),
                    CtSupplementalFont(
                        script='Cans',
                        typeface='Euphemia'
                    ),
                    CtSupplementalFont(
                        script='Cher',
                        typeface='Plantagenet Cherokee'
                    ),
                    CtSupplementalFont(
                        script='Yiii',
                        typeface='Microsoft Yi Baiti'
                    ),
                    CtSupplementalFont(
                        script='Tibt',
                        typeface='Microsoft Himalaya'
                    ),
                    CtSupplementalFont(
                        script='Thaa',
                        typeface='MV Boli'
                    ),
                    CtSupplementalFont(
                        script='Deva',
                        typeface='Mangal'
                    ),
                    CtSupplementalFont(
                        script='Telu',
                        typeface='Gautami'
                    ),
                    CtSupplementalFont(
                        script='Taml',
                        typeface='Latha'
                    ),
                    CtSupplementalFont(
                        script='Syrc',
                        typeface='Estrangelo Edessa'
                    ),
                    CtSupplementalFont(
                        script='Orya',
                        typeface='Kalinga'
                    ),
                    CtSupplementalFont(
                        script='Mlym',
                        typeface='Kartika'
                    ),
                    CtSupplementalFont(
                        script='Laoo',
                        typeface='DokChampa'
                    ),
                    CtSupplementalFont(
                        script='Sinh',
                        typeface='Iskoola Pota'
                    ),
                    CtSupplementalFont(
                        script='Mong',
                        typeface='Mongolian Baiti'
                    ),
                    CtSupplementalFont(
                        script='Viet',
                        typeface='Times New Roman'
                    ),
                    CtSupplementalFont(
                        script='Uigh',
                        typeface='Microsoft Uighur'
                    ),
                    CtSupplementalFont(
                        script='Geor',
                        typeface='Sylfaen'
                    ),
                ]
            ),
            name='Organic'
        ),
        fmt_scheme=CtStyleMatrix(
            fill_style_lst=CtFillStyleList(
                choice=[
                    CtSolidColorFillProperties(
                        choice=CtSchemeColor(
                            val=StSchemeColorVal.PH_CLR
                        )
                    ),
                    CtGradientFillProperties(
                        gs_lst=CtGradientStopList(
                            gs=[
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Tint(
                                                val=60000
                                            ),
                                            CtSchemeColor.LumMod(
                                                val=110000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=0
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Tint(
                                                val=82000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=100000
                                ),
                            ]
                        ),
                        lin_or_path=CtLinearShadeProperties(
                            ang=5400000,
                            scaled=False
                        ),
                        rot_with_shape=True
                    ),
                    CtBlipFillProperties(
                        blip=CtBlip(
                            choice=[
                                CtDuotoneEffect(
                                    choice=[
                                        CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Shade(
                                                    val=74000
                                                ),
                                                CtSchemeColor.SatMod(
                                                    val=130000
                                                ),
                                                CtSchemeColor.LumMod(
                                                    val=90000
                                                ),
                                            ],
                                            val=StSchemeColorVal.PH_CLR
                                        ),
                                        CtSchemeColor(
                                            choice=[
                                                CtSchemeColor.Tint(
                                                    val=94000
                                                ),
                                                CtSchemeColor.SatMod(
                                                    val=120000
                                                ),
                                                CtSchemeColor.LumMod(
                                                    val=104000
                                                ),
                                            ],
                                            val=StSchemeColorVal.PH_CLR
                                        ),
                                    ]
                                ),
                            ],
                            embed='rId1'
                        ),
                        tile_or_stretch=CtTileInfoProperties(
                            tx=0,
                            ty=0,
                            sx=100000,
                            sy=100000,
                            algn=StRectAlignment.TL
                        )
                    ),
                ]
            ),
            ln_style_lst=CtLineStyleList(
                ln=[
                    CtLineProperties(
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.PH_CLR
                            )
                        ),
                        prst_dash_or_cust_dash=CtPresetLineDashProperties(
                            val=StPresetLineDashVal.SOLID
                        ),
                        w=9525,
                        cap=StLineCap.FLAT,
                        cmpd=StCompoundLine.SNG,
                        algn=StPenAlignment.CTR
                    ),
                    CtLineProperties(
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.PH_CLR
                            )
                        ),
                        prst_dash_or_cust_dash=CtPresetLineDashProperties(
                            val=StPresetLineDashVal.SOLID
                        ),
                        w=15875,
                        cap=StLineCap.FLAT,
                        cmpd=StCompoundLine.SNG,
                        algn=StPenAlignment.CTR
                    ),
                    CtLineProperties(
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.PH_CLR
                            )
                        ),
                        prst_dash_or_cust_dash=CtPresetLineDashProperties(
                            val=StPresetLineDashVal.SOLID
                        ),
                        w=25400,
                        cap=StLineCap.FLAT,
                        cmpd=StCompoundLine.SNG,
                        algn=StPenAlignment.CTR
                    ),
                ]
            ),
            effect_style_lst=CtEffectStyleList(
                effect_style=[
                    CtEffectStyleItem(
                        effect_lst_or_effect_dag=CtEffectList(

                        )
                    ),
                    CtEffectStyleItem(
                        effect_lst_or_effect_dag=CtEffectList(
                            inner_shdw=CtInnerShadowEffect(
                                choice=CtSrgbColor(
                                    choice=[
                                        CtSrgbColor.Alpha(
                                            val=45000
                                        ),
                                    ],
                                    val=b'\x00\x00\x00'
                                ),
                                blur_rad=25400,
                                dist=12700,
                                dir=13500000
                            )
                        )
                    ),
                    CtEffectStyleItem(
                        effect_lst_or_effect_dag=CtEffectList(
                            outer_shdw=CtOuterShadowEffect(
                                choice=CtSrgbColor(
                                    choice=[
                                        CtSrgbColor.Alpha(
                                            val=60000
                                        ),
                                    ],
                                    val=b'\x00\x00\x00'
                                ),
                                blur_rad=38100,
                                dist=25400,
                                dir=5400000,
                                rot_with_shape=False
                            )
                        )
                    ),
                ]
            ),
            bg_fill_style_lst=CtBackgroundFillStyleList(
                choice=[
                    CtSolidColorFillProperties(
                        choice=CtSchemeColor(
                            val=StSchemeColorVal.PH_CLR
                        )
                    ),
                    CtGradientFillProperties(
                        gs_lst=CtGradientStopList(
                            gs=[
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Tint(
                                                val=90000
                                            ),
                                            CtSchemeColor.LumMod(
                                                val=110000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=0
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Shade(
                                                val=88000
                                            ),
                                            CtSchemeColor.LumMod(
                                                val=98000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=100000
                                ),
                            ]
                        ),
                        lin_or_path=CtLinearShadeProperties(
                            ang=5400000,
                            scaled=False
                        ),
                        rot_with_shape=True
                    ),
                    CtBlipFillProperties(
                        blip=CtBlip(
                            embed='rId2'
                        ),
                        tile_or_stretch=CtStretchInfoProperties(

                        )
                    ),
                ]
            ),
            name='Organic'
        )
    ),
    object_defaults=CtObjectStyleDefaults(

    ),
    extra_clr_scheme_lst=CtColorSchemeList(

    ),
    ext_lst=CtOfficeArtExtensionList(
        ext=[
            CtOfficeArtExtension(
                any_element=[
                    AnyElement(
                        qname='{http://schemas.microsoft.com/office/thememl/2012/main}themeFamily',
                        text='',
                        attributes={
                            'name': 'Organic',
                            'id': '{28CDC826-8792-45C0-861B-85EB3ADEDA33}',
                            'vid': '{7DAC20F1-423D-49E2-BD0B-50532748BAD0}',
                        }
                    ),
                ],
                uri='{05A4C25C-085E-4340-85A3-A5531E510DB2}'
            ),
        ]
    ),
    name='Organic'
)
