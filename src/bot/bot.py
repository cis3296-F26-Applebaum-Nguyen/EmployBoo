"""Creates and configures the Discord bot."""

import discord
from discord import app_commands
from discord.ext import commands

from .commands import (
    handle_help,
    handle_history,
    handle_resume_review,
    handle_review,
    handle_search,
)


def create_bot(parse_fn, search_fn, save_fn, review_fn,save_history_fn=None,history_getter=None,history_jobs_getter=None,historical_candidates_getter=None,history_match_fn=None) -> commands.Bot:
    intents = discord.Intents.default()
    bot = commands.Bot(command_prefix="!", intents=intents)

    @bot.event
    async def on_ready():
        print(f"Logged in as {bot.user}")

    @bot.tree.command(name="search", description="Search for job listings")
    @app_commands.describe(query="Describe the job you are looking for")
    async def search(interaction: discord.Interaction, query: str):
        await handle_search(
            interaction,
            query,
            parse_fn=parse_fn,
            search_fn=search_fn,
            save_fn=save_fn,
            save_history_fn=save_history_fn,
            historical_candidates_getter=historical_candidates_getter,
            history_match_fn=history_match_fn,
            review_fn=review_fn,
        )

    @bot.tree.command(name="review", description="Get an AI review of a job from your last search")
    @app_commands.describe(number="The job number from your last /search list")
    async def review(interaction: discord.Interaction, number: int):
        try:
            await handle_review(interaction, number, review_fn)
        except discord.NotFound as error:
            if error.code == 10062:
                return
            raise

    @bot.tree.command(
        name="resume_review",
        description="Compare your resume with a job from your last search",
    )
    @app_commands.describe(
        number="The job number from your last /search list",
        resume_text="Paste your resume text",
        resume_pdf="Or upload your resume as a PDF",
    )
    async def resume_review(
        interaction: discord.Interaction,
        number: int,
        resume_text: str | None = None,
        resume_pdf: discord.Attachment | None = None,
    ):
        await handle_resume_review(
            interaction, number, resume_text, resume_pdf=resume_pdf
        )

    @bot.tree.command(
        name="history",
        description="Browse your previous job searches",
    )
    async def history(interaction: discord.Interaction):
        await handle_history(
            interaction,
            history_getter=history_getter,
            history_jobs_getter=history_jobs_getter,
            save_fn=save_fn,
        )

    @bot.tree.command(
        name="help",
        description="Show all commands and how to use them",
    )
    async def help_command(interaction: discord.Interaction):
        await handle_help(interaction)

    async def setup_hook():
        synced = await bot.tree.sync()
        print(f"Globally synced {len(synced)} command(s)")
    bot.setup_hook = setup_hook
    return bot
