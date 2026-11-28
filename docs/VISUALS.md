# Visual conventions

The Unified Lab mark consists of three guest nodes joined to one U-shaped
backbone and shared substrate. The editable [SVG logo](../assets/brand/unified-lab.svg)
uses graphite, slate and muted teal, with a fixed dark tile for contrast in
both GitHub themes. Keep the mark's aspect ratio and surrounding whitespace;
use the project name as real text rather than embedding it in the logo.

Diagrams use GitHub's native Mermaid theme so its text, connectors and
backgrounds can follow the reader's theme. Labels identify actual components
and decisions. Solid connectors show flow, ownership transitions or an
explicitly labelled dependency. Dashed connectors denote optional paths or
supporting relationships.

Charts use a light neutral card with graphite type, slate and muted teal series,
and labelled units. Series and observations have text labels so color is
supplementary. A fixed card background keeps labels legible against both page
themes. Markdown tables provide the underlying comparisons on narrow screens.

| Figure | Editable source | Regeneration |
|---|---|---|
| Project mark | [Logo SVG](../assets/brand/unified-lab.svg) | Edit the SVG geometry |
| Architecture and flows | README and linked Markdown Mermaid blocks | Edit the fenced source |
| Reference fan RPM | [Cooling data](../validation/cooling.csv) | `python3 validation/render-cooling.py` |
| P3 memory observations | [Memory data](../validation/p3-memory.csv) | `python3 validation/render-p3-memory.py` |

Chart values are discrete observations with receipt labels. Configured
capacities are in tables. Use a zero baseline for bar lengths and annotate
missing or unmeasured data explicitly.
