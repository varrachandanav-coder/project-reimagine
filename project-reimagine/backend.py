# backend.py

import sqlite3
from sqlite3 import Error

class Backend:
    def __init__(self, db_file):
        """Initialize the backend with the database file."""
        self.connection = self.create_connection(db_file)

    def create_connection(self, db_file):
        """Create a database connection to the SQLite database."""
        conn = None
        try:
            conn = sqlite3.connect(db_file)
            return conn
        except Error as e:
            print(e)
        return conn

    def close_connection(self):
        """Close the database connection."""
        if self.connection:
            self.connection.close()

    def save_redesign_plan(self, user_input, redesign_plan):
        """Save the user's input and the generated redesign plan to the database."""
        sql = '''INSERT INTO redesign_plans(user_input, redesign_plan)
                 VALUES(?, ?)'''
        cur = self.connection.cursor()
        cur.execute(sql, (user_input, redesign_plan))
        self.connection.commit()
        return cur.lastrowid

    def get_redesign_plans(self):
        """Retrieve all redesign plans from the database."""
        cur = self.connection.cursor()
        cur.execute("SELECT * FROM redesign_plans")
        rows = cur.fetchall()
        return rows

    def create_table(self):
        """Create the redesign_plans table if it doesn't exist."""
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS redesign_plans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_input TEXT NOT NULL,
            redesign_plan TEXT NOT NULL
        );"""
        try:
            c = self.connection.cursor()
            c.execute(create_table_sql)
        except Error as e:
            print(e)
def generate_redesign_plan(room_photo, budget, design_theme):
    furniture = int(budget * 0.40)
    paint = int(budget * 0.30)
    lighting = int(budget * 0.20)
    extra = int(budget * 0.10)
    furniture_low = int(furniture * 0.60)
    furniture_high = int(furniture * 0.40)

    plan = f"""
# 🏠 COMPLETE HOME REDESIGN MASTER PLAN - {design_theme.upper()} THEME
**Total Budget: ${budget} | Style: {design_theme} | Estimated Time: 7-10 Days | Pages: 10+ Pages Detailed Guide**

> Ee document ni print chesukoni, shopping ki velletappudu ventha pattukellandi. Step by step anni follow aithe mee room 100% maripothundi.

---

## TABLE OF CONTENTS
1. Room Vision & Goal
2. Colour Palette Full Details
3. Budget Master Plan
4. Step 1 - Declutter & Cleaning (Day 1)
5. Step 2 - Repair & Preparation (Day 1)
6. Step 3 - Paint & Walls Full Guide (Day 2-3)
7. Step 4 - Flooring Ideas
8. Step 5 - Furniture - Full Buying Guide (Day 4)
9. Step 6 - Furniture Arrangement - 5 Layouts
10. Step 7 - Lighting - Full Plan (Day 5)
11. Step 8 - Curtains & Windows
12. Step 9 - Bed / Sofa Styling
13. Step 10 - Storage Ideas - Space Saving
14. Step 11 - Wall Decor & Art
15. Step 12 - Plants & Natural Decor
16. Step 13 - Rug, Cushions & Soft Furnishing
17. Step 14 - Study / Work Corner Setup
18. Step 15 - TV & Entertainment Corner
19. Step 16 - Smart & Budget Hacks
20. Step 17 - Full Shopping List with Prices
21. Step 18 - Day Wise Timeline 10 Days
22. Step 19 - Common Mistakes & Solutions
23. Step 20 - Maintenance - 1 Year Plan
24. Step 21 - Before / After Checklist
25. Final Words & Next Action

---

## 1. ROOM VISION & GOAL
Ee room ni {design_theme} theme lo redesign chesthunam. Manam 3 goals pettukundam.
Goal 1: Room chudataniki peddaga, neat ga, clean ga kanipinchali.
Goal 2: Prathi roju use cheyadaniki comfortable ga undali.
Goal 3: Budget ${budget} datakunda, anni panulu avvali.

{design_theme} theme ante enti? Ante simple design, ekkuva items lekunda, clean lines, light colours, konni accent items tho rich look. Ee theme lo room eppudu trendy ga untundi, bore kottadu. 5 years tharuvatha kuda ee look old avadu.

