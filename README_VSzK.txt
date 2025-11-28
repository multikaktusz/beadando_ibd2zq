README - Pitagorasz Számoló Program (App_VSzK)

 
1. FELADAT LEÍRÁSA
 
  A program egy grafikus felületű (Tkinter alapú)
  Python alkalmazás, mely a Pitagorasz-tétel alapján
  kiszámítja a hiányzó oldalt. A felhasználónak 3 mező
  áll rendelkezésére (a, b, c), ezek közül kettőt kell
  kitölteni. A program kiszámítja a harmadikat.

  Követelmények: 
- Csak két mező lehet kitöltve, különben hibaüzenet jelenik meg. 
- Csak pozitív valós szám adható meg (0 vagy negatív → hiba). 
- Befogó nem lehet nagyobb vagy egyenlő, mint az átfogó. 
- Az eredmények SQLite adatbázisba kerülnek mentésre. 
- A mentett számítások lekérdezhetők egy külön ablakban. 
- Kilépés gomb biztosítja a program bezárását.
 

2. MODULOK

  A program egyetlen fájlban található:

-   pitagorasz_VSzK.py Tartalmazza a teljes logikát, grafikus
    kezelőfelületet, adatbázis-kezelést és számítási műveleteket.


3. OSZTÁLYOK

  Class: App_VSzK 
  Feladata: - A grafikus felület inicializálása 
         - Eseménykezelés -
    Adatbázis-műveletek (mentés, lekérés) 
      - Pitagorasz számítási logika meghívása



4. FÜGGVÉNYEK

   init_db() Létrehozza az SQLite adatbázist és a szükséges táblát.

   create_widgets() Felépíti a grafikus felületet (input mezők, gombok).

   pitagorasz_VSzK() Ellenőrzi a bemenetet, elvégzi a Pitagorasz-számítást,
   kezeli a hibákat, majd elmenti az eredményt az adatbázisba.

   save_to_db(a, b, c, calculated_side) Elmenti a kiszámolt adatokat SQLite
   adatbázisba.

   clear_fields() Törli a beviteli mezők értékeit.

   show_records() Megnyit egy új ablakot és listázza az adatbázis
   tartalmát.

   exit_app() Bezárja az adatbázis-kapcsolatot, majd kilépteti az
   alkalmazást.


  
5. HASZNÁLT KÖNYVTÁRAK
  
   tkinter – GUI felület sqlite3 – Beépített SQLite adatbáziskezelő math –
   Négyzetgyök számításhoz messagebox – Hiba- és üzenetablakok
