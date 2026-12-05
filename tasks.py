import discord
from discord.ext import commands
import json
import os 
from datetime import datetime
from dotenv import load_dotenv


#load enviroment variable
load_dotenv()


Token = os.getenv("DISCORD_TOKEN")

#Setup
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

#JSON File location
FILE = "tasks.json"

#load tasks from JSON
def load_tasks():
    if os.path.exists(FILE):
         with open(FILE, "r") as file:
            return json.load(file)

    return{}

#Save to JSON
def save_tasks():
    with open(FILE, "w") as file:
        json.dump(tasks, file, indent=4)

#load already existing tasks on bot startup
tasks = load_tasks()

#bot startup message
@bot.event
async def on_ready():
    print(f"Bot is online as {bot.user}")

if Token is None:
    raise SystemExit("DISCORD_TOKEN not found. check .env")

# Add task command
@bot.command(name="addtask")
async def add_task(ctx, assignee: discord.Member, due_date: str, *, description: str):

#Check date format
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        await ctx.send("Invalid date. Use YYYY-MM-DD.")
        return

    #produce task ID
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

    #Save tasks to JSON
    save_tasks()

    await ctx.send(
        f"Task #{task_id} created!\n"
        f"Description: {description}\n"
        f"Assigned to: {assignee.mention}\n"
        f"Due date: {due_date}"
    )

#List and filter Tasks Command
@bot.command(name="tasks_list")
async def list_tasks(ctx, assignee: discord.Member = None):

    found = False

    for task_id, task in tasks.items():

        #Skip tasks that are completed 
        if task["completed"]:
            continue

        #Filter by assigned person if provided
        if assignee and task ["assignee"] != str(assignee.id):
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


#Complete Task
@bot.command(name="done")
async def complete_task(ctx, task_id: str):

# Check if task exists
    if task_id not in tasks:
     await ctx.send("Task ID does not exist.")
     return

#Check if task is completed
    if tasks[task_id]["completed"]:
     await ctx.send("This task has already been completed.")
     return


    #mark task as completed

    tasks[task_id]["completed"] = True

#Save changes
    save_tasks

    await ctx.send(f"Task #{task_id} is now marked as completed!")
    

bot.run(Token)
