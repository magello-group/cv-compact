# Spår A: PDF

Underlaget ska vara en konsultprofil i Magellos PDF-mall: roll, längd, period och bransch i vänsterkolumnen, uppdraget till höger och sidnummer som `7 (23)`. Ser PDF:en ut på något annat sätt, säg det och stanna.

Så ser ett färdigt resultat ut, med påhittade data. Titta på bilderna när du granskar ditt eget:

- [assets/overgang.png](../assets/overgang.png): sidan där de fullständiga uppdragen övergår i den kompakta listan, med logotyper och initialer.
- [assets/fore.png](../assets/fore.png) och [assets/efter.png](../assets/efter.png): hela CV:t före och efter.

Bilderna visar layouten i stort. Original-PDF:en avgör alltid symbol, sidfot och utseendet på de fullständiga uppdragen.

## 1. Förbered

Arbeta i en ny mapp utanför alla git-repon. Ändra aldrig original-PDF:en, utan kopiera in den som `original.pdf`.

Skriptet ligger i skillens mapp. Ersätt `SKILL` nedan med den absoluta sökvägen dit, och kör från arbetsmappen:

```bash
python3 -m venv venv
venv/bin/pip install pymupdf==2.3
venv/bin/python SKILL/scripts/cv_kompakt.py inspect original.pdf > inspect.txt
```

På Windows heter sökvägen `venv\Scripts\python`. `inspect.txt` innehåller all text med sida och y-läge i punkter. Kundernas logotyper sparas i `arbete/logotyper/`. Läs hela `inspect.txt` och titta på PDF:ens sidor.

## 2. Dela upp uppdragen

