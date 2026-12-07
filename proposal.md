# Project Proposal

## 1. Project Identification
- Project Title: Group Project Manager (Discord Bot)
- Course: Process Automation and Shell Scripting
- Term:Fall 2026
- Student Name(s): Devin Ouellette and Harry Garcia, Jacob Santillo
- Primary Contact: Devin Ouellette (preferably Discord but email works)
- Proposed Start Date: upon approval
- Proposed End Date: December 6th, 2026?

---

## 2. Project Selection & Motivation
Describe why you selected this project and why you are a good fit.

We are working in a group right now and see how managing group project responsibilities can get unorganized and require some structure/flexibility around group members' schedules. 

 

Devin: I'm not set on one career path yet, but I'm interested in software development and automation. This project lets me practice by building something people will potentially use, rather than just completing an exercise/homework assignment only I will see. I'm interested in seeing what it takes to make software reliable while working in a real-world production scenario. I have some experience with python, shell scripting and git through classwork, and a little bit of experience outside of class with coding in python. 

 

Harry: I am currently not set on a career path yet however I am interested in the field of computers. I am interested in hardware aspect however I would like the experience of the software side.  Similar to my peers/team  this project lets me practice by building something people could potentially be in need of rather than just completing a homework assignment only I will see. I have experience with python shell scripting  SQL and git through classwork and some practice with C++ outside of class 

Jacob: Pending input
---

## 3. Problem Statement

Group projects, especially student projects, often will lose track of who is responsible for what, when meetings are held and who showed up and or contributed. Our bot is aiming to manage this confusion and give structure to the groups in Discord. 


---

## 4. Proposed Solution Overview

We plan to build a Group Project Manager Discord bot to help a team stay organized right inside Discord. Team members will be able to create tasks with an ID, description, assignee, and due date, view open tasks filtered by person, and mark tasks as complete using their ID. The bot will also include a command to post a meeting minutes template, a help command that lists all available commands, and basic permissions so only team members can add or finish tasks. To keep the project simple, it will not connect to outside tools like Google Calendar, include a separate app or website, or automatically track user data.

---

## 5. Technical Stack & Tools
List the technologies you expect to use.  Please note that this solution MUST live within the cpt.internal network and must be maintainable by future students.

-Operating System (Linux Ubuntu VM on cpt.internal) 

-Programming Language: python, plus bash scripts 

-Libraries:discord.py 

-Storage: JSON file (stored on the VM) 

-Infrastructure: Existing student Ubuntu VM on cpt.internal running the bot 

-Tools: Git/GitHub, Cron

---

## 6. Prerequisite Knowledge & Skills
Devin: I have basic python/shell knowledge, Git basics and have had exposure through classwork. Have also worked briefly with discord.py library (connecting a personal bot to a server and coding basic functions) 

Harry:  I have basic python and SQL knowledge, git basics and understandings. Also briefly worked with discord.py library 

 Jacob: Pending Input

 Skills that need to be learned: reading and writing JSON safely in Python. Building a full bot with discord.py beyond the basics. And running a bot as a long-lived service on the VM 

---

## 7. Project Scope & Deliverables

MVP With :

-add, list and complete tasks commands 

- Meeting minutes command 

-Help command. 

-Optional Stretch Goals: reminders, attendance log, weekly summary, priorities. 


---

## 8. Milestones & Timeline
Provide a rough timeline broken into phases.

Phase 1: Approval, design 

Phase 2: Core commands and storage (MVP) 

Phase 3: Testing with classmates, error handling, fixes. 

Phase 4: additional stretch features, documentation, presentation. 


---

## 9. Risks, Constraints & Dependencies
Identify potential challenges.

-Data loss: Tasks could be lost if the bot crashes or restarts, Mitigation: save tasks to a JSON file, and add Bash backup script 

-Reliability: The bot could go offline without anyone noticing. Mitigation: run it as a service or session that restarts automatically, logs errors to a file

 

Time constraints: 

 

About a week of real build time after approval and preparing for presentation due to delay on approval. We will mitigate this by keeping the MVP small, finish it first, and treat everything else as stretch goals. 

One team member was be traveling during the start of the project, and we now have partner who is busy with work giving us minimal time to work. We plan to mitigate this by splitting commands/ workload into independent pieces so we can work asynchronously  

Separate coursework and other responsibilities are another time constraint; We all have jobs, and or sports and other responsibilities we must attend to so this will be a constraint that will have to be considered.

---

## 10. Security, Ethics & Safety Considerations

- Authentication: bot token stored outside of repo, never committed  

- Authorization: only team members can delete or edit tasks 

- Data: task text and usernames only, no sensitive data 

- Logging: Errors logged to a file 

- Ethics: Attendance tracking is visible to the team, not hidden

---

## 11. Team Structure (If Applicable)
Roles:  

Project Lead and primary contact: Devin 

Task Commands: Devin 

Meeting Minutes Command: Harry 

Help command: Jake?

Both testing and documentation roles are not concrete and may change as project develops and as schedules require 

 

Communication: Discord chat plus meeting call at time that fits in schedules. 

Conflict resolution: discuss during meetings and discord chats. 

Workload: split commands evenly, both test and document
---

## 12. Documentation & Knowledge Transfer Plan 

README with setup and commands, a deployment and maintenance guide, and a UVDESK knowledgebase article so another user/student can run, restart and extend the bot 

---

## 13. Faculty/cpt.internal Resources Requested
List any required resources:

- Bot token (provided by instructor) 

- Existing Ubuntu VM (already in use) 

No additional tickets are expected. We will submit one if needed. 

---

## 14. Acknowledgement of Expectations
By submitting this proposal, I acknowledge that:
- This is a self-directed technical project
- I am responsible for research and troubleshooting
- Evaluation will consider process, documentation, and professionalism

**Signature (Name & Date):**

Student 1:  _______Devin Ouellette_____________________ Date: _____11/10/2026__________
Student 2:  _____Harry Garcia_______________________ Date: ____11/10/26___________
Student 3:  ____________________________ Date: _______________
Student 4:  ____________________________ Date: _______________

Instructor: _________Brett Bisesti_____________ Date: __11/30/2026_________