Meeru ee plan ni bedroom ki, living room ki, study room ki, rented house ki, own house ki - daniki aina vadukovachu. Photo lekapoyina ee plan work avuthundi, endhukante anni general rules tho rasam.

Mee room size chinna aithe - furniture thakkuva pettandi. Room size pedda aithe - furniture konchem ekkuva pettandi, kani madhyalo space mathram vadilandi.

## 2. COLOUR PALETTE - FULL DETAILS
**Main Wall Colour:** Off-White, Light Beige, Light Grey - Ee 3 lo okati select chesukondi.
**Accent Wall Colour:** Dark Green, Navy Blue, Terracotta, Charcoal Grey - Ee 4 lo okati.
**Ceiling Colour:** Pure White - Eppudu white ne veyandi.
**Furniture Colour:** Natural Wood, Walnut Brown, Black, White.
**Curtain Colour:** Main wall colour kante konchem dark shade.
**Cushion Colours:** 1 Plain White, 1 Accent Colour, 1 Printed.

**Colour Combination Examples:**
Example 1: Off-White Walls + Dark Green Accent Wall + Wooden Furniture = Natural rich look.
Example 2: Light Grey Walls + Navy Blue Accent Wall + White Furniture = Modern clean look.
Example 3: Light Beige Walls + Terracotta Accent Wall + Black Furniture = Warm premium look.

**Colour Selection Tips:**
Shop ki vellinappudu paint shade card lo chusi select cheyandi, phone lo chusina colour ki real lo theda untundi. Chinna sample paint koni wall meedha oka chinna patch vesi chudandi, 1 roju aagandi, nachithe appudu full paint veyandi. Dark colour anni walls ki veyakandi, okka wall ki matrame veyandi.

## 3. BUDGET MASTER PLAN
Total Budget ${budget} ni ila divide chesam. Ee breakup ni strict ga follow avvandi.

| Category | Percentage | Amount | Details |
| --- | --- | --- | --- |
| Furniture | 40% | ${furniture} | Sofa/Bed, Table, Storage |
| Paint & Walls | 30% | ${paint} | Primer, Paint, Brushes, Putty |
| Lighting | 20% | ${lighting} | Main Light, Wall Light, Lamp |
| Decor & Extra | 10% | ${extra} | Curtains, Cushions, Plants, Art |
| **Total** | **100%** | **${budget}** |  |

**Budget Save Cheyadam Ela?**
Paint ni local shop lo konandi, brand kanna quality chudandi. Furniture ni second-hand lo kuda chudochu, polish cheyiste kotha laaga avuthundi. Decor items ni online sale lo konandi. Plants ni nursery lo konandi, online kanna cheap ga vasthayi. Ee 4 chotla save cheste meeku oka ${int(budget*0.10)} varaku miguluthundi, danitho oka manchi mirror leda rug konukovachu.

## 4. STEP 1 - DECLUTTER & CLEANING (Day 1 Morning)
Ee step chala important, chala mandhi skip chestharu, kani idey base.
Step 1.1: Room lo unna anni items bayataki teeyandi. Bed meedha, table meedha em undakudadu.
Step 1.2: 3 boxes pettandi - Box 1: Keep - Roju vadedi, Box 2: Donate / Sell - 6 months nunchi vadaleni, Box 3: Throw - Viragipoyina, panicheyani items.
Step 1.3: Cupboard, drawers anni khali chesi, vadani battalu, papers anni teeseyandi.
Step 1.4: Floor ni chimala tho, phenyl tho 2 sarlu thudavandi.
Step 1.5: Fan, windows, switch boards ni wet cloth tho thudavandi.
Step 1.6: Room lo smell potaniki 1 roju windows open ga unchandi, oka lemon piece pettandi.
Result: Room khali ayyaka meeku actual space entho telusthundi, appudu furniture size correct ga decide cheyochu.

