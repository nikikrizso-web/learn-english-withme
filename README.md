# Learn English

Angol nyelvtanfolyam magyar anyanyelvűeknek, A1-től B2-ig: napi leckék, heti olvasás, hallás utáni értés, beszédgyakorlat és teszt, nyelvtani gyűjtemény, tanulási tippek és szintfelmérő.

**Megnyitás:** https://nikikrizso-web.github.io/learn-english-withme/

## Telepítés a telefonra

- **Android:** nyisd meg a linket Chrome-ban, majd koppints az „Alkalmazás telepítése” vagy a „Hozzáadás a kezdőképernyőhöz” lehetőségre.
- **iPhone:** nyisd meg a linket Safariban, koppints a Megosztás gombra, majd a „Főképernyőhöz adás” lehetőségre.

Telepítés után az app internet nélkül is működik, és magától frissül, amikor új verzió jelenik meg. A haladás a saját eszközön mentődik; másik eszközre a „Haladás mentése és átvitele” résznél egy kóddal vihető át.

## Fájlok

- `index.html` – az egész app egy fájlban
- `manifest.webmanifest`, `icons/` – a telepíthető app adatai és ikonjai
- `sw.js` – offline működés (a `sw.template.js`-ből készül)
- `build.py` – a fő kurzusfájlból előállítja az `index.html`-t és az `sw.js`-t
