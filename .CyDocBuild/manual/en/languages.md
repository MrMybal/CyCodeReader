---
id: languages
title: Syntax highlighting
description: Choose a built-in or plugin syntax mode.
section: Work with files
order: 60
parent: editing
revision: 5
kind: guide
previous: editing#documents
next: syntax-plugins#zig-and-zon
---

## Built-in modes {#syntax}

The shared CyUI catalogue provides more than 100 modes including C/C++, C#, Rust, Java, JavaScript/TypeScript, HTML/CSS, Python, Lua, JSON, Markdown, HLSL, GLSL, Verse and logs. The Syntax menu groups them alphabetically and filters by name/extension. Automatic uses file associations; an explicit selection changes display without editing text. Logs distinguish Error and Warning lines.

Rust, Java, JavaScript/JSX, TypeScript/TSX, HTML and CSS also use incremental Tree-sitter parsing, with HTML script/style regions. Other modes use the catalogue/lexical adapters as available. [Syntax plugins](doc:syntax-plugins#definitions) can add associations or token providers.

## Scope {#services}

Colouring does not install a compiler or provide language-server completion, rename, debugger or project semantics. Those IDE services belong to CyCode. A syntax engine works without installing Rust, Java or Node.js.

## Verse {#verse}

Files ending in `.verse`, including generated `.digest.verse` files, select Verse
automatically. Highlighting covers keywords, primitive types, `@editable`
attributes, `<public>` / `<suspends>` specifiers, call names, numbers, strings
and interpolation expressions. `#`, nested `<# ... #>` and indented `<#>`
comments retain their state across lines.

```verse
score_counter := class:
    var Score:int = 0
    Add(Amount:int)<transacts>:void =
        set Score += Amount
```

This syntax mode does not start a Verse language server or compile UEFN projects.
Verse compilation and live Fortnite integration are not included.
See the [Book of Verse](https://verselang.github.io/book/00_overview/) for the language.

## Code colours {#colours}

The shared CyUI palette uses orange strings and green comments across syntax modes, with blue keywords, mauve types and turquoise functions where the mode classifies them. Comment annotations such as TODO retain the comment colour. Theme contrast can adjust the shade. Plain text keeps the normal code foreground; strings are quoted text classified by the selected syntax.
