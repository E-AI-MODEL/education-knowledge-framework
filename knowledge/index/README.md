# Gezamenlijke index

Deze index geeft één vindroute naar de kennisbank. De definitie van een recordtype staat uitsluitend in het [masterregister](../register/MASTER.md). De inhoud van een record staat in het bron- of kandidaatbestand. De index herhaalt geen inhoudelijke definities.

| Bestand | Functie |
| --- | --- |
| [registry.json](registry.json) | Vastgelegde bronidentiteiten, oorspronkelijke en actuele bestandshashes, collecties, scoped bronaliassen en invoerbestanden. |
| [catalog.json](catalog.json) | Afgeleide zoekindex van curriculumrecords, bronsecties, kandidaatkennis en relaties. |
| [archive-locators.json](archive-locators.json) | Historische bronvindplaatsen met hun bestaande zoekroutes. Geen toegelaten kennisrecords. |
| [identity-decisions.json](identity-decisions.json) | Versiegebonden vergelijkingen en gedeelde identiteiten, met behoud van de oorspronkelijke records. |
| [cross-batch-relations.json](cross-batch-relations.json) | Expliciete inhoudelijke relaties tussen verschillende kennisbestanden, gebonden aan de versies van beide eindpunten. De index vermeldt deze relaties bij beide records; de oorspronkelijke batchbestanden blijven ongewijzigd. |
| [build_catalog.py](build_catalog.py) | Bouwt de zoekindex opnieuw op en controleert verwijzingen en bronversies. |
| [export_source_snapshot.py](export_source_snapshot.py) | Controleert de oorspronkelijke 573 bestanden en reconstrueert de bronmomentopname buiten de actieve repository. |

## Identiteit en versies

- SRC identificeert een geregistreerde bronversie of een geïdentificeerde bronverwijzing. Het is geen automatische gelijkstelling van intellectuele werken. De oorspronkelijke bronidentificatie blijft bewaard als herkomst.
- ART identificeert een geregistreerd bestand; de exacte bron- en publicatiehash staan afzonderlijk vast. Een bestandshash bewijst geen betekenisgelijkheid. Nieuwe bestanden krijgen een eigen herkomst (publicatie-eigen), zonder het aantal bestanden in de oorspronkelijke bronmomentopname te wijzigen.
- COL identificeert een collectie, LOC een historische bronvindplaats. De bestaande curriculum-, record- en relatie-ID's blijven behouden. Bronsecties hebben een samengestelde identiteit (bronregistratie en oorspronkelijk sectienummer).
- De register-, framework-, taxonomie-, bron- en recordversies hebben hun eigen betekenis. Identifiers worden bij een nieuwe import niet hernummerd. Een gewijzigde betekenis of broneditie vereist een geregistreerde revisie en expliciete koppeling.
- Een alias binnen een proefbestand is alleen geldig binnen dat bestand. De globale verwijzing verbindt alias, bronidentiteit, exacte hash en opgenomen bronversie.
- De index onderscheidt lokaal bewaarde bronbestanden, bronarchieven en nog niet geïmporteerde verwijzingen. Een ontbrekend bronbestand is geen lege inhoud, en een historische zoekroute is geen goedgekeurd record.

