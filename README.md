# Telegram Group Username Export

This folder contains a small Python script that exports members from a Telegram group into a CSV spreadsheet file.

The script is named:

```text
export_telegram_members.py
```

The output file is named:

```text
telegram_usernames.csv
```

Telegram can restrict accounts for abusive automation.

## What You Need Before You Start

You need:

1. A computer with internet access.
2. A Telegram account that can see the group you want to export.
3. Permission to export that group's members.
4. A small command-line tool named `uv`.
5. About 10 to 20 minutes the first time.

`uv` will handle Python and the required Python package for you.

## What This Can And Cannot Do

- Telegram's regular Bot API cannot export all group members in bulk.
- This script uses your own Telegram user account through Telegram's MTProto API with a Python library called Telethon.
- Telegram may hide some members depending on group type, privacy settings, and your account's permissions.
- Some members do not have public usernames. Those rows will have a blank `username` value.
- Private groups usually require your Telegram account to already be a member or admin.

## Step 1: Open This Folder On Your Computer

Find the folder that contains these files:

```text
README.md
export_telegram_members.py
pyproject.toml
uv.lock
```

Keep this folder open. You will need it in the next step.

## Step 2: Open Terminal Or PowerShell

Use the instructions for your computer.

### On Mac

1. Press `Command + Space`.
2. Type `Terminal`.
3. Press `Enter`.

### On Windows

1. Press the `Windows` key.
2. Type `PowerShell`.
3. Press `Enter`.

You should now see a window where you can type commands.

## Step 3: Go To This Folder In Terminal

The computer needs to be told which folder to use.

### Easy Mac Method

In Terminal, type this, but do not press `Enter` yet:

```bash
cd 
```

Important: there is a space after `cd`.

Now drag this project folder into the Terminal window. Terminal will fill in the folder path for you.

Press `Enter`.

### Easy Windows Method

In PowerShell, type this, but do not press `Enter` yet:

```powershell
cd 
```

Important: there is a space after `cd`.

Now drag this project folder into the PowerShell window. PowerShell will fill in the folder path for you.

Press `Enter`.

### Check That You Are In The Right Place

Type this command and press `Enter`:

On Mac:

```bash
ls
```

On Windows:

```powershell
dir
```

You should see:

```text
export_telegram_members.py
pyproject.toml
uv.lock
README.md
```

If you do not see those files, you are in the wrong folder. Repeat Step 3.

## Step 4: Check That uv Works

Type this and press `Enter`:

```bash
uv --version
```

You should see something like:

```text
uv 0.8.5
```

The exact number does not matter.

If you see a `uv` version, continue to Step 5.

If the computer says `uv` is not found, install it using the instructions below.

### Install uv On Mac

Copy this whole command, paste it into Terminal, and press `Enter`:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

When it finishes, close Terminal completely, open Terminal again, repeat Step 3, then run:

```bash
uv --version
```

If you see a `uv` version, continue to Step 5.

### Install uv On Windows

Copy this whole command, paste it into PowerShell, and press `Enter`:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

When it finishes, close PowerShell completely, open PowerShell again, repeat Step 3, then run:

```powershell
uv --version
```

If you see a `uv` version, continue to Step 5.

## Step 5: Check That The Script Can Start

This command asks `uv` to prepare everything the script needs and print the script's help screen.

Copy this command, paste it into Terminal or PowerShell, and press `Enter`:

```bash
uv run python export_telegram_members.py --help
```

You should see a help screen that starts with something like:

```text
usage: export_telegram_members.py
```

If this works, the computer is ready.

If this command downloads Python or installs packages, that is normal. Let it finish.

## Step 6: Create Telegram API Credentials

Telegram requires an `api_id` and `api_hash`.

1. Open this website in your browser:

   https://my.telegram.org/apps

2. Log in with your Telegram phone number.

3. Telegram may send a login code to your Telegram app. Enter that code on the website.

4. If you see a form to create an app, use these values:

```text
App title: Member Export
Short name: memberexport
URL: https://example.com
Platform: Desktop
Description: Export members from my Telegram group
```

The URL does not need to be a real website. `https://example.com` is fine.

5. After the app is created, Telegram will show two important values:

```text
api_id
api_hash
```

Keep that browser tab open. You will copy those values in Step 9.

Do not share your `api_hash` with other people.

## Step 7: Choose The Telegram Group

The script needs one of these:

```text
@yourgroupusername
https://t.me/yourgroupusername
Group display name
Group numeric ID
```

The easiest choice is usually the group's public username, such as:

```text
@mytelegramgroup
```

If the group is private and has no username, you can try the exact display name, such as:

```text
DC Crypto Frens
```

If the script cannot find the group by name later, Step 12 shows how to list the groups your Telegram account can see.

## Step 8: Run The Export

Make sure you are still in the project folder.

Copy this command, paste it into Terminal or PowerShell, and press `Enter`:

