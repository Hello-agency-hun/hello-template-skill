# Hello Agency prezentációkészítő – Claude Code verzió

Ez a mappa a Hello Agency Canva prezentációkészítő skill **Claude Code-ra szabott** változata. Ugyanaz a tudás, ugyanaz a munkamenet, mint a Codex-verzióé, csak azoknak a munkatársaknak, akik Claude Code-ot használnak.

> **Codex-eseknek nem ez kell.** A Codex-verzió a repo gyökerében változatlanul megvan (`.agents/plugins/marketplace.json` + `plugins/hello-agency-template`). Ha te Codexet használsz, a fő README-t (`../README.md`) kövesd. Ez a `claude-code/` mappa a Codex telepítésére semmilyen hatással nincs.

## Mire való?

A skill megtanítja a Claude Code-nak, hogy a Hello Agency saját Canva masteréből készítsen prezentációkat. Ugyanazok a szabályok, mint a Codex-verzióban:

- melyik Hello Agency master prezentációt használja;
- melyik oldaltípus mire való;
- hogyan írja át a címeket és szövegeket a formázás megőrzésével;
- hogyan tegye a képeket a Canva frame-ekbe;
- mikor bontson hosszú tartalmat több diára;
- hogyan folytassa biztonságosan a munkát, ha egy Canva-szerkesztés megszakad;
- hogyan rögzítse a kutatási forrásokat és jogi caveatokat;
- mikor kérjen jóváhagyást mentés előtt.

Ez nem külön prezentációs program. A Claude Code dolgozik, a kész prezentáció a Canvában jelenik meg.

## Mire van szükséged?

1. **Claude Code** (CLI, desktop, IDE-bővítmény vagy web – bármelyik).
2. **Canva-hozzáférés** azzal a fiókkal, amely látja a Hello Agency közös Canva workspace-t, **Canva connectorként bekötve** (lásd lentebb).
3. Opcionális, de a képes körhöz ajánlott:
   - egy **képgeneráló MCP/eszköz** (2. fázis, mood-képek generálása – logót soha ne generáltass);
   - egy **böngésző-automatizáló MCP** (pl. Chrome/Playwright) a ritka „MCP-láthatatlan frame" helyreállításához.

Ha nincs Canva-hozzáférésed a Hello Agency közös workspace-hez, a skill betölthető, de nem fogja látni a master prezentációt. Ilyenkor először kérj Canva-hozzáférést.

## Telepítés

A Claude Code skilleket egy `skills/` mappából tölti be. Két lehetőség:

### A) Csak neked (személyes, minden projektben elérhető)

Másold a skill mappát a saját Claude Code skill-könyvtáradba:

```
claude-code/skills/canva-build-hello-agency-deck/
        ->  ~/.claude/skills/canva-build-hello-agency-deck/
```

Windows PowerShellben, a repo gyökeréből (`output/hello-template-skill`):

```powershell
Copy-Item -Recurse -Force `
  "claude-code/skills/canva-build-hello-agency-deck" `
  "$env:USERPROFILE/.claude/skills/canva-build-hello-agency-deck"
```

### B) Egy adott projektben (a csapatnak megosztva)

Másold a skill mappát a projekt `.claude/skills/` könyvtárába, és commitold. Így mindenki, aki a repót klónozza, megkapja a skillt:

```
<projekt>/.claude/skills/canva-build-hello-agency-deck/
```

Indíts új Claude Code sessiont a másolás után, hogy a skill betöltődjön.

## Canva connector beállítása

