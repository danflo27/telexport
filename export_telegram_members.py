import argparse
import asyncio
import csv
import getpass
import os
from pathlib import Path


DEFAULT_OUTPUT = "telegram_usernames.csv"
DEFAULT_SESSION = "telegram_export_session"


def prompt_for_value(label, default=None, secret=False):
    prompt = f"{label}"
    if default:
        prompt += f" [{default}]"
    prompt += ": "

    value = getpass.getpass(prompt) if secret else input(prompt)
    value = value.strip()
    return value or default


def parse_args():
    parser = argparse.ArgumentParser(
        description="Export Telegram group member usernames to a CSV file."
    )
    parser.add_argument(
        "group",
        nargs="?",
        help="Group username, invite link, or group ID, such as @mygroup or https://t.me/mygroup",
    )
    parser.add_argument(
        "--api-id",
        default=os.getenv("TELEGRAM_API_ID"),
        help="Telegram API ID. Can also be set with TELEGRAM_API_ID.",
    )
    parser.add_argument(
        "--api-hash",
        default=os.getenv("TELEGRAM_API_HASH"),
        help="Telegram API hash. Can also be set with TELEGRAM_API_HASH.",
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"CSV output path. Default: {DEFAULT_OUTPUT}",
    )
    parser.add_argument(
        "--session",
        default=DEFAULT_SESSION,
        help=f"Telethon session file name. Default: {DEFAULT_SESSION}",
    )
    parser.add_argument(
        "--list-dialogs",
        action="store_true",
        help="List visible group/channel dialogs and exit. Useful when a display name cannot be resolved.",
    )
    return parser.parse_args()


def get_config(args):
    api_id = args.api_id or prompt_for_value("Enter your api_id")
    api_hash = args.api_hash or prompt_for_value("Enter your api_hash", secret=True)
    group = args.group
    if not group and not args.list_dialogs:
        group = prompt_for_value("Enter group username, invite link, or group ID")

    try:
        api_id = int(str(api_id).strip())
    except ValueError as exc:
        raise ValueError("api_id must be a number from https://my.telegram.org/apps") from exc

    api_hash = str(api_hash).strip()
    group = str(group).strip() if group else ""

    if not api_hash:
        raise ValueError("api_hash is required.")
    if not group and not args.list_dialogs:
        raise ValueError("Group username, invite link, or group ID is required.")

    return api_id, api_hash, group


async def resolve_group(client, group):
    try:
        return await client.get_entity(group)
    except ValueError:
        pass

    wanted = group.casefold()
    exact_matches = []
    partial_matches = []

    async for dialog in client.iter_dialogs():
        if not (dialog.is_group or dialog.is_channel):
            continue

        title = (dialog.name or "").strip()
        if not title:
            continue

        folded = title.casefold()
        if folded == wanted:
            exact_matches.append(dialog)
        elif wanted in folded:
            partial_matches.append(dialog)

    matches = exact_matches or partial_matches
    if len(matches) == 1:
        match = matches[0]
        print(f'Using visible Telegram dialog: "{match.name}"')
        return match.entity

    if len(matches) > 1:
        print("More than one visible dialog matched that name:")
        for match in matches[:20]:
            username = getattr(match.entity, "username", None)
            username_text = f" @{username}" if username else ""
            print(f"- {match.name}{username_text} id={match.id}")
        raise ValueError(
            "Use the exact @username, t.me link, invite link, or one of the listed numeric IDs."
        )

    raise ValueError(
        f'Cannot find "{group}" by username/link/id or by visible dialog title. '
        "Try --list-dialogs to see the group names this account can access."
    )


async def list_dialogs(client):
    count = 0
    async for dialog in client.iter_dialogs():
        if not (dialog.is_group or dialog.is_channel):
            continue

        username = getattr(dialog.entity, "username", None)
        username_text = f" @{username}" if username else ""
        print(f"{dialog.name}{username_text} id={dialog.id}")
        count += 1

    print(f"Listed {count} visible group/channel dialogs.")


async def export_members(api_id, api_hash, group, output, session):
    try:
        from telethon import TelegramClient
        from telethon.errors import (
            ChannelPrivateError,
            ChatAdminRequiredError,
            FloodWaitError,
            RPCError,
        )
    except ModuleNotFoundError:
        print("Telethon is not installed yet.")
        print("From this folder, run: uv sync")
        print("Then run the script with: uv run python export_telegram_members.py")
        return

    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    client = TelegramClient(session, api_id, api_hash)

    exported = 0
    usernames = 0

    try:
        await client.start()

        if group:
            entity = await resolve_group(client, group)
        else:
            await list_dialogs(client)
            return

        with output_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["id", "username", "first_name", "last_name", "is_bot"])

            async for user in client.iter_participants(entity):
                username = user.username or ""
                if username:
                    usernames += 1

                writer.writerow(
                    [
                        user.id,
                        username,
                        user.first_name or "",
                        user.last_name or "",
                        bool(user.bot),
                    ]
                )
                exported += 1

                if exported % 100 == 0:
                    print(f"Exported {exported} members...")

    except ChatAdminRequiredError:
        print(
            "Telegram says admin privileges are required for that member list. "
            "Run this from an account that can administer or legitimately manage the group."
        )
        return
    except ChannelPrivateError:
        print(
            "Telegram says the group is private or inaccessible. "
            "Make sure this Telegram account is already a member or admin."
        )
        return
    except FloodWaitError as exc:
        print(f"Telegram rate-limited this request. Try again in {exc.seconds} seconds.")
        return
    except RPCError as exc:
        print(f"Telegram returned an API error: {exc.__class__.__name__}: {exc}")
        return
    finally:
        await client.disconnect()

    print(f"Done. Exported {exported} members to {output_path}")
    print(f"Rows with public usernames: {usernames}")
    if usernames < exported:
        print("Some members do not have public usernames, so their username cells are blank.")


async def main():
    args = parse_args()

    try:
        api_id, api_hash, group = get_config(args)
        await export_members(api_id, api_hash, group, args.output, args.session)
    except ValueError as exc:
        print(f"Input error: {exc}")


if __name__ == "__main__":
    asyncio.run(main())
