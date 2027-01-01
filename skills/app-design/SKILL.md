---
name: app-design
description: "The look of the owner's web apps, and the draft the owner accepts before anything visible is built. Use when planning, drafting, building or reviewing a page or any visible change of a web app. Not for landing pages and documentation."
license: Apache-2.0
---

# app-design

Adds to `web-app`, `web-design` and `ui-components` of the plugin `ostendorf-cloud-skills` and to `web-stack`. For every web app, not for landing pages and documentation.

The HTML files in `drafts/` are accepted drafts with invented data. Open the closest one in a browser before you start. Build with the parts of `ui`, never copy the markup of a draft. When a part of `ui` looks different from the draft, adapt the part or how the page uses it. It is no reason for another look.

## Draft first

1. Every visible change starts with a draft: a picture of the page, on a computer and a phone, with invented data.
2. The owner accepts the draft before anyone builds. Nobody else can accept it, neither an agent nor a reviewer.
3. The task names the accepted draft, so the implementer and the reviewer both work with it.
4. The finished page looks like the draft: same order, grid, sizes, controls and marks. Only real data, the second theme and what the task names may differ. A reason in the pull request is no permission.
5. When a function or a value has no place in the draft, put it behind a click. When that does not work either, ask the owner before you build it.
6. The implementer opens the draft first. With several pages, finish one, lay it beside its draft at 1440 and 360 pixels, then build the others the same way. The pull request shows draft and page side by side.
7. The reviewer renders both. Every visible difference that the task does not allow is a blocking finding, also one with a reason.

No accepted draft in the task: stop and ask the owner. Repairing a fault without a new look needs none.

## A page

- Title and one short sentence at the left, the main action at the right.
- The most important figures come first, in one strip of up to four.
- Use the width: tiles and groups stand side by side, and lists keep columns. Do not stack everything in one column.
- On a wide screen every page is at most 1280 pixels wide and stands in the middle of the space beside the navigation, settings at most 880. Tiles fill this width with more in a row. A list row is never stretched until its name and its switch stand far apart.
- Compare every page with its draft at 390, 1440 and 2560 pixels, also pages whose content did not change.
- Settings that people rarely change, such as grouping and sorting, go into one menu button at the top right, not into a bar.
- Explain in a few words. Longer text goes behind a link or into the documentation. Never show the same text twice, an internal ID, a raw address or a technical value that nobody can act on.

## Color

- Every account, bank, contract, service or category has a mark: its logo, otherwise a colored tile with an icon or two letters. The same thing has the same color on every page.
- The color of the product stays for the main action, a chosen item and good states. Income is green, a fault red. Color is never the only sign.

## Navigation, account and settings

- More than seven entries in the navigation stand in named groups, each entry with an icon. The overview comes first, without a group. A step inside a page is a button there, not an entry.
- Every app has the same two pages, opened from the menu at the name of the person at the bottom left. **Your account** holds what belongs to the person: profile, sign-in, devices, language, appearance, API keys, export, delete. **Settings** holds what belongs to the app: AI, notifications and its own options. Nothing stands on both.
- Both pages come from `ui`. No app builds its own.

## Charts

- Bars with rounded ends, thin lines, a quiet grid, one axis. The last value is written at the end of a line.
- With two or more series a legend stands above. A switch to a table is in the corner of the card.
- An estimate shows its range and says in one sentence that it is one.

## Rows and tiles

- Things of one kind use one component. They look the same and open the same way, also when one is income and the other an expense, or when they come from different features.
- A click on a row or a tile opens its details in a panel at the side. Editing, documents and deleting are there, not in the row.
- A row has buttons only when it asks for a decision, such as accepting a suggestion, or when a fault needs one click.
- A thing stands on a page once.
- Buttons that stand together have the same height, width and colors, also those of sign-in providers. Only the main action has the color of the product. Every provider shows its own logo.
- Connections to other services are tiles: mark, name, state, last sync. Services to add are tiles below them.
- On and off is a switch. One of a few choices with an explanation is a set of tiles.

