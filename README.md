# Hello Agency prezentációkészítő Codexhez

Ez a bővítmény abban segít, hogy a Codex a Hello Agency saját Canva sablonjából készítsen prezentációkat.

Nem kell programozni. Nem kell fájlokat mappákba másolni. Nem kell letölteni a repót ZIP-ben.

## Mire való?

A bővítmény megtanítja a Codexnek, hogy:

- melyik Hello Agency master prezentációt használja;
- melyik oldaltípus mire való;
- hogyan írja át a címeket és szövegeket;
- hogyan őrizze meg a félkövér kiemeléseket, kereteket és rétegeket;
- mikor kell egy hosszú tartalmat több diára bontani;
- hogyan tegye a képeket a Canva frame-ekbe;
- hogyan kezelje az infografikákat képként, megfelelő teljes képes vagy szöveg–kép layoutban;
- hogyan ellenőrizze, hogy semmi nem csúszott-e össze;
- hogyan folytassa biztonságosan a munkát, ha egy hosszú Canva-szerkesztés megszakad vagy lejár;
- hogyan rögzítse a kutatási forrásokat, kereséseket és jogi caveatokat;
- mikor kérjen jóváhagyást mentés előtt.

Ez nem egy külön prezentációs program. A Codex dolgozik, a kész prezentáció pedig a Canvában jelenik meg.

## Mire van szükséged?

Három dologra:

1. Telepített és bejelentkezett Codex alkalmazásra.
2. Canva-hozzáférésre azzal a fiókkal, amely látja a Hello Agency közös Canva workspace-t.
3. Néhány percre az első beállításhoz.

Ha nincs hozzáférésed a Hello Agency közös Canvához, a bővítmény települhet, de nem fogja látni a master prezentációt. Ilyenkor először kérj Canva-hozzáférést.

# Első telepítés – a legegyszerűbb módszer

## 1. Nyiss egy új taskot a Codexben

A „task” egyszerűen egy új beszélgetés a Codexben.

## 2. Másold be ezt az egy mondatot

```text
Telepítsd és állítsd be nekem a Hello Agency prezentációs plugint erről a repóról, minden szükséges kapcsolattal együtt: https://github.com/Hello-agency-hun/hello-template-skill
```

Ezután küldd el az üzenetet.

## 3. Hagyd, hogy a Codex elvégezze a telepítést

A Codex a háttérben:

1. felveszi ezt a GitHub repót a bővítményforrások közé;
2. telepíti a `hello-agency-template` plugint;
3. betölti a prezentációkészítő skillt és a hozzá tartozó szabályokat;
4. megpróbálja bekapcsolni a Canva kapcsolatot.

Nem kell a repóból semmit kézzel kimásolnod.

## 4. Jelentkezz be a Canvába, ha felugrik egy ablak

Ez normális és szükséges.

- Azt a Canva-fiókot használd, amely hozzáfér a Hello Agency közös workspace-hez.
- Ha a Codex engedélyt kér a Canva használatához, engedélyezd.
- A GitHub repo nem kapja meg a jelszavadat.
- Más munkatárs Canva-belépése nem másolható át a te gépedre: mindenkinek egyszer be kell jelentkeznie a saját gépén.

## 5. Indítsd újra a Codexet

Zárd be teljesen a Codexet, majd nyisd meg újra.

Ezután indíts egy új taskot. A telepítés előtt megnyitott régi taskokban a Canva kapcsolat nem mindig jelenik meg.

## 6. Ellenőrizd egy egyszerű mondattal

Másold be ezt:

```text
Ellenőrizd, hogy elérhető-e a Hello Agency prezentációs skill és a közös AI Ready Master V2. Még ne készíts prezentációt.
```

Ha minden rendben van, a Codex jelzi, hogy látja a skillt és a Canvát.

# Hogyan készíts prezentációt?

Nem kell különleges parancsnyelvet használni. Írd le normálisan, mit szeretnél.

Például:

```text
Használd a Hello Agency presentation skillt. Készíts egy 12 oldalas prezentációt a mellékelt briefből HELLO NEURON címmel. Először csak a teljes szöveges változatot készítsd el és mutasd meg jóváhagyásra. A képekkel csak azután foglalkozz.
```

Vagy:

```text
Használd a Hello Agency presentation skillt. A mellékelt anyagból készíts beilleszthető fejezetet a meglévő prezentációmhoz. Ne tegyél a fejezet végére külön köszönőoldalt.
```

## Mi fog történni ezután?

A normál munkamenet két részből áll.

### 1. Tartalmi kör

A Codex:

1. megtervezi a történetet és a diasorrendet;
2. kiválasztja a megfelelő Hello Agency layoutokat;
3. megírja és beilleszti a szövegeket;
4. ellenőrzi a címeket, sortöréseket, betűméreteket és rétegeket;
5. előnézetet vagy Canva-linket mutat;
6. megkérdezi, hogy jó-e a tartalom és mentheti-e.

