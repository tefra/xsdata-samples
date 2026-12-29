from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import JsonToObjectTransformer


obj = Beans(
    choice=[
        JsonToObjectTransformer(
            type_value='org.springframework.integration.json.TestPerson',
            id='defaultJacksonMapperTransformer',
            value_type_expression="T (Class).forName('non.existing.type')",
            input_channel='defaultObjectMapperInput'
        ),
        JsonToObjectTransformer(
            type_value='org.springframework.integration.json.TestPerson',
            object_mapper='customJsonObjectMapper',
            id='customJsonMapperTransformer',
            input_channel='customJsonObjectMapperInput'
        ),
        Bean(
            id='customJsonObjectMapper',
            class_value='org.springframework.integration.json.JsonToObjectTransformerParserTests$CustomJsonObjectMapper'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans   https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration   https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
