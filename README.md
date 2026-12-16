# AI email assistant for business owners

Your own AI assistant (Claude, ChatGPT or Gemini) tags your inbox every hour, drafts the simple replies and forwards, and emails you a brief of your mail every morning. Nothing to install.

## Quick start (20 minutes)

1. **Connect your mailbox** to your assistant:
   - Claude: claude.ai → Plugins → Microsoft 365 or Gmail
   - ChatGPT: chatgpt.com → Plugins → Outlook Email or Gmail
   - Gemini: Settings → Connected apps → Google Workspace (Gmail only)
2. **Open** [Set up your email assistant](prompts/email-setup.md), copy the text in the grey box and paste it into a new chat. It reads the last 30 days of your mail and changes nothing.
3. **Answer** its four short rounds of questions: who you work with, your tags, who on your team gets which mail, and the hour of your morning brief. It recommends an answer to each; reply "ok" or change what you want.
4. **Copy** the prompt it writes for you. This is your run prompt: your profile and a fixed part that is the same for everyone.
5. **Paste** it into a new chat with the words "dry run" after it. It shows what it would do and changes nothing. Then tell it to run.
6. **Schedule it** to run every hour. The first run at or after your brief hour also emails you the brief. The setup page says how in each assistant.

Your Inbox now keeps only what needs you: open your mail on the tag "Needs me". To change your tags or routes later, run the setup again; it reads what the assistant has learnt and proposes only what to change.

## One prompt

The kit is one prompt: the setup. The prompt that runs every hour is not a file in the kit: the setup writes it for you. It has two parts: your profile (your team, your tags, who gets what, the hour of your brief) and a fixed part that is the same for everyone.

You can skip the setup and fill in the profile by hand: the form and the fixed part are in step 3 of the setup prompt. We suggest you run the setup instead. It takes about six minutes and four answers, and without it you lose:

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

Download the skill from [the latest release](../../releases/latest) (`email-setup.skill.zip`) and upload it in claude.ai → Settings → Capabilities → Skills. Then say "set up my email assistant".

---

Works with Outlook and Gmail; details in [docs/tested-on.md](docs/tested-on.md). By [Nexion](https://nexion.com.bo).
