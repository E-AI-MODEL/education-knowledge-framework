# Algemene formatieve werkvormen

De verzameling beschrijft werkvormen voor het activeren, onderzoeken, oefenen, beoordelen, herstellen en afsluiten van onderwijsactiviteiten. Iedere werkvorm heeft een doel, deelnemers, procespositie, materialen, concrete uitvoering, zichtbare respons, vervolgafweging en beperkingen. De tijd en organisatie zijn indicatief. De docent kiest de concrete inhoud en toepassingsvoorwaarden.

| Onderdeel | Aantal |
| --- | ---: |
| Werkvormen in de oorspronkelijke bron | 49 |
| Nieuwe zelfstandige kandidaat-records | 47 |
| Bestaande werkvormen met een bronroute | 2 |
| Nieuwe inhoudelijke relaties | 13 |
| Historische promptcategorieën met een verwijzing naar de werkvorm | 15 |
| Geregistreerde bronvindplaatsen in deze verzameling | 64 |

De bestaande records DK-000003 en DK-000008 beschrijven respectievelijk voorkennis ophalen en feedback verwerken. De eerste is een afleiding van dezelfde bronactiviteit. De tweede beschrijft de gedeelde algemene werkwijze vanuit een andere bron; de specifieke oorspronkelijke redo-variant blijft via de bronroute beschikbaar.

De historische promptcategorieën verwijzen naar de betreffende werkvorm. Hun model- en commandkoppelingen zijn broninformatie. Zij vormen geen extra werkvormen en schrijven geen lesvolgorde of systeemgebruik voor.

De [records](records.json) gebruiken het bestaande werkvormprofiel F07.P03.C04. De [bronroutes](source-routes.json) verbinden alle 64 geregistreerde vindplaatsen met de nieuwe of bestaande records. De [manifestgegevens](manifest.json) leggen versie, werkvoorraad en kwaliteitsstatus vast. De [gezamenlijke index](../../index/README.md) maakt de gegevens vindbaar.

```sh
python3 knowledge/index/build_catalog.py --lookup WF-000012
python3 knowledge/index/build_catalog.py --lookup LOC-000164
python3 knowledge/engineering/validation/validate_registered.py
```

De bronversie is ongewijzigd bewaard. Historische aantallen vaktermen, vaste tijdsdrempels en scores gelden niet als algemene kwaliteits- of interventienorm. De kandidaatstatus blijft behouden; onafhankelijke inhoudsbeoordeling en externe rechtenvrijgave zijn afzonderlijke werkzaamheden.
