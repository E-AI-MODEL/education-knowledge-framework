# Education Knowledge Framework

Een zelfstandig didactisch framework en een kennisbank voor het Nederlandse voortgezet onderwijs.

Onderwijskennis wordt hier vastgelegd als afzonderlijke begrippen, handelingen, vaardigheden, doelen, taken, observaties en vormen van ondersteuning, met expliciete relaties en toepassingsvoorwaarden. Dezelfde structuur kan worden gebruikt voor verschillende vakken, didactische modellen en toepassingen, met of zonder AI. De gegevens zijn toegankelijk in JSON en Markdown; er is geen voorgeschreven applicatie nodig.

[Framework](knowledge/framework/README.md) · [Kenniscollecties](knowledge/candidates/README.md) · [Curriculum](knowledge/curriculum/README.md) · [Gegevensmodel](docs/DATA-MODEL.md) · [Gebruikslicentie](LICENSE.md)

## Architectuur

![Projectarchitectuur: zelfstandig framework, curriculum, kennisbank, index en herkomst, mogelijke toepassingen en afzonderlijk onderzoek.](docs/illustraties/project-overzicht.svg)

Het [framework](knowledge/framework/README.md) is zelfstandig te gebruiken. Het masterregister bevat 14 kennisfamilies, 337 recordtypen, 66 relatietypen, 82 indexdimensies en 52 inhoudelijke contracten. De [kennisbank](knowledge/README.md) gebruikt die definities om concrete onderwijskennis vast te leggen. Het [curriculumregister](knowledge/curriculum/README.md) bewaart de verschillende wettelijke en vernieuwde programma's met hun toepassingsvoorwaarden. De [gezamenlijke index](knowledge/index/README.md) verbindt de gegevens met hun bestands- en bronidentiteiten, zonder de oorspronkelijke records te vervangen.

Het [digitale assistentonderzoek](technical-research/README.md) is een afzonderlijk onderdeel met 50 oorspronkelijke onderzoeksbestanden, specificaties en benchmarkprotocollen. Een digitale assistent is een mogelijke afnemer van de kennisbank, geen vereiste voor het framework of de gegevens.

## Omvang en samenhang van de kennisbank

![Werkelijke verdeling van de 979 kennisrecords over veertien families en een relatiematrix met alle 1.481 inhoudelijke relaties.](docs/illustraties/kennisfamilies.svg)

De zestien gegevensbestanden bevatten samen 979 kennisrecords en 1.068 relaties. Nog eens 413 relaties verbinden kennisrecords uit verschillende bestanden. De illustratie groepeert die gegevens per kennisfamilie. De matrix telt relaties tussen families, onafhankelijk van de richting; een relatie binnen dezelfde familie kan wel tussen bestanden lopen. De afzonderlijke records, richting, reden en voorwaarden blijven in de gegevens beschikbaar.

De aantallen laten ook zien waar de kennisbank nog beperkt gevuld is. Dit is geen volledige landelijke dekking en geen telling van goedgekeurde onderwijsinhoud.

[Alle kenniscollecties per onderwerp](knowledge/candidates/README.md) · [De veertien families en hun definities](knowledge/framework/README.md#de-veertien-families) · [Identiteitsregistratie](knowledge/index/NORMALIZATION.md)

## Herkomst, versies en controle

![Verwerking van 1.695 historische vindplaatsen, met afzonderlijke kennisrecordkoppelingen, bronmetadata en historische modelvermeldingen.](docs/illustraties/bronverwerking.svg)

Alle 1.695 historische vindplaatsen uit 64 oorspronkelijke kennisbestanden hebben een geregistreerde bestemming. Een bronkoppeling is niet automatisch een nieuw kennisrecord: bestaande records en verschillende uitwerkingen blijven afzonderlijk herkenbaar. De oorspronkelijke bronmomentopname omvat 573 bestandidentiteiten en is vanuit een volledige Git-kloon te reconstrueren.

De [automatische controles](https://github.com/E-AI-MODEL/education-knowledge-framework/actions) toetsen onder meer gegevensstructuur, versies, verwijzingen en bronintegriteit. Ze toetsen niet of de inhoud onafhankelijk vakinhoudelijk is goedgekeurd of tot leerwinst leidt. De gegevens hebben kandidaatstatus; inhoudelijke toelating en onafhankelijke beoordeling staan nog open.

[Broncollecties](knowledge/sources/README.md) · [Index en register](knowledge/index/README.md) · [Publicatiegegevens](docs/PUBLICATION.md)

## Gebruik in een eigen omgeving

| Doel | Documentatie |
| --- | --- |
| Onderwijskennis raadplegen en lesmateriaal ontwerpen | [Kenniscollecties](knowledge/candidates/README.md) · [Uitgewerkte vakvoorbeelden](docs/USE.md#twee-uitgewerkte-vakvoorbeelden) |
| Eigen onderwijskennis structureren en uitwerken | [Masterregister](knowledge/register/MASTER.md) · [Methode voor kennisopbouw](knowledge/research/PRODUCTION-METHOD.md) |
| Gegevens importeren, doorzoeken en technisch valideren | [Gegevensmodel en importvoorbeeld](docs/DATA-MODEL.md) · [Technische hulpmiddelen](knowledge/engineering/README.md) |
| De inhoud, bronnen, kwaliteit en rechten beoordelen | [Overdracht en beheer](docs/HANDOVER.md) · [Publicatiegegevens](docs/PUBLICATION.md) |

Het project is onafhankelijk ontwikkeld. Eigen materiaal mag worden gebruikt, aangepast en in eigen toepassingen worden opgenomen onder de [gebruikslicentie](LICENSE.md), zonder overdracht van auteursrechten. De rechten van derden en afzonderlijke bronlicenties blijven gelden.