```bash
uv run python export_telegram_members.py
```

## Step 9: Answer The Questions

The script will ask for a few things.

When it asks:

```text
Enter your api_id:
```

Copy and paste the `api_id` from Telegram's website, then press `Enter`.

When it asks:

```text
Enter your api_hash:
```

Copy and paste the `api_hash` from Telegram's website, then press `Enter`.

Important: the `api_hash` may not appear while you type or paste it. That is normal. It is hidden on purpose.

When it asks:

```text
Enter group username, invite link, or group ID:
```

Enter the group username, link, exact name, or ID from Step 7, then press `Enter`.

The first time you log in, Telegram may also ask for:

```text
Please enter your phone
Please enter the code you received
Please enter your password
```

Use your Telegram phone number, the login code Telegram sends you, and your two-factor password if your account has one.

Phone number example:

```text
+15551234567
```

## Step 10: Wait For The Script To Finish

For large groups, the script may take a while.

Every 100 members, it may print something like:

```text
Exported 100 members...
Exported 200 members...
```

When it finishes, you should see something like:

```text
Done. Exported 1234 members to telegram_usernames.csv
Rows with public usernames: 900
```

If some members do not have public usernames, the script will say so. That is normal.

## Step 11: Open The CSV File

Look in this same project folder for:

```text
telegram_usernames.csv
```

You can open it with Excel, Numbers, Google Sheets, or any spreadsheet app.

The columns are:

```text
id,username,first_name,last_name,is_bot
```

Rows with a blank `username` are usually normal. Those members do not have public usernames visible to your account.

## Step 12: If The Script Cannot Find The Group

Use this command to list the groups and channels your Telegram account can see:

```bash
uv run python export_telegram_members.py --list-dialogs
```

The script will print group and channel names visible to your Telegram account.

Then run the export again using the exact `@username`, `https://t.me/...` link, invite link, exact display name, or listed numeric ID.

## Step 13: Run It Again Later

Next time is easier.

1. Open Terminal or PowerShell.
2. Go to this folder again with `cd`.
3. Run the same command:

```bash
uv run python export_telegram_members.py
```

The script may remember your Telegram login after the first successful run.

## Optional: Give The Group In The Command

If you already know the group username, you can include it in the command.

Example:

```bash
uv run python export_telegram_members.py @yourgroupusername
```

You can also choose a different output file:

```bash
uv run python export_telegram_members.py @yourgroupusername --output members.csv
```

## Optional: Use Saved API Values

This is optional. Skip it unless you are comfortable with environment variables.

### On Mac

```bash
export TELEGRAM_API_ID=123456
export TELEGRAM_API_HASH=your_api_hash
uv run python export_telegram_members.py @yourgroupusername
```

### On Windows PowerShell

```powershell
$env:TELEGRAM_API_ID="123456"
$env:TELEGRAM_API_HASH="your_api_hash"
uv run python export_telegram_members.py @yourgroupusername
```

## Troubleshooting

### `uv` Is Not Found

Close Terminal or PowerShell and open it again.

Then go back to Step 3 and run:

```bash
uv --version
```

If it still does not work, install `uv` again from Step 4.

### `Telethon is not installed yet`

Make sure you are running the script with `uv`, like this:

```bash
uv run python export_telegram_members.py
```

### `api_id must be a number`

The `api_id` should be numbers only, such as:

```text
123456
```

Do not paste the `api_hash` into the `api_id` question.

### `Chat admin privileges are required`

Telegram is saying your account cannot access the full member list.

Use a Telegram account that is an admin or has legitimate permission to manage the group.

### `The group is private or inaccessible`

Make sure the Telegram account you logged in with is already a member or admin of the group.

### `Cannot find any entity` Or `Cannot find "..."`

Try one of these:

```text
@groupusername
https://t.me/groupusername
Invite link
Exact group display name
Numeric ID from --list-dialogs
```

You can list visible groups with:

```bash
uv run python export_telegram_members.py --list-dialogs
```

### Fewer Rows Than Expected

Telegram may only expose part of the member list because of group settings, privacy restrictions, or your account permissions.

### No Login Code Arrives

Open Telegram on your phone or computer and look for a login message from Telegram.

Also check that you entered your phone number with the country code, such as:

```text
+15551234567
```

### The CSV Opens But Looks Weird

Open the file with a spreadsheet app and choose comma-separated values if asked.

The file is a normal CSV file with this header row:

```text
id,username,first_name,last_name,is_bot
```

### You Want To Start Over

Close Terminal or PowerShell, open it again, and start from Step 3.

## Important Files To Keep Private

After the first successful login, the script may create local Telegram login session files:

```text
telegram_export_session.session
telegram_export_session.session-journal
```

Do not share those files.

Also be careful with:

```text
telegram_usernames.csv
```

That file contains member information from your Telegram group.
