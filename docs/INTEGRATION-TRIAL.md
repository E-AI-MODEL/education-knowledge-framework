# De volledige kennisbank laden en testen

De kennisbank levert gestructureerde didactische kennis naast een bestaande leermiddelenbank. Laat je huidige inhoud staan. Test apart of de kennisbank context selectiever maakt of vaste keuzes buiten het model laat, zonder dat de didactische kwaliteit daalt.

| Stap | Wat gebeurt er? | Wat gebeurt er niet? |
| --- | --- | --- |
| [Repo downloaden (ZIP)](https://github.com/E-AI-MODEL/education-knowledge-framework/archive/refs/heads/main.zip) | Je haalt de actuele hoofdbranch op, inclusief documentatie en bronarchief. | Niets wordt geïnstalleerd of gekoppeld. De ZIP op deze link is geen vastgezette release. |
| [GitHub-controles bekijken](https://github.com/E-AI-MODEL/education-knowledge-framework/actions/workflows/framework-validation.yml) | Je ziet de structuur-, bron- en consistentiecontroles per commit. Met schrijfrechten in een eigen fork kun je dezelfde workflow handmatig starten als Actions daar is ingeschakeld. | Dit meet geen leerwinst, antwoordkwaliteit of tokenbesparing. |
| Lokaal laden, hieronder | Je vertaalt de geïndexeerde records, relaties en curriculumrecords naar JSONL en krijgt een manifest met aantallen en bestandschecksums. | Het script wijzigt de repo niet, roept geen model aan, uploadt niets en importeert niets in jouw assistent. |

## 1. Maak het lokale pakket

Pak de ZIP uit of check een specifieke commit uit met Git. Open een terminal in de hoofdmap. Noteer voor de proef de gebruikte commit. Vereist Python 3.10 of hoger; geen extra pakketten.

~~~sh
python3 knowledge/engineering/export_trial.py --output /tmp/ekf-trial
~~~

Kies een nieuwe uitvoermap waarvan de bovenliggende map bestaat. Laat de uitvoeroptie weg om alleen te controleren en de aantallen te zien. Het script stopt bij een onvindbaar record, afwijkende bestandshash, dubbel ID of relatie zonder geldige eindpunten.

- **records.jsonl** en **relations.jsonl** bevatten alle kandidaatkennis en de geregistreerde kennisrelaties. De oorspronkelijke gegevens staan in **data**; **index** en **repository_path** behouden de vindroute. Richting, bewijsstatus, toepassingsvoorwaarden en rechten blijven ongewijzigd.
- **curriculum.jsonl**, **sources.jsonl** en **register/** bewaren curriculumversies, bronmetadata en definities apart. Gebruik het bronarchief via de repo; voeg de oorspronkelijke bronbestanden niet blind toe aan de zoekindex.
- **trial_cases.jsonl** bevat de [Frans-proefkaart](../knowledge/candidates/french-havo2-trial/README.md) met fase-, hulp- en bewijsregels; de kaart verwijst naar kennisrecords uit dezelfde export.
- **manifest.json** geeft aantallen en hashes. Vergelijk bij import de aantallen per bestand met het manifest. Bewaar rechten en kandidaatstatus bij gebruik. Het pakket geeft geen aanvullende distributierechten; controleer rechten en toepasselijkheid voordat je de uitvoer buiten je eigen testomgeving verspreidt of in productie opneemt.

## 2. Laad naast je eigen materiaal

Gebruik een tijdelijke index of aparte testomgeving. Indexeer de kandidaatkennis op record-ID en bewaar relaties apart op **subject_id** en **object_id**. Haal naast een gevonden record alleen toepasselijke relaties en hun relevante bijbehorende records op. Gebruik curriculum en taxonomie voor selectie; stop niet de hele databank in de prompt. Houd de leermiddelen van je eigen assistent in alle standen beschikbaar.

## 3. Vergelijk je eigen assistent

Gebruik dezelfde vragen, modelversie en modelinstellingen. Neem ook vragen op met een onduidelijke leerlingreactie of waarbij een hint de bedoelde leerstap kan weggeven.

1. **Nulmeting:** huidige assistent met eigen leermiddelen.
2. **Records:** dezelfde assistent met de kennisrecords als extra bron.
3. **Records en relaties:** dezelfde assistent, met ook gerichte selectie via de relaties.

Noteer per vraag de werkelijke invoer- en uitvoertokens over alle modelaanroepen, de geselecteerde records en of het antwoord vakinhoudelijk klopt, de bedoelde leerstap bij de leerling laat en naar de juiste bron verwijst. Vergelijk pas daarna tokengebruik. Neem eventuele indexatiekosten apart mee. Als je tokengebruik schat in plaats van meet, label het als schatting.

Deze repo levert het laadpakket en de route om te vergelijken. De aansluiting op een externe assistent, de uitvoering van de proef en het oordeel over kwaliteit en tokenbesparing horen bij de ontvangende testomgeving.
