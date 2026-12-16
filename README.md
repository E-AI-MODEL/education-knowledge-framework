# Education Knowledge Framework

Een zelfstandig didactisch framework en een kennisbank voor het Nederlandse voortgezet onderwijs.

Onderwijskennis wordt hier vastgelegd als afzonderlijke begrippen, handelingen, vaardigheden, doelen, taken, observaties en vormen van ondersteuning, met expliciete relaties en toepassingsvoorwaarden. Dezelfde structuur kan worden gebruikt voor verschillende vakken, didactische modellen en toepassingen, met of zonder AI. De gegevens zijn toegankelijk in JSON en Markdown; er is geen voorgeschreven applicatie nodig.

[Framework](knowledge/framework/README.md) · [Kenniscollecties](knowledge/candidates/README.md) · [Curriculum](knowledge/curriculum/README.md) · [Gegevensmodel](docs/DATA-MODEL.md) · [Gebruikslicentie](LICENSE.md)

## Start met de hele kennisbank

[**Download de repo (ZIP)**](https://github.com/E-AI-MODEL/education-knowledge-framework/archive/refs/heads/main.zip) · [**Bekijk de GitHub-controles**](https://github.com/E-AI-MODEL/education-knowledge-framework/actions/workflows/framework-validation.yml) · [**Open de laad- en testinstructie**](docs/INTEGRATION-TRIAL.md)

**Download** haalt een ZIP van de huidige hoofdbranch op. **GitHub-controles** opent de bestaande testruns. **Laad- en testinstructie** opent de stappen om de hele kennisbank lokaal te laden en in je eigen assistent te testen. Je voert het commando zelf uit; er wordt niets automatisch gekoppeld of verstuurd. Gebruik voor een herhaalbare proef één vastgelegde commit.

## Architectuur

![Projectarchitectuur: zelfstandig framework, curriculum, kennisbank, index en herkomst, mogelijke toepassingen en afzonderlijk onderzoek.](docs/illustraties/project-overzicht.svg)

Het [framework](knowledge/framework/README.md) is zelfstandig te gebruiken. Het masterregister bevat 14 kennisfamilies, 337 recordtypen, 66 relatietypen, 82 indexdimensies en 52 inhoudelijke contracten. De [kennisbank](knowledge/README.md) gebruikt die definities om concrete onderwijskennis vast te leggen. Het [curriculumregister](knowledge/curriculum/README.md) bewaart de verschillende wettelijke en vernieuwde programma's met hun toepassingsvoorwaarden. De [gezamenlijke index](knowledge/index/README.md) verbindt de gegevens met hun bestands- en bronidentiteiten, zonder de oorspronkelijke records te vervangen.

Het [onderzoek naar digitale assistenten](technical-research/README.md) staat los van de kennisbank. Je hebt geen assistent nodig om de gegevens te gebruiken.

## De kennisbank

![Verdeling van de kandidaatrecords en relaties over de 14 kennisfamilies.](docs/illustraties/kennisfamilies.svg)

**1.034 kandidaatrecords · 1.553 relaties · 152 van 337 recordtypen vertegenwoordigd.** De recordtypen geven aan welke soorten kennis aanwezig zijn, niet hoe volledig de inhoud per type is. De kandidaatinhoud is nog niet onafhankelijk vakinhoudelijk beoordeeld.

[Blader door de kenniscollecties](knowledge/candidates/README.md) · [Bekijk de 14 kennisfamilies](knowledge/framework/README.md#de-veertien-families)

## Herkomst en controle

De [index](knowledge/index/README.md) koppelt records aan hun bronnen en versies. De [automatische controles](https://github.com/E-AI-MODEL/education-knowledge-framework/actions) toetsen structuur, verwijzingen en bestandsintegriteit.

[Bronarchief](knowledge/sources/README.md) · [Overzicht van de bronherkomst](docs/illustraties/bronverwerking.svg) · [Publicatiegegevens](docs/PUBLICATION.md)

## Gebruik in een eigen omgeving

| Doel | Documentatie |
| --- | --- |
| Onderwijskennis raadplegen en lesmateriaal ontwerpen | [Kenniscollecties](knowledge/candidates/README.md) · [Uitgewerkte vakvoorbeelden](docs/USE.md#twee-uitgewerkte-vakvoorbeelden) |
| Eigen onderwijskennis structureren en uitwerken | [Masterregister](knowledge/register/MASTER.md) · [Methode voor kennisopbouw](knowledge/research/PRODUCTION-METHOD.md) |
| Gegevens importeren, doorzoeken en technisch valideren | [Gegevensmodel en importvoorbeeld](docs/DATA-MODEL.md) · [Technische hulpmiddelen](knowledge/engineering/README.md) |
| De inhoud, bronnen, kwaliteit en rechten beoordelen | [Overdracht en beheer](docs/HANDOVER.md) · [Publicatiegegevens](docs/PUBLICATION.md) |

Het project is onafhankelijk ontwikkeld. Eigen materiaal mag worden gebruikt, aangepast en in eigen toepassingen worden opgenomen onder de [gebruikslicentie](LICENSE.md), zonder overdracht van auteursrechten. De rechten van derden en afzonderlijke bronlicenties blijven gelden.
