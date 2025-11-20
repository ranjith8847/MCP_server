# http

from fastapi import FastAPI


app = FastAPI(title = "Calculator API")

@app.post("/multiply")
def multiply(a: float, b: float) -> float:
    """ Multiply two numbers 
    
    args: a (float): The first number.
        | b (float): The second number.

    returns: float: The product of the two numbers.

    """

    result = a * b
    return {"result": result}

@app.post("/add")
def add_numbers(x: float, y: float) -> float:
    """ Add two numbers 
    
    args: x (float): The first number.
        | y (float): The second number.

    returns: float: The sum of the two numbers.

    """

    result = x + y
    return {"result": result}

@app.post("/subtract")
def subtract(minuend: float, subtrahend: float) -> float:
    """ Subtract two numbers 
    
    args: minuend (float): The number from which another number is to be subtracted.
        | subtrahend (float): The number to be subtracted.

    returns: float: The difference of the two numbers.

    """

    result = minuend - subtrahend
    return {"result": result}

@app.post("/divide")
def divide(dividend: float, divisor: float) -> float:
    """ Divide two numbers 
    
    args: dividend (float): The number to be divided.
        | divisor (float): The number to divide by.

    returns: float: The quotient of the two numbers.

    """

    if divisor == 0:
        return {"error": "Divisor cannot be zero."}
    result = dividend / divisor
    return {"result": result}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)