- Nyare uppdrag behålls i full form. Äldre uppdrag blir kompakta.
- Skriptet förutsätter att alla fullständiga uppdrag kommer före de kompakta. Ligger de om vartannat, visa vilka det gäller och fråga användaren hur de ska hanteras.
- Finns inga äldre uppdrag, säg det och minska bara filstorleken, se [Bara mindre fil](#bara-mindre-fil). Är originalet över 10 sidor, ställ sedan frågan om 10 sidor.

## 3. Skriv de kompakta raderna

Varje uppdrag blir två rader:

```text
[logotyp]   Exempelbolaget · Lösningsarkitekt              2012 – 2014
            Ny bokningslösning med integrationer mot tre betalsystem.
```

- **Kund:** som i originalet. `AB` och liknande får strykas.
- **Roll:** oförändrad.
- **Period:** bara årtal. Samma start- och slutår skrivs som ett år.
- **Vad:** en mening på högst 70 tecken, så att den får plats på en rad. Börja med det konsulten gjorde eller levererade och ta med en eller två viktiga tekniker om de ryms.
- **Ordning:** samma som i originalet, alltså nyast först.
- **Slå ihop** uppdrag bara om de har samma kund och samma roll och ligger intill varandra i listan. Perioden får inte dölja ett längre uppehåll. Redovisa varje sammanslagning för användaren.
- **Logotyp:** använd filen från `arbete/logotyper/` som hör till uppdraget. Titta på bilden först, så att den är rätt och hel. Saknas logotyp, sätt `logo` till `null` och ange 2–3 bokstäver i `initials`. Hämta inte logotyper från nätet.

## 4. Skriv `config.json`

```json
{
  "original": "original.pdf",
  "output": "fornamn-efternamn-kompakt.pdf",
  "title": "Förnamn Efternamn – CV",
  "keep_pages": 8,
  "cut_y": 290,
  "end_pages": [23],
  "heading": "Tidigare uppdrag",
  "lead": "Uppdrag 1999 – 2015 i sammandrag. Fullständiga beskrivningar lämnas gärna på begäran.",
  "rows": [
    {
      "logo": "arbete/logotyper/s09-y324.png",
      "initials": "EX",
      "customer": "Exempelbolaget",
      "role": "Lösningsarkitekt",
      "period": "2012 – 2014",
      "what": "Ny bokningslösning med integrationer mot tre betalsystem."
    }
  ],
  "sections": [
    {"title": "Utbildning", "table": [["Utbildning", "År", "Skola"], ["Datateknik", "1999", "KTH"]]},
    {"title": "Språk", "table": [["Språk", "Nivå"], ["Svenska", "Modersmål"]]},
    {"title": "Övriga kompetenser", "tags": ["C#", "Azure"]}
  ],
  "note": "Framtaget med AI-stöd. Magello ansvarar för innehållet.",
  "must_be_gone": ["ett ord ur ett borttaget uppdrag"]
}
```

| Fält | Betydelse |
|---|---|
| `keep_pages` | Sista originalsidan som innehåller något av ett fullständigt uppdrag. |
| `cut_y` | Var på den sidan den kompakta listan börjar, i punkter. Välj ett värde strax under det sista fullständiga uppdraget, taggarna inräknade, och ovanför nästa uppdrags logotyp, roll och rubrik. Allt därunder raderas. Använd `null` om inget äldre uppdrag börjar på sidan, då börjar listan på en ny sida. |
| `end_pages` | Originalsidor som läggs sist oförändrade, vanligtvis "Om AI-stödet i framtagandet av denna konsultprofil". |
| `sections` | Allt mellan sista uppdraget och slutsidorna: utbildning, certifikat, språk, kompetenser. Ta med **alla** rader och taggar ordagrant och i samma ordning. Tabeller som delas av en sidbrytning i originalet sätts ihop. |
| `note` | AI-raden, ordagrant. Utelämna fältet om raden inte finns i originalet. Den får inte försvinna om den finns. |
| `must_be_gone` | Några ord som bara finns i borttagna beskrivningar, minst ett från sidan där `cut_y` används. Skriptet kontrollerar att de är borta. |

## 5. Bygg och granska

```bash
venv/bin/python SKILL/scripts/cv_kompakt.py build config.json
```

Skriptet hämtar symbol och sidfot från originalets sida 2, raderar gammal text på riktigt och skriver om alla sidnummer. Det avbryter om något saknas. Lägg aldrig en vit ruta över gammal text i stället, eftersom texten då går att söka fram och kopiera.

Typsnitten Roboto och Roboto Condensed hämtas från Google Fonts. Saknas nätåtkomst och typsnitten inte är installerade blir det Arial. Lämna inte över en sådan version utan att säga det.

Titta sedan på **varje** bild i `arbete/granskning/` och kontrollera att:

- det sista fullständiga uppdraget är helt, med alla taggar, och att inget av nästa uppdrag syns
- varje logotyp hör till rätt kund och inte är avklippt
- beskrivningarna ryms på en rad och inget når ner i sidfoten
- varje äldre uppdrag i originalet finns med, eller är redovisat som sammanslaget
- årtal, roller och beskrivningar stämmer mot originalet
- antalet rader och taggar i `sections` är lika många som i originalet

Rätta och bygg om tills allt stämmer.

## 6. Lämna över

Ge användaren PDF:en och berätta kort:

- antal sidor och filstorlek före och efter, samt vilken gräns som användes
- vilket uppdrag som är det sista i full form
- vilka uppdrag som slogs ihop och vilka kunder som fick initialer
- var arbetsmappen ligger, och att den innehåller originalet och all text ur CV:t. Föreslå att den raderas när PDF:en är godkänd, men radera den inte utan ett ja
- att de korta beskrivningarna är nyskrivna och behöver läsas av en människa före utskick

Är PDF:en över 10 sidor, avsluta med [frågan om att kompaktera mer](../SKILL.md#om-cvt-fortfarande-är-över-10-sidor).

Skicka eller publicera inte filen själv.

## Bara mindre fil

Vill användaren bara ha en mindre fil, eller finns inget att korta, komprimera utan att ändra innehållet. Det fungerar för alla PDF:er, inte bara Magellos mall:

```bash
venv/bin/python SKILL/scripts/cv_kompakt.py compress original.pdf fornamn-efternamn-mindre.pdf
```

Bilder över 220 dpi räknas om till 150 dpi. Kommentarer, markeringar, bilagor och metadata utom titeln tas bort, även vid `build`. Skriptet skriver ut hur många, berätta det för användaren. Titta på några sidor med foto och logotyper innan du lämnar över filen, och berätta storleken före och efter. `build` komprimerar redan på samma sätt.
