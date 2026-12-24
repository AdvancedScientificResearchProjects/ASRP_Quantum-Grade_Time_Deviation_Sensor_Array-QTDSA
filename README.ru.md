[English](README.md) · **Русский**

# QTDSA — Массив сенсоров отклонения времени квантового класса

<picture><source media="(max-width: 600px)" srcset="guide/assets/banner/hero-banner-mobile.ru.svg"><img src="guide/assets/banner/hero-banner.ru.svg" alt="QTDSA: стадия концепции, типы датчиков, каналы и дорожная карта"></picture>

<details><summary>Описание рисунка</summary>

Баннер: QTDSA, стадия концепции, 4 типа датчиков, 8–64 каналов, 4 фазы дорожной карты, ни одна не начата.

</details>

<div align="center">

**<!-- claim:s-qtdsa-array-definition -->Многоканальная система сверхточного измерения отклонений времени и частоты на основе массива гетерогенных осцилляторов<!-- /claim:s-qtdsa-array-definition -->**

[![ASRP](https://img.shields.io/badge/ASRP-Research-blue)](https://github.com/AdvancedScientificResearchProjects)
![Language](https://img.shields.io/badge/Language-EN%2FRU-brightgreen)
![Status](https://img.shields.io/badge/Status-Concept%20%2F%20Design%20Stage-yellow)
![Типы датчиков](https://img.shields.io/badge/типы_датчиков-4-blue)
![Каналы](https://img.shields.io/badge/каналы-%E2%89%A5_8_(цель_16%E2%80%9364)-blue)
![Дорожная карта](https://img.shields.io/badge/дорожная_карта-0_из_4_фаз_начато-lightgrey)
![Оборудование](https://img.shields.io/badge/оборудование-не_построено-red)

**Часть Экосистемы ASRP**

</div>

> **Как читать.** <!-- claim:f-spec-no-validated-result -->Значки и числа описывают проект, а не измерения. Ничто здесь не является проверенным результатом.<!-- /claim:f-spec-no-validated-result -->
> Числа — проектные цели и значения технического задания, если страница не говорит иного; см. [Заявлено и показано](#заявлено-и-показано).

---

<div align="center">

[![💛 Поддержать нашу работу](https://img.shields.io/badge/💛%20Support%20our%20work-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/en/patrons)

> **Если эта работа вам полезна — поддержите нас.** 7 уровней меценатства — от Главного Филантропа до Индивидуального Вкладчика.
>
> **Поддержать:** <https://asrp.tech/en/patrons>
> **Инвестиционные запросы:** _в ожидании — добавляется при предоставлении_<!-- /claim:f-guides-open-investment-contact-pending -->

</div>

---

## Быстрая навигация

| Section | Содержание · Status · Full page |
|---|---|
| 🧭 [Обзор](#обзор) | Что измеряется и как; зачем это · Концепция определена · [guide/STUDY.ru.md](guide/STUDY.ru.md) |
| 🔬 [Заявлено и показано](#заявлено-и-показано) | Каждое утверждение, строка-источник, состояние; открытые вопросы · Читать первым · [guide/EVIDENCE.ru.md](guide/EVIDENCE.ru.md) |
| ⚙️ [Техническое задание](#техническое-задание) | Архитектура, датчики, ядро измерения, модель задержек · Определено, оборудование не построено · [guide/DESIGN.ru.md](guide/DESIGN.ru.md) |
| 🗺️ [Дорожная карта](#дорожная-карта) | Четыре фазы · 0 из 4 начато · [guide/DESIGN.ru.md](guide/DESIGN.ru.md#дорожная-карта) |
| 📁 [Структура](#структура) | Планируемая структура репозитория · Запланировано, не создано · [guide/DESIGN.ru.md](guide/DESIGN.ru.md#планируемая-структура) |
| 🧩 [Шаблоны задач](#шаблоны-задач) | Референсная задача для ядра измерения · Определено · [guide/DESIGN.ru.md](guide/DESIGN.ru.md#шаблон-задачи) |
| 👥 [Команда](#команда) | <!-- claim:f-guides-team-roster-tbd -->Участники · Пока не опубликовано · [guide/STUDY.ru.md](guide/STUDY.ru.md#команда)<!-- /claim:f-guides-team-roster-tbd --> |
| 🔒 [Безопасность](#безопасность) | Уровни классификации данных · Стандартно, применяется · [guide/ECOSYSTEM.ru.md](guide/ECOSYSTEM.ru.md#классификация-данных) |
| 📜 [Связь с патентом](#связь-с-патентом) | Патентная основа, если есть · Заявки по QTDSA нет · [guide/ECOSYSTEM.ru.md](guide/ECOSYSTEM.ru.md#связь-с-патентом) |
| 🌐 [Экосистема ASRP](#экосистема-asrp) | Смежные репозитории и заявки · Актуально · [guide/ECOSYSTEM.ru.md](guide/ECOSYSTEM.ru.md) |
| ✉️ [Контакты](#контакты) | Контакты организации · Актуально · [guide/ECOSYSTEM.ru.md](guide/ECOSYSTEM.ru.md#контакты) |

---

## Обзор

QTDSA — это аппаратно-программная концепция многоканальной системы.<!-- /claim:s-qtdsa-concept-definition --> <!-- claim:f-spec-principle-indirect -->Она определяет отклонение времени не напрямую,
а через нестабильность фазы и частоты<!-- /claim:f-spec-principle-indirect --> между гетерогенным массивом независимых <!-- claim:f-spec-heterogeneous-array -->осцилляторов (кварц, TCXO, OCXO и
экспериментальные MCU-часы)<!-- /claim:f-spec-heterogeneous-array -->, компенсирует задержки кабелей, аппаратуры и связи и визуализирует результат с высоким разрешением.

**Ключевой принцип:** система не измеряет время напрямую. Она измеряет фазу, частоту и их флуктуации и выводит из них
отклонение времени. <!-- claim:f-spec-not-a-clock -->**Это не часы — это детектор нестабильности.**<!-- /claim:f-spec-not-a-clock -->

Полная страница: [guide/STUDY.ru.md](guide/STUDY.ru.md) (что это за исследование, зачем, от чего зависит).

## Заявлено и показано

**Статус: концепция / стадия проектирования.** Репозиторий задаёт только техническое задание, архитектуру и дорожную
карту. <!-- claim:f-spec-concept-stage-no-hardware -->Оборудование не построено, прошивка не написана, измерительные данные не собраны.<!-- /claim:f-spec-concept-stage-no-hardware --> Таблица ниже отделяет то,
что написано в README, от того, что показывает репозиторий.

<picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/claimed-vs-shown-mobile.ru.svg"><img src="guide/assets/diagrams/claimed-vs-shown.ru.svg" alt="Заявлено и показано: пять проектных утверждений и их состояние"></picture>

<details><summary>Описание рисунка</summary>

Пять проектных утверждений README и их состояние в репозитории: проектные цели, формула, план и непроверенная патентная основа; ничего не измерено и не построено.

</details>

Полная страница: [guide/EVIDENCE.ru.md](guide/EVIDENCE.ru.md) (каждая строка с источником и открытые вопросы).

## Техническое задание

Задание охватывает тринадцать областей: концепция системы, архитектура, массив датчиков, ядро измерения, эталон,
компенсация задержек<!-- /claim:s-qtdsa-spec-thirteen-areas -->, связь, программное обеспечение, интерфейс, внешние факторы, экспериментальные режимы,
аппаратные блоки и ограничения. Ключевые значения: <!-- claim:f-spec-channels-min8-target16-64 -->минимум 8 каналов при цели 16–64 канала<!-- /claim:f-spec-channels-min8-target16-64 -->; <!-- claim:f-spec-resolution-10-50ps -->разрешение 10–50 пс<!-- /claim:f-spec-resolution-10-50ps -->;<!-- claim:s-qtdsa-quartz-range-fpga -->
кварцевые резонаторы от 32 кГц до 50 МГц; ядро измерения на FPGA с TDC.<!-- /claim:s-qtdsa-quartz-range-fpga --> <!-- claim:f-spec-mcu-auxiliary -->MCU-часы экспериментальны и служат только
вспомогательным каналом.<!-- /claim:f-spec-mcu-auxiliary -->

<picture><source media="(max-width: 600px)" srcset="guide/assets/diagrams/measurement-chain-mobile.ru.svg"><img src="guide/assets/diagrams/measurement-chain.ru.svg" alt="Цепочка измерения: осцилляторы, ядро измерения, компенсация задержек, метрики"></picture>

<details><summary>Описание рисунка</summary>

Цепочка измерения: осцилляторы, ядро FPGA и TDC, компенсация задержек, метрики; эталоны питают ядро.

</details>

Полная страница: [guide/DESIGN.ru.md](guide/DESIGN.ru.md).

## Дорожная карта

Четыре фазы: 4–8 каналов; 16+ каналов с компенсацией задержек; распределённая система; интеграция атомных часов.<!-- /claim:f-spec-roadmap-four-phases --><!-- claim:f-spec-roadmap-none-started -->
**Ни одна из четырёх фаз ещё не начата.**<!-- /claim:f-spec-roadmap-none-started -->

Полная страница: [guide/DESIGN.ru.md](guide/DESIGN.ru.md#дорожная-карта).

## Структура

На теге `pre-showcase-2026-11` в репозитории был только этот `README.md`<!-- /claim:s-qtdsa-pre-showcase-readme-only --> (строка 230 архива: `git ls-tree -r --name-only HEAD` возвращал только `README.md`); затем showcase добавил `guide/`, `tools/`, `tests/` и `archive/`. Дерево ниже по-прежнему планируемая структура продукта и не создано.
Структура ниже (hardware, firmware, software, docs) — **планируемая**, <!-- claim:f-spec-structure-only-readme -->на неё ссылается техническое задание. Она ещё не создана.<!-- /claim:f-spec-structure-only-readme -->

Полная страница: [guide/DESIGN.ru.md](guide/DESIGN.ru.md#планируемая-структура).

## Шаблоны задач

Референсная задача — многоканальное ядро измерения: не менее 8 каналов, разрешение фазы 50 пс или лучше,
синхронная обработка и интеграция с эталонным тактовым сигналом.<!-- /claim:f-spec-issue-template-core -->

Полная страница: [guide/DESIGN.ru.md](guide/DESIGN.ru.md#шаблон-задачи).

## Команда

Состав команды в этом репозитории не опубликован. Он оставлен для заполнения владельцем, а не выдуман.

Полная страница: [guide/STUDY.ru.md](guide/STUDY.ru.md#команда).

## Безопасность

Техническое задание определяет четыре уровня классификации данных (PUBLIC, RESEARCH, RESTRICTED, INTERNAL). Не сказано,
какой уровень относится к этому README<!-- /claim:f-guides-open-security-level-unassigned -->; это открытый вопрос.

Полная страница: [guide/ECOSYSTEM.ru.md](guide/ECOSYSTEM.ru.md#классификация-данных).

## Связь с патентом

**Заявки на патент QTDSA нет.**<!-- /claim:f-spec-no-qtdsa-patent --> Исследование поисковое. QTDSA не привязана ни к одной существующей патентной заявке
ASRP (Kazpatent). <!-- claim:f-spec-ecosystem-patents-not-basis -->Патентные заявки, перечисленные для экосистемы, приведены только как контекст<!-- /claim:f-spec-ecosystem-patents-not-basis -->, и **заявка — это не выданный патент**.

Полная страница: [guide/ECOSYSTEM.ru.md](guide/ECOSYSTEM.ru.md#связь-с-патентом).

## Экосистема ASRP

Шесть смежных исследовательских репозиториев (три исследования гиперболического поля, ASRP.art, исследование НЛО и
PLFM RADAR) и четыре патентные заявки приведены для контекста.<!-- /claim:s-qtdsa-ecosystem-counts --> <!-- claim:s-qtdsa-ecosystem-no-dependency -->Ни один из списков не является зависимостью QTDSA.<!-- /claim:s-qtdsa-ecosystem-no-dependency -->

Полная страница: [guide/ECOSYSTEM.ru.md](guide/ECOSYSTEM.ru.md).

## Открытые вопросы

Противоречия внутри этого репозитория (минимум каналов, формулировка разрешения, уровень безопасности, планируемые файлы,
идентификаторы экосистемы) перечислены без исправления в исходных файлах.<!-- /claim:s-qtdsa-inconsistencies-unfixed -->

Полная страница: [guide/EVIDENCE.ru.md](guide/EVIDENCE.ru.md#открытые-вопросы).

## Контакты

Организация: Товарищество с ограниченной ответственностью «Перспективные Научно-Исследовательские Разработки» / Advanced
Scientific Research Projects LLP (Республика Казахстан). Веб-сайт: [asrp.tech](https://asrp.tech).
Email: info@asrp.tech.

Полная страница: [guide/ECOSYSTEM.ru.md](guide/ECOSYSTEM.ru.md#контакты).

---

<div align="center">

**Последнее обновление:** July 2026<!-- /claim:f-guides-last-updated-july-2026 -->

**Статус:** Концепция и техническое задание определены; оборудование не построено, прошивка не написана, измерительные
данные не собраны.

</div>

---

## Навигационный индекс

[Обзор](#обзор) · [Заявлено и показано](#заявлено-и-показано) · [Техническое задание](#техническое-задание) · [Дорожная карта](#дорожная-карта) · [Структура](#структура) · [Шаблоны задач](#шаблоны-задач) · [Команда](#команда) · [Безопасность](#безопасность) · [Связь с патентом](#связь-с-патентом) · [Экосистема ASRP](#экосистема-asrp) · [Открытые вопросы](#открытые-вопросы) · [Контакты](#контакты)

Архивная версия README до реструктуризации: [archive/README_2026-11-19_pre-showcase.md](archive/README_2026-11-19_pre-showcase.md).
