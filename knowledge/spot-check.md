# Spot check (ADR-0006 D8 step 5)

Random 10 % sample (min 5) of findings with semantic: pass. Seed 20261207. A human fills the verdict column.

| id | claim | quote | locator | verdict |
|---|---|---|---|---|
| f-spec-inconsistency-phase1-vs-min8 | Roadmap Phase 1 plans 4-8 channels while the topology section sets a minimum of 8 channels, so the first phase may fall below the stated minimum. | \| **Phase 1 / Фаза 1** \| 4–8 channels / 4–8 каналов \| | archive/README_2026-11-19_pre-showcase.md:218 | |
| f-spec-mcu-auxiliary | MCU-based clocks are experimental and are not a precise time source; they serve only as an auxiliary channel. | ⚠️ **EN:** MCU is not a precise time source — used only as an auxiliary channel. | archive/README_2026-11-19_pre-showcase.md:121 | |
| f-guides-limitations-quartz-mcu-wireless | The study states three limitations: quartz is not absolute time, an MCU is not a precision time source, and a wireless link is not precise measurement. | - Quartz is not absolute time. An MCU is not a precision time source. A wireless link is not precise measurement. | guide/DESIGN.md:102 | |
| f-guides-patent-applications-not-granted | The study states that the patent rows on its ecosystem page are applications, not granted patents, that their status is not established by the repository, and that none is the IP basis for QTDSA. | **An application is not a granted patent.** The patent rows below are applications listed for ecosystem context | guide/ECOSYSTEM.md:13 | |
| f-spec-ui-scale-nanoseconds | The UI is specified to scale down to nanoseconds, although the measurement core targets picosecond resolution. | - Scale down to nanoseconds / Масштаб до наносекунд | archive/README_2026-11-19_pre-showcase.md:183 | |
