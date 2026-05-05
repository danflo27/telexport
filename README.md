# Telegram group username export

Small Python script that logs in as **your** Telegram account (via [Telethon](https://github.com/LonamiWebs/Telethon)) and writes group members to **`telegram_usernames.csv`**.

Bulk member export is **not** available through the normal Bot API; this uses MTProto like the official apps. Telegram may limit or hide members based on group type, privacy, and your role. Blank `username` cells are normal when someone has no public username. Use exports responsibly; abusive automation can get accounts restricted.

## What you need

- A Telegram account that can access the target group.
- **uv** — installs Python and dependencies for you. Check with `uv --version`.

### Install uv

**Mac (Terminal):**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Then **close and reopen** the terminal, or `uv` may not be found.

## Run it

**1. Open a terminal in this project folder**

`cd telexport` or `cd path/to/telexport`

Confirm you see `export_telegram_members.py`, `pyproject.toml`, and `uv.lock` (`ls` on Mac, `dir` on Windows).

(Optional) **`uv sync`** installs everything from `uv.lock` into a local `.venv`. You usually do not need to run it by itself: **`uv run`** will sync automatically before it runs the script. Use **`uv sync`** when you want the environment ready without running Python (for example before going offline, or in scripts/CI).

**2. Sanity check**

```bash
uv run python export_telegram_members.py --help
```

First run may download Python and packages; that is expected.

**3. API credentials**

1. Open [https://my.telegram.org/apps](https://my.telegram.org/apps) and sign in with your phone (code goes to the Telegram app).
2. Create an app if asked, for example:

   | Field       | Example value |
   | ----------- | ------------- |
   | App title   | Member Export |
   | Short name  | memberexport |
   | URL         | https://example.com |
   | Platform    | Desktop |
   | Description | Export members from my Telegram group |

3. Copy **`api_id`** (digits only) and **`api_hash`**. Do not share `api_hash`.

**4. Start the export**

```bash
uv run python export_telegram_members.py
```

Or pass the group up front (still prompts for API secrets unless you use env vars below):

```bash
uv run python export_telegram_members.py @YourGroup
uv run python export_telegram_members.py @YourGroup --output members.csv
```

**5. Prompts**

| Prompt | What to enter |
| -------- | --------------- |
| `api_id` | The numeric `api_id` from the website |
| `api_hash` | The `api_hash` (nothing may show as you paste — that is normal) |
| Group | `@username`, `https://t.me/...`, invite link, exact **display name**, or numeric ID |
| First login | Phone with country code (e.g. `+15551234567`), SMS/app code, 2FA password if enabled |

**6. Output**

File: **`telegram_usernames.csv`** in this folder (unless you used `--output`).

Columns: `id`, `username`, `first_name`, `last_name`, `is_bot`

### If the group is not found

List groups/channels your account can see, then re-run with an exact `@name`, link, or ID from the list:

```bash
uv run python export_telegram_members.py --list-dialogs
```

### Optional: environment variables (skip api_id / api_hash prompts)

**Mac / Linux:**

```bash
export TELEGRAM_API_ID=123456
export TELEGRAM_API_HASH=your_api_hash
uv run python export_telegram_members.py @YourGroup
```

**Windows PowerShell:**

```powershell
$env:TELEGRAM_API_ID="123456"
$env:TELEGRAM_API_HASH="your_api_hash"
uv run python export_telegram_members.py @YourGroup
```

## Troubleshooting (short)

| Issue | What to try |
| ----- | ----------- |
| `uv` not found | New terminal window; reinstall uv; confirm `uv --version` |
| Telethon not installed | Use `uv run python ...`, or run **`uv sync`** once then `uv run ...`; do not use system `python` without the venv |
| `api_id must be a number` | Digits only for `api_id`; do not paste `api_hash` there |
| Admin / private / cannot find entity | Need appropriate access; try `--list-dialogs` and use exact `@username`, link, or ID |
| Fewer rows than expected | Telegram limits visibility; not always full list |
| No login code | Check Telegram app; use full international number |
| Weird CSV in Excel | Open as CSV / comma-delimited; header is `id,username,...` |

## Files to keep private

The script may create **`*.session`** files (Telegram login). Do not upload or share them, or **`telegram_usernames.csv`**, or your **`api_hash`**.
