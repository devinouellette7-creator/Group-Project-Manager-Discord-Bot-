import discord
from discord.ext import commands
import json
import os
from datetime import datetime
from dotenv import load_dotenv
import random
from discord.ext import tasks as dtasks


# List of Gifs for !done command
DONE_GIFS = [
    "https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExOTIwMW4ybXJ4amF3cGp3MWEzNDN6eGNoZ3dxNnV6OTBiYjMzbTBpMiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/l0Iyl55kTeh71nTXy/giphy.gif",
    "https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExaGV3ZmhkMDhib243eDBvOXIyMjJ0NXFzbjQ1emp0czBxMnRnYnRyNCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/DC88BTLaGyD6bgtAyw/giphy.gif",
    "https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExamNlMnp4d3FsZnhpN2VnaGdwY2NvcTkxemF6ZjQ1OHl4bmxzeHZxNyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/TG080vRGwrNBHPfKo4/200.webp",
    "https://media2.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3aGIyZGFsY3B6Zm50dWZkcWw0M3I0ZjN5Mm1iZWZwMnM3YmVuMngyZSZlcD12MV9naWZzX3JlbGF0ZWQmY3Q9Zw/4OKiERTwYyAHEjDMns/giphy.webp",
]

ADD_GIFS = [
    "https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExcnhrcGlyY2xhdWEwbWQ1MDN6bmJmM3U4NDR3cjR6YnZmaXg5dHJtYiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/R84bEx7etWPDFafKhm/200.webp",
    "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExYnpnNGt3N3Z1anhocW84ZW83aHBvbjJ1ZXpmamlrdWMyYjVjM3hxNSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/R0nn6JhamSFd2LlP6B/giphy.gif",
]


# load enviroment variable
load_dotenv()


Token = os.getenv("DISCORD_TOKEN")

# Setup
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

# JSON File location
FILE = "tasks.json"

# load tasks from JSON
def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as file:
            return json.load(file)

    return {}

# Save to JSON
def save_tasks():
    with open(FILE, "w") as file:
        json.dump(tasks, file, indent=4)

# load already existing tasks on bot startup
tasks = load_tasks()

# bot startup message
@bot.event
async def on_ready():
    print(f"Bot is online as {bot.user}")
    if not check_due_dates.is_running():
        check_due_dates.start()

if Token is None:
    raise SystemExit("DISCORD_TOKEN not found. check .env")

# Add task command
@bot.command(name="addtask")
async def add_task(ctx, assignee: discord.Member, due_date: str, *, description: str):

    # Check date format
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        await ctx.send("Invalid date. Use YYYY-MM-DD.")
        return

    # produce task ID
    if tasks:
        task_id = str(max(int(key) for key in tasks) + 1)
    else:
        task_id = "1"

    # Create Task
    tasks[task_id] = {
        "description": description,
        "assignee": str(assignee.id),
        "due_date": due_date,
        "completed": False
    }

    # Save tasks to JSON
    save_tasks()

    await ctx.send(
        f"📌Task #{task_id} created!\n"
        f"Description: {description}\n"
        f"Assigned to: {assignee.mention}\n"
        f"Due date: {due_date}"
    )
    await ctx.send(random.choice(ADD_GIFS))

# List and filter Tasks Command
@bot.command(name="tasks_list")
async def list_tasks(ctx, assignee: discord.Member = None):

    found = False

    for task_id, task in tasks.items():

        # Skip tasks that are completed
        if task["completed"]:
            continue

        # Filter by assigned person if provided
        if assignee and task["assignee"] != str(assignee.id):
            continue

        await ctx.send(
            f"**Task # {task_id}**\n"
            f"Description: {task['description']}\n"
            f"Assigned to: <@{task['assignee']}>\n"
            f"Due date: {task['due_date']}"
        )

        found = True

    if not found:
        await ctx.send("No tasks Found")


# Complete Task
@bot.command(name="done")
async def complete_task(ctx, task_id: str):

    # if task exists
    if task_id not in tasks:
        await ctx.send("Task ID does not exist.")
        return

    # if task is completed
    if tasks[task_id]["completed"]:
        await ctx.send("This task has already been completed.")
        return

    # mark task as completed
    tasks[task_id]["completed"] = True

#saves chaneges
    save_tasks()

    await ctx.send(f"Task #{task_id} is now marked as completed!")
    await ctx.send(random.choice(DONE_GIFS))

#Reminder for due dates/overude tasks. sends reminders to users DM.
REMINDER_HOUR = 0
last_reminder_date=""
    
