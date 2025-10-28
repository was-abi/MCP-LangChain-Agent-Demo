# MCP LangChain Agent Demo

A demonstration project showcasing how to build AI agents using LangChain, LangGraph, and Model Context Protocol (MCP) servers for tool integration.

## Features

- **Multi-Server MCP Client**: Connects to multiple MCP servers simultaneously
- **Math Server**: Local Python-based MCP server providing mathematical operations (add, multiply)
- **Weather Server**: HTTP-based MCP server for weather information
- **AI Agent Integration**: Uses LangChain and LangGraph to create intelligent agents
- **OpenRouter AI**: Integration with OpenRouter API for LLM services

## Project Structure

```
mcpdemolangchain/
├── client.py              # Main client application
├── mathserver.py          # Math MCP server (FastMCP)
├── weather.py             # Weather MCP server setup
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
├── .python-version        # Python version specification
└── README.md              # This file
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd mcpdemolangchain
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env  # If you have an example file
# Edit .env and add your OpenRouter API key
```

## Usage

### Running the Math Server
```bash
python mathserver.py
```

### Running the Weather Server
```bash
# Start the weather server (implementation depends on weather.py)
python weather.py
```

### Running the Client Application
```bash
python client.py
```

## Dependencies

- **langchain-openai**: OpenAI integration for LangChain
- **python-dotenv**: Environment variable management
- **langchain-mcp-adapters**: MCP adapters for LangChain
- **fastmcp**: Fast MCP server implementation
- **mcp**: Model Context Protocol library
- **langgraph**: Graph-based agent framework
- **langchain**: Core LangChain library

## Key Components

### Math Server (`mathserver.py`)
- Built with FastMCP
- Provides `add` and `multiply` tools
- Uses stdio transport for communication

### Client Application (`client.py`)
- Uses `MultiServerMCPClient` to connect to multiple MCP servers
- Integrates with OpenRouter AI for LLM services
- Creates intelligent agents using LangChain/LangGraph
- Demonstrates tool invocation and response handling

## Configuration

The project uses environment variables for configuration:
- `OPENROUTER_API_KEY`: Your OpenRouter API key for LLM services

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- LangChain for the powerful agent framework
- LangGraph for graph-based agent orchestration
- Model Context Protocol (MCP) for standardized tool integration
- OpenRouter for providing accessible LLM services
