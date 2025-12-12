I have generated the `README.md` file with the content discussed above. You can download it below and place it in the root of your repository.

````markdown:readme.md
# FastMCP Server & LangChain Client Examples

This repository demonstrates how to build and consume **Model Context Protocol (MCP)** servers using Python. It explores different transport mechanisms (HTTP and STDIO) and integrates with **LangChain** to enable LLMs to dynamically discover and use tools.

## 📂 Project Structure

```text
FastAPI_MCP_HTTP
├── fast_mcp_client_langchain.py   # LangChain client that connects to the HTTP MCP Server
├── fast_mcp_server.py             # Weather MCP Server (Exposed via HTTP/FastAPI)
├── fastapi_mcp_http.py            # Standard FastAPI implementation (Reference/Comparison)
└── Use_Case_1
    └── fastmcp_calculator.py      # Calculator MCP Server (Runs on STDIO)
````

## 🚀 Overview

This project implements three main components:

1.  **Weather MCP Server (`fast_mcp_server.py`):**

      * Built with `FastMCP`.
      * Connects to the National Weather Service (NWS) API.
      * Exposes tools: `get_alerts` and `get_forecast`.
      * Configured to run over **HTTP** (compatible with generic HTTP clients).

2.  **LangChain Client (`fast_mcp_client_langchain.py`):**

      * Connects to the Weather MCP Server.
      * Dynamically fetches the tool schema (JSON) from the server.
      * Converts MCP tools into LangChain `StructuredTool` objects.
      * Uses an OpenAI-compatible model (via SAP AI Core) to answer queries like "Get the forecast for latitude 30.0...".

3.  **Calculator MCP Server (`Use_Case_1/fastmcp_calculator.py`):**

      * Built with `FastMCP`.
      * Provides math tools: `add`, `multiply`, `divide`.
      * Configured to run over **STDIO** (Standard Input/Output), making it ideal for integration with MCP-native hosts (like Claude Desktop or IDEs).

## 🛠️ Prerequisites

  * Python 3.10+
  * An API Key/Deployment for the LLM (The code uses `gen_ai_hub` for SAP AI Core, but can be adapted for standard OpenAI).

## 📦 Installation

1.  **Clone the repository:**

    ```bash
    git clone [https://github.com/ranjith8847/MCP_server.git](https://github.com/ranjith8847/MCP_server.git)
    cd MCP_server
    ```

2.  **Install dependencies:**
    It is recommended to use a virtual environment.

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate

    pip install fastmcp fastapi uvicorn httpx langchain langchain-openai generics-ai-hub-sdk
    ```

## 🏃 Usage

### Scenario A: Weather Server (HTTP) + LangChain Client

This scenario demonstrates connecting a Python script to a running MCP server over HTTP.

**1. Start the Weather Server**
This file exposes a FastAPI/ASGI app object. Run it using `uvicorn`:

```bash
uvicorn fast_mcp_server:app --host 0.0.0.0 --port 8000
```

*The server is now listening at `http://localhost:8000`.*

**2. Configure and Run the Client**
Open `fast_mcp_client_langchain.py` and update the `BASE_URL`:

```python
# In fast_mcp_client_langchain.py
BASE_URL = "http://localhost:8000" 
```

*Note: Ensure you have your LLM credentials configured (e.g., SAP AI Core env variables).*

Run the client:

```bash
python fast_mcp_client_langchain.py
```

-----

### Scenario B: Calculator Server (STDIO)

This server runs over Standard I/O, which is the default for `FastMCP`. You can test this using the MCP Inspector or by configuring an MCP Host (like Claude Desktop).

**To run/test directly:**

```bash
python Use_Case_1/fastmcp_calculator.py
```

*(Note: This will wait for JSON-RPC messages via stdin. It will not appear to "do" anything until it receives a message).*

To inspect it with the MCP Inspector (if installed):

```bash
npx @modelcontextprotocol/inspector python Use_Case_1/fastmcp_calculator.py
```

-----

### Scenario C: Standard FastAPI (Comparison)

`fastapi_mcp_http.py` is included as a reference to show how a similar Calculator API looks using *pure* FastAPI without the MCP protocol wrapper.

```bash
uvicorn fastapi_mcp_http:app --port 8002
```

You can view the Swagger docs at `http://localhost:8002/docs`.

## 🤝 Contributing

Contributions are welcome\! Please open an issue or submit a pull request for improvements.