## 5. STEP 2 - REPAIR & PREPARATION (Day 1 Evening)
Step 2.1: Walls lo cracks unte putty tho fill cheyandi, 4 hours aaranivvandi.
Step 2.2: Switch boards loose unte tight cheyandi, wires bayataki unte tape veyandi.
Step 2.3: Door hinges ki oil veyandi, sound raakunda.
Step 2.4: Window ki jaali lekapothe veyinchandi, dhomalu rakunda.
Step 2.5: Floor tiles pagilipothe, oka temporary mat veyandi, full flooring ki budget saripodhu kabatti.
Step 2.6: Measurement teesukondi - Room length, width, height, window size, door size anni oka paper meedha rasukondi. Furniture konetappudu ee paper pattukellandi.
Tip: Repair ki ekkuva budget pettakandi, maximum ${int(budget*0.05)} lone aipovali.

## 6. STEP 3 - PAINT & WALLS FULL GUIDE (Day 2-3) - Budget ${paint}
Step 3.1: Mundu painter ni pilavandi leda meeru veskunte inka save avuthundi. Meeru vesthe YouTube lo 1 video chusi veyandi, chala easy.
Step 3.2: Primer - Motham walls ki 1 coat primer veyandi. Primer valla paint ekkuva rojulu untundi, colour kuda baaga vasthundi.
Step 3.3: Main Paint - 3 walls ki Off-White / Light colour 2 coats veyandi. 1st coat aarina tharuvatha 4 hours aagi 2nd coat veyandi.
Step 3.4: Accent Wall - Bed / TV venaka unna wall ni select chesukoni dark colour 2 coats veyandi. Ee wall meedha TV pettina, photo frames pettina chala baguntundi.
Step 3.5: Ceiling - Pure white 1 coat veyandi. Ceiling ki colour veyakandi.
Step 3.6: Doors & Windows Frame - Wooden colour leda white colour veyandi, kottha laaga kanipisthayi.
Step 3.7: Paint aarina tharuvatha 1 roju room ni open ga unchandi, smell povali.
Shopping: Primer 2 litres, Main Paint 5 litres, Accent Paint 2 litres, Roller 1, Brushes 2, Masking Tape 1, Putty 1 kg.
Mistakes: Paint veyetappudu floor meedha paper veyandi, leda paint paduthundi. Fan on chesi paint veyakandi, dust antukuntundi.

## 7. STEP 4 - FLOORING IDEAS - LOW BUDGET
Full flooring marchadaniki budget saripodhu, kabatti ee tricks vadandi.
Idea 1: Oka pedda rug / carpet veyandi - Room motham kotha laaga kanipisthundi.
Idea 2: Vinyl floor stickers - Cheap ga vasthayi, peel chesi stick cheyochu.
Idea 3: Floor ni red oxide leda polish tho clean cheyandi.
Idea 4: Bed / Sofa kindha mat veyandi, floor kanipinchakunda.
Floor colour ki rug colour contrast ga undali. Ex: Brown floor ki beige rug, Grey floor ki blue rug.

## 8. STEP 5 - FURNITURE FULL BUYING GUIDE (Day 4) - Budget ${furniture}
**Main Furniture List:**
1. Sofa / Bed - Budget ${furniture_low} - Simple design, storage unte inka manchidi. Colour: Grey, Beige, Brown lo okati.
2. Centre Table / Study Table - Budget ${furniture_high} - Wooden, foldable, round corners unte pillalu unna illalo safe.
3. Storage - Cupboard leda 2 Storage Boxes - Battalu, books anni dachukovachu.
4. Side Table - Bed pakkana oka chinna table - Lamp, phone pettukovachu.
5. Chair - Oka comfortable chair - Study ki, kurchodaniki.

**Konetappudu 7 Rules:**
Rule 1: Size measure chesi konandi, shop lo peddaga kanipinchina furniture intlo peddaga anipisthundi.
Rule 2: Multi-use furniture konandi - Storage bed, sofa-cum-bed, foldable table.
Rule 3: Heavy carving unna furniture vaddu, clean cheyadam kastam.
Rule 4: Local shop lo price compare chesi konandi, online lo 3 shops lo price chudandi.
Rule 5: Wooden furniture aithe termite proof adigi konandi.
Rule 6: Second-hand furniture aithe polish cheyinchandi, kotha laaga avuthundi.
Rule 7: Bill theesukondi, warranty adagandi.

