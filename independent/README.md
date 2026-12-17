# independent/

Teaching that is not the University of Greater Manchester: workshops, tutorials,
community sessions, social video. Same deck machinery, different identity.

Nothing here yet. When the first course lands, it gets:

  independent/<course-slug>/W1/D1/S1/01-topic/01-topic.md
    same week/day/session/topic model as university/

and its own theme:

  .vscode/themes/<name>.css   e.g. ai.css, finance.css

Theme rules (see AGENTS.md §4):

  - A theme changes the palette and typography tokens only. Columns, sections,
    layouts, cards and image sizing stay in the shared core.
  - `theme: ugm` in front matter becomes `theme: <name>`.
  - Never fork the layout rules into a second theme; that is how the
    `.columns` / `.cols` split happened last time.
