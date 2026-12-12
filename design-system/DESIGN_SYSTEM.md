# ATM – Designsystem

Status: centralt GitHub-referenssystem, visat i ATM:s isolerade Design-laboratorium. Stilarna är inte implementerade på övriga ATM-sidor. Utgångspunkt: Card Design System v6 och godkända bildförslag från 12 december 2026.

## Grundregler
- Mörk skogsgrön bakgrund. Bakgrundens hexvärde är ett förslag.
- Solida kort är matta, ogenomskinliga, med diskret diagonal gradient (135°). Forest Green ska tydligt skilja sig från Glass.
- Glass har ett brett mörkt transparent centrum, svagt ljusare kanter och elliptisk radial gradient. Behåll den tidigare, tydligare färgade glasversionen, inte den senare mer transparenta.
- Gemensam radie 24 px, grundpadding 28 px, mjuka skuggor och nedtonade kanter.
- Rubriker inne i kortet: Inter 18 px, vikt 600, radavstånd 22 px, 16 px från överkant och 18 px från vänsterkant. Symbol direkt till vänster, 7 px gap, cirka 13 px synlig höjd (optiskt samma som första versalen). Meningsform: Kampanjer, inte KAMPANJER. Ikonens faktiska synliga höjd kan behöva justeras efter SVG-viewBox.

## Färger
- forest: #3E785C → #30654D
- white: #FAFAFA → #F0F1F0
- gray: #454545 → #3B3B3B
- evergreen: #1F4F3C → #1D4937
- teal: #2E6F6B → #2A6662
- olive: #556B46 → #4E6240
- sand: #D7C8B2 → #C6B8A4
- terracotta: #8A4E3B → #7F4836
- bordeaux: #6B2E3A → #622A35
- navy: #2E4A6D → #2A4464

## Användning
Solida kort: `card card--forest card--with-heading` (byt variant efter behov). Färgade glaskort: `card card--tinted-glass card--teal-glass card--with-heading`. Ursprungligt neutralt glas: `card card--glass`. Alternativt neutralt glas: `card card--glass-neutral`. Rubrikklass: `card__heading`.

## Arbetsregler
Läs detta dokument och CSS-filerna inför varje visuell ändring. Ändra tokens centralt, undvik lokala specialvärden. Ingen befintlig sida får importera filerna innan integration uttryckligen godkänts. CSS-värden är rekonstruktioner av bildförslag och ska verifieras visuellt innan driftsättning. Referensbilder kan läggas i references/ senare.


## Designlaboratorium i ATM
- Vyn **Design** ligger under kugghjulet **Utvecklare** och används för att prova komponenter före eventuell användning på andra sidor.
- Vyn laddar `design-tokens.css` och `components.css` direkt från den här katalogen i en sandboxad iframe. CSS-reglerna påverkar inte ATM:s övriga sidor.
- Exempelvyn innehåller enbart exempeldata och gör inga databasändringar.
- Att en komponent visas i Design innebär inte att den är godkänd för användning i resten av ATM. Sådan implementering kräver Martins uttryckliga godkännande.
- Nya komponenter och visuella regler ska först dokumenteras i detta system och provas i Design.
