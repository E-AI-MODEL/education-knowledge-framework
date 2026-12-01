# Gezamenlijke index

Deze index geeft één vindroute naar de kennisbank. De definitie van een recordtype staat uitsluitend in het [masterregister](../register/MASTER.md). De inhoud van een record staat in het bron- of kandidaatbestand. De index herhaalt geen inhoudelijke definities.

| Bestand | Functie |
| --- | --- |
| [registry.json](registry.json) | Vastgelegde bronidentiteiten, oorspronkelijke en actuele bestandshashes, collecties, scoped bronaliassen en invoerbestanden. |
| [catalog.json](catalog.json) | Afgeleide zoekindex van curriculumrecords, bronsecties, kandidaatkennis en relaties. |
| [archive-locators.json](archive-locators.json) | Historische bronvindplaatsen met hun bestaande zoekroutes. Geen toegelaten kennisrecords. |
| [build_catalog.py](build_catalog.py) | Bouwt de zoekindex opnieuw op en controleert verwijzingen en bronversies. |

## Identiteit en versies

- SRC identificeert een geregistreerde bronversie of een geïdentificeerde bronverwijzing. Het is geen automatische gelijkstelling van intellectuele werken. De oorspronkelijke bronidentificatie blijft bewaard als herkomst.
- ART identificeert een geregistreerd bestand; de exacte bron- en publicatiehash staan afzonderlijk vast. Een bestandshash bewijst geen betekenisgelijkheid. Nieuwe bestanden krijgen een eigen herkomst (publicatie-eigen), zonder het aantal bestanden in de oorspronkelijke bronmomentopname te wijzigen.
- COL identificeert een collectie, LOC een historische bronvindplaats. De bestaande curriculum-, record- en relatie-ID's blijven behouden. Bronsecties hebben een samengestelde identiteit (bronregistratie en oorspronkelijk sectienummer).
- De register-, framework-, taxonomie-, bron- en recordversies hebben hun eigen betekenis. Identifiers worden bij een nieuwe import niet hernummerd. Een gewijzigde betekenis of broneditie vereist een geregistreerde revisie en expliciete koppeling.
- Een alias binnen een proefbestand is alleen geldig binnen dat bestand. De globale verwijzing verbindt alias, bronidentiteit, exacte hash en opgenomen bronversie.
- De index onderscheidt lokaal bewaarde bronbestanden, bronarchieven en nog niet geïmporteerde verwijzingen. Een ontbrekend bronbestand is geen lege inhoud, en een historische zoekroute is geen goedgekeurd record.

De gebruikte principes sluiten aan op de [HOVI API-opzet](https://api.hovi.nl/api-opzet/) en de [Edu-V-afspraken voor catalogusinformatie](https://edu-v.atlassian.net/wiki/spaces/AFSPRAKENS/pages/1169588225): vaste identiteiten, versiegebonden metadata en scheiding van aggregatieniveaus. HOVI beschrijft onderwijsaanbod en Edu-V beschrijft onder meer leermaterialen; dit register doet geen aanspraak op formele conformiteit met die standaarden.

## Gebruik

Vanaf de hoofdmap van de repository:

```sh
python3 knowledge/index/build_catalog.py --check
python3 knowledge/index/build_catalog.py --lookup NLVO-KD2006-22
python3 knowledge/index/build_catalog.py --lookup PP002-WI-K01
python3 knowledge/index/build_catalog.py --family F09
```

Na gecontroleerde toevoeging van een collectie of bronversie wordt de afgeleide catalogus opnieuw gegenereerd met `--write`. Nieuwe bestanden in de curriculum-, kennis- en broncollecties moeten in het register staan. Een nieuwe kandidaatbatch moet bovendien als invoer zijn geregistreerd. De controle weigert ongeregistreerde bestanden en niet-aangewezen batches. GitHub Actions toetst of de opgeslagen catalogus exact overeenkomt met de geregistreerde invoer. De controles toetsen lokale bestandsintegriteit, bronidentiteiten, JSON-pointers, relatieverwijzingen en toegestane taxonomieroutes. De lokale historische JSON-pointers en regelselectors worden eveneens op oplosbaarheid gecontroleerd. De controle van een selector bewijst geen inhoudelijke juistheid. Afwijkende selectornotaties in de oorspronkelijke algemene didactiekcollectie blijven expliciet onbevestigd.

De publicatieversie bevat alle eerder vastgelegde curriculumsecties en de vijf kandidaatbatches. De twee [historische broncollecties](../sources/README.md) zijn volledig lokaal opgenomen: 64 oorspronkelijke bestanden en 1.695 vindplaatsen. De index verwijst naar de lokale bronversies met behoud van alle bestaande identificaties. De [oorspronkelijke integratie-indexen en bronreviews](../sources/history/README.md) zijn lokaal bewaard. De aanvullende tests vergelijken de 88 oorspronkelijke bronidentiteiten, vijf aliassen, 814 taxonomieroutes en 83 bronreviews met de actuele index. Inhoudelijke normalisatie en publicatierechten worden afzonderlijk beoordeeld.

[Terug naar de kennisbank](../README.md) · [Framework](../framework/README.md)
