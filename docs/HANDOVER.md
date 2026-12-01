# Overdracht en beheer

Dit document beschrijft wat een ontvangende organisatie in handen krijgt, welke bestanden daarbij horen, hoe zij de gegevens kan beheren en welke onderdelen nog uit de oorspronkelijke broncollecties moeten worden overgebracht. Het uitgangspunt is de huidige stand van de bestanden (as-is), niet een toekomstige volledige landelijke vulling.

## Overdrachtspakket

| Onderdeel | Inhoud en vindroute | Huidige stand |
| --- | --- | --- |
| Definities | [Framework](../knowledge/framework/README.md), centraal register, profielen, relatiebetekenissen en kwaliteitsafspraken | 18 canonieke bestanden en de frameworkexport aanwezig |
| Curriculum | [Curriculumregistratie](../knowledge/curriculum/README.md), bronversies, toepassingsvoorwaarden, dekkingsregister en vergelijkingen | 238 curriculumrecords, 364 bronsecties aanwezig |
| Onderwijskennis | [Kenniscollecties](../knowledge/candidates/README.md), vijf gegevensbestanden, manifesten, bronnotities en vergelijking | 164 records, 173 relaties aanwezig; beoordelingsstatus per record |
| Bronregistratie en vindbaarheid | [Index](../knowledge/index/README.md), bestandidentiteiten, bronversies, herkomst, vindplaatsen en afgeleide catalogus | Aanwezig; een deel van de oorspronkelijke bestanden staat alleen in het bronarchief |
| Gegevensgebruik en onderhoud | [Handleiding](USE.md), [gegevensmodel](DATA-MODEL.md), [kennisopbouw](../knowledge/research/PRODUCTION-METHOD.md), [vulplan](../knowledge/PLAN-VAN-AANPAK.md) | Aanwezig |
| Controles en publicatie | [Technische hulpmiddelen](../knowledge/engineering/README.md), [validatieafspraken](../knowledge/framework/VALIDATION.md), [publicatiegegevens](PUBLICATION.md) | Structurele controles aanwezig; oorspronkelijke aanvullende testbestanden nog niet allemaal lokaal |
| Oorspronkelijke kenniscollecties | Historische bronbestanden, bronnotities, licenties en oude indexen | Geregistreerd; verdere lokale overdracht vereist |
| Technisch onderzoek | Architectuur, onderzoeksverslagen, benchmarkprotocollen, resultaten en onderzoeksatlas | Afzonderlijk overdrachtsonderdeel, nog niet lokaal voltooid |

## Oorspronkelijke bestanden

De [bestandsregistratie](../knowledge/index/registry.json) bevat de volledige inventaris van de vastgelegde bronmomentopname: 573 oorspronkelijke bestanden, waarvan 449 lokaal in deze publicatie. De overige 124 zijn geregistreerd met oorspronkelijke padnaam, blobhash en beschikbaarheid `retained_in_source_archive`. De actuele hashes en aantallen volgen steeds uit het register.

| Nog lokaal over te brengen | Bestanden | Vindroute in het register |
| --- | ---: | --- |
| Eerste historische kenniscollecties, catalogus en manifest | 14 | ART-000452 t/m ART-000465 |
| Aanvullende broncollecties, begrippen, menselijke handelingen, microstructuren, bronlicenties en bijbehorende inventarissen | 50 | ART-000509 t/m ART-000558 |
| Oorspronkelijke bron- en integratie-indexen en bronreview | 5 | ART-000484, 000488, 000494, 000500, 000501 |
| Validatieplan en vier oorspronkelijke aanvullende testbestanden | 5 | ART-000467, 000473, 000475, 000476, 000477 |
| Onderzoeksdocumentatie, benchmarks, illustraties, atlas, gebruikscasus en oorspronkelijke workflow | 50 | ART-000001, ART-000003 t/m 000035, ART-000037, ART-000559 t/m 000573 |

