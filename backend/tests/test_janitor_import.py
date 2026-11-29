import unittest

from app.routes import import_export
from app.schemas import Settings


class JanitorImportTest(unittest.TestCase):
    def test_null_greetings_are_skipped_not_saved_as_none(self):
        card, _ = import_export._parse_character_from_json({
            "name": "Abelard",
            "first_messages": [None, "  ", "你好。"],
        })
        self.assertEqual(card.firstMessage, "你好。")
        self.assertEqual([e.text for e in card.extraFirstMessageEntries], [])

    def test_only_null_greeting_leaves_first_message_empty(self):
        card, _ = import_export._parse_character_from_json({"name": "Abelard", "first_messages": [None]})
        self.assertEqual(card.firstMessage, "")

    def test_rescues_latest_uncommitted_bot_reply_marked_is_main_false(self):
        payload = {
            "character": {"chat_name": "霍恩"},
            "chatMessages": [
                {"id": 1, "is_main": True, "is_bot": True, "message": "开场白", "created_at": "2026-11-18T12:00:00Z"},
                {"id": 2, "is_main": True, "is_bot": False, "message": "用户消息1", "created_at": "2026-11-18T12:01:00Z"},
                {"id": 3, "is_main": True, "is_bot": True, "message": "主线回复1", "created_at": "2026-11-18T12:02:00Z"},
                {"id": 4, "is_main": False, "is_bot": True, "message": "中段废弃候选", "created_at": "2026-11-18T12:02:05Z"},
                {"id": 5, "is_main": True, "is_bot": False, "message": "用户消息2", "created_at": "2026-11-18T12:03:00Z"},
                {"id": 6, "is_main": False, "is_bot": True, "message": "最新未定稿回复", "created_at": "2026-11-18T12:03:10Z"},
            ],
        }
        preview = import_export._janitor_preview_from_payload(payload)
        self.assertEqual(preview["messageCount"], 5)
        messages = import_export._janitor_messages_to_chat_messages(payload, "char-1", None, Settings())
        self.assertEqual(
            [(m.role, m.content) for m in messages],
            [
                ("assistant", "开场白"),
                ("user", "用户消息1"),
                ("assistant", "主线回复1"),
                ("user", "用户消息2"),
                ("assistant", "最新未定稿回复"),
            ],
        )
        self.assertIsNone(messages[-1].greetingVariants)

    def test_multiple_trailing_uncommitted_bot_replies_become_variants_not_extra_messages(self):
        payload = {
            "chatMessages": [
                {"id": 1, "is_main": True, "is_bot": True, "message": "开场白", "created_at": "2026-11-18T12:00:00Z"},
                {"id": 2, "is_main": True, "is_bot": False, "message": "你好", "created_at": "2026-11-18T12:01:00Z"},
                {"id": 3, "is_main": False, "is_bot": True, "message": "候选一", "created_at": "2026-11-18T12:01:05Z"},
                {"id": 4, "is_main": False, "is_bot": True, "message": "候选二", "created_at": "2026-11-18T12:01:10Z"},
            ],
        }
        preview = import_export._janitor_preview_from_payload(payload)
        self.assertEqual(preview["messageCount"], 3)
        messages = import_export._janitor_messages_to_chat_messages(payload, "char-1", None, Settings())
        self.assertEqual([m.content for m in messages], ["开场白", "你好", "候选二"])
        self.assertEqual(messages[-1].greetingVariants, ["候选一", "候选二"])
        self.assertEqual(messages[-1].greetingVariantIndex, 1)

    def test_trailing_non_main_bot_reply_is_ignored_when_main_bot_reply_already_exists(self):
        payload = {
            "chatMessages": [
                {"id": 1, "is_main": True, "is_bot": False, "message": "question", "created_at": "2025-01-01"},
                {"id": 2, "is_main": True, "is_bot": True, "message": "main answer", "created_at": "2025-01-02"},
                {"id": 3, "is_main": False, "is_bot": True, "message": "alternative", "created_at": "2025-01-03"},
            ],
        }
        preview = import_export._janitor_preview_from_payload(payload)
        self.assertEqual(preview["messageCount"], 2)
        messages = import_export._janitor_messages_to_chat_messages(payload, "char-1", None, Settings())
        self.assertEqual([m.content for m in messages], ["question", "main answer"])

    def test_single_first_message_is_preserved(self):
        payload = {
            "chatMessages": [
                {"id": 1, "is_main": True, "is_bot": True, "message": "仅开场白", "created_at": "2026-11-18T12:00:00Z"},
            ],
        }
        preview = import_export._janitor_preview_from_payload(payload)
        self.assertEqual(preview["messageCount"], 1)
        messages = import_export._janitor_messages_to_chat_messages(payload, "char-1", None, Settings())
        self.assertEqual([(m.role, m.content) for m in messages], [("assistant", "仅开场白")])


if __name__ == "__main__":
    unittest.main()
