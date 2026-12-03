# Gebruikershandleiding

Deze handleiding is bedoeld voor docenten, onderwijsontwikkelaars, onderzoekers, gegevensbeheerders en softwareontwikkelaars. U kunt de kennisbank raadplegen zonder de oorspronkelijke applicaties te installeren.

## Een onderwerp opzoeken

Open de [kenniscollecties](../knowledge/candidates/README.md) en kies bijvoorbeeld breuken, decimalen, procenten en verhoudingen. In [de rekenbundel](../knowledge/candidates/production-pilot-002/wi.json) staat het record `PP002-WI-K01` met de naam "Breuk als rationaal getal". Het bevat een definitie, voorbeelden, tegenvoorbeelden, context, bronverwijzingen en relaties. Een voorbeeld is 3/4 = 3 : 4 = 0,75.

Via relatie `PP002-WI-R001` is het begrip verbonden met "Noemer en gelijke delen" (`PP002-WI-K02`). De relatie heeft een richting, reden en toepassingsvoorwaarde. Relaties maken het mogelijk verwante kennis, handelingen, doelen en opdrachten te vinden zonder dezelfde informatie in elk record te herhalen.

Een docent die een procentopgave wil ontwerpen kan verder zoeken bij `PP002-WI-G02` ("Percentages en verhoudingen in context") en `PP002-WI-C02` ("Referentie en berekening kloppen"). De [uitleg bij de bundel](../knowledge/candidates/production-pilot-002/README.md) laat zien hoe een mogelijk fout antwoord tot een vervolgvraag kan leiden. De antwoordpatronen in dat voorbeeld zijn fictief; de relatie beschrijft een mogelijke verklaring, geen vastgestelde diagnose.

Voor doelgericht schrijven is dezelfde structuur beschikbaar in [de taalbundel](../knowledge/candidates/production-pilot-002/nl.json). Begin bijvoorbeeld bij `PP002-NL-K01` ("Communicatief doel") en `PP002-NL-A01` ("Doelgericht schrijven").


## Twee uitgewerkte vakvoorbeelden

De volgende voorbeelden volgen daadwerkelijk geregistreerde records en relaties uit de kennisbundels. De mogelijke leerlingreacties zijn ontworpen voorbeelden. Er zijn geen waargenomen leerlingprestaties of gemeten effecten aan verbonden.

### Voorbeeld 1: procenten en verhoudingen

![Zes bestaande kandidaatkennisrecords en vijf geselecteerde relaties uit het rekenvoorbeeld.](illustraties/kennisrelaties.svg)

Open de [rekenbundel](../knowledge/candidates/production-pilot-002/wi.json). Een trui kost €80 en krijgt 25% korting. Een jas van €160 heeft dezelfde procentuele korting. De leerling moet aangeven wat in beide situaties 100% is en de kortingsbedragen vergelijken.

| Wat u zoekt | Record-ID | Geregistreerde samenhang |
| --- | --- | --- |
| Leerdoel: percentages en verhoudingen in context | `PP002-WI-G02` | Verbonden met de curriculumversies, de beoogde handeling en het criterium. |
| Handeling: referentie kiezen en evenredig rekenen | `PP002-WI-A02` | Vereist kennis van de referentiehoeveelheid (`PP002-WI-K06`) en evenredig schalen (`PP002-WI-K07`). |
| Criterium: referentie en berekening kloppen | `PP002-WI-C02` | Het leerdoel verwijst naar dit criterium; de diagnostische vraag onderzoekt het. |
| Diagnostische vraag | `PP002-WI-D02` | Verwijst naar het mogelijke antwoord `PP002-WI-R03`: bij beide prijzen €25 korting. |
| Mogelijke verklaring | `PP002-WI-Y03` | De leerling leest een percentage mogelijk als bedrag of kiest €100 als geheel. De verklaring staat niet vast; taalverwarring en een rekenfout blijven mogelijk. |
| Herstel: referentie vastleggen | `PP002-WI-H02` | Reageert op de mogelijke verklaring nadat deze nader is onderzocht. De leerling benoemt beide referentiebedragen, vergelijkt en rekent zelf. |
| Nieuwe eigen kortingsberekening | `PP002-WI-T03` | Een tas kost €120 met 15% korting. De leerling geeft zonder voorbeeld of hint de referentie en berekening. De taak onderzoekt hetzelfde criterium en is als herneming van D02 geregistreerd. |

