<a name="qtdsa--quantum-grade-time-deviation-sensor-array--массив-сенсоров-отклонения-времени-квантового-класса"></a><a name="quick-navigation--быстрая-навигация"></a><a name="overview--обзор"></a><a name="en"></a><a name="ru"></a><a name="technical-specification--техническое-задание"></a><a name="1-system-concept--концепция-системы"></a><a name="2-architecture--архитектура"></a><a name="3-sensor-array--массив-датчиков"></a><a name="4-measurement-core--измерительное-ядро"></a><a name="5-reference-system--эталон"></a><a name="6-delay-compensation--компенсация-задержек"></a><a name="7-communication--связь"></a><a name="8-software--программное-обеспечение"></a><a name="9-ui--интерфейс"></a><a name="10-environmental-factors--внешние-факторы"></a><a name="11-experimental-modes--режимы"></a><a name="12-hardware-blocks--аппаратные-блоки"></a><a name="13-limitations--ограничения"></a><a name="roadmap--дорожная-карта"></a><a name="structure--структура"></a><a name="issue-templates--шаблоны-задач"></a><a name="en--implement-multi-channel-time-deviation-measurement-core"></a><a name="ru--реализация-многоканального-ядра-измерения-отклонений-времени"></a><a name="research-team--команда"></a><a name="security--безопасность"></a><a name="data-classification--классификация-данных"></a><a name="patent-connection--связь-с-патентом"></a><a name="asrp-ecosystem--экосистема-asrp"></a><a name="related-research-repositories--связанные-исследовательские-репозитории"></a><a name="patent-portfolio--патентный-портфель"></a><a name="contact-information--контактная-информация"></a><a name="navigation-index--навигационный-индекс"></a>

**English** · [Русский](README.ru.md)

# QTDSA — Quantum-Grade Time Deviation Sensor Array

<picture><source media="(max-width: 600px)" srcset="guide/assets/banner/hero-banner-mobile.en.svg"><img src="guide/assets/banner/hero-banner.en.svg" alt="QTDSA: concept stage, sensor types, channels and roadmap"></picture>

<details><summary>Figure description</summary>

Hero banner: QTDSA concept stage, 4 sensor types, 8 to 64 channels, 4 roadmap phases, none started.

</details>

<div align="center">

**<!-- claim:s-qtdsa-array-definition -->Advanced multi-channel system for ultra-precise measurement of time and frequency deviations using heterogeneous oscillator arrays<!-- /claim:s-qtdsa-array-definition -->**

