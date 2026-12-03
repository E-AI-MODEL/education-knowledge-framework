# Digitaal assistentonderzoek

Dit onderdeel beschrijft het onderzoek naar een digitale assistent-leraar. Het onderzoekt welke ondersteuning met gewone software kan worden uitgevoerd, waar een taalmodel nodig is en wat de gekozen taakverdeling betekent voor kwaliteit, kosten en schaalbaarheid. Het onderzoek is onafhankelijk van de VO-kennisbank en bevat geen verplichte runtime of AI-configuratie voor het framework.

## Leesroute

| Onderdeel | Inhoud |
| --- | --- |
| [Onderzoeksbeschrijving](docs/TECHNICAL-RESEARCH.md) | Oorspronkelijk overzicht, vergelijkingsvarianten A–D en onderzoeksstand van de bronmomentopname. |
| [Onderzoeksplan](docs/PLAN.md) en [onderzoeksindeling](research/ONDERZOEKSINDELING.md) | Onderzoeksvragen, tien onderzoekssporen, werkwijze en fasen. |
| [Functionele eisen](research/FUNCTIONELE-EISEN.md) en [technische specificatie](research/TECHNISCHE-SPECIFICATIE.md) | De gedeelde functies en te vergelijken technische uitvoeringen. |
| [Technische audit](research/TECHNIEKAUDIT.md), [verkenning](research/VERKENNING.md) en [hergebruik](research/HERGEBRUIK.md) | Onderzochte mechanismen, eerdere implementaties en gebruiksrechten. |
| [Combinatiehypothese](research/COMBINATIE-HYPOTHESE.md), [onderzoeksbesluit](research/FASE-3B-3C-BESLUIT.md) en [startcontract](benchmarks/4A-STARTCONTRACT.md) | Afgebakende vergelijking van compilatie, strategiebehoud, regelroutes en modelcontext. |
| [Benchmarkprotocol](benchmarks/PROTOCOL.md), [technische proeven](benchmarks/TECHNISCHE-PROEVEN.md) en [schaalmodel](benchmarks/SCHAALMODEL.md) | Scenario's, meeteenheden, vergelijking en schaalveronderstellingen. De [scenario's](benchmarks/scale-scenarios.json) zijn ook machineleesbaar. |
| [Onderzoeksatlas](docs/illustraties/atlas/README.md) | 18 bewaarde SVG-diagrammen, actuele en historische HTML-weergaven van de oorspronkelijke atlas, machineleesbaar register en generator. |
| [Bronregister](research/register/RONDE-01.md) | Oorspronkelijke bronverkenningen en verdiepingsrondes [09](research/register/RONDE-09.md), [09 afgeleid](research/register/RONDE-09-AFGELEID.md), [10](research/register/RONDE-10-VERDIEPING.md) en [11](research/register/RONDE-11-VERGELIJKING.md), plus [repositoryregister](research/register/public-repositories.json) en [Publieke onderzoekscontext](research/public-context/BRONNEN.md). |
| [Gebruikscasus Frans 2 havo](curriculum/french-havo2/USE-CASE.md) | Een oorspronkelijke casusspecificatie voor de vergelijking. |

Open de [HTML-atlas](docs/illustraties/atlas/index.html) lokaal in een browser. De [historische atlas](docs/illustraties/atlas/ARCHIEF-V1.md) en de [bijbehorende HTML-versie](docs/illustraties/atlas/archief-v1.html) zijn afzonderlijk beschikbaar. De [atlasregistratie](docs/illustraties/atlas/atlas-registry.json) bevat bronidentiteiten en historische verwijzingen. De [generator](docs/illustraties/atlas/build-atlas.mjs) is bewaard; voor het lezen van de atlas is uitvoering niet nodig.

![Onderzoeksindeling](docs/illustraties/onderzoeksindeling.svg)

## Overgedragen onderzoeksstand

Deze map bevat de 50 oorspronkelijke onderzoeksbestanden uit commit `4805dd82398d06e344db67d61080119bfce7c218` van E-AI-MODEL/EAI-teacher-assistent. De onderzoeksmaterialen zijn inhoudelijk behouden. De actuele documentatie is op onderdelen redactioneel herzien om de onafhankelijke publicatie te verduidelijken. De oorspronkelijke bytes en paden zijn via de vastgelegde Git-geschiedenis controleerbaar en te reconstrueren. De atlas documenteert het ontwerp van 27 november 2026.

Het oorspronkelijke overzicht verwijst naar afzonderlijke proefcode en resultaten in [PR #4 van de bronrepository](https://github.com/E-AI-MODEL/EAI-teacher-assistent/pull/4). Deze verwijzing is onderdeel van de momentopname. De code en resultaten uit die afzonderlijke branch, latere ontwikkelversies en externe bronrepositories zijn niet onderdeel van de 50 bestanden. De overdracht vormt geen nieuwe uitvoering van de technische proeven of verificatie van eerder gerapporteerde effecten.

De oorspronkelijke [validatieworkflow](.github/workflows/knowledge-validation.yml) staat onder dit onderzoeksarchief en wordt niet door GitHub Actions uitgevoerd. Voor de kennisbank geldt de eigen [actuele workflow](../.github/workflows/framework-validation.yml).

## Vindbaarheid en beheer

De onderzoekspaden zijn onder `technical-research/` opgenomen; één bronregister heeft een neutraal publicatiepad. Verwijzingen binnen de onderzoeksmap blijven daarmee herkenbaar. Historische verwijzingen naar oorspronkelijke kennisbank- of projectbestanden worden via de [gezamenlijke index](../knowledge/index/README.md) herleid naar hun huidige locatie. Gebruik de [bronexport](../docs/HANDOVER.md#oorspronkelijke-momentopname-herstellen) om de volledige oorspronkelijke mapstructuur, inclusief oorspronkelijke relatieve links, terug te halen. Voor de actuele projectillustraties gebruikt u [projectoverzicht](../docs/illustraties/project-overzicht.svg) en [kennisrelaties](../docs/illustraties/kennisrelaties.svg). De [kennisbank](../knowledge/README.md) en het [framework](../knowledge/framework/README.md) zijn zelfstandig beschikbaar.

De 50 onderzoeksbestanden hebben dezelfde oorspronkelijke ART-identiteiten. Collectie `COL-000009` brengt ze samen in het centrale bestandsregister. Rechten en bronvermeldingen blijven brongebonden.

[Projectoverzicht](../README.md) · [Overdracht en beheer](../docs/HANDOVER.md)
