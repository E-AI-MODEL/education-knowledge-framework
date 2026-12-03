# Overdracht en beheer

Dit document beschrijft wat een ontvangende organisatie in handen krijgt, welke bestanden daarbij horen, hoe zij de gegevens kan beheren en hoe de oorspronkelijke bronmomentopname behouden blijft. Het uitgangspunt is de huidige stand van de bestanden (as-is), niet een toekomstige volledige landelijke vulling.

## Begin met deze vier onderdelen

| Vraag van de ontvangende organisatie | Waar te beginnen |
| --- | --- |
| Wat is het framework en wat kan onze organisatie ermee? | [Projectoverzicht](../README.md) en [framework](../knowledge/framework/README.md) |
| Welke onderwijskennis kunnen we bekijken en verder uitwerken? | [Kenniscollecties per onderwerp](../knowledge/candidates/README.md) en [twee uitgewerkte vakvoorbeelden](USE.md#twee-uitgewerkte-vakvoorbeelden) |
| Kunnen we de gegevens in onze eigen omgeving lezen en onderhouden? | [Gegevensmodel en importvoorbeeld](DATA-MODEL.md), [index](../knowledge/index/README.md) en [technische hulpmiddelen](../knowledge/engineering/README.md) |
| Welke kwaliteit, herkomst en rechten zijn vastgelegd? | [Publicatiegegevens](PUBLICATION.md), [broncollecties](../knowledge/sources/README.md) en de overdrachtscontrole hieronder |

Het framework kan zelfstandig worden gebruikt om eigen leermiddelen of onderwijskennis te structureren. De kennisbank levert daarnaast concrete kandidaatinhoud. Het technische assistentonderzoek kan apart worden bestudeerd, bijvoorbeeld bij de ontwikkeling van ondersteuning binnen bestaande lessen; het is geen vereiste voor gebruik van de gegevens. Het project is zelfstandig ontwikkeld en richt zich niet op een specifieke afnemer.

## Overdrachtspakket

| Onderdeel | Inhoud en vindroute | Huidige stand |
| --- | --- | --- |
| Definities | [Framework](../knowledge/framework/README.md), centraal register, profielen, relatiebetekenissen en kwaliteitsafspraken | 18 canonieke bestanden en de frameworkexport aanwezig |
| Curriculum | [Curriculumregistratie](../knowledge/curriculum/README.md), bronversies, toepassingsvoorwaarden, dekkingsregister en vergelijkingen | 238 curriculumrecords, 364 bronsecties aanwezig |
| Onderwijskennis | [Kenniscollecties](../knowledge/candidates/README.md), zeventien gegevensbestanden, manifesten, bronnotities en vergelijking | 1.034 records, 1.553 relaties aanwezig; beoordelingsstatus per record |
| Bronregistratie en vindbaarheid | [Index](../knowledge/index/README.md), bestandidentiteiten, bronversies, herkomst, vindplaatsen en afgeleide catalogus | Alle 573 oorspronkelijke bestandidentiteiten lokaal beschikbaar |
| Gegevensgebruik en onderhoud | [Handleiding](USE.md), [gegevensmodel](DATA-MODEL.md), [kennisopbouw](../knowledge/research/PRODUCTION-METHOD.md), [vulplan](../knowledge/PLAN-VAN-AANPAK.md) | Aanwezig |
| Controles en publicatie | [Technische hulpmiddelen](../knowledge/engineering/README.md), [validatieafspraken](../knowledge/framework/VALIDATION.md), [publicatiegegevens](PUBLICATION.md) | Structurele controles en alle vier oorspronkelijke aanvullende testbestanden aanwezig; actuele tests in de CI |
| Oorspronkelijke kenniscollecties | [Bronbestanden, bronnotities, licenties en oude indexen](../knowledge/sources/README.md) | Alle 64 oorspronkelijke bestanden lokaal aanwezig; 1.695 vindplaatsen, waarvan 1.465 gekoppeld aan kennisrecords, 113 afzonderlijk geregistreerd als bronmetadata, 117 gearchiveerd als historische modelvermeldingen; alle 1.695 vindplaatsen verwerkt, geen onafhankelijke inhoudsbeoordeling |
| Technisch onderzoek | [Specificaties, onderzoeksverslagen, benchmarkprotocollen, onderzoeksatlas en gebruikscasus](../technical-research/README.md) | Alle 50 geregistreerde oorspronkelijke onderzoeksbestanden lokaal aanwezig |

## Oorspronkelijke bestanden

De [bestandsregistratie](../knowledge/index/registry.json) bevat 573 oorspronkelijke bestandidentiteiten. Alle hebben een lokaal publicatiebestand: 541 bestanden zijn in hun oorspronkelijke vorm opgenomen, 32 hebben een redactioneel herziene publicatieversie. Van die 32 zijn 22 exacte oorspronkelijke versies in lokale bronkopieën bewaard en tien via de vastgelegde Git-geschiedenis beschikbaar. De bronmomentopname is vastgezet in `source_snapshot` (repository, commit en tree).

| Overdrachtsdeel | Bestanden | Vindroute |
| --- | ---: | --- |
| Eerder overgedragen framework, curriculum, kennisbundels en bijbehorende bestanden | 449 | [Kennisbank](../knowledge/README.md) en centrale index |
| Historische kennis- en broncollecties | 64 | [Broncollecties](../knowledge/sources/README.md) |
| Oorspronkelijke integratie, bronreviews en validatie | 10 | [Historische integratie](../knowledge/sources/history/README.md) |
| Technisch onderzoek, benchmarks, specificaties, illustraties, atlas en workflow | 50 | [Technisch onderzoek](../technical-research/README.md) |
| **Totaal** | **573** | [Bestandsregister](../knowledge/index/registry.json) |

De exacte lokale bronkopieën worden via `provenance.source_snapshot_artifact_id` aan hun bestaande ART-identiteit gekoppeld. Voor redactioneel herziene documenten die niet als exacte bronkopie in de actuele publicatie staan, registreert `provenance.historical_original` de vastgelegde Git-commit. Voor één hernoemd bestand wordt ook het oorspronkelijke pad uit die commit gereconstrueerd. De extra archiefkopieën en nieuwe publicatiedocumenten tellen niet mee bij de 573 oorspronkelijke bestanden. De [historische revisies](../knowledge/sources/history/original-revisions/README.md) zijn geen tweede beheerde taxonomie. Gebruik de actuele publicatiepaden en definities voor nieuwe kennisrecords.

De oorspronkelijke bestandsnamen en relatieve verwijzingen blijven in de bronkopieën of de vastgelegde Git-geschiedenis bewaard. De [indexhandleiding](../knowledge/index/README.md) legt uit hoe een oorspronkelijke padnaam naar een actuele lokale locatie of de exacte bronversie wordt herleid. Een lokaal bewaard bronbestand is nog geen genormaliseerd kennisrecord.

## Technisch onderzoek

Het [digitale assistentonderzoek](../technical-research/README.md) heeft eigen vragen en bewijsmateriaal. Het pakket bevat de 50 onderzoeksbestanden uit de bronmomentopname, met technische specificaties, functionele eisen, onderzoeksindeling, vergelijkingen en besluiten, beschreven experimenten, benchmarkprotocollen, schaalmodel, technische audits, onderzoeksatlas en oorspronkelijke workflow. De workflow is als historisch bestand bewaard en niet actief gemaakt. De documenten verwijzen ook naar onderzoek buiten de vastgelegde momentopname; die externe code, gegevens en resultaten worden niet als lokaal overgedragen gepresenteerd.

De ontvanger moet kunnen reconstrueren welke technische varianten zijn onderzocht, welke aannames en testcondities zijn gebruikt, welke resultaten zijn waargenomen en welke uitkomsten nog niet beschikbaar zijn. Maak per onderzoek een verwijzing naar de gebruikte code-, data- en documentversies. Houd een voorgesteld ontwerp, gerealiseerde code, uitgevoerde test en waargenomen resultaat afzonderlijk herkenbaar. De kennisbank en het framework vereisen deze assistent of een AI-model niet.

## Oorspronkelijke momentopname herstellen

Met Python 3, vanaf de hoofdmap van de repository:

```sh
python3 knowledge/index/export_source_snapshot.py --check
python3 knowledge/index/export_source_snapshot.py --output /pad/naar/nieuwe-bronmap
```

De [exportfunctie](../knowledge/index/export_source_snapshot.py) controleert de oorspronkelijke blobhash en bestandsgrootte van alle 573 bestanden en reconstrueert de oorspronkelijke Git-tree-identiteit. Gebruik een volledige Git-kloon, geen ZIP-download of ondiepe kloon. De uitvoer bevat uitsluitend de oorspronkelijke bestanden met hun oorspronkelijke paden; zij vertegenwoordigt de historische bronversie, niet de actuele publicatie. De doelmap mag niet bestaan en moet buiten de actieve repository liggen. De huidige kennisbank blijft ongewijzigd. De oorspronkelijke workflow wordt alleen als bestand geëxporteerd; de export voert geen historische code uit.

## Uitgifte en beheer

Gebruik voor een overdracht een vastgelegde Git-commit of een versiegebonden archief. Lever de bestanden, manifesten, definities, bronverwijzingen, relatiegegevens, beoordelingsstatussen, rechteninformatie en handleidingen gezamenlijk uit. Een zelfstandige frameworkexport kan ook afzonderlijk worden gemaakt. Verifieer de bestandsintegriteit en voer de controles uit die in de [index](../knowledge/index/README.md) en [frameworkdocumentatie](../knowledge/framework/README.md) staan.

De ontvangende organisatie kiest haar eigen opslag en software. Zij beheert de inhoud op basis van het bestaande register, behoudt identifiers en bronversies en legt betekeniswijzigingen vast als revisies. Bij uitbreiding worden nieuwe bronnen en bestanden geregistreerd, gegevens aan de passende inhoudelijke contracten gekoppeld en de catalogus opnieuw gegenereerd. Het [vulprotocol](../knowledge/register/fill-protocol.json) en [kennisopbouw](../knowledge/research/PRODUCTION-METHOD.md) beschrijven de werkwijze.

Voor structureel beheer moeten verantwoordelijkheden worden belegd voor registerbeheer, curriculumactualisatie, vakinhoudelijke beoordeling, rechten, kwaliteitscontrole, publicatie en versiebeheer. Een nieuwe beheerorganisatie kan die rollen zelf verdelen; er is nog geen landelijke beheerorganisatie aangewezen.

## Overdrachtscontrole

De ontvangende organisatie moet zelfstandig een bronversie, curriculumdoel, vakbegrip, menselijke handeling, taak, criterium, mogelijke fout en bijbehorende relatie kunnen vinden. Zij moet de gegevens met behoud van IDs, herkomst en status in eigen software kunnen lezen en een wijziging kunnen registreren. Controleer ook een situatie zonder AI, ontbrekende bronbestanden, een gewijzigde bronversie en het verschil tussen een kandidaat-record en een beoordeeld record.

Een praktische afnemerscontrole kan beginnen met de twee [vakvoorbeelden](USE.md#twee-uitgewerkte-vakvoorbeelden): volg een doel naar de bijbehorende handeling, het criterium, de taak, een mogelijke fout en de vervolgactie. Lees vervolgens één record met het importvoorbeeld in het [gegevensmodel](DATA-MODEL.md) en volg een historische vindplaats terug naar de exacte bronversie. Registreer de uitkomst en eventuele ontbrekende informatie. Deze praktische controle door een ontvangende organisatie staat nog open. De [gebruikslicentie](../LICENSE.md) regelt het gebruik van eigen materiaal; rechten voor verdere zelfstandige verspreiding en materiaal van derden moeten afzonderlijk worden beoordeeld. De [publicatiegegevens](PUBLICATION.md) leggen vast welke controles al beschikbaar zijn en wat hun uitkomst betekent.

[Projectoverzicht](../README.md) · [Gebruikershandleiding](USE.md)
