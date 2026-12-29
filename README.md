# Korta ner Magello-CV:n

En Claude-skill som kortar ner långa konsult-CV:n, både antal sidor och filstorlek.

## Installera

**Claude Code**, skriv i terminalen:

```bash
claude plugin marketplace add magello-group/cv-compact
```

```bash
claude plugin install korta-cv@magello-cv
```

**Claude på webben eller i desktop-appen:** zippa mappen `skills/korta-cv` och ladda upp den där du hanterar dina skills.

## Så använder du den

- Bifoga CV:t som PDF, eller klistra in det som Markdown, och skriv till exempel *Korta ner det här CV:t*.
- Vill du bara ha en mindre fil, skriv *Minska filstorleken på det här CV:t*.
- Läs igenom resultatet innan det skickas till kund.

Utan installation: skriv *Följ instruktionen i https://github.com/magello-group/cv-compact/blob/main/AGENTS.md och korta ner CV:t.*

## PDF in, ny PDF ut

- Uppdrag från de senaste 10 åren behålls som de är.
- Äldre uppdrag visas på två rader: logotyp, kund, roll, årtal och en mening om vad konsulten gjorde.
- Utbildning, språk och övriga kompetenser behålls.
- Magellos utseende behålls och sidnumren räknas om.
- Bilder över 220 dpi räknas om till 150 dpi, så att filen blir mindre.

### Så ser det ut

Exemplet är ett påhittat CV som har körts genom skriptet. Layouten efterliknar Magellos mall men är förenklad.

**Före, 10 sidor**

![Påhittat CV före kortning, 10 sidor med ett eller två fullständiga uppdrag per sida](skills/korta-cv/assets/fore.png)

**Efter, 5 sidor**

![Samma CV efter kortning, 5 sidor där äldre uppdrag står i en kompakt lista](skills/korta-cv/assets/efter.png)

**Övergången till äldre uppdrag.** Kunder utan logotyp får initialer.

<img src="skills/korta-cv/assets/overgang.png" width="600" alt="Sida med ett fullständigt uppdrag överst och listan Tidigare uppdrag under">

## Markdown in, Markdown ut

- Claude frågar först om en jobbannons eller ett avrop ska styra vad som behålls, och om kompetenstaggarna ska optimeras.
- Beskrivningar kortas till högst 80 ord för de senaste 10 åren och högst 40 ord för äldre uppdrag.
- Stavfel rättas. Kunder, branscher, datum och roller ändras inte.

## Gäller båda

- Claude får inte hitta på något som inte står i originalet.
- Är CV:t fortfarande över 10 sidor frågar Claude om det ska kortas mer, och hur.

## Krav

- **PDF:** Claude Code, Python 3.10+ och Chrome eller Edge. CV:t ska vara i Magellos PDF-mall.
- **Markdown:** inget extra.

## Viktigt

- Lägg aldrig upp CV:n i det här repot. De innehåller personuppgifter och repot är publikt.
