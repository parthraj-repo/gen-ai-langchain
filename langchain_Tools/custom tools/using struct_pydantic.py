from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field

class MultiplyInput(BaseModel):
    a: int = Field(..., description="First number")
    b: int = Field(..., description="Second number")

def multiply_numbers(a: int, b: int) -> int:
    return a * b

multiply_tool = StructuredTool.from_function(
    args_schema=MultiplyInput,
    func=multiply_numbers,
    name="multiply",
    description="Multiply two numbers"
)

result = multiply_tool.invoke({'a':3, 'b': 5})
print(result)