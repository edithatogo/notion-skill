"""
Notion Skill - Repository Reflection & Linear Integration

This package provides tools for syncing repository structure,
conductor tracks, and Linear project data to Notion databases.

Version 1.2.0 - All improvements implemented
"""

__version__ = "1.2.0"
__author__ = "Notion Integration Team"

# Core clients
# Bidirectional sync
from .bidirectional_sync import BidirectionalSync

# Conflict resolution
from .conflict_resolution import (
    Conflict,
    ConflictResolver,
    ConflictStrategy,
    ConflictType,
)

# Dependency visualization
from .dependency_visualization import DependencyGraph, generate_dependency_visualization

# Error recovery
from .error_recovery import ErrorRecoveryManager, ErrorType, RetryStrategy, with_retry

# Analysis modules
from .git_analyzer import GitAnalyzer

# Incremental sync
from .incremental_sync import ChangeSet, IncrementalSyncManager, SyncState
from .linear_client import LinearClient

# MCP server
from .mcp_server import NotionSkillMCPServer, create_mcp_server

# Multi-workspace
from .multi_workspace import WorkspaceConfig, WorkspaceManager
from .notion_client import NotionClient

# Templates
from .notion_templates import create_database_payload, get_all_templates, get_template

# Sync engine
from .sync_engine import SyncEngine

# Metrics
from .sync_metrics import MetricsCollector, SyncMetrics
from .track_parser import TrackParser

# Webhook server
from .webhook_server import (
    LinearWebhookHandler,
    NotionWebhookHandler,
    WebhookServer,
    create_webhook_server,
)

__all__ = [
    # Core clients
    "NotionClient",
    "LinearClient",
    "GitAnalyzer",
    "TrackParser",
    "SyncEngine",
    # Incremental sync
    "IncrementalSyncManager",
    "SyncState",
    "ChangeSet",
    # Bidirectional sync
    "BidirectionalSync",
    # Conflict resolution
    "ConflictResolver",
    "ConflictStrategy",
    "ConflictType",
    "Conflict",
    # Error recovery
    "ErrorRecoveryManager",
    "ErrorType",
    "RetryStrategy",
    "with_retry",
    # Templates
    "get_template",
    "get_all_templates",
    "create_database_payload",
    # Metrics
    "MetricsCollector",
    "SyncMetrics",
    # MCP server
    "NotionSkillMCPServer",
    "create_mcp_server",
    # Webhook server
    "WebhookServer",
    "create_webhook_server",
    "LinearWebhookHandler",
    "NotionWebhookHandler",
    # Dependency visualization
    "DependencyGraph",
    "generate_dependency_visualization",
    # Multi-workspace
    "WorkspaceManager",
    "WorkspaceConfig",
]