Deze tabel is een leesroute naar het bestandsregister. De oorspronkelijke momentopname is vastgezet in `source_snapshot` (repository, commit en tree). Bekijk bijvoorbeeld `ART-000452` via de lookup in de [indexhandleiding](../knowledge/index/README.md). Behoud oude bestandsnamen binnen bronarchieven voor herleidbaarheid; gebruik neutrale collectienamen en vaste identifiers voor de nieuwe kennisbank.

Verdere overdracht omvat de volledige geregistreerde broninhoud waar publicatierechten dat toelaten, inclusief historische versies en betekenisvolle verschillen. Een geregistreerde vindplaats is niet hetzelfde als een lokaal beschikbaar bronbestand. Een lokaal opgenomen bronbestand is nog geen genormaliseerd kennisrecord. Bewaar deze drie toestanden afzonderlijk.

## Technisch onderzoek

Het digitale assistentonderzoek heeft eigen vragen en bewijsmateriaal. Tot het overdrachtspakket behoren de technische specificaties, functionele eisen, onderzoeksindeling, vergelijkingen en besluiten, experimenten, benchmarkprotocollen en resultaten, schaalmodel, technische audits, de onderzoeksatlas en oorspronkelijke validatietests. In het bestandsregister zijn de bronpaden en hashes vastgelegd; de onderzoeksbestanden zijn nog niet volledig lokaal overgebracht.

De ontvanger moet kunnen reconstrueren welke technische varianten zijn onderzocht, welke aannames en testcondities zijn gebruikt, welke resultaten zijn waargenomen en welke uitkomsten nog niet beschikbaar zijn. Maak per onderzoek een verwijzing naar de gebruikte code-, data- en documentversies. Houd een voorgesteld ontwerp, gerealiseerde code, uitgevoerde test en waargenomen resultaat afzonderlijk herkenbaar. De kennisbank en het framework vereisen deze assistent of een AI-model niet.

## Uitgifte en beheer

Gebruik voor een overdracht een vastgelegde Git-commit of een versiegebonden archief. Lever de bestanden, manifesten, definities, bronverwijzingen, relatiegegevens, beoordelingsstatussen, rechteninformatie en handleidingen gezamenlijk uit. Een zelfstandige frameworkexport kan ook afzonderlijk worden gemaakt. Verifieer de bestandsintegriteit en voer de controles uit die in de [index](../knowledge/index/README.md) en [frameworkdocumentatie](../knowledge/framework/README.md) staan.

De ontvangende organisatie kiest haar eigen opslag en software. Zij beheert de inhoud op basis van het bestaande register, behoudt identifiers en bronversies en legt betekeniswijzigingen vast als revisies. Bij uitbreiding worden nieuwe bronnen en bestanden geregistreerd, gegevens aan de passende inhoudelijke contracten gekoppeld en de catalogus opnieuw gegenereerd. Het [vulprotocol](../knowledge/register/fill-protocol.json) en [kennisopbouw](../knowledge/research/PRODUCTION-METHOD.md) beschrijven de werkwijze.

Voor structureel beheer moeten verantwoordelijkheden worden belegd voor registerbeheer, curriculumactualisatie, vakinhoudelijke beoordeling, rechten, kwaliteitscontrole, publicatie en versiebeheer. Een nieuwe beheerorganisatie kan die rollen zelf verdelen; er is nog geen landelijke beheerorganisatie aangewezen.

## Overdrachtscontrole

De ontvangende organisatie moet zelfstandig een bronversie, curriculumdoel, vakbegrip, menselijke handeling, taak, criterium, mogelijke fout en bijbehorende relatie kunnen vinden. Zij moet de gegevens met behoud van IDs, herkomst en status in eigen software kunnen lezen en een wijziging kunnen registreren. Controleer ook een situatie zonder AI, ontbrekende bronbestanden, een gewijzigde bronversie en het verschil tussen een kandidaat-record en een beoordeeld record.

Deze praktische afnemerscontrole en de beoordeling van rechten voor verdere uitlevering zijn nog niet afgerond. De [publicatiegegevens](PUBLICATION.md) leggen vast welke controles al beschikbaar zijn en wat hun uitkomst betekent.

[Projectoverzicht](../README.md) · [Gebruikershandleiding](USE.md)
