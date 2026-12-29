from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import Channel


obj = Beans(
    choice=[
        Bean(
            id='idGenerator',
            choice=[
                ConstructorArg(
                    choice=Bean(
                        class_value='org.springframework.integration.core.MessageIdGenerationTests.SampleIdGenerator'
                    )
                ),
            ],
            class_value='org.mockito.Mockito',
            factory_method='spy'
        ),
        Channel(
            id='foo'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
