```mermaid
flowchart TD
  Q{"What are you setting?"} --> T["Text or an app"] --> S["<b>Arbux Sans</b>"]
  Q --> C["Code or columns"] --> M["<b>Arbux Mono</b>"]
  Q --> D["For dyslexic readers<br>or children"] --> E["<b>Arbux Easy Read</b>"]
  Q --> H["School handwriting"] --> J["<b>Arbux Joined</b>"]
  Q --> P["Tiny 8px labels"] --> X["<b>Arbux Micro</b>"]
  Q --> O["Emoji"] --> K["<b>Arbux Colour</b>"]
```

## Good settings to start from

| Where | Size | Line height |
|---|---|---|
| Long reading | 18px | 1.6 |
| Notes and body text | 16px | 1.6 |
| Cards and interface | 14px | 1.5 |
| Labels | 12px | 1.4 |
| Small print, short passages only | 11px | 1.5 |

Keep lines to about 65 characters. Arbux runs wider than most screen fonts: about 13% wider than the Mac system font at 16px.
These settings have not been tested with readers yet.

## Good to know

- **Arbux Joined in Word:** tick *Use Contextual Alternates* under Font, Advanced, or the letters stay apart. Not tried in Word yet: [issue 145](https://github.com/rogerbucks/arbux-font/issues/145).
- **Arbux Colour on a web page:** name it before Arbux Sans, or some signs lose their colour.
- **Installing:** use the TTF files or the OTF files, not both. They share the same names.

Every setting and its reason: [design spec, section 6](https://github.com/rogerbucks/arbux-font/blob/main/docs/design-spec.md#6-recommended-text-settings).
How to install or link the fonts: [README](https://github.com/rogerbucks/arbux-font#install).
