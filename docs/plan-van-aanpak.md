# Plan van aanpak: overdracht en integratieproef

Peildatum: 4 december 2026. Referentieversie: [`e9bd725`](https://github.com/E-AI-MODEL/education-knowledge-framework/tree/e9bd7250528a5202b259be0f3d936d5f5767e447).

Het Education Knowledge Framework is een zelfstandig gegevensframework voor het Nederlandse voortgezet onderwijs. Dit plan gaat over **de volledige kennisbank laden, beoordelen en toepassen in een bestaande assistent**. De [inhoudelijke opbouw en het onderhoud van de kennisbank](../knowledge/PLAN-VAN-AANPAK.md) blijven een afzonderlijk werkspoor.

## Wat er al staat

| Onderdeel | Geverifieerde stand |
| --- | --- |
| Repo | De hoofdonderdelen zijn `knowledge/`, `docs/` en `technical-research/`. Geen `src/`-pakket of notebookstructuur als fundament. |
| Gegevens | 1.034 kandidaatrecords, 1.553 kennisrelaties en 238 curriculumrecords. Er zijn 152 van 337 recordtypen vertegenwoordigd. Dat is geen maat voor volledige dekking of onafhankelijke goedkeuring. |
| Controle | [Framework validation op de referentiecommit](https://github.com/E-AI-MODEL/education-knowledge-framework/actions/runs/47370370784) is groen: structurele controles, bronintegriteit, catalogus en export. Dat is geen vakinhoudelijke beoordeling of effectmeting. |
| Overdracht | [PR #18](https://github.com/E-AI-MODEL/education-knowledge-framework/pull/18) is gemerged. De [laad- en testinstructie](INTEGRATION-TRIAL.md) levert lokaal JSONL met manifest en hashes. Het exportscript werkt met Python 3.10+ zonder extra pakketten of API-sleutel. Er is geen modelaanroep of automatische aansluiting. |
| Rechten | [LICENSE.md](../LICENSE.md) regelt gebruik van het eigen materiaal voor zover de auteur rechthebbende is. Rechten op materiaal van derden blijven brongebonden. Een publieke repository is geen algemene toestemming voor herpublicatie. |

## 1. Bevries en controleer de overdracht

- [ ] Laat de ontvanger de [vastgezette ZIP](https://github.com/E-AI-MODEL/education-knowledge-framework/archive/e9bd7250528a5202b259be0f3d936d5f5767e447.zip) gebruiken, niet een wisselende hoofdbranch. Houd de uitgepakte repo naast de export: de JSONL bevat bronmetadata, niet alle oorspronkelijke bronbestanden.
- [ ] Laat de ontvanger de hele bank in een aparte testomgeving laden. Controleer het manifest, de aantallen na import, de relatie-eindpunten en het behoud van kandidaatstatus en rechten. Volg één geïmporteerd record daadwerkelijk terug naar de bronpassage, bijvoorbeeld `DID001-T03`.
- [ ] Bepaal vóór doorgifte welke gegevens in de testomgeving mogen worden ingelezen. Gebruik geen herleidbare leerlinggegevens voor deze proef.

**Klaar als:** een ontvanger de import en de broncontrole zelfstandig kan herhalen en eventuele uitsluitingen expliciet zijn.

## 2. Meet de bijdrage van de hele bank

- [ ] Gebruik één vaste vraagset, hetzelfde model, dezelfde instellingen en dezelfde bestaande leermiddelen in drie standen: alleen de bestaande assistent; met de kennisrecords erbij; met de records én gericht opgehaalde relaties.
- [ ] Leg per vraag invoer- en uitvoertokens over alle aanroepen, gebruikte bronnen en antwoordkwaliteit vast. Houd eventuele indexatiekosten apart. Neem zowel gewone vragen als ambigu leerlingwerk en gevallen waarin een hint de leerstap kan weggeven op.
- [ ] Leg vóór de proef vast wat een aanvaardbaar antwoord is. Minder tokens bij verlies van vakinhoud, passende ondersteuning of bronverwijzing tellen niet als winst.

**Klaar als:** per stand duidelijk is wat beter, gelijk of slechter wordt, en of het verschil te herhalen is. Over tokenbesparing, leereffect of productiekwaliteit is nog geen uitkomst vastgesteld.

## 3. Bouw alleen wat de proef nodig blijkt te hebben

- [ ] Leg vast waar de import of proef vastloopt. Bouw alleen een dunne koppeling als een concreet doelsysteem JSONL of de relaties niet goed kan verwerken. Behoud de bestaande ID's, herkomst en taxonomie.
- [ ] Beslis na de proef of een GitHub Release het beheer en de overdracht verbetert. Packaging of PyPI zijn geen voorwaarde voor dit gegevensframework. Een licentiewijziging is geen onderdeel van dit plan.
- [ ] Laat onafhankelijke vakinhoudelijke beoordeling en eventuele productietoelating apart beslissen. Een geslaagde import of een hoge recordtelling is daarvoor niet voldoende.
