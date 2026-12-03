# Gegevensmodel

Het centrale begrippen- en classificatieregister beschrijft welke soorten gegevens er zijn, welke velden daarbij horen en welke relaties kunnen worden gelegd. De feitelijke gegevens staan in afzonderlijke bestanden. De gezamenlijke index maakt deze vindbaar; de index is een afgeleid overzicht.

## Gegevenssoorten en identiteiten

| Gegevenssoort | Identiteit | Bestand |
| --- | --- | --- |
| Familie, categorie en recordtype | F01–F14 en onderliggende vaste type-ID's | [F01–F07](../knowledge/register/families-01-07.json), [F08–F14](../knowledge/register/families-08-14.json) |
| Recordprofiel en inhoudelijke eisen | Profiel-ID en versie | [Contracten](../knowledge/register/record-contracts.json), [aanvulling](../knowledge/register/record-contracts-addendum.json), [typeprofielen](../knowledge/register/type-profile-candidates.json) |
| Relatietype en classificatie | Bestaande predicate of facet-ID | [Relaties](../knowledge/register/relations.json), [classificaties](../knowledge/register/classifications-and-indexes.json) |
| Bronregistratie | SRC-ID | [Bestands- en bronregister](../knowledge/index/registry.json) |
| Bestand en collectie | ART-ID, COL-ID | [Bestands- en bronregister](../knowledge/index/registry.json) |
| Kennis- of curriculumrecord | Bestaande record-ID | [Catalogus](../knowledge/index/catalog.json), onderliggend gegevensbestand |
| Bronsectie | Samengestelde identiteit uit bronregistratie en oorspronkelijk sectienummer | [Catalogus](../knowledge/index/catalog.json) |
| Inhoudelijke relatie | Bestaande relatie-ID | [Catalogus](../knowledge/index/catalog.json), onderliggend gegevensbestand |
| Historische vindplaats | LOC-ID | [Vindplaatsen](../knowledge/index/archive-locators.json) |
| Vergelijkingsgroep en gedeelde identiteit | CMP-ID, NID-ID | [Identiteitsregistratie](../knowledge/index/NORMALIZATION.md) |

Een bronversie, bestand en inhoudelijk record zijn verschillende objecten. Een vergelijkingsgroep verzamelt records die inhoudelijk vergeleken zijn; een gedeelde identiteit benoemt een gemeenschappelijke bron of een expliciet begrensde betekenis. Geen van beide vervangt de record-ID of de oorspronkelijke relaties. Een hash controleert of een bestand ongewijzigd is. Hij bewijst niet dat twee records dezelfde betekenis hebben. Een oude broncode kan bewaard blijven als herkomst zonder onderdeel te worden van de nieuwe classificatie.

## Een kennisrecord lezen

Het daadwerkelijk opgeslagen record `PP002-WI-K01` uit [de rekenbundel](../knowledge/candidates/production-pilot-002/wi.json) illustreert de opbouw.

| Veld | Betekenis |
| --- | --- |
| `id`, `type_id` | Identiteit van het record en verwijzing naar het recordtype. |
| `profile_id`, `profile_version` | Inhoudelijke eisen en de versie waarmee het record is opgebouwd. |
| `label`, `definition_or_ref`, `content` | Naam, definitie en vakspecifieke inhoud; precieze velden hangen af van het profiel. |
| `applicability` | Context en toepassingsbereik. |
| `provenance` | Bronverwijzingen, herkomsttype en afleidingsreden. Bronaliassen zijn geldig binnen het gegevensbestand; het bronregister koppelt ze aan een globale bronidentiteit. |
| `revision` | Versie en revisiedatum van het record. |
| `relation_refs` | Identiteiten van relaties waarbij het record betrokken is. |
| `quality_status`, `rights_status`, `uncertainty` | Beoordelingsstatus, rechteninformatie en openstaande onzekerheid. |

Dit voorbeeld is geen universeel schema. Gebruik voor elk recordtype het toepasselijke [inhoudelijke profiel](../knowledge/register/type-profile-candidates.json) en de [profielstatus](../knowledge/register/record-type-profile-status.json). Een status `candidate` of `not_checked` is een expliciete beoordelingsstatus, geen ontbrekende inhoud of afkeuring. Behoud die status bij import.

Een relatie bevat eigen identiteit, `subject_id`, `predicate`, `object_id`, reden, voorwaarden, context, herkomst en reviewstatus. De relatiedefinitie bepaalt de betekenis en richting. Classificaties maken records vindbaar; ze zijn geen vervanging van inhoudelijke relaties.

## Import en onderhoud

![Van de record-ID PP002-WI-K01 via catalogus en bestandsregister naar het record in wi.json.](illustraties/technische-vindroute.svg)

De catalogus bevat onder andere record-ID, gegevenssoort, bestands-ID, JSON-pointer, bron-ID's en status. Een afnemer kan dit gebruiken om de gegevens in een eigen database onder te brengen. Onderstaand voorbeeld leest één werkelijk geregistreerd record, zonder extra softwarepakketten. Voer het uit vanaf de hoofdmap van een lokale kopie.

```python
import json
from pathlib import Path

root = Path("knowledge/index")
catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
registry = json.loads((root / "registry.json").read_text(encoding="utf-8"))

entry = next(r for r in catalog["records"] if r["id"] == "PP002-WI-K01")
artifact = next(a for a in registry["artifacts"] if a["id"] == entry["artifact_id"])
if artifact["publication_path"] is None:
    raise ValueError("Het bestand is alleen in het bronarchief geregistreerd")
record = json.loads(Path(artifact["publication_path"]).read_text(encoding="utf-8"))
for segment in entry["pointer"].split("/")[1:]:
    key = segment.replace("~1", "/").replace("~0", "~")
    record = record[int(key)] if isinstance(record, list) else record[key]

assert record["id"] == entry["id"]
print(record["label"], record["definition_or_ref"])
```

De catalogus bevat voor kennisrecords ook het veld `normalization`, met een `comparison_id` en eventueel een `identity_id`. De bijbehorende beslissingen staan in het geregistreerde bestand `identity-decisions.json`. Bij een bronidentiteit verwijst `canonical_curriculum_id` naar het bestaande curriculumrecord. Bewaar bij een gedeelde betekenis alle afzonderlijke contexten, bronverwijzingen en relatie-endpoints. Een identiteitsvoorstel geeft geen toestemming om records samen te voegen of automatisch als inhoudelijk goedgekeurd aan te merken. De afgeleide catalogus bevat daarnaast `source_routes`: per verwerkte historische LOC-identiteit een verwijzing naar het nieuwe of bestaande kennisrecord en de versiegebonden bronroute. Bij een kennisrecord staan de betreffende `historical_locator_ids`. Een historische categorie, een bronvariant en een inhoudelijke afleiding blijven afzonderlijke toestanden.

Voor een volledige import: bewaar de bronbestanden en hun hashes, lees alle gegevenssoorten met hun eigen betekenis, behoud IDs en lokale relaties, registreer ontbrekende externe bronbestanden, en controleer de passende contracten. Gebruik een nieuwe revisie bij gewijzigde inhoud; hernummer bestaande IDs niet. Bouw de afgeleide catalogus opnieuw op na wijzigingen aan geregistreerde invoer.

De huidige technische controles en hun grenzen staan in de [validatiebeschrijving](../knowledge/framework/VALIDATION.md) en de [indexdocumentatie](../knowledge/index/README.md).

[Gebruikershandleiding](USE.md) · [Overdracht en beheer](HANDOVER.md)