Een ontwikkelaar kan deze onderdelen afzonderlijk in een les opnemen. Een docent kan bijvoorbeeld eerst de diagnostische vraag gebruiken, vervolgens vaststellen welke uitleg nodig is en later de nieuwe taak aanbieden. De mogelijke fout bepaalt niet automatisch de gekozen ondersteuning.

De bundel bevat ook een geplande latere notatiecontrole (`PP002-WI-T04`) en een transferkandidaat in kaartcontext (`PP002-WI-T05`). Die onderzoeken andere afgebakende handelingen. Het opnemen van deze taken bewijst niet dat een leerling kennis later nog beheerst of kan toepassen.

### Voorbeeld 2: doelgericht schrijven en reviseren

Open de [taalbundel](../knowledge/candidates/production-pilot-002/nl.json). Vier leerlingen willen op woensdag in lokaal B14 oefenen. Toestemming is nog nodig. De leerling schrijft een verzoek aan de docent en een uitnodiging aan een groepsgenoot, met behoud van de feiten en passend bij beide lezers.

| Wat u zoekt | Record-ID | Geregistreerde samenhang |
| --- | --- | --- |
| Leerdoel: functioneel schrijven | `PP002-NL-G01` | Verbindt de beoogde schrijfhandeling, de curriculumversies en de criteria voor feiten, bedoeling en afstemming. |
| Handeling: doelgericht schrijven | `PP002-NL-A01` | Vereist kennis van het communicatieve doel (`PP002-NL-K01`) en omvat deelhandelingen voor lezer, informatie en formulering. |
| Schrijfopdracht | `PP002-NL-T01` | Onderzoekt de criteria `PP002-NL-C01` en `PP002-NL-C02`. Een mogelijke reactie (`PP002-NL-R03`) stelt de ruimte ten onrechte als zeker voor. |
| Mogelijke verklaring | `PP002-NL-Y03` | De leerling verwisselt mogelijk aanvraag en bevestiging. Een incidenteel vergeten taakgegeven is een andere verklaring. |
| Revisieopdracht | `PP002-NL-T02` | Onderzoekt die verklaring en de revisiebeslissing (`PP002-NL-C03`). De leerling bewaart het concept en motiveert de wijziging of het behoud. |
| Herstel: gerichte revisie | `PP002-NL-H02` | Laat de leerling de feitkaart vergelijken met het concept en zelf kiezen wat aangepast moet worden. |
| Nieuwe schrijf- en revisieproef | `PP002-NL-T03` | Andere feiten en ontvangers, zonder aangereikte modelzinnen of inhoudelijke feedback tijdens de taak. Onderzoekt alle drie criteria. |

De taakverdeling kan worden aangepast aan het leerdoel. Een digitaal hulpmiddel kan bijvoorbeeld een voorbeeldtekst aanreiken tijdens instructie. Voor de zelfstandige proef vraagt de bundel eigen schrijf- en revisiehandelingen zonder die ondersteuning. Een beter eindproduct met hulp volstaat niet als bewijs van zelfstandige uitvoering.

### Dezelfde kennis in verschillende uitvoeringen

Bij een formatieve quiz kan het doel zijn dat de leerling zelf vragen ontwerpt, of dat de leerling aangeboden vragen beantwoordt. In de kennisbank zijn deze activiteiten afzonderlijk geregistreerd: [zelf vragen ontwerpen](../knowledge/candidates/didactic-responses-001/records.json) (`WF-000111`) en [door AI opgestelde vragen beantwoorden](../knowledge/candidates/historical-instruction-versions-001/records.json) (`HIV-000002`). Relatie `CBR-000404` in het [relatiebestand](../knowledge/index/cross-batch-relations.json) beschrijft het verschil. Beide staan in dezelfde vergelijkingsgroep, zonder samenvoeging van hun identiteit.

