# Vakinhoudelijke kennisbundels 001

Deze collectie bevat twee uitgewerkte vakonderwerpen, met kennis, handelingen, doelen, criteria, taken en relaties. De inhoud gebruikt het centrale register v0.2 en de 52 bestaande contracten. De records hebben beoordelingsstatus kandidaat. De oorspronkelijke ontwikkelversie is 6367ca66cdc3b655334a679e3a196106f1a64f38 (PR 14 en 15 gemerged).

| Bundel | Records | Relaties | Families met records |
| --- | ---: | ---: | ---: |
| [Breuken, decimalen, procenten en verhoudingen](production-001-wi.json) | 30 | 28 | 14 |
| [Doelgericht schrijven](production-001-nl.json) | 31 | 28 | 14 |

De bijbehorende manifesten bevatten bronlocators, blob-hashes, vijf registryversies, veldinventaris, afbakening per bron en familie, resterende inhoud, reviewplan, dekkingsdelta en revisielog. De juridische status is overgenomen uit het bewaarde bronregister met peildatum 30 november 2026; geen nieuwe juridische toets of toewijzing aan een schoolcohort. De 2006- en 2026-doelen blijven apart; aansluiting is niet gelijkwaardigheid. Historische uitwerkingen blijven volledig behouden in hun bestaande bronbestanden.

## Voorbeeldketens

- WI: het afgeleide doel krijgt het criterium referentie en procentberekening, concrete taken met korting en stijging, antwoordmodel, afzonderlijke mogelijke foutpatronen, begripsherstel en een nieuwe zelfstandige poging. De vergelijking 3/5 tegenover 3/8 onderzoekt de onjuiste losse-noemerregel; de tweede vergelijking 2/5 tegenover 5/8 begrenst de omgekeerde veralgemening.
- NL: het afgeleide doel krijgt criteria voor begrijpelijke tekst en brongetrouwe revisie. Twee fictieve bronfragmenten leveren een mededeling, een contrastvraag en een nieuwe e-mailopdracht voor een andere lezer. Meerdere passende teksten en gemotiveerde behoudskeuzes zijn geldig. Een lengteargument wordt niet automatisch een diagnose.

Kandidaatrelaties zijn expliciet en voorwaardelijk. Geen gegenereerde leerlingresultaten, geen verplichte AI-rol, geen automatische interventiekeuze. Geen effectclaim. De [bronnotities](source-notes.json) leggen alleen geraadpleegde aanbevelingen en hun grenzen vast, niet een volledige literatuurreview. De taakmaterialen zijn fictief.

## Herhaalbare controle

Voer vanaf de repo-root uit:

```sh
python3 knowledge/engineering/validation/validate.py knowledge/candidates/production-001/production-001-wi.json --extended
python3 knowledge/engineering/validation/validate.py knowledge/candidates/production-001/production-001-nl.json --extended
python3 -m unittest discover -s knowledge/engineering/validation -p 'test_production_001.py' -v
```

De CI voert de validator en de [bundeltests](../../engineering/validation/test_production_001.py) uit. De [oorspronkelijke testcode en referentieversie](../../sources/history/README.md) zijn bewaard. De controles omvatten structurele profielen, bronhashes, JSON-pointers, exacte doelzinnen, manifesten, lokale referenties, kandidaatstatus en negatieve mutaties. Raadpleeg de CI-uitvoer voor de feitelijk uitgevoerde controles. De controles worden niet als geslaagd in de records vastgelegd: de bestaande validator vereist not_checked voor alle kandidaatkwaliteitsdimensies; raadpleeg de daadwerkelijke CI-uitvoer. De maker heeft inhoudelijke afleidingen en samenhang gecontroleerd en correcties in beide manifesten vastgelegd. De oorspronkelijke modeluitvoer, volledige modelconfiguratie en aparte ongeziene referentieset zijn niet beschikbaar.

## Resterend

De collectie werkt een deel van de officiële doelen uit. Verdere vakinhoud, contextvarianten, afzonderlijke retentie- en transfertoetsen, overige relevante recordtypen en onafhankelijke inhoudsreview blijven nodig. Geen beperking op latere landelijke vulling. Geen bronrecords verwijderd, geen globale dekkingsstatus gewijzigd. Het doel is om vóór grotere productie de kwaliteit van deze kennisbundels met de historische referenties te vergelijken en te herstellen waar nodig. Rechten en overdrachtsproef blijven open. G01–G05 zijn niet vrijgegeven.
