#libraries

from fastmcp import FastMCP 

mcp = FastMCP(name = "Calculator")


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """ Multiply two numbers 
    
    args: a (float): The first number.
        | b (float): The second number.

    returns: float: The product of the two numbers.

    """

    return a*b

@mcp.tool(
    name = "add",
    description = "Add two numbers.",
    tags = {"math", "arithmetic"}
)
def add_numbers(x: float, y: float) -> float:
    """ Add two numbers 
    
    args: x (float): The first number.
        | y (float): The second number.

    returns: float: The sum of the two numbers.

    """

    return x + y

@mcp.tool()
def divide(dividend: float, divisor: float) -> float:
    """ Divide two numbers 
    
    args: dividend (float): The number to be divided.
        | divisor (float): The number to divide by.

    returns: float: The quotient of the two numbers.

    """

    if divisor == 0:
        raise ValueError("Divisor cannot be zero.")
    return dividend / divisor

if __name__ == "__main__":
    mcp.run() #STDIO by default