Een aanbieder kan zo kiezen welke handeling past bij het doel, zonder dat de keuze voor een bepaalde toepassing of broncode die beslissing al vastlegt.

## Zoeken met de index

Open [catalog.json](../knowledge/index/catalog.json) om records en relaties op ID terug te vinden. Gebruik [registry.json](../knowledge/index/registry.json) om bij een bestands- of bronidentiteit het bestand, de versie en de beschikbaarheid te vinden. De [historische vindplaatsen](../knowledge/index/archive-locators.json) geven toegang tot geregistreerde bronroutes.

Met Python 3, vanaf de hoofdmap van een lokale kopie:

```sh
python3 knowledge/index/build_catalog.py --lookup PP002-WI-K01
python3 knowledge/index/build_catalog.py --lookup PP002-WI-R001
python3 knowledge/index/build_catalog.py --family F09
python3 knowledge/index/build_catalog.py --check
```

Een historisch bronvoorbeeld is `LOC-000844`, de Learn-instructie om drie quizvragen te genereren. De catalogus koppelt deze vindplaats aan `HIV-000002`. Met de volgende opdrachten vindt u de exacte bronroute, het kennisrecord en de contrastrelatie:

```sh
python3 knowledge/index/build_catalog.py --lookup LOC-000844
python3 knowledge/index/build_catalog.py --lookup HIV-000002
python3 knowledge/index/build_catalog.py --lookup CBR-000404
```

De zoekopdracht geeft onder meer de bestandsidentiteit (`artifact_id`) en het pad binnen de JSON (`pointer`). Zoek de bestandsidentiteit op met dezelfde lookup-opdracht. Het veld `publication_path` is het lokale bestandspad. Alle 573 oorspronkelijke bestandidentiteiten zijn lokaal beschikbaar. Bij redactioneel herziene publicatiebestanden is ook de oorspronkelijke blobversie terug te vinden via de [index](../knowledge/index/README.md), zo nodig vanuit een volledige Git-kloon.

## Curriculum gebruiken

Open de [curriculumregistratie](../knowledge/curriculum/README.md). Raadpleeg eerst de bronversie, het leergebied, de toepassingsvoorwaarden, de geldigheidsdatum en waar nodig het cohort of examenjaar. Huidige wettelijke mogelijkheden (as-is), vernieuwde en toekomstige programma's (to-be) en de schoolkeuze worden afzonderlijk bewaard. Een koppeling tussen oude en nieuwe doelen is een beschreven vergelijking; gebruik haar niet als automatische gelijkstelling.

De optionele JavaScript-selectiefunctie kan bronversies en toepassingsvoorwaarden controleren. Zie de [technische hulpmiddelen](../knowledge/engineering/README.md).

## Gegevens gebruiken in een eigen omgeving

De JSON-bestanden kunnen in een eigen programma, gegevensopslag of zoekomgeving worden gelezen. Gebruik de bestaande identifiers en behoud de verwijzingen naar bronnen, versies, kwaliteitsstatus en rechten. Het [gegevensmodel](DATA-MODEL.md) geeft een lees- en importvoorbeeld. Wie alleen de definities nodig heeft, gebruikt de [zelfstandige frameworkexport](../knowledge/framework/README.md).

Een docent hoeft niet alle 14 families of alle velden voor elke les in te vullen. Kies de informatie die bij de vraag past. De beschikbare kennis is beschreven met toepassingsvoorwaarden; de geschiktheid voor een specifieke klas en leerling blijft afhankelijk van de context.

[Projectoverzicht](../README.md) · [Overdracht en beheer](HANDOVER.md)
