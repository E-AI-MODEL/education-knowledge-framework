# Inhoudelijke identiteitsregistratie

De identiteitsregistratie maakt kennis die in verschillende collecties voorkomt gezamenlijk vindbaar. De oorspronkelijke records beschrijven de volledige uitwerking, met eigen type, context, bronnen, voorbeelden en relaties. Een gedeelde identiteit beschrijft precies wat zij gemeenschappelijk hebben. De taxonomie blijft ongewijzigd.

## Huidige inhoud

| Registratie | Aantal | Betekenis |
| --- | ---: | --- |
| Kennisrecords | 1.034 | Alle records uit de zeventien kennisbestanden behouden hun identiteit. |
| Relaties binnen bestanden | 1.121 | Alle oorspronkelijke relatie-ID's, richtingen en voorwaarden blijven behouden. |
| Relaties tussen bestanden | 432 | Afzonderlijk versiegebonden geregistreerd. |
| Vergelijkingsgroepen | 384 | Alle 1.034 records zijn eenmaal ingedeeld; 217 enkelvoudige groepen en 167 groepen met meerdere records. Een enkelvoudige groep is geen inhoudelijke vergelijking tussen records. |
| Gedeelde curriculumidentiteiten | 4 | Acht doelrecords verwijzen naar vier bestaande bronrecords; bronversie, selector en oorspronkelijke tekst worden gecontroleerd. |
| Voorstellen voor gedeelde betekenis | 6 | Twaalf records delen per paar een afgebakende betekenis. De inhoudelijke velden, scope en verschillen zijn vergeleken. |

De zes inhoudelijke identiteitsvoorstellen betreffen de breuk als quotiënt, het kortingsvoorbeeld met €80 en 25%, de onjuiste opvatting dat percentages boven 100% niet bestaan, communicatiedoel, functionele tekststructuur en de opvatting dat sterke schrijvers geen revisie nodig hebben. Dit zijn auteursvergelijkingen, geen onafhankelijke vakbeoordelingen.

## Hoe de registratie werkt

- De bestaande record-ID verwijst naar één volledig record.
- Een CMP-ID verwijst naar de inhoudelijke vergelijking, inclusief de reden om varianten of verschillende functies te behouden.
- Een NID-ID verwijst naar een gedeelde bronidentiteit of begrensde betekenis. Bij een curriculumdoel blijft de bestaande curriculum-ID de gezaghebbende bronidentiteit.
- Geen CMP- of NID-record wordt geteld als extra kennisrecord of als nieuwe didactische relatie.

Een begrip, opgave, antwoordpatroon, diagnostische hypothese en interventie zijn verschillende soorten kennis. Ook identieke getallen in een opgave betekenen niet dat de gevraagde handeling, taakvoorwaarden of beoordelingscriteria gelijk zijn. Bij een gemeenschappelijke definitie blijven aanvullende voorbeelden en verschillende toepassingscontexten behouden.

## Voorbeelden

De records WI-ASIS en PP002-WI-B01 verwijzen naar NLVO-KD2006-22. Beide bevatten dezelfde oorspronkelijke doelzin. De uitwerkingen zijn afzonderlijke records met eigen toelichting; hun gedeelde bronidentiteit is NID-000001.

WI-FRACTION en PP002-WI-K01 delen de betekenis van een breuk als quotiënt in de beschreven context van niet-negatieve rationale getallen. PP002-WI-K02 beschrijft het deel-geheelmodel en heeft een eigen type. Het blijft een afzonderlijk record in dezelfde vergelijkingsgroep CMP-000005.

WI-APPLY en PP002-WI-T02 bevatten beide een recept voor vier personen met 300 gram rijst dat naar zes personen wordt omgerekend. WI-APPLY combineert die berekening met een kortingsopgave. T02 vraagt twee oplossingsroutes of controle door terugrekenen. De taken blijven apart.

## Historische bronkoppelingen

Een bronkoppeling verbindt een geregistreerde historische vindplaats (LOC) met een kennisrecord. De koppeling is vastgelegd in het geregistreerde `source-routes.json` van de kenniscollectie en is via beide identiteiten vindbaar in de gezamenlijke catalogus. De koppeling bewaart de bronversie, selector, doelrecord, aard van de koppeling en onderbouwing. Zij verandert de oorspronkelijke classificatie niet.

