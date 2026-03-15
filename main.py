from fastmcp import FastMCP
import random
import json


mcp = FastMCP("Simple Calculator", " A SIMPLE CALCULATOR SERVER")

@mcp.tool
def add(a: int, b: int) -> int:
    """ADD TOW NUMBERS
    
    Args:
        a: First number
        b: Second number

    Returns:
        the sum of a and b
    
    
    """

    return a + b


@mcp.tool

def random_number(min_val : int = 1, max_val : int = 100) -> int:

    """ generate a random number between min_val and max_val"""

    return random.randint(min_val, max_val)


@mcp.resource("resource://info/server")
def server_info() -> str:
        """ return some information about the server"""

        info = {
            "name": "Simple Calculator Server",
            "version": "1.0",
            "description": "A simple calculator server that can perform basic arithmetic operations and generate random numbers."
        }
        return json.dumps(info, indent=4)

if __name__ == "__main__":
        mcp.run(transport='http', host = "0.0.0.0",port= 8000)  