A Canva Claude Code-ban **MCP connectorként** működik (nem a Codex „app" mechanizmusával). A tool-jai `mcp__<canva-server>__...` néven jelennek meg (pl. `get-design`, `start-editing-transaction`).

**Ajánlott út – claude.ai connector:**

1. Nyisd meg a claude.ai connector / integrációs beállításokat.
2. Add hozzá / engedélyezd a **Canva** connectort.
3. Jelentkezz be azzal a Canva-fiókkal, amely látja a Hello Agency workspace-t.
4. Ha jogosultságot kér, engedélyezd.
5. Indíts **új** Claude Code sessiont – a connector tool-jai a frissen indított sessionben töltődnek be.

> A bejelentkezés (OAuth) interaktív sessionben történik. Egy háttérben/nem-interaktívan futó session nem tudja lefuttatni a belépési folyamatot.

**Alternatíva – saját MCP-config (CLI-felhasználóknak):** ha nem claude.ai connectorral, hanem saját MCP-szerverrel kötöd be a Canvát, lásd a [`mcp.json.example`](mcp.json.example) sablont, és állítsd be `claude mcp`-vel vagy egy projekt-szintű `.mcp.json`-nal. A sablonban lévő URL/parancs **helykitöltő** – a Canva hivatalos MCP-elérését a saját/rendszergazdai beállításod szerint töltsd ki.

## Használat

Nem kell speciális parancsnyelv. Írd le normálisan, mit szeretnél, és hivatkozz a skillre. Például:

```text
Használd a canva-build-hello-agency-deck skillt. Készíts egy 12 oldalas prezentációt a mellékelt briefből HELLO NEURON címmel. Először csak a teljes szöveges változatot készítsd el és mutasd meg jóváhagyásra. A képekkel csak azután foglalkozz.
```

Vagy egy beilleszthető fejezethez:

```text
Használd a canva-build-hello-agency-deck skillt. A mellékelt anyagból készíts beilleszthető fejezetet a meglévő prezentációmhoz. Ne tegyél a fejezet végére külön köszönőoldalt.
```

### A munkamenet két körből áll

**1. Tartalmi kör** – a Claude Code megtervezi a történetet és a diasorrendet, kiválasztja a megfelelő Hello Agency layoutokat, megírja és beilleszti a szövegeket, ellenőrzi a címeket/sortöréseket/betűméreteket/rétegeket, előnézetet mutat, és jóváhagyást kér. Ilyenkor még semleges placeholder képek lehetnek – ez szándékos, nem hiba.

**2. Képes kör** – csak a tartalom elfogadása után dönti el, melyik diához milyen kép kell, felhasználja a saját képeidet vagy generál, feltölti a Canvába, behelyezi a megfelelő frame-ekbe, ellenőrzi a cropot/keretet/rétegsorrendet, majd újra jóváhagyást kér a végleges mentés előtt.

### Ne ijedj meg ezektől

- **Sok ellenőrzést futtat:** a diák elcsúszását előzi meg.
- **Placeholder kép látszik a tartalmi körben:** szándékos.
- **Mentési engedélyt kér:** biztonsági lépés – a Canva-módosítások addig csak draftok.
- **Lejárt a Canva-szerkesztés:** a mentett műveleti lista alapján új tranzakcióban folytatja, és ügyel rá, hogy semmi ne kerüljön be kétszer.
- **Több oldalas lesz a kértnél:** hosszú tartalomnál inkább új diát használ, mint olvashatatlanul kicsi betűt.

## Ha azt írja, hogy a Canva nem elérhető

Ha ilyet látsz:

```text
Canva connector is not available in this session
```

akkor a skill valószínűleg betöltődött, csak a Canva connector nincs bekötve ebbe a sessionbe:

1. Ellenőrizd, hogy a **Canva** connector engedélyezve van a claude.ai connector beállításokban (vagy a saját MCP-configodban).
2. Jelentkezz be a Hello Agency workspace-hez hozzáférő Canva-fiókkal.
3. Indíts **új** Claude Code sessiont.
4. Írd be ellenőrzésképp:

```text
Ellenőrizd a Canva kapcsolatot és a Hello Agency AI Ready Master V2 (DAHP_2UkSqc) elérését. Még ne készíts prezentációt.
```

Ha ezután sem működik, lehet, hogy a céges/rendszergazdai policy tiltja az MCP connectorokat. Ilyenkor rendszergazdai segítség szükséges.

## Mit tartalmaz ez a mappa?

- `skills/canva-build-hello-agency-deck/SKILL.md` – a prezentációkészítő skill, Claude Code-ra adaptálva (Canva MCP tool-nevek, connector-preflight, böngésző- és képgenerálás-leképezés). A tetején egy **„Claude Code tooling map"** szekció rögzíti, hogyan képződnek le a hivatkozott képességek.
- `skills/canva-build-hello-agency-deck/references/` – a Hello Agency layoutkatalógus, kapacitási, rétegzési, képkezelési, QA- és sémafájlok. **Ezek bitre azonosak a Codex-verzióéval** (eszközfüggetlen domain-tudás).
- `skills/canva-build-hello-agency-deck/scripts/validate_project_state.py` – a projekt-manifest validátor (változatlan).
- `mcp.json.example` – Canva MCP-config sablon a saját MCP-t használóknak.

## Kapcsolat a Codex-verzióval

- A **domain-tudás közös**: a `references/` fájlok és a validátor script azonosak. Ha a Hello Agency master vagy a szabályok változnak, mindkét verzióban frissíteni kell őket.
- A **különbség** csak a futtatókörnyezet: a Codex plugin/app + `openai.yaml` helyett itt Claude Code skill + MCP connector + ez a README van.
- A repo gyökerében lévő Codex telepítés (`.agents/plugins/marketplace.json`, `plugins/`) érintetlen; ez a mappa csak hozzáadás.