## Accepted drafts

From Cashflut, accepted on 30 December 2026.

| File | Shows |
|---|---|
| `connections.html`, `connection-open.html` | tiles for connections, panel with a switch for each account |
| `recurring.html`, `recurring-open.html` | figures, equal rows for income and expenses, suggestions below them, panel with details |
| `accounts.html`, `accounts-edit.html` | groups side by side, the menu for grouping, editing an arrangement |
| `overview.html` | the most important figure, what needs the person, three cards |
| `overview-period.html`, `overview-period-open.html` | overview from salary to salary: what is left after the contracts still to come, panel for the period |
| `transactions.html`, `transaction-open.html` | search and few filters, groups by day, panel for editing |
| `statistics.html`, `net-worth.html`, `forecast.html` | figures, charts, lists beside them |
| `budgets.html`, `goals.html` | tiles with progress |
| `household.html` | people, shares, shared accounts, the short menu |
| `household-shares.html`, `household-person.html` | panels to change the shares and one person |
| `settings.html` | settings of an app: the areas as tabs at the top, then groups of switches |
| `transactions-wide.html` | the width of a page on a wide screen |
| `household-share.html` | choice how the household counts for a person, contracts of the person and of the household |
| `categories.html`, `category-open.html` | categories with a color and an icon, panel to choose them |
| `account.html` | the account page of every app and the menu at the name |
| `email.html` | the layout of every email an app sends: head in the color of the app, facts as a small table, one button |
| `keycloak-sign-in.html` | the sign-in page of accounts.ostendorf.cloud, in dark and light |
| `alert-board.html`, `alert-board-open.html` | Alert Board: alerts grouped by the judgment, one row for each cause, panel with the judgment first |
| `alert-board-integrations.html`, `alert-board-integrations-open.html` | Alert Board: connected systems as tiles, panel with the rules for automatic tasks |
| `windkraft-overview.html`, `windkraft-task-open.html`, `windkraft-runners.html` | Windkraft: what needs the person first, then what runs, panel of a task with the approval on top, runners with their slots |
| `solobill-overview.html`, `solobill-invoices.html`, `solobill-invoice-open.html` | Solobill: open amounts and a list of what is to do, invoices with one state each, panel of an invoice |
| `solobill-invoice-write.html`, `solobill-expense-receipt.html` | Solobill: write an invoice with the live PDF beside it, book an expense with the receipt on the left |
| `solobill-api-tokens.html`, `solobill-api-token-create.html`, `solobill-api-token-confirm.html` | API tokens in the settings: one list, panel to create one, a confirmation with one button when the sign-in is old |
| `inbox-agent-finish.html`, `inbox-agent-rules.html` | Inbox Agent: finish a mail and remember its folder as a rule, rules in two groups by when they act |
| `my-wishes-api-keys.html`, `my-wishes-api-keys-mcp.html` | My Wishes, accepted on 1 January 2027: panel of the API keys with steps for connecting a program, command line first, MCP second |
| `cv-pdf.typ` | The CV as PDF from the CV service, accepted on 1 January 2027. It is a Typst file, two pages of A4, without letter spacing |
| `rules.html`, `rule-open.html` | list of rules with conditions as chips and a filter, editor in a side panel with a preview of what changes |
| `ai-settings.html`, `ai-settings-household.html` | on or off, what the model gets, choice of the model with its facts in the tile, automatic categories with a slider |

The sign-in page of every app and the pages of Calbridge, accepted on 31 December 2026. `sign-in` is drawn with the colors of Calbridge, every app uses its own.

| Draft | Page |
|---|---|
| `sign-in` | Sign-in with password, passkey, email link and providers |
| `calbridge-calendars`, `calbridge-calendars-open` | Connected calendar accounts as tiles, one opened at the side |
| `calbridge-connections`, `calbridge-connections-open` | Connections between calendars, one opened at the side |
| `calbridge-shares` | Shares, one tile for each person |
