---
id: version-control
title: Compare files and Git revisions
description: Review read-only snapshots of live tabs and repository data.
section: Work with files
order: 120
parent: editing
revision: 3
kind: guide
previous: search#results
next: settings#appearance
---

## Compare {#providers}

Compare selects two live tabs, an external disk file or the last saved version. Unsaved text is included. Choose side-by-side/unified layout, search and previous/next change. Both sides share the scrolling canvas. Source documents and disk files are unchanged. Refresh stale snapshots after editing.

## Try comparing two drafts {#compare-practice}

**Goal:** see a text difference without editing either source. You need two ordinary documents; neither Git nor saved files are required.

```steps
{"items":[{"title":"Prepare two documents","body":"Use Ctrl+N twice. Put `status = draft` in one tab and `status = ready` in the other.","result":"Two distinct editable tabs are open.","troubleshooting":"Paged documents are not used in whole-text comparisons; use small drafts for this exercise."},{"title":"Choose both sides","body":"Open Compare → Compare files. Select the two tabs as Left document and Right document, then choose Compare.","result":"A read-only comparison highlights the changed line.","troubleshooting":"Choose two different tabs. See [comparison checks](doc:troubleshooting#git) for optional Git providers."},{"title":"Review without applying","body":"Switch between split/unified views and previous/next change. Close the comparison when finished.","result":"The drafts still contain their original text. Comparison does not merge or save them. Refresh the snapshot after further edits."}]}
```

## Git comparisons {#git}

Install Git in PATH and keep the bundled Git file comparisons plugin enabled. Its menu detects the active file's local repository. Compare the buffer with HEAD/index or review HEAD-to-index staged changes. The code/line context menu opens file or selection history, following renames, with differences against a parent, buffer or another selected revision.

These are local read-only operations. Reader does not stage, commit, push or pull. Git context and comparison providers use the [plugin contract](doc:comparison-api#contract); missing Git, untracked files and unsupported content are reported explicitly.