@dtasks.loop(seconds=60)
async def check_due_dates():
    global last_reminder_date
    now=datetime.now()
    today = now.strftime("%Y-%m-%d")


    if now.hour < REMINDER_HOUR:
        return

    
    changed = False

    for task_id, task in tasks.items():
        if task["completed"] or task ["due_date"] > today:
            continue

        if task.get("last_reminded") == today:
            continue

        if task["due_date"] < today:
            message = f"🚨 Task # {task_id} Is OVERDUE! (was due {task['due_date']})\n Task Description: {task['description']}"
        else: 
            message = f"🕓 Task # {task_id} Is Due Today\n Task Description : {task['description']}"

        try:
            user=await bot.fetch_user(int(task["assignee"]))
            await user.send(message)  #send reminder message to user DM
            task["last_reminded"] = today
            changed = True
        except discord.HTTPException:
            pass

    if changed:
        save_tasks()

#Reminder for due dates/overude tasks. sends reminders to users DM.
REMINDER_HOUR = 0
last_reminder_date=""
    
@dtasks.loop(seconds=60)
async def check_due_dates():
    global last_reminder_date
    now=datetime.now()
    today = now.strftime("%Y-%m-%d")


    if now.hour < REMINDER_HOUR:
        return

    
    changed = False

    for task_id, task in tasks.items():
        if task["completed"] or task ["due_date"] > today:
            continue

        if task.get("last_reminded") == today:
            continue

        if task["due_date"] < today:
            message = f"🚨 Task # {task_id} Is OVERDUE! (was due {task['due_date']})\n Task Description: {task['description']}"
        else: 
            message = f"🕓 Task # {task_id} Is Due Today\n Task Description : {task['description']}"

        try:
            user=await bot.fetch_user(int(task["assignee"]))
            await user.send(message)  #send reminder message to user DM
            task["last_reminded"] = today
            changed = True
        except discord.HTTPException:
            pass

    if changed:
        save_tasks()


# Meeting Button + Popup CMDs

class MeetingModal(discord.ui.Modal):
    def __init__(self, meeting_title):
        super().__init__(title=f"Meeting Notes: {meeting_title}"[:45])
        self.meeting_title = meeting_title

    date = discord.ui.TextInput(label="Date", placeholder="e.g., Dec 6, 2026", required=True)
    attendees = discord.ui.TextInput(label="Attendees", placeholder="e.g., Parker, Devin", required=True)
    topics = discord.ui.TextInput(
        label="Topics Discussed",
        style=discord.TextStyle.paragraph,
        required=True,
    )
    decisions = discord.ui.TextInput(
        label="Decisions Made",
        style=discord.TextStyle.paragraph,
        required=True,
    )
    next_meeting = discord.ui.TextInput(
        label="Next Meeting Time",
        placeholder="e.g., Wednesday at 5 PM",
        required=False,
    )

    async def on_submit(self, interaction: discord.Interaction):
        notes = (
            f"**Meeting Notes: {self.meeting_title}**\n"
            f"**Submitted by:** {interaction.user.mention}\n"
            f"**Date:** {self.date.value}\n"
            f"**Attendees:** {self.attendees.value}\n"
            f"**Topics Discussed:**\n{self.topics.value}\n"
            f"**Decisions Made:**\n{self.decisions.value}\n"
            f"**Next Meeting Time:** {self.next_meeting.value or 'TBD'}"
        )
        await interaction.response.send_message(notes)


class MeetingButton(discord.ui.View):
    def __init__(self, meeting_title):
        super().__init__(timeout=300)
        self.meeting_title = meeting_title

    @discord.ui.button(label="Fill Out Meeting Notes", style=discord.ButtonStyle.primary)
    async def open_form(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(MeetingModal(self.meeting_title))


@bot.command()
async def meeting(ctx, *, title="Team Meeting"):
    await ctx.send(
        f"Click the button to fill out notes for **{title}**:",
        view=MeetingButton(title),
    )


@bot.command()
async def help(ctx):
    msg = (
        "**Available Commands:**\n"
        "`!meeting` - Opens a button and form to post meeting notes\n"
        "`!addtask @user YYYY-MM-DD description` - Add a new task\n"
        "`!tasks_list` - Show open tasks (or add `@user` to filter)\n"
        "`!done id` - Mark a task as completed\n"
        "`!help` - Shows this list of commands"
    )
    await ctx.send(msg)


bot.run(Token)