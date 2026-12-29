from mathml.models.org.w3.pkg_1998.math.math_ml import Apply
from mathml.models.org.w3.pkg_1998.math.math_ml import Ci
from mathml.models.org.w3.pkg_1998.math.math_ml import Cn
from mathml.models.org.w3.pkg_1998.math.math_ml import Csymbol
from mathml.models.org.w3.pkg_1998.math.math_ml import List
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Selector
from mathml.models.org.w3.pkg_1998.math.math_ml import Sin


obj = Math(
    choice=[
        List(
            choice_1=[
                Apply(
                    choice=[
                        Csymbol(
                            content=[
                                'sin',
                            ]
                        ),
                        Ci(
                            content=[
                                'x',
                            ]
                        ),
                    ]
                ),
                Apply(
                    choice=[
                        Sin(

                        ),
                        Ci(
                            content=[
                                'x',
                            ]
                        ),
                    ]
                ),
                Apply(
                    choice=[
                        Selector(

                        ),
                        Ci(
                            content=[
                                'X',
                            ]
                        ),
                        Cn(
                            content=[
                                '2',
                            ]
                        ),
                    ]
                ),
                Apply(
                    choice=[
                        Csymbol(
                            content=[
                                'set',
                            ],
                            cd='set1'
                        ),
                        Ci(
                            content=[
                                'a',
                            ]
                        ),
                        Ci(
                            content=[
                                'b',
                            ]
                        ),
                        Ci(
                            content=[
                                'c',
                            ]
                        ),
                    ]
                ),
            ]
        ),
    ]
)
