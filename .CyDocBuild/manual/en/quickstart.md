---
id: quickstart
title: Open your files
description: Create a draft, find repeated text and save your first file.
section: Start here
order: 10
parent: overview
revision: 3
kind: guide
previous: overview#getting-started
next: tour#interface
---

## First edit {#first-work}

**Goal:** create a small document, locate repeated text and save it without touching an existing file. Allow a few minutes. Reader must be open; no project, compiler, Git or assistant provider is required.

```steps
{"items":[{"title":"Create a draft","body":"Press **Ctrl+N**. Click inside the new editor tab.","result":"An untitled, editable document is active.","troubleshooting":"If the sidebar has focus, click the editor before typing. See [interface controls](doc:tour#interface)."},{"title":"Enter a small example","body":"Type three separate lines: `alpha`, `beta`, `alpha`. Keep the repeated word in lower case.","result":"The tab contains three lines and indicates unsaved changes.","troubleshooting":"A read-only file is not needed for this exercise; create a new draft instead."},{"title":"Find the repeated word","body":"Press **Ctrl+F**, enter `alpha` and use **F3** to move to the next result. Leave selection-only search off.","result":"Both occurrences are marked and the active match moves between the first and third lines. The document text stays unchanged.","troubleshooting":"If there is no match, check the query and search scope. See [search checks](doc:troubleshooting#search)."},{"title":"Save your file","body":"Press **Ctrl+S**. Choose a writable folder and a new filename such as `reader-practice.txt`. Confirm the save.","result":"The tab displays the filename and its unsaved-change indicator clears. The file is now on disk.","troubleshooting":"If saving is refused, keep the draft open and follow [save checks](doc:troubleshooting#save)."}]}
```

## Continue with your files {#open-files}

Use Ctrl+O to select one or several files, drag files onto Reader or pass paths on its command line. Choose a syntax for an untitled draft when useful. Ctrl+Shift+S is Save As; Ctrl+Alt+S saves all open documents. Ctrl+Shift+F searches all open buffers, including unsaved drafts.

A `.sln` or `.uproject` opens as text. It does not start an IDE project. Next, follow the [illustrated tour](doc:tour#interface), [safe editing](doc:editing#documents) or [comparison exercise](doc:version-control#compare-practice).

## Close carefully {#close}

Ctrl+W closes the active tab. If changes remain, choose **Save**, **Discard** or **Cancel**. Cancel keeps the document open. Closing Reader uses the same guard. Save useful drafts explicitly: complete session/Undo restoration and durable crash recovery are not supplied.
