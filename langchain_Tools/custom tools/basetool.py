from langchain.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field

# arg schema using pydantic

class multiplyiinput(BaseModel):
    a : int = Field(..., description="the first number to add")
    b : int = Field(..., description="the second number to add")

class multiplytool(BaseTool):
    name: str= "multiply"
    description: str = "multiply two numbers"

    args_schema: type[BaseModel]=multiplyiinput


    def _run(self, a: int, b: int) -> int:
        return a*b


multiply_tool=multiplytool()

result= multiply_tool.invoke({'a':3, 'b':3})



