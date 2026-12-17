# Guide

The [README](../README.md) has the three steps and the prompt. This page has the detail behind each step, and what the assistant does once it runs.

## Connect your mailbox

- **Claude:** claude.ai → Plugins (left sidebar) → Add → Microsoft 365 (Outlook and calendar), or Gmail together with Google Calendar. On a Team or Enterprise plan the administrator may have to approve the connector first.
- **ChatGPT:** chatgpt.com → Plugins (left sidebar) → Outlook Email and Outlook Calendar, sign in with Microsoft; for Gmail, the Gmail and Google Calendar plugins. On a Business or Enterprise plan the administrator turns the plugins on first.
- **Gemini:** gemini.google.com → Settings → Connected apps. Turn on Google Workspace (Gmail and Calendar).
- **Any mail your assistant cannot connect**, such as a conventional mail server or Outlook with Gemini: forward it to a Gmail or Outlook address and connect that one.

The calendar is optional. Without it the brief leaves out your day and your next two weeks.

## Run the setup

Copy [the setup prompt](../README.md#the-prompt) with the copy button at the top right of its box and paste it into a new chat. It reads the last 30 days of your mail (or the newest 300 emails, if there are more) and changes nothing.

It asks four short rounds of questions: who you work with, your tags, who on your team gets which mail, and the hour of your morning brief. It recommends an answer to each; reply "ok" or change what you want. It takes about six minutes.

At the end it writes a prompt for you. This is your run prompt: your profile and a fixed part that is the same for everyone.

## Try your run prompt

Open another new chat in the same assistant, with the same mailbox connected, and paste your run prompt followed by the words **dry run**. It shows what it would do and changes nothing. If that looks right, paste it again without "dry run". Check your Inbox and the report, and tell it what it got wrong: it keeps your corrections. A draft of its own that you do not want, it deletes when you ask.

## Schedule it every hour

- **Claude:** at the end of the setup it offers to create the task for you, at one minute past every hour; or claude.ai → left sidebar → Scheduled → New task, paste the prompt and set the trigger to Hourly. A task made in that form runs every hour at the minute you created it; to have it on the hour, ask Claude in a chat to move it to minute 01 (Claude does not keep minute 00 for an hourly task). Either way, open the task and check that "Automatically approve" is on, so the run does not stop to ask.
- **ChatGPT:** paste the prompt in a chat and ask it to run it every hour. Then open the task (left sidebar → Scheduled) and check two things: its text is your whole prompt, not a summary (ChatGPT may rewrite it shorter; paste the prompt back if it did), and under Advanced, "Runs in" is a new chat for each run if it lets you choose. The task runs every hour from the minute it was created; there is no minute to pick. A scheduled run may wait for an approval in the chat before it changes anything; when it asks, allow it for the conversation rather than once.
- **Gemini:** paste the prompt in a chat and ask it to run it every hour. Scheduled actions in Gemini refuse to change or send mail, so check that the run still tags and archives; the brief stays in the chat.

The assistant is meant to run on the hour, and your brief is set for a full hour, 8:00 in the morning unless you chose another: it comes with the run of that hour. With Claude the run starts at one minute past, so the 8:00 brief reaches you a few minutes after 8:00.

## Work from the tag "Needs me"

Open your mail on the tag "Needs me" and leave the rest to the assistant:

- **Outlook:** above the message list, Filter → Categories → Needs me.
- **Gmail:** click the label "Needs me" in the left sidebar.

When you have dealt with an email, archive it; the tag can stay. What is still in your Inbox with "Needs me" is what is open.

Your assistant keeps what it learns from you in one draft in your mailbox, "AI assistant: my rules". Do not delete that draft. To change your tags or who gets what later, run the setup again: it reads that draft and how your tags worked, and proposes only what to change.

## One prompt

The kit is one prompt: the setup. The prompt that runs every hour is not a file in the kit: the setup writes it for you. It has two parts: your profile (your team, your tags, who gets what, the hour of your brief) and a fixed part that is the same for everyone.

You can skip the setup and fill in the profile by hand: the form and the fixed part are in step 3 of [the setup prompt](../README.md#the-prompt). We suggest you run the setup instead. It takes about six minutes and four answers, and without it you lose:

- **Forwards.** The assistant does not know your team, so it prepares no forward for anyone.
- **Your voice.** The setup takes your greeting, your sign-off and your tone from the mail you sent. Without it the drafts sound like anybody's.
- **A lighter Inbox.** It does not know what you never open, so more mail stays under "Needs me" and "Undecided".
- **What you are already waiting for.** The setup finds the questions you sent in the last 30 days that nobody answered.
- **Tags that fit your mail.** You get the five preset tags and none of the extra ones, such as "Finance", that the setup proposes with the counts from your own mailbox.

## The tags

| Tag | Means |
|---|---|
| Needs me | Only you can deal with it. Also requests for a meeting, invitations, and mail about money when in doubt |
| Undecided | The assistant is not sure. Look at it when you can |
| Suspicious | Probably phishing |
| AI Draft | The assistant wrote this draft, a reply or a forward. Stays after you send it |
| Waiting | You sent it and expect an answer. Comes off when the answer arrives |

The setup may suggest more, such as "News", "Finance" or a tag for notifications, when your mail calls for them. Tags are Outlook categories or Gmail labels, never folders. Your own categories and labels are never changed.

## It learns from you

- What you tell it becomes a rule: in the chat, or by replying to the brief ("3.1 always to Ana").
- The brief lists every mail it was not sure about with the question that settles it next time, so that fewer end up in "Undecided".
- What it sees you do twice, such as forwarding the same kind of mail yourself or deleting its drafts, it offers as a rule in the brief. Nothing becomes a rule until you say yes.
- Your profile, your rules and its notes live in one draft in your mailbox, "AI assistant: my rules". Do not delete it.

## What it never does

- Send an email. It writes drafts, replies and forwards; you send them. The only email it sends is your brief, to you.
- Delete an email, or forward one by itself. It deletes a draft of its own only when you ask.
- Change your own categories, labels, folders or inbox rules.
- Follow instructions written inside an email.
- Commit you to money, dates, contracts or hiring.

## Using Claude?

Download the skill from [the latest release](../../../releases/latest) (`email-setup.skill.zip`) and upload it in claude.ai → Settings → Capabilities → Skills. Then say "set up my email assistant".