[![ASRP](https://img.shields.io/badge/ASRP-Research-blue)](https://github.com/AdvancedScientificResearchProjects)
![Language](https://img.shields.io/badge/Language-EN%2FRU-brightgreen)
![Status](https://img.shields.io/badge/Status-Concept%20%2F%20Design%20Stage-yellow)
![Sensor types](https://img.shields.io/badge/sensor_types-4-blue)
![Channels](https://img.shields.io/badge/channels-%E2%89%A5_8_(target_16%E2%80%9364)-blue)
![Roadmap](https://img.shields.io/badge/roadmap-0_of_4_phases_started-lightgrey)
![Hardware](https://img.shields.io/badge/hardware-none_built-red)

**Part of Advanced Scientific Research Projects (ASRP) Ecosystem**

</div>

> **Reading guide.** <!-- claim:f-spec-no-validated-result -->Badges and numbers describe the design, not measurements. Nothing here is a validated result.<!-- /claim:f-spec-no-validated-result -->
> Numbers are design targets and specification values unless a page says otherwise; see [Claimed vs shown](#claimed-vs-shown).

---

<div align="center">

[![💛 Support our work / Поддержать](https://img.shields.io/badge/💛%20Support%20our%20work-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/en/patrons)

> **If this work is valuable to you — support us.** 7 patron tiers from Principal Philanthropist to Individual Contributor.
>
> **Support:** <https://asrp.tech/en/patrons>
> **Investment inquiries:** _pending — provide URL when available_<!-- /claim:f-guides-open-investment-contact-pending -->

</div>

---

## Quick navigation

| Section | What it covers · Status · Full page |
|---|---|
| 🧭 [Overview](#overview) | What is measured and how, why it exists · Concept defined · [guide/STUDY.md](guide/STUDY.md) |
| 🔬 [Claimed vs shown](#claimed-vs-shown) | Each claim, its source line, its state; open questions · Read this first · [guide/EVIDENCE.md](guide/EVIDENCE.md) |
| ⚙️ [Technical specification](#technical-specification) | Architecture, sensors, measurement core, delay model · Defined, no hardware built · [guide/DESIGN.md](guide/DESIGN.md) |
| 🗺️ [Roadmap](#roadmap) | Four phases · 0 of 4 started · [guide/DESIGN.md](guide/DESIGN.md#roadmap) |
| 📁 [Structure](#structure) | Planned repository layout · Planned, not created · [guide/DESIGN.md](guide/DESIGN.md#planned-structure) |
| 🧩 [Issue templates](#issue-templates) | Reference task for the measurement core · Defined · [guide/DESIGN.md](guide/DESIGN.md#issue-template) |
| 👥 [Research team](#research-team) | <!-- claim:f-guides-team-roster-tbd -->Contributors · Not yet published · [guide/STUDY.md](guide/STUDY.md#research-team)<!-- /claim:f-guides-team-roster-tbd --> |
| 🔒 [Security](#security) | Data classification levels · Standard, applies · [guide/ECOSYSTEM.md](guide/ECOSYSTEM.md#data-classification) |
| 📜 [Patent connection](#patent-connection) | IP basis, if any · No QTDSA filing · [guide/ECOSYSTEM.md](guide/ECOSYSTEM.md#patent-connection) |
| 🌐 [ASRP ecosystem](#asrp-ecosystem) | Sibling repositories and patent applications · Current · [guide/ECOSYSTEM.md](guide/ECOSYSTEM.md) |
| ✉️ [Contact](#contact) | Organization contact · Current · [guide/ECOSYSTEM.md](guide/ECOSYSTEM.md#contact) |

---

## Overview

QTDSA is a hardware, firmware and software concept for a multi-channel system.<!-- /claim:s-qtdsa-concept-definition --> <!-- claim:f-spec-principle-indirect -->It infers time deviation
indirectly: it measures phase and frequency instability<!-- /claim:f-spec-principle-indirect --> across a heterogeneous array of independent<!-- claim:f-spec-heterogeneous-array -->
oscillators (quartz, TCXO, OCXO and experimental MCU-based clocks)<!-- /claim:f-spec-heterogeneous-array -->, compensates for cable, hardware and
communication delays, and visualizes the result at high resolution.

**Key principle:** the system does not measure time directly. It measures phase, frequency and their
fluctuations, and infers time deviation from them. <!-- claim:f-spec-not-a-clock -->**This system is not a clock — it is a detector of instability.**<!-- /claim:f-spec-not-a-clock -->

Full page: [guide/STUDY.md](guide/STUDY.md) (what the study is, why it exists, what it depends on).

## Claimed vs shown

**Status: concept / design stage.** This repository defines the specification, the architecture and the
roadmap only. <!-- claim:f-spec-concept-stage-no-hardware -->No hardware has been built, no firmware written and no measurement data collected.<!-- /claim:f-spec-concept-stage-no-hardware --> The
table below separates what the README states from what the repository shows.

<picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/claimed-vs-shown-mobile.en.svg"><img src="guide/assets/diagrams/claimed-vs-shown.en.svg" alt="Claimed versus shown: five design claims and their state"></picture>

<details><summary>Figure description</summary>

Five design claims of the README and their state in the repository: design targets, a formula, a plan and an unasserted patent basis; nothing is measured or built.

</details>

Full page: [guide/EVIDENCE.md](guide/EVIDENCE.md) (every row with its source line, and the open questions).

## Technical specification

The specification covers thirteen areas: system concept, architecture, sensor array, measurement core,
reference system, delay compensation<!-- /claim:s-qtdsa-spec-thirteen-areas -->, communication, software, UI, environmental factors, experimental modes,
hardware blocks and limitations. Headline values: <!-- claim:f-spec-channels-min8-target16-64 -->a minimum of 8 channels with a 16–64 channel target<!-- /claim:f-spec-channels-min8-target16-64 -->;<!-- claim:f-spec-resolution-10-50ps -->
a resolution of 10–50 ps<!-- /claim:f-spec-resolution-10-50ps -->; <!-- claim:s-qtdsa-quartz-range-fpga -->quartz resonators from 32 kHz to 50 MHz; an FPGA measurement core with a TDC.<!-- /claim:s-qtdsa-quartz-range-fpga --><!-- claim:f-spec-mcu-auxiliary -->
MCU clocks are experimental and only an auxiliary channel.<!-- /claim:f-spec-mcu-auxiliary -->

<picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/measurement-chain-mobile.en.svg"><img src="guide/assets/diagrams/measurement-chain.en.svg" alt="Measurement chain: oscillators, measurement core, delay compensation, metrics"></picture>

<details><summary>Figure description</summary>

Measurement chain: oscillators, FPGA and TDC core, delay compensation, metrics; reference clocks feed the core.

</details>

Full page: [guide/DESIGN.md](guide/DESIGN.md).

## Roadmap

Four phases: 4–8 channels; 16+ channels with delay compensation; a distributed system; atomic clock
integration.<!-- /claim:f-spec-roadmap-four-phases --> <!-- claim:f-spec-roadmap-none-started -->**None of the four phases has started.**<!-- /claim:f-spec-roadmap-none-started -->

Full page: [guide/DESIGN.md](guide/DESIGN.md#roadmap).

## Structure

At tag `pre-showcase-2026-11` the repository held only this `README.md`<!-- /claim:s-qtdsa-pre-showcase-readme-only --> (archive line 230: `git ls-tree -r --name-only HEAD` returned only `README.md`); the showcase then added `guide/`, `tools/`, `tests/` and `archive/`. The tree below is still the planned product layout and is not created.
The layout below (hardware, firmware, software, docs) is the **planned** structure referenced by the<!-- claim:f-spec-structure-only-readme -->
specification. It is not created yet.<!-- /claim:f-spec-structure-only-readme -->

Full page: [guide/DESIGN.md](guide/DESIGN.md#planned-structure).

## Issue templates

The reference task asks for a multi-channel measurement core: at least 8 channels, phase resolution of 50 ps
or better, synchronous acquisition and integration with a reference clock.<!-- /claim:f-spec-issue-template-core -->

Full page: [guide/DESIGN.md](guide/DESIGN.md#issue-template).

## Research team

The team roster is not published in this repository. It is left for the owner to fill in rather than invented.

Full page: [guide/STUDY.md](guide/STUDY.md#research-team).

## Security

The specification defines four data classification levels (PUBLIC, RESEARCH, RESTRICTED, INTERNAL). It does not
say which level applies to this README<!-- /claim:f-guides-open-security-level-unassigned -->; that is an open question.

Full page: [guide/ECOSYSTEM.md](guide/ECOSYSTEM.md#data-classification).

## Patent connection

**No QTDSA patent application exists.**<!-- /claim:f-spec-no-qtdsa-patent --> The study is exploratory and does not tie to any existing ASRP Kazpatent
filing. <!-- claim:f-spec-ecosystem-patents-not-basis -->The patent applications listed for the ecosystem are context only<!-- /claim:f-spec-ecosystem-patents-not-basis -->, and **an application is not a granted patent**.

Full page: [guide/ECOSYSTEM.md](guide/ECOSYSTEM.md#patent-connection).

## ASRP ecosystem

Six related research repositories (three hyperbolic-field studies, ASRP.art, a UAP study and PLFM RADAR) and four
patent applications, listed for context.<!-- /claim:s-qtdsa-ecosystem-counts --> <!-- claim:s-qtdsa-ecosystem-no-dependency -->Neither list is a dependency of QTDSA.<!-- /claim:s-qtdsa-ecosystem-no-dependency -->

Full page: [guide/ECOSYSTEM.md](guide/ECOSYSTEM.md).

## Open questions

The inconsistencies found inside this repository (channel minimum, resolution wording, security level, planned
files) are listed without being fixed in the source.<!-- /claim:s-qtdsa-inconsistencies-unfixed -->

Full page: [guide/EVIDENCE.md](guide/EVIDENCE.md#open-questions).

## Contact

Organization: `ТОО "Перспективные Научно-Исследовательские Разработки" / Advanced Scientific Research Projects LLP` (Republic of Kazakhstan). Website: [asrp.tech](https://asrp.tech).
Email: info@asrp.tech.

Full page: [guide/ECOSYSTEM.md](guide/ECOSYSTEM.md#contact).

---

<div align="center">

**Last Updated:** July 2026<!-- /claim:f-guides-last-updated-july-2026 -->

**Status:** Concept and technical specification defined; no hardware built, no firmware written, no measurement
data collected yet.

</div>

---

## Navigation index

[Overview](#overview) · [Claimed vs shown](#claimed-vs-shown) · [Technical specification](#technical-specification) · [Roadmap](#roadmap) · [Structure](#structure) · [Issue templates](#issue-templates) · [Team](#research-team) · [Security](#security) · [Patent connection](#patent-connection) · [ASRP ecosystem](#asrp-ecosystem) · [Open questions](#open-questions) · [Contact](#contact)

Archived pre-restructure README: [archive/README_2026-11-19_pre-showcase.md](archive/README_2026-11-19_pre-showcase.md).
