# Publicatiegegevens

Peildatum van de inhoudelijke momentopname: 3 december 2026.

Het Education Knowledge Framework heeft een eigen Git-geschiedenis. De definities zijn overgebracht uit een vastgelegde ontwikkelversie. Het centrale register blijft de gezaghebbende definitie van de categorieën en relaties.

| Onderdeel | Inhoud van deze versie |
| --- | --- |
| Framework 0.1.1-candidate | Alle 18 canonieke frameworkbestanden. 12 byte-identiek met de bron, zes redactioneel herzien of met bijgewerkte hashverwijzingen. |
| Curriculum | Alle 397 bestanden uit de bestaande curriculummap en bijbehorende selectiebestanden zijn overgedragen. |
| Kenniscollecties | Zeventien gegevensbestanden met 1.034 records en 1.121 relaties, plus 432 relaties tussen bestanden (1.553 in totaal), manifesten, vergelijking en voorbeeldillustratie. |
| Kennisopbouw en onderhoud | Vulplan, instructies, bronbehoud en referentiegevallen. |
| Gezamenlijke index 0.1.0-candidate | 573 oorspronkelijke bestandspaden, 93 bronregistraties en 1.695 historische vindplaatsen, waarvan 1.465 met een kennisrecordkoppeling, 113 geregistreerd als bronmetadata en 117 als historische modelvermeldingen. Alle vindplaatsen hebben een geregistreerde bestemming; onafhankelijke inhoudsbeoordeling staat open. Alle 573 oorspronkelijke bestandidentiteiten zijn lokaal aanwezig. Van 541 is de publicatieversie byte-identiek met de bron; 32 hebben een redactioneel herziene publicatieversie. De exacte oorspronkelijke versies zijn bij 22 in lokale bronkopieën en bij 10 in vastgelegde Git-geschiedenis bewaard. |
| Historische broncollecties | 64 oorspronkelijke bestanden, byte-identiek overgebracht; 1.695 vindplaatsen. De broncollecties zijn afzonderlijk beschikbaar in [knowledge/sources](../knowledge/sources/README.md). |
| Historische integratie en validatie | Tien oorspronkelijke bestanden, inclusief bronindex, 814 oorspronkelijke taxonomieroutes, 83 bronreviews en vier aanvullende testbestanden. Zie [historische integratie](../knowledge/sources/history/README.md). |
| Technisch onderzoek | 50 oorspronkelijke onderzoeksbestanden, waarvan 41 byte-identiek en negen redactioneel herzien, in [technical-research](../technical-research/README.md). |

Het [frameworkmanifest](../knowledge/framework/manifest.json) bevat per canoniek bestand de oorspronkelijke en actuele blobhash. Het [bestandsregister](../knowledge/index/registry.json) houdt ook de beschikbaarheid van historische bestanden bij. Nieuwe documentatie die in deze repository ontstaat krijgt een eigen bestandsidentiteit; zij verandert het aantal oorspronkelijke bestanden niet. De [bronexport](../knowledge/index/export_source_snapshot.py) biedt een controle op de volledige oorspronkelijke Git-tree en een zelfstandige export. Oude brontermen blijven herkenbaar in broninhoud, bronverantwoording en oorspronkelijke identificaties.

## Kwaliteit en toepasselijkheid

De automatische controles omvatten frameworkexport, registerstructuur, kennisrecordcontracten, onderbouwselectie, versiegebonden curriculumvergelijking en de gezamenlijke index. Raadpleeg de resultaten in [GitHub Actions](https://github.com/E-AI-MODEL/education-knowledge-framework/actions). De inhoudelijke kwaliteitsstatus staat per record en relatie in de gegevens. De huidige pakketversie heeft nog geen formeel toegelaten kennisrecords, onafhankelijke vakinhoudelijke beoordeling of aangetoonde leerwinst. De praktische overdrachtsproef staat nog open.

De curriculumregistratie heeft een eigen peildatum en toepasselijkheidscontract; deze gegevens bepalen niet zonder context welk programma op een school of cohort van toepassing is. De actuele dekking staat in de curriculumregisters.

## Toegang en gebruiksrechten

De openbare repository is in te zien. De [gebruikslicentie](../LICENSE.md) verleent kosteloze, niet-exclusieve toestemming voor gebruik, aanpassing en integratie van het eigen materiaal, zonder overdracht van auteursrechten. Zelfstandige verdere distributie en sublicentiëring vallen buiten deze toestemming, behoudens andere geldige rechten. Rechten en toeschrijving blijven per bron vastgelegd; materiaal van derden en afzonderlijke bronlicenties behouden hun eigen voorwaarden. De volledige geregistreerde bronmomentopname is vanuit een volledige Git-kloon te reconstrueren. Verwijzingen naar externe bronnen of latere ontwikkelversies vallen buiten deze bestandsoverdracht.

[Projectoverzicht](../README.md) · [Overdracht en beheer](HANDOVER.md)
