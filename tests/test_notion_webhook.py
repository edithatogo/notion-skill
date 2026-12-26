from unittest.mock import Mock

from src.webhook_server import NotionWebhookHandler


def test_page_event_forwards_the_changed_properties():
    sync = Mock()
    handler = NotionWebhookHandler(sync)
    page = {"id": "page-1", "properties": {"status": "ready"}}

    result = handler.handle_webhook({"type": "page", "page": page}, {})

    assert result == {"success": True, "page_id": "page-1"}
    sync.assert_called_once_with("notion_page", "page-1", page["properties"])


def test_database_event_reads_the_database_payload():
    payload = {"type": "database", "database": {"id": "db-1"}}
    result = NotionWebhookHandler().handle_webhook(payload, {})
    assert result == {"success": True, "database_id": "db-1"}
