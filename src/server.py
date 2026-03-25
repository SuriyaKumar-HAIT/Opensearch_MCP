from fastmcp import FastMCP
from opensearchpy import OpenSearch
from typing import Any
import os

# Initialize FastMCP
mcp = FastMCP("OpenSearch MCP")

# OpenSearch Configuration
OPENSEARCH_NODE = os.environ.get("OPENSEARCH_NODE", "http://localhost:9200")
client = OpenSearch(
    hosts=[OPENSEARCH_NODE],
    http_compress=True,
    use_ssl=False,
    verify_certs=False,
    ssl_assert_hostname=False,
    ssl_show_warn=False
)

@mcp.tool()
def search_indices(
    index: str,
    q: str = None,
    body: dict[str, Any] = None,
    size: int = 10,
    from_: int = 0,
) -> dict[str, Any]:
    """
    Search within indices using OpenSearch DSL (body) or query string (q).
    """
    try:
        response = client.search(
            index=index,
            q=q,
            body=body,
            size=size,
            from_=from_
        )
        return {
            "ok": True,
            "data": response.get("hits", {}),
        }
    except Exception as e:
        return {"ok": False, "error": str(e)}

@mcp.tool()
def list_indices() -> dict[str, Any]:
    """
    List all available indices in the cluster.
    """
    try:
        response = client.cat.indices(format="json")
        return {
            "ok": True,
            "data": response,
        }
    except Exception as e:
        return {"ok": False, "error": str(e)}

@mcp.tool()
def index_document(
    index: str,
    body: dict[str, Any],
    id: str = None,
    refresh: bool = True,
) -> dict[str, Any]:
    """
    Create or update a document in an index.
    """
    try:
        response = client.index(
            index=index,
            id=id,
            body=body,
            refresh=refresh
        )
        return {
            "ok": True,
            "data": response,
        }
    except Exception as e:
        return {"ok": False, "error": str(e)}

@mcp.tool()
def delete_document(index: str, id: str) -> dict[str, Any]:
    """
    Delete a document from an index.
    """
    try:
        response = client.delete(
            index=index,
            id=id
        )
        return {
            "ok": True,
            "data": response,
        }
    except Exception as e:
        return {"ok": False, "error": str(e)}

@mcp.tool()
def cluster_health() -> dict[str, Any]:
    """
    Get the health status of the OpenSearch cluster.
    """
    try:
        response = client.cluster.health()
        return {
            "ok": True,
            "data": response,
        }
    except Exception as e:
        return {"ok": False, "error": str(e)}

@mcp.resource("opensearch://indices")
def get_indices_resource() -> dict[str, Any]:
    """List of all indices in the OpenSearch cluster"""
    return {"data": client.cat.indices(format="json")}

@mcp.resource("opensearch://cluster/health")
def get_cluster_health_resource() -> dict[str, Any]:
    """Health status of the OpenSearch cluster"""
    return {"data": client.cluster.health()}

if __name__ == "__main__":
    # For local testing via stdio
    mcp.run()