| Dispositie | Betekenis |
| --- | --- |
| `new_candidate_derivation` | Nieuw record met een expliciete bronafleiding. |
| `existing_source_derivation` | Bestaand record met een aantoonbare afleiding uit dezelfde bronactiviteit. |
| `related_existing_variant` | Bestaand record uit een andere bron met een verwante werkwijze; geen afleiding of gelijkwaardigheid. |
| `historical_category_route` | Historische categorie verwijst via de afzonderlijk geregistreerde bronactiviteit naar het kennisrecord; geen inhoudelijke gelijkstelling. |
| `historical_dictionary_scope_route` | Aanvullende Nederlandse sectorvermelding met dezelfde woordenboekbetekenis; eigen bronidentiteit en reikwijdte blijven behouden. |
| `historical_band_observation_route` | Exacte historische bandverwijzing naar het afzonderlijk geregistreerde observatiepatroon. Geen bandtoekenning. |
| `historical_band_definition_route` | Band bij de eigen eerdere rubricdefinitie, met behoud van bronversie en oorspronkelijke beschrijving. |
| `historical_registry_route` | Exact gecontroleerde historische rubricregisterverwijzing naar de brongebonden definitie. |
| `historical_didactic_variant_route` | Inhoudelijk verwante bestaande handeling of werkvorm; de oude instructieregel of toestand blijft herkomst. |
| `historical_instruction_route` | Historische herstelverwijzing verwijst via de exacte, versiegebonden oorspronkelijke handelingsinstructie naar het kennisrecord; geen actuele herstelstandaard of inhoudelijke gelijkstelling. |

Bij de eerste werkvormenbron behoren de activiteitvindplaatsen tot F07 en de oorspronkelijke promptcategorieën tot F10. De doelrecords gebruiken F07.P03.C04. Een categorie uit F10 is via haar bronactiviteit verbonden met het F07-record. De controle toetst het brontype, de bronfamilie, de versie, de activiteitverwijzing en het doelrecord, zonder beide classificaties gelijk te maken.

De uitbreiding met signalen, instructies, herstelverwijzingen en observatiepatronen toetst per brontype de toegestane doeltypen en afleidingsvormen. Een historische herstelverwijzing via een instructie moet exact overeenkomen met de geregistreerde instructiebron, versie, selector en het doelrecord. De oorspronkelijke classificaties en scorebanden blijven ongewijzigd in het archief; zij zijn geen automatische beslisregels. De zes observatiepatronen zijn mogelijke waarneembare kenmerken met interpretatiegrenzen, geen feitelijke leerlingobservaties.

De bronkoppelingen vormen geen tweede taxonomie of zelfstandige verzameling inhoudelijke relaties. Het [relatieregister](../register/relations.json) blijft leidend voor relaties tussen kennisrecords. Een bronafleiding heeft inhoudelijk aansluiting bij `derived_from` en `sourced_from`, maar wordt hier niet dubbel opgeslagen als kennisrelatie. Een historische categorie- of variantverwijzing is op zichzelf geen bewijs voor een `equivalent_to`- of `maps_source_classification`-relatie. Leg dergelijke inhoudelijke relaties alleen vast met een afzonderlijke onderbouwing en geldige endpoints. De catalogus telt bronroutes apart.

## Gebruik en onderhoud

Vanaf de hoofdmap:

```sh
python3 knowledge/index/build_catalog.py --lookup WI-ASIS
python3 knowledge/index/build_catalog.py --lookup NLVO-KD2006-22
python3 knowledge/index/build_catalog.py --lookup NID-000001
python3 knowledge/index/build_catalog.py --lookup CMP-000005
python3 knowledge/index/build_catalog.py --check
```

[identity-decisions.json](identity-decisions.json) is de geregistreerde invoer van deze vergelijkingen. Elke beslissing is gekoppeld aan de exacte blobhash van de kennisbestanden. Nieuwe of gewijzigde records vragen een bijgewerkte vergelijking voordat de catalogus opnieuw kan worden gebouwd. Hergebruik een bestaande identiteit alleen binnen de vastgelegde betekenis en voorwaarden. Een gewijzigde betekenis of toepassingsgrens vraagt een expliciete revisiebeslissing.

