# Didactische signalen, instructies en herstelhandelingen

Deze collectie beschrijft algemene didactische observatiepatronen, signalen, interventies, werkvormen, handelingsinstructies en herstelpatronen. Een signaal is een aanwijzing, toestand of onzekerheid en geen vastgestelde diagnose. Een interventie is een concrete voorwaardelijke onderwijsreactie. Een handelingsinstructie of werkvorm is onafhankelijk van de oorspronkelijke slashcodes of toepassingen te gebruiken. Een herstelpatroon beschrijft een concrete aanleiding, uitvoering, voorwaarden, tegenindicaties en vervolgcontrole.

| Broncollectie | Vindplaatsen | Nieuwe records |
| --- | ---: | ---: |
| [Signalen en interventies](signals/source-routes.json) | 35 | 33 |
| [Handelingsinstructies](instructions/source-routes.json) | 58 | 40 |
| [Herstelverwijzingen](fixes/source-routes.json) | 58 | 13 |
| [Observatiepatronen](observations/source-routes.json) | 6 | 6 |
| Totaal | 157 | 92 |

De dertien nieuwe herstelpatronen verwerken vijftien bronpassages. Veertig historische herstelstandaardverwijzingen verwijzen via hun oorspronkelijke, expliciet geregistreerde handelingsinstructie naar een kennisrecord. De overige drie herstelvindplaatsen zijn twee aantoonbare bestaande bronafleidingen en één verwante interventie. De originele scorebanden, standaardkeuzen en detectiepatronen blijven broninformatie; zij zijn geen automatisch diagnose- of beslissysteem. Bij de zes observatiepatronen worden waarneembare kenmerken, mogelijke verklaringen en tegenindicaties onderscheiden. Een trefwoord of systeemmelding vormt op zichzelf geen betrouwbare inhoudelijke waarneming.

De [records en relaties](records.json) volgen de bestaande taxonomie en recordprofielen. De 103 nieuwe relaties verbinden concrete mogelijke waarnemingen, signalen, onderwijsreacties, instructies en herstelhandelingen onder expliciete voorwaarden. De [gezamenlijke index](../../index/README.md) maakt alle records en vindplaatsen toegankelijk. Eerdere gegevensbestanden, bronbestanden en identiteiten blijven behouden. De [identiteitsregistratie](../../index/NORMALIZATION.md) beschrijft de vergelijkingen met eerder werk. De koppelingen met historische bronpassages zijn geen extra inhoudelijke relaties.

De [manifestregistratie](manifest.json) bevat aantallen, bronversies, uitgewerkte recordtypen en beoordelingsstatus. De inhoud is een kandidaatuitwerking; onafhankelijke inhoudsbeoordeling, effectonderzoek en externe hergebruikvrijgave zijn niet uitgevoerd.

```sh
python3 knowledge/index/build_catalog.py --lookup LOC-000001
python3 knowledge/index/build_catalog.py --lookup OBS-000001
python3 knowledge/engineering/validation/validate_registered.py
```
