# Oorspronkelijke revisies

De publicatieversie bevat 32 oorspronkelijke bestanden die redactioneel zijn aangepast of waarvan hashverwijzingen zijn bijgewerkt. Hun oorspronkelijke inhoud blijft reconstrueerbaar. Deze map bevat 21 exacte bronkopieën en één redactionele leesversie; een andere exacte kopie is de eerder bewaarde [oorspronkelijke referentieversie](../research/historical-method-evidence.json). Tien exacte oorspronkelijke versies zijn in de vastgelegde Git-geschiedenis bewaard.

Gebruik voor actuele definities, contracten, classificaties en gebruiksinstructies het [framework](../../../framework/README.md) en de [kennisbank](../../../README.md). De bestanden hier beschrijven een historische stand. Zij zijn geen tweede geldend register.

## Een oorspronkelijke versie terugvinden

Zoek in [registry.json](../../../index/registry.json) het oorspronkelijke bestand op aan de hand van zijn ART-identiteit. De oorspronkelijke blobhash staat in `provenance.blob_sha`. Een exacte lokale archiefkopie heeft een eigen ART-identiteit met `provenance.source_snapshot_artifact_id` dat verwijst naar het oorspronkelijke ART-record. Haar publicatiehash is gelijk aan de oorspronkelijke blobhash. Voor oorspronkelijke versies die uitsluitend via Git-geschiedenis beschikbaar zijn, registreert het oorspronkelijke ART-record `provenance.historical_original`. Controle en reconstructie vereisen een volledige Git-kloon.

De oorspronkelijke paden zijn bewaard binnen deze map; de redactionele leesversie van het [README-bestand op projectniveau](project-root/README.md) staat in een eigen submap om verwarring met deze handleiding te voorkomen. De [bronexport](../../../../docs/HANDOVER.md#oorspronkelijke-momentopname-herstellen) reconstrueert de oorspronkelijke paden automatisch. Verwijzingen naar andere oorspronkelijke bestanden kunnen via hetzelfde register worden opgelost.

[Historische integratie](../README.md) · [Overdracht en beheer](../../../../docs/HANDOVER.md)
