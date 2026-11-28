# Visual conventions

The [project logo](../assets/brand/unified-lab.png) uses the owner-supplied
purple dual-GPU illustration. The supplied illustration is rigidly rotated 17 degrees clockwise to align
the GPU cards horizontally, then framed in an upright 1024 × 1024 white
square. No elements are redrawn or stretched. The illustration is branding, not
a depiction of two physical GPUs in the reference station. The project name
remains real text in the README.

The chart theme uses a pale lavender surface, deep plum text and violet/orchid
series. The presentation is an original SVG implementation inspired by
[Nivaaz Sehmbhi's Modern Purple Graph Design with Design System](https://www.figma.com/community/file/1428370901779055606/modern-purple-graph-design-with-design-system)
(CC BY 4.0). No Figma template assets are imported. Shared tokens live in
`validation/chart_theme.py`. A fixed light card keeps labels legible in both
GitHub themes. Data labels and grouping convey meaning independently of color. Compact
GitHub-style typography, inset content and slim bars reduce visual weight.

Architecture diagrams retain GitHub's native Mermaid theme. Solid connectors
show flow, ownership transitions or a labelled dependency; dashed connectors
mark optional paths or supporting relationships.

| Figure | Source | Regeneration |
|---|---|---|
| Project mark | [Square PNG](../assets/brand/unified-lab.png) | Preserve the supplied illustration and square aspect |
| Architecture and flows | README and linked Mermaid blocks | Edit the fenced source |
| Reference fan RPM | [Cooling data](../validation/cooling.csv) | `python3 validation/render-cooling.py` |
| P3 memory observations | [Memory data](../validation/p3-memory.csv) | `python3 validation/render-p3-memory.py` |

Charts use a zero baseline, exact measured values and labelled units. L0 and
L1 are separate memory pools. Observations are discrete snapshots, not
continuous time series. Missing values are not inferred. Markdown evidence
tables remain available on narrow screens.
