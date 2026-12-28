# Schema frozen from ENT_04A_GL02, unchanged.
FIELDS = """objektbezeichnung titel kurztitel ort masse materialien techniken
material_technik_bemerkungen personen funktionen_der_personen ereignisse_zu_personen
datierung datierung_von datierung_bis ereignisse_zur_datierung ort_zeit_bemerkung
schlagworte beschreibung kontext""".split()
LABELS = {
    "Person": "PERSON",
    "Organisation oder Institution": "ORGANISATION",
    "Unternehmen": "UNTERNEHMEN",
    "geografischer Ort": "ORT",
    "Straße oder Platz": "STRASSE_PLATZ",
    "Adresse": "ADRESSE",
    "benanntes Bauwerk oder Denkmal": "BAUWERK",
    "historisches Ereignis": "EREIGNIS",
    "Veranstaltung": "VERANSTALTUNG",
    "Datum oder Zeitraum": "ZEIT",
    "benanntes Werk oder Publikation": "WERK",
    "benanntes Produkt oder Objekt": "PRODUKT",
    "Marke oder Handelsname": "MARKE",
}
# Same type IDs as GL01, different model-facing labels and descriptions.
EN = dict(zip([
    "person", "organization or institution", "company", "geographic location",
    "street or square", "street address", "named building or monument",
    "historical event", "organized event", "date or time period",
    "named work or publication", "named product or object", "brand or trade name"
], LABELS.values()))
DE_DESC = dict(zip(LABELS, [
    "Eigenname einer Person, auch Namensfragmente in Namensfeldern. Keine Berufsbezeichnungen.",
    "Name einer Institution, Behörde, Schule, Vereinigung oder Körperschaft.",
    "Name eines konkreten Unternehmens, Verlags, Herstellers oder Geschäfts.",
    "Name einer Stadt, Region, eines Landes oder geografischen Gebietes.",
    "Eigenname einer Straße, eines Platzes oder Weges, auch historische Namen.",
    "Konkrete Straßenanschrift mit Hausnummer, gegebenenfalls Postbezirk.",
    "Eigenname eines Bauwerks, Denkmals, Bahnhofs oder Veranstaltungsgebäudes.",
    "Konkretes geschichtliches Ereignis. Keine allgemeinen Rollen oder Ereignistypen.",
    "Benannte konkrete Veranstaltung, Aufführung, Ausstellung oder Fest.",
    "Datumsangabe, Jahr, datierbarer Zeitraum, relative Zeitangabe oder Epoche.",
    "Titel eines Werks, Buchs, Films, Musikstücks oder einer Publikation.",
    "Individueller Name eines Produkts, Modells oder benannten Objekts. Keine Gattungen oder Materialien.",
    "Markenname, Warenzeichen oder konkreter Handelsname, auch Materialhandelsname."
]))
EN_DESC = dict(zip(EN, [
    "Proper name of a person, including partial names in actor fields; exclude occupations.",
    "Name of a specific institution, authority, school, association or other organization.",
    "Name of a specific company, manufacturer, publisher or business.",
    "Proper name of a geographic place, city, region or country.",
    "Proper name of a street, square or road, including historical names.",
    "Specific street address including house number, optionally a postal district.",
    "Proper name of a building, monument, railway station or venue.",
    "Specific historical event, excluding generic roles or event categories.",
    "Named specific organized event, performance, exhibition or festival.",
    "Calendar date, year, time period, relative temporal expression or historical era.",
    "Title of a specific work, book, film, musical work or publication.",
    "Individual name of a product, model or named object; exclude generic objects and materials.",
    "Commercial brand, trademark or specific trade name, including material trade names."
]))
