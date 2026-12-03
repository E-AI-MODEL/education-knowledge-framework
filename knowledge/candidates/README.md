# Kenniscollecties

De kenniscollecties bevatten algemene didactische kennis en vakinhoudelijke uitwerkingen volgens het centrale begrippen- en classificatieregister. De records beschrijven onder meer begrippen, handelingen, doelen, criteria, taken, mogelijke fouten, feedback en beoordeling. De relaties leggen vast hoe die onderdelen in een gegeven context samenhangen.

## Inhoud per onderwerp

De onderstaande indeling is een leesroute. De recordtypen, relaties en vaste identificaties in het [centrale register](../register/MASTER.md) blijven leidend. Sommige collecties bevatten meerdere soorten kennis; hun volledige inhoud staat in het gekoppelde bestand.

### Vakinhoud en lesuitwerking

| Collectie | Inhoud | Gegevens en herkomst |
| --- | --- | --- |
| Vakinhoudelijke kennisbundels 001 | 61 records en 56 relaties over rekenen en schrijven, inclusief bronverwerking. | [Bundels en bronnotities](production-001/README.md) |
| Vakinhoudelijke kennisbundels 002 | 93 records en 109 relaties over breuken, procenten en verhoudingen, en doelgericht schrijven en reviseren. | [Uitleg, gegevens en controle](production-pilot-002/README.md) |

### Didactische activiteiten, feedback en herstel

| Collectie | Inhoud | Gegevens en herkomst |
| --- | --- | --- |
| Algemene didactiek | Tien records over kennis ophalen, feedback, herstel en ondersteuningsafbouw; acht relaties. | [Records](pilot-general-001.json) · [Manifest](pilot-general-001.manifest.json) |
| Algemene formatieve werkvormen | 47 nieuwe records, 13 relaties; twee bestaande werkvormen hergebruikt en 64 bronroutes geregistreerd. | [Werkvormen en bronroutes](workforms-001/README.md) |
| Eigen uitvoering, argumentatie en professioneel oordeel | 55 nieuwe records, 54 relaties; twee bestaande werkvormen hergebruikt en 57 bronroutes geregistreerd. | [Werkvormen en bronroutes](workforms-002/README.md) |
| Didactische signalen, instructies en herstelhandelingen | 92 nieuwe records, 103 relaties; 157 bronroutes uit vier bronnen. | [Collectie en bronkoppelingen](didactic-responses-001/README.md) |
| Historische observaties en herstelpatronen | 108 observatiepatronen, twee herstelrecords, negen bronroutes naar bestaande records, 74 interne relaties. | [Collectie](historical-observations-001/README.md) |
| Historische instructievarianten | Elf nieuwe werkvormen met onderscheiden uitvoerders, handelingen en bewijsgrenzen; elf relaties met eerder uitgewerkte kennis. | [Instructievarianten](historical-instruction-versions-001/README.md) |

| Formatieve cyclus, didactische principes, zelfregulatie en bewijs | 55 nieuwe records in 51 eerder ongevulde recordtypen; 53 interne en 19 intercollectierelaties. | [Bronnen en uitwerkingen](didactic-evidence-001/README.md) |

### Handelingen, vaardigheden en deelhandelingen

| Collectie | Inhoud | Gegevens en herkomst |
| --- | --- | --- |
| Menselijke handelingen | 103 records, 187 betekenisverschillen en 103 bronroutes. | [Collectie en werkvoorraad](historical-750-001/README.md) |
| Vaardigheden van leerlingen en onderwijsprofessionals | 118 vaardigheden, 16 indelingsbegrippen, 158 relaties en 153 bronroutes, waarvan 19 naar bestaande handelingen. | [Collectie](historical-skills-001/README.md) |
| Microstructuren en samengestelde menselijke handelingen | 93 deelhandelingen, 26 indelingsbegrippen, zes samengestelde handelingen, 201 interne relaties en 119 bronroutes. | [Collectie](historical-microstructures-001/README.md) |

### Begrippen, bronversies en historische indelingen

| Collectie | Inhoud | Gegevens en herkomst |
| --- | --- | --- |
| Historische indelingsbegrippen en versievergelijking | 28 definities, 11 interne en 115 intercollectierelaties, 219 bronroutes en 37 metadataregistraties. | [Collectie](historical-classification-001/README.md) |
| Begrippen, sectortermen en historische registerinformatie | 91 definities, 85 interne en 33 intercollectierelaties, 105 bronroutes, 76 metadataregistraties en 117 historische modelvermeldingen. | [Collectie en werkvoorraad](historical-667-001/README.md) |
| Historische rubricversies Hub en Learn | 19 definities, negen vergelijkingen binnen de collectie, 19 met eerdere versies en 369 bronroutes, inclusief de instructies, herstelvoorstellen en flags. | [Rubrics en bronversies](historical-rubric-versions-001/README.md) |

## Omvang en beoordeling

De algemene didactiekcollectie gebruikt negen oorspronkelijke profielmappings. De twee vakinhoudelijke collecties gebruiken het uitgebreide register. De zeventien gegevensbestanden bevatten samen 1.034 verschillende record-ID's en 1.121 relaties. Het afzonderlijke relatiebestand bevat 432 verbindingen tussen kennisbestanden. Samen zijn dat 1.553 verschillende relatie-ID's. De aantallen geven het aantal geregistreerde records en relaties weer. De twee vakinhoudelijke collecties werken vier dezelfde curriculumdoelen uit, met behoud van hun oorspronkelijke doelidentiteit. De [identiteitsregistratie](../index/NORMALIZATION.md) maakt de gedeelde brondoelen en inhoudelijke vergelijkingen vindbaar. De 1.034 records zijn verdeeld over 384 vergelijkingsgroepen. Vier gedeelde curriculumidentiteiten zijn aan hun bestaande bronrecords gekoppeld. Zes inhoudelijke identiteitsvoorstellen beschrijven een afgebakende gedeelde betekenis; de verschillende uitwerkingen blijven afzonderlijk beschikbaar. De [gebruikershandleiding](../../docs/USE.md#twee-uitgewerkte-vakvoorbeelden) toont hoe u inhoudelijke relaties volgt. Het [oorspronkelijke vergelijkingsdocument](COMPARISON.md) blijft als ontwikkelgeschiedenis beschikbaar. De status van deze records is `candidate`; inhoud, herkomst en afzonderlijke kwaliteitsstatussen staan in elk gegevensbestand. Formele toelating is nog niet geregistreerd.

## Gegevens controleren

Voer vanaf de map `knowledge/` uit:

```sh
python3 engineering/validation/validate.py candidates/pilot-general-001.json
python3 engineering/validation/validate.py candidates/production-001/production-001-wi.json --extended
python3 engineering/validation/validate.py candidates/production-001/production-001-nl.json --extended
python3 engineering/validation/validate.py candidates/production-pilot-002/wi.json --extended
python3 engineering/validation/validate.py candidates/production-pilot-002/nl.json --extended
python3 engineering/validation/validate_registered.py
python3 -m unittest discover -s engineering/validation -p 'test_*.py' -v
```

De validator controleert onder meer verplichte en voorwaardelijke velden, profielversies, bronnen, lokale verwijzingen en relatievoorwaarden. De uitgebreide variant ondersteunt alle versiegebonden kandidaatcontracten. Structurele validatie en inhoudelijke beoordeling worden afzonderlijk geregistreerd.

[Centraal register](../register/MASTER.md) · [Kennisbank](../README.md) · [Methode voor kennisopbouw](../research/PRODUCTION-METHOD.md)