## 9. STEP 6 - FURNITURE ARRANGEMENT - 5 LAYOUTS
Layout 1 - Small Bedroom: Bed ni corner lo, cupboard ni opposite wall ki, study table ni window pakkana.
Layout 2 - Living Room: Sofa ni accent wall ki aanukoni, TV ni opposite wall ki, centre table madhyalo.
Layout 3 - Study Room: Table ni window pakkana light kosam, bookshelf ni wall ki, chair ni table mundhu.
Layout 4 - Rented Room: Anni furniture ni walls ki aanukoni pettandi, madhyalo pedda khali space undali.
Layout 5 - Family Room: Sofa ni L-shape lo, rug madhyalo, plants corners lo.
**Golden Rule:** Nadavadaniki minimum 3 feet space undali. Door open cheyagane furniture addam raakudadu. Window ki furniture addam pettakandi, light block avuthundi.

## 10. STEP 7 - LIGHTING FULL PLAN (Day 5) - Budget ${lighting}
Lighting 3 layers lo undali.
Layer 1 - Main Light: Ceiling ki oka pedda warm white LED panel - Room motham veluguthundi.
Layer 2 - Task Light: Study table meedha table lamp, bed pakkana reading lamp - Chaduvukodaniki, paniki.
Layer 3 - Mood Light: Accent wall daggara LED strip, leda oka fairy lights - Night time lo room chala beautiful ga untundi.
**Bulb Selection:** Warm White 3000K - Room ki warm feeling kosam. White Light 6000K - Study table kosam matrame.
**Tips:** Lights anni okesari veyakandi, dimmer unte brightness thagginchukovachu. Mirror mundu light pedithe room inka bright ga untundi.

## 11. STEP 8 - CURTAINS & WINDOWS
Curtains ni floor varaku pettandi, window kante konchem peddaga. Short curtains valla room height thakkuva kanipisthundi.
Colour: Main wall colour ki matching, leda accent colour lo. Printed curtains kanna plain curtains {design_theme} theme ki baguntayi.
Curtain Rod: Black leda golden rod - Chinna detail kani look peddaga marusthundi.
Day Time: Curtains pakkana jaripi natural light rani vandi. Night Time: Curtains vesi privacy maintain cheyandi.
Budget Tip: Readymade curtains online lo cheap ga vasthayi, tailor ki kuttinchadam kanna cheap.

## 12. STEP 9 - BED / SOFA STYLING
Bed Styling: White bedsheets veyandi, meedha 1 accent colour bed runner veyandi. 2 sleeping pillows + 2 cushions pettandi. Bed ni roju morning ne sari cheyandi.
Sofa Styling: Sofa meedha 3 cushions - 2 plain, 1 printed. Oka light blanket / throw ni sofa meedha veyandi, winter lo use avuthundi, look kuda baguntundi.
Bedsheet Change: Vaaram ki 2 sarlu bedsheets marchandi, room eppudu fresh ga untundi.

## 13. STEP 10 - STORAGE IDEAS - SPACE SAVING
Idea 1: Bed kindha storage boxes - Season battalu, extra items dachukovachu.
Idea 2: Wall Shelves - Books, plants, decor items ki wall shelves pettandi, floor space save avuthundi.
Idea 3: Behind Door Hooks - Bags, caps, towels ki hooks.
Idea 4: Boxes with Labels - Prathi box meedha label veyandi, vetakadam easy.
Idea 5: Vertical Storage - Cupboard paina varaku pettandi, horizontal ga kakunda vertical ga alochinchandi.
Rule: Prathi item ki oka fixed place undali, place leni item ni intlo pettakandi.

