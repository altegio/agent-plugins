# <Program name>

<One line: what the program does and for whom.>
Built on Altegio by way <B, C, D or E>: <the way in words>.
Path: <"short: no requirements file, no plan file and no test cases were written", or "short after step N of the full path" with the files that exist, or "full">.
Runs: <where the program runs now, for example "on the owner's computer, started by hand">.
Review: <"none: nobody but the agent that wrote this code has read it", or who read the code and when>.

This program is built with the skill `altegio-build` of the Altegio AI Toolkit. Before you change or run it, open that skill and follow it.

## Plan

The plan the owner agreed to:

1. <line 1 of the plan: the way and why>
2. <line 2: the API actions with their statuses>
3. <line 3: what is missing>
4. <line 4: the rights>
5. <line 5: the owner's own steps>
6. <line 6: where the program runs and why>

## Commands

- Run: `<the command that runs the program>`
- Check: `<the command that runs the checks, or "none">`

## Rules

Every agent that works on this project follows these rules.

1. **Errors.** Check the answer of every call to Altegio. When a call fails, say what failed and stop, or retry as rule 2 allows. The message about a failed call gives the HTTP status and what the answer itself says: its `code` and `title`, or the first 200 characters of its body when it has neither. Name no cause that the answer does not give. Never go on with empty data as if it were real.
2. **Retries.** Retry only after a timeout or a temporary server failure, with a pause, at most three times. Never repeat by itself an action that changes something: report the failure.
3. **Log.** Write one line for each run and for each call to Altegio: the time, what was done, the outcome and the HTTP status. No secrets, no client phones or emails.
4. **Counters.** End each run with one line: how many calls, how many failures, how long it took. A program that runs all the time has an address that answers whether it is alive.
5. **Secrets.** Read them only from environment variables. The file `.env` is listed in `.gitignore`. No secret in the code, the repository, the log or the chat.
6. **API.** Use only the actions and fields from the API description on the portal, through the `altegio-docs` connection. Before you say "done", check every call against it. If the description cannot be read, say that the calls are not checked.
7. **Rights.** The program uses only these rights: <the rights from line 4 of the plan>.
8. **Test Location.** A run or a test by an agent that changes data in Altegio goes only to a Location that the owner called a test Location, and only after the owner's yes in this conversation.
9. **Changes.** When the owner asks to change what the program does and the line `Path:` above says `full`, change `docs/spec.md` first and get the owner's yes. Then change the code. When the change alters a line of the plan above, such as the Locations or the rights, get the owner's yes to the new line, write it into the plan above, and into rule 7 when the rights changed, and only then change the code.
10. **Done.** Say "done" only after the checks ran, and give their outcome with it.
11. **Name.** Every call to Altegio carries a `User-Agent` header with the name of this program and its version, for example `day-plan/1.0`. A call that carries the default name of an HTTP library can be refused with `403` before it reaches the API: the standard library of Python is refused this way.
