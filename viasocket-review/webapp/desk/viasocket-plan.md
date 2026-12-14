# viaSocket plan: emailing sign-in codes for the Plug review desk

Goal: the desk emails its 6-digit sign-in codes and team invites from one Gmail account the team owns.

## Keys

- `VIASOCKET_ORG_ID` = 4160, `VIASOCKET_PROJECT_ID` = projYhfjq3JD, `VIASOCKET_EMBED_SECRET` (given by the developer).
- Stored in the app's server settings on Embarko (env vars of `plug-review-team`) and in a git-ignored `desk/.env` for local tests. Never in git, the page, or logs.
- These replace the Embarko Integrations keys the desk used before (a different viaSocket project).
- The secret was pasted in a chat, so it counts as leaked: once the email works, replace it in viaSocket (embed project, Settings, Signing secret, Replace) and put the new one straight into Embarko's settings for the app.

## Code

- The `viasocket-apps` npm package (0.21.4, Node 20+) replaces the desk's hand-written viaSocket module.
- One fixed viaSocket user id for the team: `plug-review-company` (not a person, so the connection outlives any admin).

## Action

`Send_Email` `v57` on `gmail` (action_id `rowogelpy0h6`), run through the enabled app (`user.enable` once, then `viasocket.runAction`).

| input | who gives it | when |
| --- | --- | --- |
| Gmail account (the connection) | an admin, in the Connect popup on the Team tab | once |
| `to` | the desk's code: the person signing in, or the person invited | per run |
| `subject` | the desk's code: "123456 is your Plug review desk code" / "You are invited…" | per run |
| `messageBody` | the desk's code: the code and how long it works, or the invite link | per run |
| `fromName` | the desk's code: "Plug review desk" | constant |
| `from`, `cc`, `bcc`, `replyTo`, `attachments`, `labelIds` | left out on purpose | — |

## Tests

1. Keys: `listConnections` for the team user answers an empty list (no 401).
2. Gmail: after the admin clicks Connect Gmail, one test email goes to the admin's own address (test target), then one real sign-in code.
3. `npx -y viasocket-apps check desk`, every FAIL fixed.

## Also

- The message "Codes cannot be emailed yet" will say what to do: admins sign in with their password, then connect Gmail on the Team tab.
