# Tested on

What the kit did in each assistant, on a demo mailbox filled with invented mail (a 15-person heating and cooling company). Assistants change often, so check on your own plan before relying on a row.

## The setup and the run it writes

Run on 16 December 2026 in Claude (claude.ai, Team plan, Opus 5.5 Medium) with Outlook, on the demo mailbox: 116 received and 20 sent emails of 30 days, one draft of the owner, his own category "Client A" on three emails. Every result was checked in the mailbox itself, not in the assistant's report.

- **Setup:** four rounds, each answered in one line, about six minutes from the paste to the written prompt. It changed nothing. The connector does not show an email's categories in search results, so the setup asked for the owner's own. The fixed part of the prompt it wrote was the kit's text word for word, twice.
- **First run, by hand:** about eight minutes without a question, 64 emails of one week. 22 "Needs me", 2 "Undecided", 2 "Suspicious", 38 archived (8 with "Finance"), nine drafts, all with "AI Draft" and none on the owner's own draft, "Waiting" on four sent emails (one of them twelve days old), the brief emailed, the memory draft created with the profile, the rules and the notes. "Client A" stayed on all three emails. A sender the profile listed as cold sales stayed in the Inbox as "Undecided", because the calendar holds an appointment with him.
- **Second run, by hand,** after three new emails, three sent ones and two of the assistant's drafts removed: about two minutes. It sorted only the new emails, took "Waiting" off the question that was answered, wrote a new forward draft to the colleague a reply named, noted the two things the owner had done himself, and sent no second brief.
- **Corrections in the chat:** two became rules in the memory draft, one tag came off two emails, and one of the assistant's own drafts was deleted on request (it went to Deleted Items).
- **Setup run again** (about six minutes): it found the memory draft, said how the tags had worked, and proposed only what to change: the rule moved into the profile, one new route from what the owner had forwarded himself, one kind of draft dropped because he had deleted it twice.
- **As a scheduled task:** at the end of the setup the assistant created the hourly task itself when asked. Started with "Run now" on a fresh mailbox, it ran in the cloud with nobody in the chat and no approval: in about five minutes it had tagged, archived, written eight drafts and its memory, and sent no brief, because the hour of the brief had not come. The next run started by itself at its minute: in about two minutes it sorted only the two emails that had arrived since, wrote one forward draft and rewrote the same memory draft, again without a brief. Its report was five lines, not the one line the prompt asks for.
- **Whole flow again on 17 December,** on a fresh mailbox, with this version: the setup (four rounds) wrote a run prompt whose part 2 matched the README word for word; the dry run changed nothing; the first run by hand took about eight minutes: 22 "Needs me", 1 "Undecided", 2 "Suspicious", 42 archived (11 with "Finance"), nine drafts, "Waiting" on five sent emails, "Client A" kept on its three emails, the memory as formatted text with tables. It also set "AI Draft" on the memory draft, which the prompt now rules out. Asked at the end of the setup, Claude created the hourly task at minute 01 with the whole prompt, unchanged.
- **The hourly task through a day, 17 December:** the 07:01 run sorted the one new email and sent no brief; the 08:01 run sent the brief once (formatted, links on "open", 577 words); the 09:01 run found nothing new and sent no second brief. With three new emails and the owner's reply to the brief, the 10:01 run tagged the answer "Needs me" and took "Waiting" off the question, drafted a forward for a routine service request, archived cold sales, and turned the reply into three rules, but left the email the reply was about untouched. With the line that applies a reply to its email, a run started by hand at 10:21 moved that email to a forward draft for the colleague, took "Needs me" off an email the owner said was settled, and updated the rule instead of adding a second one.

## Which assistant, which mailbox

| Assistant | Outlook (Microsoft 365) | Gmail | Other mail servers (IMAP) |
|---|---|---|---|
| Claude (claude.ai) | Works: the runs above. The connector cannot create mail folders, which the kit does not need | Not run with this version; the connector sets labels | No connector: forward to Gmail or Outlook |
| ChatGPT | Works: setup, dry run and first run on 16 December, in a Business workspace with the Outlook plugin. The run prompt it wrote kept part 2 word for word; the run sorted and archived like Claude's, kept the owner's own category, wrote 8 forward drafts and sent one brief. Its Outlook tool refused the memory as formatted text, so the memory is plain text; its tools that send mail take plain text only, so its brief has no links | Not run with this version | No connector |
| Gemini | No connector | Not run with this version | No connector |
| Copilot in Outlook | Analyses the mailbox, declines to change it | Not applicable | Not applicable |
| Grok | Not tested | Not tested | Not tested |

## Scheduled runs

| Assistant | Where a scheduled task is created | Runs alone | Changes and sends mail in a scheduled run |
|---|---|---|---|
| Claude (claude.ai) | The setup offers to create it at its end; or left sidebar → Scheduled → New task. Hourly is the shortest interval. Asked for minute 00, Claude moves an hourly task to the minute it was created (its scheduling tool says so: tasks are spread over the hour); asked for minute 01, it keeps it. "Hourly" in the form has no minute to choose | Yes: the kit's own task started by itself at its minute | Yes, with the task's permissions on "Auto" ("Automatically approve") |
| ChatGPT | In a chat: ask for a scheduled task. Every hour from the minute it was created; no minute to pick. On 16 December the first run created the task without being asked and stored a shorter rewrite of the prompt (2,350 of 3,193 words), running in the same chat every hour: the prompt now forbids both, and the guide says to check the task's text | Yes, with a small test prompt | Yes, after one approval in the chat, with a small test prompt |
| Gemini | In a chat: ask for a scheduled action | Yes, with a small test prompt | No: scheduled actions refuse to change or send mail; it offers a draft |

## Not tested yet

Gemini and Gmail with this version of the kit; a mailbox larger than the reading limit; a whole working day on the hourly schedule.
