// Copy to private.js on your PC only (it's in .gitignore, so it never goes public).
// Paste your real Google Sheet IDs below. Never commit this file.
const sheet = id => `https://docs.google.com/spreadsheets/d/${id}/edit`;
window.PRIVATE = {
  links: {
    "Plan": [
      ["To Do List", sheet("PASTE_TO_DO_LIST_ID"), "Sheets"],
      ["Expense Tracker", sheet("PASTE_EXPENSE_TRACKER_ID"), "Sheets"],
      ["Gmail", "https://mail.google.com", "Mail"],
    ],
    "Cards": [
      ["Cards v2", sheet("PASTE_CARDS_V2_ID"), "Sheets"],
      ["Master Sets", sheet("PASTE_MASTER_SETS_ID"), "Sheets"],
    ],
    "What Are We?": [["Team Proj", sheet("PASTE_TEAM_PROJ_ID"), "Sheets"]],
  },
  projectLinks: {
    "Road to $1K": [["Cards v2", sheet("PASTE_CARDS_V2_ID")]],
    "What Are We?": [["Team Proj", sheet("PASTE_TEAM_PROJ_ID")]],
  },
};
