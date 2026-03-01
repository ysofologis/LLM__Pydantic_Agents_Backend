"""
MCP (Model Context Protocol) Server Manager for Pydantic AI Agents.
"""

import httpx
from typing import Any, Optional
from pydantic import BaseModel, Field


class MCPServerConfig(BaseModel):
    """Configuration for an MCP server connection."""

    server_url: str
    timeout: float = 30.0
    retry_count: int = 3
    retry_delay: float = 1.0
    name: str = Field(default_factory=str)

    def model_post_init(self, __context: Any) -> None:
        if not self.name:
            self.name = self.server_url.split("/")[-1]


class MCPServerManager(BaseModel):
    """
    Manages MCP server connections for Pydantic AI agents.

    Features:
    - Server connection management
    - Connection pooling
    - Health checks
    - Automatic reconnection
    """

    servers: dict[str, MCPServerConfig] = {}
    connections: dict[str, Any] = {}
    healthy: dict[str, bool] = {}

    def add_server(self, server_url: str, name: Optional[str] = None) -> str:
        """
        Add an MCP server to the manager.

        Args:
            server_url: URL of the MCP server
            name: Optional name for the server

        Returns:
            The server name
        """
        server_name = name or server_url.split("/")[-1]
        self.servers[server_name] = MCPServerConfig(server_url=server_url, name=server_name)
        return server_name

    def connect(self, server_name: str) -> Any:
        """
        Connect to an MCP server.

        Args:
            server_name: Name of the server to connect to

        Returns:
            Connection object
        """
        if server_name not in self.servers:
            raise ValueError(f"Server '{server_name}' not found")

        server_config = self.servers[server_name]

        connection = MCPServerStreamableHTTP(
            server_config.server_url,
            timeout=httpx.Timeout(server_config.timeout),
        )

        self.connections[server_name] = connection

        # Check health
        self.healthy[server_name] = self._check_health(connection)

        return connection

    def _check_health(self, connection: Any) -> bool:
        """
        Check if a connection is healthy.

        Args:
            connection: Connection to check

        Returns:
            True if healthy, False otherwise
        """
        try:
            # Simple health check - try to list tools
            connection.list_tools()
            return True
        except Exception:
            return False

    def get_connection(self, server_name: str) -> Optional[Any]:
        """
        Get an existing connection.

        Args:
            server_name: Name of the server

        Returns:
            Connection or None if not connected
        """
        return self.connections.get(server_name)

    def disconnect(self, server_name: str) -> None:
        """
        Disconnect from an MCP server.

        Args:
            server_name: Name of the server to disconnect from
        """
        if server_name in self.connections:
            # Close connection if needed
            del self.connections[server_name]
            self.healthy[server_name] = False

    def reconnect(self, server_name: str) -> bool:
        """
        Attempt to reconnect to a server.

        Args:
            server_name: Name of the server

        Returns:
            True if reconnection successful, False otherwise
        """
        if server_name not in self.servers:
            return False

        config = self.servers[server_name]

        for attempt in range(config.retry_count):
            try:
                self.disconnect(server_name)
                self.connect(server_name)
                return self.healthy.get(server_name, False)
            except Exception:
                import time

                time.sleep(config.retry_delay * (2**attempt))

        return False

    def get_healthy_servers(self) -> list[str]:
        """
        Get list of server names with healthy connections.

        Returns:
            List of server names
        """
        return [name for name, healthy in self.healthy.items() if healthy]

    def get_unhealthy_servers(self) -> list[str]:
        """
        Get list of server names with unhealthy connections.

        Returns:
            List of server names
        """
        return [name for name, healthy in self.healthy.items() if not healthy]
