# Historische integratie en validatie

De bestanden in deze map bewaren de oorspronkelijke integratie, bronreviews, bronregistratie en validatiegeschiedenis van de kennisbank. Zij zijn ongewijzigd overgebracht uit de vastgelegde bronmomentopname. De [gezamenlijke index](../../index/README.md) is de actuele vindroute; de historische indexen zijn geen tweede beheerde taxonomie of actuele catalogus.

| Bestand | Functie in de oorspronkelijke ontwikkeling |
| --- | --- |
| [Integratiebeschrijving](register/INTEGRATION.md) | Herkomst van de contracten, bronindeling en ontwikkelbeslissingen. |
| [Collectie-index](register/collection-index.json) | Oorspronkelijke indeling van zes verzamelingen. |
| [Bronindex](register/source-index.json) | 88 oorspronkelijke bronidentiteiten en vijf scoped aliassen. |
| [Bronlocatorindex](register/source-locator-taxonomy-index.json) | 814 historische taxonomieroutes. |
| [Bronreview](register/historical-source-review-083.json) | 83 uitgewerkte bronbeoordelingen met de oorspronkelijke classificatiegrenzen. |
| [Validatieplan](engineering/VALIDATION-PLAN.md) | Oorspronkelijk ontwerp van de kwaliteitscontrole. |
| [Oorspronkelijke bundeltest 001](engineering/validation/test_production_001.py) en [002](engineering/validation/test_production_pilot_002.py) | Exacte historische testcode. De actuele tests staan in [engineering/validation](../../engineering/validation/). |
| [Oorspronkelijk referentiebestand](research/historical-method-evidence.json) | De exacte bronversie waar de manifesten van kennisbundels 001 naar verwijzen. |

De oorspronkelijke paden in deze documenten en JSON-bestanden verwijzen naar de bronmomentopname. Zoek het oorspronkelijke pad op in [registry.json](../../index/registry.json) via `provenance.path`; `publication_path` vermeldt de huidige locatie. Voor de exacte revisie van een bestand gebruikt u de bijbehorende blobhash. Historische links hoeven niet rechtstreeks vanuit deze archiefmap te werken.

De [oorspronkelijke revisies](original-revisions/README.md) bewaren daarnaast de exacte bronversies van alle redactioneel herziene publicatiebestanden; de referentieversie hierboven is daar één van.

De oorspronkelijke aanvullende contracttests en validatortests zijn rechtstreeks opgenomen in de actuele testmap. De twee bundeltests zijn aangepast aan de huidige documentatie en de bewaarde referentieversie; de oorspronkelijke broncode blijft hier beschikbaar.

[Broncollecties](../README.md) · [Overdracht en beheer](../../../docs/HANDOVER.md)