De gebruikte principes sluiten aan op de [HOVI API-opzet](https://api.hovi.nl/api-opzet/) en de [Edu-V-afspraken voor catalogusinformatie](https://edu-v.atlassian.net/wiki/spaces/AFSPRAKENS/pages/1169588225): vaste identiteiten, versiegebonden metadata en scheiding van aggregatieniveaus. HOVI beschrijft onderwijsaanbod en Edu-V beschrijft onder meer leermaterialen; dit register doet geen aanspraak op formele conformiteit met die standaarden.

## Oorspronkelijke bestanden en revisies

De 573 oorspronkelijke bestandidentiteiten hebben een actueel publicatiebestand. Bij een ongewijzigd bestand zijn de oorspronkelijke en actuele blobhash gelijk. Bij een redactioneel herziene publicatieversie is de exacte oorspronkelijke versie beschikbaar via een afzonderlijk ART-record of `provenance.historical_original` in de vastgelegde Git-geschiedenis. Gebruik `publication_path` voor de actuele locatie en `provenance.path` voor het bronpad; bij één hernoemd bronbestand is dit veld een neutraal publicatiealias en wordt het exacte oorspronkelijke pad uit de historische Git-tree gereconstrueerd. Zoek een lokale archiefkopie via `provenance.source_snapshot_artifact_id` en de oorspronkelijke blobhash. De volledige bronexport vereist een volledige Git-kloon. De [historische revisies](../sources/history/original-revisions/README.md) staan buiten het actieve register.

De onderzoeksbestanden staan in [COL-000009](../../technical-research/README.md), gescheiden van de curriculum- en kennisrecords. De gezamenlijke index maakt ze vindbaar; zij worden niet als didactische kennisrecords geteld.

## Identiteitsregistratie

De [identiteitsregistratie](NORMALIZATION.md) verbindt uitwerkingen van hetzelfde brondoel met het bestaande curriculumrecord. Bij inhoudelijke overeenkomst legt zij de gedeelde betekenis en de toepasselijke voorwaarden vast. De catalogus geeft per kennisrecord een vergelijkings-ID (CMP) en waar van toepassing een gedeelde identiteit (NID). Beide zijn via dezelfde zoekfunctie toegankelijk. Zij veranderen de bestaande taxonomie of record-ID's niet.

## Gebruik

Vanaf de hoofdmap van de repository:

```sh
python3 knowledge/index/build_catalog.py --check
python3 knowledge/index/build_catalog.py --lookup NLVO-KD2006-22
python3 knowledge/index/build_catalog.py --lookup PP002-WI-K01
python3 knowledge/index/build_catalog.py --lookup NID-000001
python3 knowledge/index/build_catalog.py --lookup CMP-000005
python3 knowledge/index/build_catalog.py --lookup LOC-000164
python3 knowledge/index/build_catalog.py --lookup WF-000012
python3 knowledge/index/build_catalog.py --family F09
python3 knowledge/index/build_catalog.py --lookup COL-000009
python3 knowledge/index/export_source_snapshot.py --check
```

Na gecontroleerde toevoeging van een collectie of bronversie wordt de afgeleide catalogus opnieuw gegenereerd met `--write`. Nieuwe bestanden in de curriculum-, kennis- en broncollecties en in het technische onderzoeksarchief moeten in het register staan. Een nieuwe kandidaatbatch moet bovendien als invoer zijn geregistreerd. De controle weigert ongeregistreerde bestanden, niet-aangewezen batches, ontbrekende vergelijkingsregistraties en identiteitsbeslissingen die op een andere bestandsversie zijn gebaseerd. GitHub Actions toetst of de opgeslagen catalogus exact overeenkomt met de geregistreerde invoer. De controles toetsen lokale bestandsintegriteit, bronidentiteiten, JSON-pointers, relatieverwijzingen en toegestane taxonomieroutes. De lokale historische JSON-pointers en regelselectors worden eveneens op oplosbaarheid gecontroleerd. De controle van een selector bewijst geen inhoudelijke juistheid. De oudere selectornotatie in de oorspronkelijke algemene didactiekcollectie wordt tegen de lokale, geregistreerde bronversie gecontroleerd. De controle stopt als de verwijzing niet bestaat, niet in de ondersteunde vorm staat of meerdere resultaten oplevert. De oorspronkelijke notatie blijft bewaard.

De publicatieversie bevat alle eerder vastgelegde curriculumsecties en zestien kandidaatbatches. De [eerste werkvormenverzameling](../candidates/workforms-001/README.md), de [tweede werkvormenverzameling](../candidates/workforms-002/README.md), de [didactische collectie](../candidates/didactic-responses-001/README.md), de [menselijke handelingen](../candidates/historical-750-001/README.md), de [vaardigheidscollectie](../candidates/historical-skills-001/README.md), de [microstructuurcollectie](../candidates/historical-microstructures-001/README.md), de [observatie- en herstelcollectie](../candidates/historical-observations-001/README.md), de [historische indelingsbegrippen](../candidates/historical-classification-001/README.md), de [begrippen- en registercollectie](../candidates/historical-667-001/README.md) en de [rubricversies Hub en Learn](../candidates/historical-rubric-versions-001/README.md) bevatten samen 1.465 bronroutes die in de catalogus vindbaar zijn bij de oorspronkelijke LOC-identiteiten en bij de betrokken kennisrecords. De twee [historische broncollecties](../sources/README.md) zijn volledig lokaal opgenomen: 64 oorspronkelijke bestanden en 1.695 vindplaatsen. De index verwijst naar de lokale bronversies met behoud van alle bestaande identificaties. De [oorspronkelijke integratie-indexen en bronreviews](../sources/history/README.md) zijn lokaal bewaard. De aanvullende tests vergelijken de 88 oorspronkelijke bronidentiteiten, vijf aliassen, 814 taxonomieroutes en 83 bronreviews met de actuele index. De identiteitsregistratie omvat de zestien bestaande kennisbestanden. Daarnaast zijn 113 bronmetadataregistraties apart vindbaar via `source_reviews` en de LOC-zoekopdracht; zij hebben geen kennisrecord als doel. Via dezelfde LOC-zoekopdracht zijn 117 historische modelvermeldingen toegankelijk. Het veld `disposition` onderscheidt `historical_model_only` van `historical_metadata_only`. Alle 1.695 vindplaatsen hebben een geregistreerde bestemming. De [historische instructievarianten](../candidates/historical-instruction-versions-001/README.md) beschrijven afzonderlijke activiteiten bij inhoudelijke verschillen; de versiegebonden bronroutes blijven bij Hub en Learn. Inhoudelijke vakbeoordeling en publicatierechten worden afzonderlijk behandeld.

[Terug naar de kennisbank](../README.md) · [Framework](../framework/README.md)

Relaties tussen collecties worden in het afzonderlijke relatiebestand vastgelegd. De controle weigert ontbrekende of lokale eindpunten, dubbele relaties, verouderde eindpuntversies en onterechte vrijgave. Beide records zijn via de catalogus met het relatie-ID verbonden. Inhoudelijke betekenis en toepassingsvoorwaarden blijven afzonderlijk beoordeelbaar.
