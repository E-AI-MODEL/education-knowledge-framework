# Gebruikershandleiding

Deze handleiding is bedoeld voor docenten, onderwijsontwikkelaars, onderzoekers, gegevensbeheerders en softwareontwikkelaars. U kunt de kennisbank raadplegen zonder de oorspronkelijke applicaties te installeren.

## Een onderwerp opzoeken

Open de [kenniscollecties](../knowledge/candidates/README.md) en kies bijvoorbeeld breuken, decimalen, procenten en verhoudingen. In [de rekenbundel](../knowledge/candidates/production-pilot-002/wi.json) staat het record `PP002-WI-K01` met de naam "Breuk als rationaal getal". Het bevat een definitie, voorbeelden, tegenvoorbeelden, context, bronverwijzingen en relaties. Een voorbeeld is 3/4 = 3 : 4 = 0,75.

Via relatie `PP002-WI-R001` is het begrip verbonden met "Noemer en gelijke delen" (`PP002-WI-K02`). De relatie heeft een richting, reden en toepassingsvoorwaarde. Relaties maken het mogelijk verwante kennis, handelingen, doelen en opdrachten te vinden zonder dezelfde informatie in elk record te herhalen.

Een docent die een procentopgave wil ontwerpen kan verder zoeken bij `PP002-WI-G02` ("Percentages en verhoudingen in context") en `PP002-WI-C02` ("Referentie en berekening kloppen"). De [uitleg bij de bundel](../knowledge/candidates/production-pilot-002/README.md) laat zien hoe een mogelijk fout antwoord tot een vervolgvraag kan leiden. De antwoordpatronen in dat voorbeeld zijn fictief; de relatie beschrijft een mogelijke verklaring, geen vastgestelde diagnose.

Voor doelgericht schrijven is dezelfde structuur beschikbaar in [de taalbundel](../knowledge/candidates/production-pilot-002/nl.json). Begin bijvoorbeeld bij `PP002-NL-K01` ("Communicatief doel") en `PP002-NL-A01` ("Doelgericht schrijven").

## Zoeken met de index

Open [catalog.json](../knowledge/index/catalog.json) om records en relaties op ID terug te vinden. Gebruik [registry.json](../knowledge/index/registry.json) om bij een bestands- of bronidentiteit het bestand, de versie en de beschikbaarheid te vinden. De [historische vindplaatsen](../knowledge/index/archive-locators.json) geven toegang tot geregistreerde bronroutes.

Met Python 3, vanaf de hoofdmap van een lokale kopie:

```sh
python3 knowledge/index/build_catalog.py --lookup PP002-WI-K01
python3 knowledge/index/build_catalog.py --lookup PP002-WI-R001
python3 knowledge/index/build_catalog.py --family F09
python3 knowledge/index/build_catalog.py --check
```

De zoekopdracht geeft onder meer de bestandsidentiteit (`artifact_id`) en het pad binnen de JSON (`pointer`). Zoek de bestandsidentiteit op met dezelfde lookup-opdracht. Het veld `publication_path` is het lokale bestandspad. Alle 573 oorspronkelijke bestandidentiteiten zijn lokaal beschikbaar. Bij redactioneel herziene publicatiebestanden is ook de oorspronkelijke blobversie terug te vinden via de [index](../knowledge/index/README.md).

## Curriculum gebruiken

Open de [curriculumregistratie](../knowledge/curriculum/README.md). Raadpleeg eerst de bronversie, het leergebied, de toepassingsvoorwaarden, de geldigheidsdatum en waar nodig het cohort of examenjaar. Huidige wettelijke mogelijkheden (as-is), vernieuwde en toekomstige programma's (to-be) en de schoolkeuze worden afzonderlijk bewaard. Een koppeling tussen oude en nieuwe doelen is een beschreven vergelijking; gebruik haar niet als automatische gelijkstelling.

De optionele JavaScript-selectiefunctie kan bronversies en toepassingsvoorwaarden controleren. Zie de [technische hulpmiddelen](../knowledge/engineering/README.md).

## Gegevens gebruiken in een eigen omgeving

De JSON-bestanden kunnen in een eigen programma, gegevensopslag of zoekomgeving worden gelezen. Gebruik de bestaande identifiers en behoud de verwijzingen naar bronnen, versies, kwaliteitsstatus en rechten. Het [gegevensmodel](DATA-MODEL.md) geeft een lees- en importvoorbeeld. Wie alleen de definities nodig heeft, gebruikt de [zelfstandige frameworkexport](../knowledge/framework/README.md).

Een docent hoeft niet alle 14 families of alle velden voor elke les in te vullen. Kies de informatie die bij de vraag past. De beschikbare kennis is beschreven met toepassingsvoorwaarden; de geschiktheid voor een specifieke klas en leerling blijft afhankelijk van de context.

[Projectoverzicht](../README.md) · [Overdracht en beheer](HANDOVER.md)