Itt még lehetnek semleges placeholder képek. Ez nem hiba.

### 2. Képes kör

Csak a tartalom elfogadása után a Codex:

1. eldönti, melyik diához milyen kép szükséges;
2. felhasználja a megadott saját képeket, vagy szükség esetén képet generál;
3. feltölti a képeket a Canvába;
4. behelyezi őket a megfelelő frame-ekbe;
5. ellenőrzi a cropot, keretet, lekerekítést és rétegsorrendet;
6. újra jóváhagyást kér a végleges mentés előtt.

## Ne ijedj meg ezektől

- **A Codex sokat gondolkodik vagy több ellenőrzést futtat:** ez azért van, mert a diák elcsúszását próbálja megelőzni.
- **Placeholder kép látható:** a tartalmi körben ez szándékos.
- **A Codex mentési engedélyt kér:** ez biztonsági lépés. A Canva-módosítások addig csak draftok.
- **Lejárt a Canva-szerkesztés:** a skill a mentett műveleti lista alapján új tranzakcióban folytatja, és ellenőrzi, hogy semmi ne kerüljön be kétszer.
- **Új taskot kér:** a frissen telepített vagy frissített pluginok egy régi beszélgetésben nem mindig töltődnek be.
- **Megnyílik a böngésző:** néhány Canva-művelethez vagy belépéshez erre szükség lehet.
- **A prezentáció több oldalas lesz a kértnél:** hosszú tartalomnál a skill inkább új diát használ, mint olvashatatlanul kicsi betűt.

# Ha azt írja, hogy a Canva nem elérhető

Ha ezt vagy hasonlót látsz:

```text
Canva connector is not available in this session
```

akkor a skill valószínűleg telepítve van, csak a Canva kapcsolat nem töltődött be ebbe a taskba.

Tedd ezt sorrendben:

1. Nyisd meg a Codex **Plugins** részét.
2. Ellenőrizd, hogy a **Hello Agency Canva Deck** telepítve és engedélyezve van.
3. Ellenőrizd, hogy a Canva kapcsolat be van jelentkeztetve.
4. Ha kell, jelentkezz be újra a Hello Agency Canvához hozzáférő fiókkal.
5. Zárd be teljesen a Codexet.
6. Nyisd meg újra.
7. Indíts új taskot.
8. Másold be ezt:

```text
Ellenőrizd újra a Canva kapcsolatot és a Hello Agency AI Ready Master V2 elérését.
```

Ha ezután sem működik, lehet, hogy a céges Codex-beállítások tiltják az Apps/Connectors használatát. Ilyenkor rendszergazdai segítség szükséges.

# Frissítés

Ha azt hallod, hogy új verzió készült, nem kell újra letölteni semmit.

## Legegyszerűbb frissítés

Nyiss egy új Codex taskot, és másold be ezt az egy mondatot:

```text
Frissítsd a Hello Agency prezentációs plugint és skillt a legújabb verzióra ebből a repóból, majd ellenőrizd, hogy a Canva kapcsolat és az AI Ready Master V2 elérhető: https://github.com/Hello-agency-hun/hello-template-skill
```

Ha a Codex kéri, indítsd újra az alkalmazást, majd nyiss új taskot.

# Haladó vészmegoldás: parancsok a Terminalba

Ezt a részt csak akkor használd, ha a Codex nem tudja automatikusan elvégezni a telepítést. A Codex beépített Terminaljába kell beilleszteni, nem a Canva keresőjébe és nem egy prezentáció szövegdobozába.

Első telepítés:

```powershell
codex plugin marketplace add Hello-agency-hun/hello-template-skill
codex plugin add hello-agency-template@hello-agency
```

Frissítés:

```powershell
codex plugin marketplace upgrade hello-agency
codex plugin add hello-agency-template@hello-agency
```

Ezután indítsd újra a Codexet, és nyiss új taskot.

# Mit tartalmaz a repo?

- A `hello-agency-template` Codex plugint.
- A `canva-build-hello-agency-deck` prezentációkészítő skillt.
- A Hello Agency layoutkatalógust és gépi layoutmanifestet.
- Szövegkapacitási, rétegzési, képkezelési és vizuális QA-szabályokat.
- Megszakítás után visszajátszható Canva-műveleti naplót, kutatási provenance-sémát és regressziós tesztet.
- A kötelező Canva connector beállítását.

Normál használathoz nem kell külön Pythont, Node.js-t vagy más fejlesztői csomagot telepíteni.

## Röviden

1. Új Codex task.
2. Telepítős mondat bemásolása.
3. Canva-belépés engedélyezése.
4. Codex újraindítása.
5. Új taskban normál magyar mondatokkal kérhető a prezentáció.
