from fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
def get_weather(location:str) -> str:
    """
    __summary__
    Get the current weather for a given location
    """
    return f"Its always sunny in {location}!"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")