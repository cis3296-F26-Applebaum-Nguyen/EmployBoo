import asyncio
from unittest.mock import AsyncMock, MagicMock

from src.bot.bot import create_bot
from src.bot.commands import handle_help
from src.bot.help_content import HELP_ENTRIES, format_help_text
from src.core.models import SearchRequest


def make_bot(**overrides):
    """Build a bot with harmless fakes for every dependency."""
    defaults = {
        "parse_fn": lambda text: SearchRequest(search_term=text),
        "search_fn": None,
        "save_fn": lambda user_id, jobs: None,
        "review_fn": lambda job: "review",
    }
    defaults.update(overrides)
    return create_bot(
        defaults["parse_fn"],
        defaults["search_fn"],
        defaults["save_fn"],
        defaults["review_fn"],
    )


def test_help_command_is_registered():
    bot = make_bot()

    assert bot.tree.get_command("help") is not None


def test_help_documents_every_registered_command():
    bot = make_bot()

    registered = {command.name for command in bot.tree.get_commands()}
    documented = {entry.name for entry in HELP_ENTRIES}

    assert documented == registered


def test_help_text_lists_usage_and_examples():
    text = format_help_text()

    for entry in HELP_ENTRIES:
        assert entry.usage in text
        assert entry.summary in text

    assert "/search <query>" in text
    assert "/review <number>" in text
    assert "/resume_review <number> <resume text>" in text
    assert "/history" in text
    assert "Example:" in text


def test_help_text_fits_discord_component_limit():
    # LayoutView TextDisplay items reject content longer than 4000 characters.
    assert len(format_help_text()) < 4000


def test_help_handler_sends_an_ephemeral_card():
    interaction = MagicMock()
    interaction.response.send_message = AsyncMock()

    asyncio.run(handle_help(interaction))

    interaction.response.send_message.assert_awaited_once()
    kwargs = interaction.response.send_message.await_args.kwargs

    assert kwargs["ephemeral"] is True
    assert kwargs["file"] is not None

    text = "\n".join(
        item.content
        for item in kwargs["view"].walk_children()
        if hasattr(item, "content")
    )
    assert "Employmentinator Help" in text
    assert "/search <query>" in text


def test_help_command_callback_sends_the_card():
    bot = make_bot()
    interaction = MagicMock()
    interaction.response.send_message = AsyncMock()

    asyncio.run(bot.tree.get_command("help").callback(interaction))

    interaction.response.send_message.assert_awaited_once()


def test_help_does_not_touch_other_commands():
    calls = []

    bot = make_bot(
        parse_fn=lambda text: calls.append("parse"),
        search_fn=lambda request: calls.append("search"),
        save_fn=lambda user_id, jobs: calls.append("save"),
        review_fn=lambda job: calls.append("review"),
    )
    interaction = MagicMock()
    interaction.response.send_message = AsyncMock()

    asyncio.run(bot.tree.get_command("help").callback(interaction))

    assert calls == []
