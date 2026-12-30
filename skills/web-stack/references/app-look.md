# The look of the apps

For every web app, not for landing pages and documentation. The owner chose it on 30 December 2026. The HTML files in `app-look/` are the accepted drafts, with invented data. Open one in a browser before you build a page. Build with the parts of `ui`, never copy the markup of a draft.

## Show it first

- A visible change starts with a draft picture that the owner accepts. No accepted draft in the task: stop and ask for it. Repairing a fault without a new look needs none.
- Put pictures of the finished page into the pull request, on a computer and a phone, light and dark.

## A page

- Title and one short sentence at the left, the main action at the right.
- The most important figures come first, in one strip of up to four.
- Use the width: tiles and groups stand side by side, and lists keep columns. Do not stack everything in one column.
- Settings that people rarely change, such as grouping and sorting, go into one menu button at the top right, not into a bar.
- Explain in a few words. Longer text goes behind a link or into the documentation. Never show the same text twice, an internal ID, a raw address or a technical value that nobody can act on.

## Color

- Every account, bank, contract, service or category has a mark: its logo, otherwise a colored tile with an icon or two letters. The same thing has the same color on every page.
- The color of the product stays for the main action, a chosen item and good states. Income is green, a fault red. Color is never the only sign.

## Rows and tiles

- Things of one kind use one component. They look the same and open the same way, also when one is income and the other an expense, or when they come from different features.
- A click on a row or a tile opens its details in a panel at the side. Editing, documents and deleting are there, not in the row.
- A row has buttons only when it asks for a decision, such as accepting a suggestion, or when a fault needs one click.
- A thing stands on a page once.
- Connections to other services are tiles: mark, name, state, last sync. Services to add are tiles below them.
- On and off is a switch. One of a few choices with an explanation is a set of tiles.

## Drafts

| File | Shows |
|---|---|
| `connections.html`, `connection-open.html` | tiles for connections, panel with a switch for each account |
| `recurring.html`, `recurring-open.html` | figures, suggestions, equal rows for income and expenses, panel with details |
| `accounts.html`, `accounts-edit.html` | groups side by side, the menu for grouping, editing an arrangement |
| `ai-settings.html` | a switch, a choice of two tiles, a short overview instead of long text |