## 14. STEP 11 - WALL DECOR & ART
Accent wall meedha em pettandi? 3 options.
Option 1: 1 Pedda Frame - Family photo leda nature photo - 24x36 size.
Option 2: 3 Chinna Frames - Oke line lo 3 frames - Clean look.
Option 3: Wall Clock + 2 Frames - Clock kuda use avuthundi, decor kuda.
Migilina walls ki em vaddu, khali ga unchandi, room spacious ga untundi.
Photo Frames Colour: Black frames anni photos ki suit avuthayi. Golden frames aithe premium look vasthundi.
DIY Idea: Mee pillalu vesina drawings ni frame chesi pettandi, chala special ga untundi, kharchu kuda undadu.

## 15. STEP 12 - PLANTS & NATURAL DECOR
Plants valla room ki life vasthundi, air kuda clean avuthundi.
Best Indoor Plants: Money Plant - Water lo kuda peruguthundi, Snake Plant - Neellu ekkuva avasaram ledu, Aloe Vera - Skin ki kuda use, Peace Lily - Puvvulu vasthayi.
Plants Ekkada Pettandi? 1 plant window pakkana, 1 plant corner lo, 1 chinna plant study table meedha.
Pots: White / Terracotta pots - {design_theme} theme ki perfect. Plastic pots vaddu, cheap ga kanipisthayi.
Care: Vaaram ki 1 sari neellu chalu, ekkuva neellu posthe plants pothayi. 15 days ki okasari aakulu thudavandi.

## 16. STEP 13 - RUG, CUSHIONS & SOFT FURNISHING
Rug: Centre lo oka rug veyandi, size - Sofa / Bed kante konchem chinna size. Colour - Beige, Grey, leda accent colour. Rug valla room ki cosy feeling vasthundi, kallaki kuda soft ga untundi.
Cushions: 4 cushions konandi - 2 plain, 1 printed, 1 accent colour. Cushion covers ni 6 months ki okasari marchandi, room kotha laaga anipisthundi.
Throws: Oka light blanket ni sofa meedha veyandi.
Bedsheets: White + Light colour bedsheets 2 sets konandi, marchi marchi vadandi.

## 17. STEP 14 - STUDY / WORK CORNER SETUP
Table ni window pakkana pettandi, natural light lo chaduvukunte kallu noppi raadu.
Table meedha em undali? Lamp, 1 plant, books matrame. Ekkuva items pettakandi, distraction avuthundi.
Wall meedha oka board pettandi - Timetable, important notes antinchukovachu.
Chair comfortable ga undali, 2 hours kurchunna noppi raakudadu.
Cable Management: Wires anni oka box lo leda tape tho wall ki stick cheyandi, messy ga kanipinchakudadu.

## 18. STEP 15 - TV & ENTERTAINMENT CORNER
TV ni accent wall meedha pettandi, eye level lo undali, meda noppi raakunda.
TV kindha oka chinna unit pettandi - Remote, set-top box, books pettukovachu.
TV pakkana 1 plant, 1 frame pettandi, corner complete avuthundi.
Speaker unte corner lo pettandi, sound baaga vasthundi.
Tip: TV chuse distance - TV size ki 6 times distance lo sofa pettandi, kallaki manchidi.

## 19. STEP 16 - SMART & BUDGET HACKS - MONEY SAVE
Hack 1: Paint meeru veste painter charge ${int(budget*0.10)} save avuthundi.
Hack 2: Furniture ni festival sale lo konandi, 30% varaku discount vasthundi.
Hack 3: Old furniture ki paint vesi, kotha handles vesi reuse cheyandi.
Hack 4: Decor items ni DIY cheyandi - Old bottles ki paint vesi flower vase cheyandi.
Hack 5: Curtains ni old bedsheets tho kuttinchandi, kotha laaga untundi.
Hack 6: Friends tho exchange cheyandi - Meeku vadani item vallaki, vallaki vadani item meeku.
Ee hacks tho meeku minimum ${int(budget*0.15)} save avuthundi.

