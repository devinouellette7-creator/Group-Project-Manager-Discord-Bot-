
**This Project is a Discord Bot that is a python based application desinged to provide structure to Groups working in Discord**

The bot Provides Commands that allow users to track completed tasks, access avaiable commands, and create metting notes templates.

**Features**
    - Task completion tracking
    - Meeting notes template
    - Help Command
    - Discord-based interaction
    - Task Due date Reminder Messages
    - Automatic Backups using cron script (backup_json.sh copies tasks json into /config/backups with the date in filename, please note that backups older than 14 days are deleted automatically)


**Requirements**
    - Python 3 
    - Discord account
    - Discord server or server permissions to add bot
    - Required Python dependencies (stored in requirements.txt)
    - OPTIONAL, for automatic backups: Linux system
    

**Installation**
1. Clone the project repository
2. Navigate to the project directory
3. Install reqirements (pip install -r requirements.txt)
4. Configure The Discord Bot token using enviroment variable (.env)
5. Make sure the bot has nessacry discord permissions. in our case we gave it adminstrator.

**Running the Bot**
Start the bot by running in your terminal:

python tasks.py

**Avaiable commands**
1. !help : Displays avaiable commands
2. !taskadd : creates task
3. !tasks_list @username: gives list of tasks that are currently open. can be used with a username or without for all tasks within group
4. !done (task id) : marks task as complete
5. !meeting: posts a meeting notes template.

**Confiugration**

The bot requires a Discord token to connect to discord,

Set enviroment variable  DISCORD_TOKEN=

Store the token securly using an enviroment variable. Never upload personal token publicly to GitHub etc..

Troubleshooting

If bot does not respond: Check that the bot is running and has required permissions

Verify that enviroment variable contains the correct token

Make sure dependencies are install (requirements.txt)

Contributers
Devin Ouellette
Harrison Garcia
