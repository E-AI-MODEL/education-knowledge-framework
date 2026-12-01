# Technische hulpmiddelen voor de kennisbank

Deze map bevat code om gegevens en contracten te controleren. Voor het lezen of gebruiken van de kennisbank is geen applicatieruntime nodig.

| Hulpmiddel | Functie |
| --- | --- |
| [Contractresolver](validation/contract_registry.py) | Controleert de versiegebonden registerbestanden en koppelt de 337 kandidaat-recordtypen aan hun profielen. |
| [Kandidaatvalidator](validation/validate.py) | Controleert de oorspronkelijke proefmappings of, met `--extended`, de uitgebreide kandidaatcontracten. |
| [Curriculumselectie](curriculum/selection.mjs) | Voorbeeld van selectie op bronversie en toepasselijkheidsvoorwaarden. Zie de [curriculumdocumentatie](../curriculum/README.md) voor het bereik en de testresultaten. |
| [Gezamenlijke index](../index/README.md) | Geeft één vindroute naar de geregistreerde bronnen, bestanden, curriculumrecords, kandidaten en relaties. |
| [Frameworkexport](../framework/export.py) | Maakt een zelfstandig pakket van definities, contracten en documentatie, zonder de concrete kennisrecords. |

De [kenniscollecties](../candidates/README.md) bevatten de uitvoerbare controleopdrachten. De Python-validator gebruikt alleen de standaardbibliotheek. De vier oorspronkelijke aanvullende testbestanden zijn opgenomen: tests voor de validator, uitgebreide contracten, manifesten, bronverwijzingen en de twee vakinhoudelijke collecties. De [oorspronkelijke versies en het validatieplan](../sources/history/README.md) zijn bewaard. De CI voert de actuele tests uit. Deze controles beoordelen de structuur, niet de wetenschappelijke of didactische geldigheid.

Een geautomatiseerde inhoudsproductiepipeline is nog niet gerealiseerd. De [methode voor kennisopbouw](../research/PRODUCTION-METHOD.md) en [productie-instructies](../research/PRODUCTION-INSTRUCTIONS.md) beschrijven de inhoudelijke werkwijze. Generatie, broncontrole, vakinhoudelijke beoordeling en herstel moeten afzonderlijk toetsbaar blijven. Er is geen nieuwe applicatieruntime of echte modelaanroep in deze map gerealiseerd.

[Terug naar de kennisbank](../README.md)
