# Education Knowledge Framework

Een onafhankelijk didactisch framework en een kennisbank voor het Nederlandse voortgezet onderwijs, beschikbaar in JSON en Markdown. Een school, leermiddelenontwikkelaar, onderzoeker of softwareontwikkelaar kan de structuur en inhoud in een eigen omgeving gebruiken en verder uitwerken.

Het framework beschrijft **hoe onderwijskennis wordt vastgelegd**. De kennisbank bevat concrete onderwijskennis volgens die afspraken: vakbegrippen, handelingen, leerdoelen, opdrachten, feedback en beoordeling. Relaties verbinden deze onderdelen. Het materiaal is niet gebonden aan een onderwijsmodel, AI-systeem, leverancier of applicatie.

## Wat is beschikbaar?

| Onderdeel | Inhoud | Direct naar |
| --- | --- | --- |
| Didactisch framework | 14 kennisfamilies, 337 recordtypen, 66 relatietypen, 82 indexdimensies, 52 contracten | [Definities en toepassing](knowledge/framework/README.md) |
| Curriculum | 238 curriculumrecords, 364 wettelijke bronsecties | [Curriculum en dekking](knowledge/curriculum/README.md) |
| VO-kennisbank | 979 kennisrecords, 1.481 relaties in en tussen zestien gegevensbestanden | [Inhoud per onderwerp](knowledge/candidates/README.md) |
| Gezamenlijke index | 91 bronregistraties, 573 oorspronkelijke bestandidentiteiten, 1.695 historische vindplaatsen | [Zoeken en herkomst volgen](knowledge/index/README.md) |
| Digitaal assistentonderzoek | 50 oorspronkelijke onderzoeksbestanden, specificaties, gebruikscasus en benchmarkprotocollen | [Onderzoek en atlas](technical-research/README.md) |

![Samenhang tussen framework, VO-kennisbank, index en afzonderlijk technisch onderzoek](docs/illustraties/project-overzicht.svg)

## Wat kunt u ermee?

| Toepassing | Begin hier |
| --- | --- |
| Lesmateriaal ontwikkelen vanuit leerdoelen, vakkennis, handelingen, opdrachten en criteria | [Uitgewerkte voorbeelden voor rekenen en schrijven](docs/USE.md#twee-uitgewerkte-vakvoorbeelden) |
| Didactische ondersteuning ontwerpen met werkvormen, vaardigheden, feedback en herstelhandelingen | [Kenniscollecties per onderwerp](knowledge/candidates/README.md) |
| Gegevens opzoeken en opnemen in eigen software | [Gebruikershandleiding](docs/USE.md) en [gegevensmodel met importvoorbeeld](docs/DATA-MODEL.md) |
| Eigen onderwijskennis toevoegen en de gegevens beheren | [Centraal register](knowledge/register/MASTER.md), [kennisopbouw](knowledge/research/PRODUCTION-METHOD.md) en [overdracht](docs/HANDOVER.md) |

### Een voorbeeld: procenten

Een leerling moet bepalen welk bedrag 100% is en daarop een korting berekenen. De kennisbank beschrijft de benodigde begrippen, het leerdoel, de eigen handeling, een criterium, een diagnostische vraag en mogelijke reacties. Bij een fout zijn meerdere verklaringen opgenomen, met vervolgvragen, herstel en een nieuwe taak zonder hulp.

In de [gebruikershandleiding](docs/USE.md#voorbeeld-1-procenten-en-verhoudingen) kunt u deze samenhang volgen aan de hand van de werkelijk geregistreerde records. Het is een ontworpen onderwijssituatie, geen verslag van gemeten leerlingprestaties.

## Herkomst, kwaliteit en overdracht

Alle 1.695 historische vindplaatsen uit 64 oorspronkelijke kennisbestanden hebben een geregistreerde bestemming: 1.465 kennisrecordkoppelingen, 113 bronmetadataregistraties en 117 historische modelvermeldingen. De volledige geregistreerde momentopname van 573 oorspronkelijke bestanden is lokaal te herstellen.

Het framework is ontworpen voor het gehele VO; de beschikbare vakuitwerkingen en curriculumdekking zijn nog niet landelijk volledig. De gegevens hebben een kandidaatstatus. De [automatische controles](https://github.com/E-AI-MODEL/education-knowledge-framework/actions) toetsen structuur, bronintegriteit, versies en verwijzingen. Onafhankelijke vakinhoudelijke beoordeling en formele toelating zijn niet afgerond. Openbare inzage geeft geen algemene toestemming voor hergebruik of verspreiding.

[Overdracht en beheer](docs/HANDOVER.md) · [Publicatiegegevens en gebruiksrechten](docs/PUBLICATION.md) · [Technische hulpmiddelen](knowledge/engineering/README.md)

Voor het lezen en gebruiken van de kennisbank is geen AI-model of oorspronkelijke applicatie nodig. Het [digitale assistentonderzoek](technical-research/README.md), waaronder de [gebruikscasus Frans 2 havo](technical-research/curriculum/french-havo2/USE-CASE.md), is afzonderlijk raadpleegbaar.
