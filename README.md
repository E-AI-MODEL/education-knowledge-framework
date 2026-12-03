# Education Knowledge Framework

Een onafhankelijk didactisch framework en een kennisbank voor het Nederlandse voortgezet onderwijs.

Het framework beschrijft soorten kennis, handelingen, doelen, criteria, opdrachten en observaties en hun onderlinge relaties. De kennisbank bevat concrete uitwerkingen volgens deze afspraken. De gegevens staan in JSON en Markdown, met eigen identiteiten en herleidbare bronnen. Ze zijn niet gebonden aan een onderwijsmodel, AI-systeem, leverancier of applicatie.

[Framework](knowledge/framework/README.md) · [Kenniscollecties](knowledge/candidates/README.md) · [Curriculum](knowledge/curriculum/README.md) · [Gebruikershandleiding](docs/USE.md) · [Gebruikslicentie](LICENSE.md)

## Hoe de repository in elkaar zit

![Overzicht van het framework, de kennisbank, curriculum, index en afzonderlijk digitaal assistentonderzoek.](docs/illustraties/project-overzicht.svg)

| Onderdeel | Wat is vastgelegd? | Naar de inhoud |
| --- | --- | --- |
| Didactisch framework | 14 kennisfamilies, 337 recordtypen, 66 relatietypen, 82 indexdimensies en 52 contracten. | [Definities en toepassing](knowledge/framework/README.md) |
| Curriculum | 238 curriculumrecords en 364 wettelijke bronsecties, met versie en toepassingsvoorwaarden. | [Curriculum en dekking](knowledge/curriculum/README.md) |
| VO-kennisbank | 979 kennisrecords en 1.481 relaties in en tussen zestien gegevensbestanden. De collecties zijn per onderwerp geordend. | [Kenniscollecties](knowledge/candidates/README.md) |
| Index en register | 91 bronregistraties, 573 oorspronkelijke bestandidentiteiten en 1.695 historische vindplaatsen. | [Zoeken en herkomst volgen](knowledge/index/README.md) |

Het [digitale assistentonderzoek](technical-research/README.md) bevat daarnaast 50 oorspronkelijke onderzoeksbestanden, specificaties, gebruikscasus en benchmarkprotocollen. Het onderzoek is afzonderlijk raadpleegbaar en geen technische voorwaarde voor gebruik van de kennisbank.

## Een voorbeeld

Een trui kost €80, een jas €160. Beide krijgen 25% korting. Wat moet een leerling hiervoor kennen en kunnen? Wat zegt een antwoord van €25 bij beide bedragen over de gekozen referentiehoeveelheid?

In de rekenbundel zijn het begrip, het leerdoel, de handeling, de diagnostische vraag en het criterium afzonderlijk beschreven en met relaties verbonden. Bij een mogelijk fout antwoord staan verschillende verklaringen, herstelhandelingen en een nieuwe taak zonder hulp. Een docent of ontwikkelaar kan deze onderdelen afzonderlijk raadplegen en combineren. De relaties leggen vast waarom onderdelen bij elkaar horen en onder welke voorwaarden. Ze schrijven geen vaste lesvolgorde of automatisch didactisch besluit voor.

![Zes bestaande kandidaatkennisrecords en vijf geselecteerde relaties uit het rekenvoorbeeld.](docs/illustraties/kennisrelaties.svg)

[Volg het rekenvoorbeeld aan de hand van de werkelijke records](docs/USE.md#voorbeeld-1-procenten-en-verhoudingen).

De voorbeelden zijn ontworpen onderwijssituaties, geen verslagen van waargenomen leerlingprestaties of gemeten leereffecten.

## Begin bij de vraag die u hebt

| Ik wil… | Begin hier |
| --- | --- |
| Onderwijskennis of didactische uitwerkingen bekijken | [Kenniscollecties per onderwerp](knowledge/candidates/README.md) |
| Zien hoe de gegevens bij het ontwerpen van onderwijs kunnen helpen | [Uitgewerkte voorbeelden voor rekenen en schrijven](docs/USE.md#twee-uitgewerkte-vakvoorbeelden) |
| Zelf gegevens lezen en opnemen in software | [Gegevensmodel en importvoorbeeld](docs/DATA-MODEL.md), [index](knowledge/index/README.md) en [technische hulpmiddelen](knowledge/engineering/README.md) |
| Eigen onderwijskennis volgens het framework beschrijven | [Centraal register](knowledge/register/MASTER.md), [kennisopbouw](knowledge/research/PRODUCTION-METHOD.md) en [overdracht](docs/HANDOVER.md) |
| De inhoud, bronnen, kwaliteit en rechten beoordelen | [Overdracht en beheer](docs/HANDOVER.md) en [publicatiegegevens](docs/PUBLICATION.md) |

## Een technische vindroute

![Van de record-ID PP002-WI-K01 via catalogus en bestandsregister naar het record in wi.json.](docs/illustraties/technische-vindroute.svg)

Het record `PP002-WI-K01` beschrijft de breuk als rationaal getal. In [catalog.json](knowledge/index/catalog.json) staat bij deze identiteit het bestands-ID `ART-000057` en de JSON-pointer `/records/0`. Het [register](knowledge/index/registry.json) koppelt dit bestands-ID aan het actuele publicatiepad en de bestandsversie. Het record zelf staat in [wi.json](knowledge/candidates/production-pilot-002/wi.json). De catalogus is een afgeleid overzicht; de inhoud en de definities blijven in hun eigen bestanden.

Vanaf de hoofdmap van een lokale kopie kan dezelfde identiteit worden opgezocht met:

```sh
python3 knowledge/index/build_catalog.py --lookup PP002-WI-K01
```

De bronverwijzingen, relaties, kwaliteitsstatus en rechteninformatie horen bij het record. Bewaar deze bij import. Zie het [gegevensmodel](docs/DATA-MODEL.md) voor de complete leesroute en de betekenis van de verschillende identiteiten.

## Herkomst, beoordeling en overdracht

Alle 1.695 historische vindplaatsen uit 64 oorspronkelijke kennisbestanden hebben een geregistreerde bestemming: 1.465 kennisrecordkoppelingen, 113 bronmetadataregistraties en 117 historische modelvermeldingen. De geregistreerde momentopname van 573 oorspronkelijke bestanden is vanuit een volledige Git-kloon te herstellen. De actuele publicatie bevat waar nodig neutraal geredigeerde teksten; de oorspronkelijke bytes zijn in de vastgelegde geschiedenis bewaard.

Het framework is ontworpen voor het gehele VO. De beschikbare vakuitwerkingen en curriculumdekking zijn nog niet landelijk volledig. De gegevens hebben kandidaatstatus. De [automatische controles](https://github.com/E-AI-MODEL/education-knowledge-framework/actions) toetsen structuur, bronintegriteit, versies en verwijzingen; zij vormen geen onafhankelijke vakinhoudelijke beoordeling of empirische toets van leereffecten. Formele toelating en onafhankelijke inhoudsbeoordeling staan nog open. Eigen materiaal mag worden gebruikt, aangepast en in eigen toepassingen worden opgenomen onder de [gebruikslicentie](LICENSE.md). De rechten van derden en afzonderlijke bronlicenties blijven gelden.

De [overdrachtsdocumentatie](docs/HANDOVER.md) biedt iedere geïnteresseerde organisatie een vertrekpunt voor beoordeling, import en beheer. Het project is onafhankelijk en niet verbonden aan een specifieke aanbieder of ontvangende organisatie.