## 20. STEP 17 - FULL SHOPPING LIST WITH PRICES
| No | Item | Qty | Estimated Price |
| --- | --- | --- | --- |
| 1 | Primer + Paint + Brushes | 1 Set | ${paint} |
| 2 | Main Furniture - Sofa/Bed | 1 | ${furniture_low} |
| 3 | Table + Chair | 1 Set | ${furniture_high} |
| 4 | Main LED Light | 1 | ${int(lighting*0.40)} |
| 5 | Wall Lamp + Table Lamp | 2 | ${int(lighting*0.60)} |
| 6 | Curtains | 2 | ${int(extra*0.30)} |
| 7 | Cushions + Rug | 4+1 | ${int(extra*0.30)} |
| 8 | Plants + Pots | 3 | ${int(extra*0.20)} |
| 9 | Wall Art / Frames | 3 | ${int(extra*0.20)} |
| **Total** |  |  | **${budget}** |

**Shopping Tips:** List pattukoni vellandi, list lo leni item konakandi. 3 shops lo price adigi konandi. Bill theesukondi.

## 21. STEP 18 - DAY WISE TIMELINE - 10 DAYS
Day 1: Declutter + Cleaning + Repair
Day 2: Primer + 1st Coat Paint
Day 3: 2nd Coat Paint + Accent Wall
Day 4: Furniture Shopping
Day 5: Furniture Arrange
Day 6: Lighting Fitting
Day 7: Curtains + Rug + Cushions
Day 8: Plants + Wall Art + Decor
Day 9: Study Corner + TV Corner Setup
Day 10: Final Cleaning + Photos + Friends ni pilichi chupinchandi

## 22. STEP 19 - COMMON MISTAKES & SOLUTIONS
Mistake 1: Budget lekunda shopping - Solution: Ee list pattukellandi.
Mistake 2: Size measure cheyakunda konadam - Solution: Measurement paper pattukellandi.
Mistake 3: Dark colour anni walls ki - Solution: Okka wall ki matrame.
Mistake 4: Ekkuva furniture - Solution: Less is more, 5 items chalu.
Mistake 5: Lighting marchipovadam - Solution: 3 layers lighting compulsory.
Mistake 6: Plants ki ekkuva neellu - Solution: Vaaram ki 1 sari chalu.
Mistake 7: Okkasari motham konadam - Solution: Step by step konandi, nachakapothe marchukovachu.
Mistake 8: Copy cheyadam - Solution: Pinterest lo chusina photo ni copy kakunda, mee taste ki adjust cheyandi.

## 23. STEP 20 - MAINTENANCE - 1 YEAR PLAN
Roju: Bed sari cheyadam, 10 mins arrange.
Vaaram: Dusting, plants ki neellu, bedsheets marchadam.
Nelaki: Curtains wash, cushion covers wash, deep cleaning.
3 Nelalaki: Furniture polish check, paint touch-up ekkada aina poyinda chudandi.
6 Nelalaki: Cushion covers marchandi, oka kotha plant konandi.
1 Year ki: Room ni malli oka sari ee plan tho review cheyandi, em marchalo chudandi.
Ee maintenance follow aithe room eppudu kotha laaga untundi, malli redesign cheyalsina avasaram undadu.

## 24. STEP 21 - BEFORE / AFTER CHECKLIST
Before Photo teesukunnara? Yes / No
After Photo teesukunnara? Yes / No
Budget lo ayyinda? Yes / No
Room spacious ga anipisthunda? Yes / No
Lighting bagunda? Yes / No
Friends ki nachinda? Yes / No
Ee checklist lo anni Yes aithe mee redesign 100% success.

## 25. FINAL WORDS & NEXT ACTION
Ee plan motham chadivara? Ippudu action teesukondi.
Step 1: Ippude oka paper teesukoni mee room measurement rasukondi.
Step 2: Repu paint shop ki velli colour samples chudandi.
Step 3: Ee plan ni print chesukoni fridge meedha antinchandi, prathi roju chusthu untaru.
Mee room redesign ayyaka, before / after photos teesi friends ki chupinchandi. Vallu kuda meeku ilanti plan adugutharu.
**Gurthu Pettukondi:** Manchi room ante costly room kadu, neat ga, love tho arrange chesina room. Mee ${budget} budget lo kuda chala manchi room cheyochu. All the best!
"""
    return plan