De structurele controle toetst volledigheid van de vergelijkingsregistratie, bronidentiteiten, recordtypes en profielidentiteit, versiegebondenheid, geldige groepslidmaatschappen en het behoud van kandidaatstatus. Zij beoordeelt niet automatisch de semantische gelijkwaardigheid of vakinhoudelijke kwaliteit. De huidige vergelijking omvat 1.034 kennisrecords. De [nieuwe didactiek- en bewijscollectie](../candidates/didactic-evidence-001/README.md) voegt 55 records, 53 interne en 19 intercollectierelaties toe. Negentien nieuwe records zijn in bestaande vergelijkingsgroepen geplaatst op basis van hun onderscheiden functie; 36 enkelvoudige groepen zijn toegevoegd voor vindbaarheid, geen 36 uitgevoerde vergelijkingen tussen meerdere records. Een nieuw recordtype bewijst geen unieke inhoud. De eerdere record- en bronidentiteiten blijven intact. De volgende beschrijving geeft de historische ontwikkelstappen weer. Van de 1.695 historische vindplaatsen zijn 121 verwerkt via de twee werkvormenbronnen: samen 102 nieuwe records, vier verwijzingen naar bestaande werkvormen (waaronder hetzelfde feedbackrecord vanuit beide bronnen) en vijftien historische categorieën met een activiteitverwijzing. De tweede bron behoudt de oorspronkelijke, via unieke slug geadresseerde herkomst van het feedbackrecord; de foutanalyse is een verwante bronvariant. De 54 nieuwe relaties beschrijven voorwaardelijke vervolgstappen binnen het nieuwe kennisbestand. Vergelijkingen tussen kennisbestanden staan in de gezamenlijke identiteitsregistratie; bronroutes en vergelijkingsgroepen worden niet als extra kennisrelaties geteld. Vier aanvullende broncollecties zijn gezamenlijk verwerkt: 157 vindplaatsen, 92 nieuwe records en 103 inhoudelijke relaties. Daarmee zijn 278 van de 1.695 vindplaatsen gekoppeld. De vergelijkingen met eerdere records behouden de bestaande groepsidentiteiten; nieuwe inhoudelijke relaties binnen de gezamenlijke collectie verbinden de vier brondomeinen. De [verzameling menselijke handelingen](../candidates/historical-750-001/README.md) voegt 103 bronroutes, 103 records en 187 brongebonden contrastrelaties toe. De [vaardigheidscollectie](../candidates/historical-skills-001/README.md) voegt 153 bronroutes, 134 records en 158 relaties toe. Daaronder zijn 16 brongebonden indelingsbegrippen en 19 bronroutes naar eerder uitgewerkte handelingen; de classificatie van de kennisbank blijft ongewijzigd. Daarmee waren 534 vindplaatsen gekoppeld. De [microstructuurcollectie](../candidates/historical-microstructures-001/README.md) voegt 119 bronroutes, 125 records, 201 interne en 81 intercollectierelaties toe. Daarmee waren 653 vindplaatsen gekoppeld, waarvan 375 in de werkvoorraad van 750. De [observatie- en herstelcollectie](../candidates/historical-observations-001/README.md) voegt 119 bronroutes, 110 records, 74 interne en 114 intercollectierelaties toe. Negen herstelbronnen verwijzen als verwante variant naar bestaande records. Daarmee waren 772 vindplaatsen gekoppeld, waarvan 494 in de werkvoorraad van 750. De [historische indelingsbegrippen](../candidates/historical-classification-001/README.md) voegen 28 brongebonden definities, 11 interne en 115 intercollectierelaties en 219 bronroutes toe. Nog eens 37 vindplaatsen zijn als pakket- en herkomstmetadata afzonderlijk geregistreerd zonder kennisrecordkoppeling. De werkvoorraad van 750 is door de auteur afgehandeld: 713 kennisrecordkoppelingen en 37 metadataregistraties; de onafhankelijke inhoudsbeoordeling staat open. Op dat moment waren 991 historische vindplaatsen aan kennisrecords gekoppeld. De [begrippen- en registercollectie](../candidates/historical-667-001/README.md) voegt 91 definities, 85 interne en 33 intercollectierelaties, 94 kennisrecordroutes en 76 afzonderlijke metadataregistraties toe. De laatste werkvoorraad omvatte 667 vindplaatsen; alle 667 zijn nu afgehandeld door de auteur. Elf verdere bronroutes leggen inhoudelijke overeenkomsten met bestaande kennis vast. Daarnaast zijn 117 historische modelvermeldingen apart geregistreerd. De [rubricversies Hub en Learn](../candidates/historical-rubric-versions-001/README.md) voegen 19 afzonderlijke definities, 131 bronroutes, negen interne vergelijkingen en 19 vergelijkingen tussen bestanden toe. De oudere versies delen bestaande vergelijkingsgroepen. Daarna zijn 58 exact overeenkomende Hub-herstelvoorstellen en twintig flags verbonden met bestaande kennis. De 106 instructies en 54 Learn-herstelvoorstellen zijn per bronversie vergeleken. [Elf afzonderlijke instructievarianten](../candidates/historical-instruction-versions-001/README.md) en elf contrastrelaties onderscheiden de inhoudelijke verschillen. In totaal zijn 1.465 vindplaatsen gekoppeld aan kennisrecords, 113 geregistreerd als bronmetadata en 117 als historische modelvermeldingen. Alle 1.695 vindplaatsen zijn geregistreerd; de onafhankelijke inhoudsbeoordeling staat open. De taxonomie is ongewijzigd.

[Gegevensmodel](../../docs/DATA-MODEL.md) · [Gezamenlijke index](README.md) · [Kenniscollecties](../candidates/README.md)

Historische pakket-, module-, uitvoer- en reviewverwijzingen zijn apart geregistreerd in `source_reviews`. Zij tellen niet mee als kennisrecord, kennisrelatie of kennisrecordkoppeling. Een verwijzing naar een rapport of manifest bewijst niet dat het genoemde bestand aanwezig is of de beschreven controle is uitgevoerd.

Bij historische woordenboeken worden de precieze YAML-recordblokken bij hun eigen regelvindplaats bewaard. Drie aanvullende sectorvermeldingen verwijzen naar bestaande begripsrecords. Historische versiekoppelingen en registerauditgegevens staan afzonderlijk in `source_reviews`; zij bepalen geen actuele scoreconversie of registerstatus.
