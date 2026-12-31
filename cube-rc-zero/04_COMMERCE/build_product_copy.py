#!/usr/bin/env python3
"""Product page copy for the 29 products on kbachcube.com (snapshot 2026-12-27).
Writes PRODUCT_COPY.csv (one row per SKU, ready to paste or import) and PRODUCT_COPY.md (readable).
Copy states only what the product type and the site's own name/attributes support. No speed, age,
authenticity or warranty claims. Khmer is AI-written and follows the vocabulary already used on the site."""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
# sku: (descEn, descKh, goodForEn, goodForKh, notForEn, notForKh)
C = {
"KC-3-WARRIOR": (
 "A simple, light 3x3 with no magnets. It turns smoothly out of the box and costs little, so it is an easy first cube for learning the solve.",
 "គូប 3x3 ធម្មតា ស្រាល គ្មានមេដែក។ បង្វិលរលូនតាំងពីបើកប្រអប់ ហើយតម្លៃស្រួល ស័ក្តិសមជាគូបដំបូងសម្រាប់រៀនដោះ។",
 "First-time solvers, students, gifts, a spare cube for the bag.",
 "អ្នកទើបរៀន សិស្ស កាដូ ឬគូបបម្រុងដាក់ក្នុងកាបូប។",
 "Solvers who already time themselves and want a magnetic feel. Look at the RS3M V5 instead.",
 "អ្នកដែលចាប់ម៉ោងរួចហើយ ហើយចង់បានគូបមានមេដែក។ សូមមើល RS3M V5 វិញ។"),
"KC-3-MPRO": (
 "A magnetic 3x3 at a beginner price. The magnets help each layer settle into place at the end of a turn, which makes the cube feel more controlled while you learn.",
 "គូប 3x3 មានមេដែក ក្នុងតម្លៃកម្រិតចាប់ផ្ដើម។ មេដែកជួយឱ្យស្រទាប់នីមួយៗចូលទីតាំងពេលបង្វិលចប់ ធ្វើឱ្យគូបនឹង និងងាយបញ្ជាពេលកំពុងរៀន។",
 "Beginners who want to start with magnets, and anyone moving up from a basic cube.",
 "អ្នកចាប់ផ្ដើមដែលចង់ប្រើគូបមានមេដែកតាំងពីដំបូង ឬអ្នកចង់ប្ដូរពីគូបធម្មតា។",
 "Buyers on the tightest budget: the Warrior S teaches the same solve for less.",
 "អ្នកមានថវិកាតិចបំផុត៖ Warrior S រៀនដោះបានដូចគ្នា ក្នុងតម្លៃទាបជាង។"),
"KC-3-RS3M": (
 "A magnetic 3x3 from MoYu's RS3M V5 line, widely used as a step up from a first cube. Magnets give each turn a clear stop, and the tension can be adjusted to suit your hands.",
 "គូប 3x3 មានមេដែក ស៊េរី RS3M V5 របស់ MoYu ដែលគេនិយមប្រើបន្ទាប់ពីគូបដំបូង។ មេដែកធ្វើឱ្យការបង្វិលមានចំណុចឈប់ច្បាស់ ហើយអាចកែកម្រិតតឹង-ធូរតាមដៃបាន។",
 "Solvers who can finish the cube and now want to get quicker.",
 "អ្នកដែលដោះគូបចេញហើយ ហើយចង់ហាត់ឱ្យលឿនជាងមុន។",
 "Someone who has never solved a cube and only wants to try: a basic cube is enough to start.",
 "អ្នកមិនធ្លាប់ដោះសោះ ហើយគ្រាន់តែចង់សាក៖ គូបធម្មតាគ្រប់គ្រាន់សម្រាប់ចាប់ផ្ដើម។"),
"KC-3-RS3M-BALL": (
 "The RS3M V5 in its ball-core MagLev version. The ball core adds magnetic positioning at the centre, and MagLev replaces the springs with magnets for a lighter turn.",
 "RS3M V5 ជំនាន់ស្នូលបាល់ និង MagLev។ ស្នូលបាល់បន្ថែមមេដែកនៅកណ្ដាលជួយឱ្យស្រទាប់ចូលទីតាំង ហើយ MagLev ប្រើមេដែកជំនួសរ៉ឺស័រ ធ្វើឱ្យបង្វិលស្រាលជាង។",
 "Regular solvers who practise with a timer and want a lighter, more stable cube than the standard RS3M.",
 "អ្នកហាត់ជាប្រចាំដោយចាប់ម៉ោង ហើយចង់បានគូបស្រាល និងនឹងជាង RS3M ធម្មតា។",
 "Beginners: the standard RS3M V5 costs much less and the difference is hard to feel at first.",
 "អ្នកទើបរៀន៖ RS3M V5 ធម្មតាថោកជាងច្រើន ហើយដំបូងៗពិបាកដឹងពីភាពខុសគ្នា។"),
"KC-3-WRM": (
 "A 3x3 from MoYu's WeiLong WRM line, the brand's competition range. Built for fast, precise turning with adjustment options for experienced hands.",
 "គូប 3x3 ស៊េរី WeiLong WRM ដែលជាស៊េរីកម្រិតប្រកួតរបស់ MoYu។ រចនាសម្រាប់ការបង្វិលលឿន និងច្បាស់ ហើយអាចកែតម្រូវបានសម្រាប់អ្នកមានបទពិសោធន៍។",
 "Solvers who practise seriously and want a competition-level cube without the highest price.",
 "អ្នកហាត់យ៉ាងមុតមាំ ហើយចង់បានគូបកម្រិតប្រកួត ដោយមិនចាំបាច់ចំណាយថ្លៃបំផុត។",
 "First-time solvers. A competition cube will not solve it for you; start with a beginner model.",
 "អ្នកទើបរៀន។ គូបកម្រិតប្រកួតមិនដោះជំនួសអ្នកទេ សូមចាប់ផ្ដើមពីគូបកម្រិតចាប់ផ្ដើមសិន។"),
"KC-3-GAN": (
 "A GAN 3x3 with MagLev, where magnets take the place of springs for a light, quiet turn. GAN is one of the best-known names in competition cubes.",
 "គូប 3x3 របស់ GAN ប្រើ MagLev ដែលយកមេដែកមកជំនួសរ៉ឺស័រ ធ្វើឱ្យបង្វិលស្រាល និងស្ងាត់។ GAN ជាម៉ាកមួយដែលល្បីជាងគេក្នុងចំណោមគូបកម្រិតប្រកួត។",
 "Experienced solvers who know the feel they want, and collectors.",
 "អ្នកមានបទពិសោធន៍ដែលដឹងថាខ្លួនចូលចិត្តគូបបែបណា និងអ្នកសន្សំគូប។",
 "Beginners. Most will not notice what the extra money buys until they have practised for months.",
 "អ្នកទើបរៀន។ ភាគច្រើនមិនទាន់ដឹងពីអ្វីដែលតម្លៃបន្ថែមផ្ដល់ឱ្យ រហូតដល់ហាត់បានច្រើនខែ។"),
"KC-2-QIDI": (
 "A small, simple 2x2 with no magnets. Fewer pieces than a 3x3, and a low-cost way to try a second puzzle.",
 "គូប 2x2 តូច ធម្មតា គ្មានមេដែក។ មានគ្រាប់តិចជាង 3x3 ហើយជាវិធីចំណាយតិចដើម្បីសាកគូបប្រភេទទីពីរ។",
 "Younger learners with an adult's help, 3x3 solvers adding a second puzzle, pocket carry.",
 "ក្មេងៗដែលមានមនុស្សធំជួយ អ្នកដោះ 3x3 ដែលចង់បានគូបប្រភេទទីពីរ ឬដាក់ក្នុងហោប៉ៅ។",
 "Anyone expecting it to teach the 3x3: the 2x2 has no edge pieces, so the 3x3 still needs its own lessons.",
 "អ្នកគិតថាវានឹងបង្រៀនដោះ 3x3៖ 2x2 គ្មានគ្រាប់គែមទេ ដូច្នេះ 3x3 នៅតែត្រូវរៀនមេរៀនផ្សេង។"),
"KC-2-RS2M": (
 "A magnetic 2x2 from MoYu's RS line. Magnets keep the layers lined up, which matters on a 2x2 because solves are very short and every turn counts.",
 "គូប 2x2 មានមេដែក ស៊េរី RS របស់ MoYu។ មេដែកជួយឱ្យស្រទាប់ត្រង់ជួរ ដែលសំខាន់សម្រាប់ 2x2 ព្រោះការដោះខ្លីណាស់ ហើយការបង្វិលម្ដងៗសុទ្ធតែមានតម្លៃ។",
 "Solvers who time their 2x2 and want a steadier cube.",
 "អ្នកចាប់ម៉ោង 2x2 ហើយចង់បានគូបនឹងជាងមុន។",
 "Someone buying a 2x2 only to try it once: the QiDi S2 is enough.",
 "អ្នកទិញ 2x2 គ្រាន់តែចង់សាកលេង៖ QiDi S2 គ្រប់គ្រាន់ហើយ។"),
"KC-4-QIYUAN": (
 "A 4x4 with no magnets at an entry price. The 4x4 adds centre and edge pairing on top of what you know from the 3x3.",
 "គូប 4x4 គ្មានមេដែក ក្នុងតម្លៃកម្រិតចាប់ផ្ដើម។ 4x4 បន្ថែមការផ្គុំកណ្ដាល និងផ្គូគែម ពីលើអ្វីដែលអ្នកចេះពី 3x3។",
 "Anyone who can solve a 3x3 and wants the next challenge without spending much.",
 "អ្នកដែលដោះ 3x3 ចេញហើយ ហើយចង់សាកកម្រិតបន្ទាប់ដោយចំណាយតិច។",
 "People who cannot yet solve a 3x3. Learn that first; the 4x4 builds on it.",
 "អ្នកមិនទាន់ដោះ 3x3 ចេញ។ សូមរៀន 3x3 សិន ព្រោះ 4x4 បន្តពីនោះ។"),
"KC-4-RS4M": (
 "A magnetic 4x4 from MoYu's RS line. Magnets help the inner and outer layers line up, which cuts down on the lock-ups that make big cubes frustrating.",
 "គូប 4x4 មានមេដែក ស៊េរី RS របស់ MoYu។ មេដែកជួយឱ្យស្រទាប់ក្នុង និងក្រៅត្រង់ជួរ កាត់បន្ថយការគាំងដែលធ្វើឱ្យគូបធំពិបាកលេង។",
 "Solvers who practise 4x4 regularly and want it to feel stable.",
 "អ្នកហាត់ 4x4 ជាប្រចាំ ហើយចង់ឱ្យគូបនឹងល្អ។",
 "Someone trying a 4x4 for the first time on a small budget: the QiYuan S3 costs far less.",
 "អ្នកសាក 4x4 លើកដំបូង ហើយថវិកាតិច៖ QiYuan S3 ថោកជាងច្រើន។"),
"KC-5-QIZHENG": (
 "A 5x5 with no magnets at an entry price. It has fixed centres like a 3x3, so many people find it a natural step after the 4x4.",
 "គូប 5x5 គ្មានមេដែក ក្នុងតម្លៃកម្រិតចាប់ផ្ដើម។ វាមានកណ្ដាលថេរដូច 3x3 ដូច្នេះមនុស្សច្រើនយល់ថាវាជាជំហានបន្តដ៏សមពី 4x4។",
 "Solvers who have done the 4x4 and want a longer, calmer solve.",
 "អ្នកដោះ 4x4 ចេញហើយ ហើយចង់បានការដោះវែង និងស្ងប់ជាង។",
 "Anyone who has not solved a 3x3 yet.",
 "អ្នកមិនទាន់ដោះ 3x3 ចេញ។"),
"KC-5-MGC": (
 "A magnetic 5x5 from YJ's MGC line. Magnets hold the many layers in line, so the cube stays controlled through a long solve.",
 "គូប 5x5 មានមេដែក ស៊េរី MGC របស់ YJ។ មេដែកទប់ស្រទាប់ជាច្រើនឱ្យត្រង់ជួរ ធ្វើឱ្យគូបនឹងល្អពេញមួយការដោះដ៏វែង។",
 "Regular big-cube solvers who want a 5x5 they can time themselves on.",
 "អ្នកលេងគូបធំជាប្រចាំ ដែលចង់បាន 5x5 សម្រាប់ចាប់ម៉ោង។",
 "First 5x5 buyers who only want to learn the method: the QiZheng S2 does that for much less.",
 "អ្នកទិញ 5x5 លើកដំបូងដើម្បីរៀនក្បួន៖ QiZheng S2 ធ្វើបានដូចគ្នា ក្នុងតម្លៃទាបជាងច្រើន។"),
"KC-6-QIFAN": (
 "A 6x6 with no magnets. A long solve that uses the same ideas as the 4x4, with more pieces to pair.",
 "គូប 6x6 គ្មានមេដែក។ ការដោះវែង ប្រើគំនិតដូច 4x4 ប៉ុន្តែមានគ្រាប់ត្រូវផ្គូច្រើនជាង។",
 "Patient solvers who already handle the 4x4 and 5x5.",
 "អ្នកមានភាពអត់ធ្មត់ ដែលដោះ 4x4 និង 5x5 បានរួចហើយ។",
 "Beginners, and small hands: it is a large cube.",
 "អ្នកទើបរៀន និងអ្នកដៃតូច ព្រោះគូបនេះធំ។"),
"KC-7-QIXING": (
 "A 7x7 with no magnets, the largest cube we stock. A long, absorbing solve for people who enjoy the process more than the clock.",
 "គូប 7x7 គ្មានមេដែក ជាគូបធំបំផុតដែលយើងមាន។ ការដោះវែង និងជក់ចិត្ត សម្រាប់អ្នកដែលចូលចិត្តដំណើរការដោះ ជាងការប្រណាំងនឹងម៉ោង។",
 "Big-cube fans, collectors, a display piece that can actually be solved.",
 "អ្នកចូលចិត្តគូបធំ អ្នកសន្សំ ឬដាក់តាំងលម្អដែលដោះបានពិត។",
 "Beginners, and small hands.",
 "អ្នកទើបរៀន និងអ្នកដៃតូច។"),
"KC-P-QIMING": (
 "A Pyraminx: a pyramid-shaped puzzle with four faces. It has fewer pieces than a 3x3 and many people learn it in an afternoon.",
 "ពីរ៉ាមីត៖ ល្បែងរាងពីរ៉ាមីតមានបួនមុខ។ មានគ្រាប់តិចជាង 3x3 ហើយមនុស្សច្រើនរៀនចេះក្នុងរយៈពេលមួយរសៀល។",
 "A quick, friendly second puzzle; a gift for someone who already has a cube.",
 "ល្បែងទីពីរដែលរៀនបានលឿន ឬកាដូសម្រាប់អ្នកមានគូបរួចហើយ។",
 "Solvers who time their Pyraminx: the magnetic RS version is steadier.",
 "អ្នកចាប់ម៉ោងពីរ៉ាមីត៖ ជំនាន់មានមេដែក RS នឹងជាង។"),
"KC-P-RSM": (
 "A magnetic Pyraminx from MoYu's RS line. Magnets give each turn a clear stop so the tips and layers do not overshoot.",
 "ពីរ៉ាមីតមានមេដែក ស៊េរី RS របស់ MoYu។ មេដែកធ្វើឱ្យការបង្វិលមានចំណុចឈប់ច្បាស់ មិនឱ្យចុង និងស្រទាប់រំលងទីតាំង។",
 "Solvers who practise Pyraminx with a timer.",
 "អ្នកហាត់ពីរ៉ាមីតដោយចាប់ម៉ោង។",
 "Someone who only wants to try the shape: the QiMing S2 is enough.",
 "អ្នកគ្រាន់តែចង់សាករាងនេះ៖ QiMing S2 គ្រប់គ្រាន់ហើយ។"),
"KC-S-QICHENG": (
 "A Skewb: a cube that turns around its corners instead of its faces. Short solves and a very different feel from a 3x3.",
 "ស្គូប៖ គូបដែលបង្វិលជុំវិញជ្រុង មិនមែនបង្វិលតាមមុខទេ។ ការដោះខ្លី ហើយអារម្មណ៍ខុសពី 3x3 ខ្លាំង។",
 "Solvers who want something new that is quick to learn.",
 "អ្នកចង់សាកអ្វីថ្មីដែលរៀនបានលឿន។",
 "First-time buyers who want to learn the classic cube: start with a 3x3.",
 "អ្នកទិញលើកដំបូងដែលចង់រៀនគូបបុរាណ៖ សូមចាប់ផ្ដើមពី 3x3។"),
"KC-SQ1-QIFA": (
 "A Square-1: a puzzle that changes shape as you turn it. You first bring it back to a cube, then solve the colours.",
 "Square-1៖ ល្បែងដែលប្ដូររាងពេលបង្វិល។ ដំបូងត្រូវធ្វើឱ្យវាត្រឡប់ជារាងគូបវិញ រួចទើបដោះពណ៌។",
 "Solvers who already know several puzzles and want a real challenge.",
 "អ្នកចេះល្បែងច្រើនប្រភេទរួចហើយ ហើយចង់បានការប្រកួតប្រជែងពិតៗ។",
 "Beginners. It is one of the harder puzzles to learn.",
 "អ្នកទើបរៀន។ វាជាល្បែងមួយដែលពិបាករៀនជាងគេ។"),
"KC-M-QIHENG": (
 "A Megaminx: twelve faces, solved with ideas very close to the 3x3. It looks hard, but if you can solve a 3x3 you already know most of it.",
 "មេហ្គាមីង៖ មានដប់ពីរមុខ ដោះដោយប្រើគំនិតស្រដៀង 3x3 ខ្លាំង។ មើលទៅពិបាក ប៉ុន្តែបើអ្នកដោះ 3x3 ចេញ អ្នកចេះភាគច្រើនរួចហើយ។",
 "3x3 solvers who want a longer solve and an impressive-looking puzzle.",
 "អ្នកដោះ 3x3 ដែលចង់បានការដោះវែងជាង និងល្បែងដែលមើលទៅអស្ចារ្យ។",
 "Anyone who has not solved a 3x3 yet.",
 "អ្នកមិនទាន់ដោះ 3x3 ចេញ។"),
"KC-CLK-QIYI": (
 "A magnetic Clock: a two-sided puzzle of small dials that you turn until every clock points to twelve. No colours to match, just pins and wheels.",
 "Clock មានមេដែក៖ ល្បែងពីរមុខមាននាឡិកាតូចៗ ដែលត្រូវបង្វិលរហូតទាល់តែនាឡិកាទាំងអស់ចង្អុលលេខដប់ពីរ។ មិនមានពណ៌ត្រូវផ្គូទេ មានតែម្ជុល និងកង់។",
 "Solvers collecting every competition event, and people who like logic more than finger speed.",
 "អ្នកចង់លេងគ្រប់ប្រភេទប្រកួត និងអ្នកចូលចិត្តគិតជាងល្បឿនម្រាមដៃ។",
 "Someone looking for a cube: this is a different kind of puzzle.",
 "អ្នកកំពុងរកគូប៖ នេះជាល្បែងប្រភេទផ្សេង។"),
"KC-F-MIRROR": (
 "A Mirror Cube: one colour, with pieces of different sizes. It solves like a 3x3, but you match shapes instead of colours.",
 "គូបកញ្ចក់៖ មានពណ៌តែមួយ ប៉ុន្តែគ្រាប់មានទំហំខុសៗគ្នា។ ដោះដូច 3x3 ដែរ តែផ្គូរាងជំនួសឱ្យផ្គូពណ៌។",
 "3x3 solvers who want a twist on what they know; a good-looking desk piece.",
 "អ្នកដោះ 3x3 ដែលចង់បានអ្វីប្លែកពីអ្វីដែលខ្លួនចេះ ឬដាក់លម្អលើតុ។",
 "Anyone who has not learned the 3x3 yet: it is harder to learn on this.",
 "អ្នកមិនទាន់ចេះ 3x3៖ រៀនលើគូបនេះពិបាកជាង។"),
"KC-F-FISHER": (
 "A Fisher Cube: a 3x3 cut at an angle, so it loses its cube shape when scrambled. The solve is a 3x3 solve with a few surprises.",
 "គូប Fisher៖ ជា 3x3 ដែលកាត់ទ្រេត ដូច្នេះពេលលាយវាខូចរាងគូប។ ការដោះគឺដូច 3x3 ដែលមានចំណុចភ្ញាក់ផ្អើលខ្លះ។",
 "Confident 3x3 solvers who want a shape puzzle.",
 "អ្នកដោះ 3x3 ស្ទាត់ ដែលចង់សាកល្បែងប្ដូររាង។",
 "Beginners.",
 "អ្នកទើបរៀន។"),
"KC-F-IVY": (
 "An Ivy Cube: a leaf-patterned puzzle that turns on four corners. One of the easiest twisty puzzles to solve.",
 "គូប Ivy៖ ល្បែងមានរាងស្លឹកឈើ បង្វិលតាមជ្រុងបួន។ ជាល្បែងបង្វិលមួយដែលងាយដោះជាងគេ។",
 "A first puzzle for someone who finds the 3x3 intimidating; a small gift.",
 "ល្បែងដំបូងសម្រាប់អ្នកដែលខ្លាច 3x3 ឬកាដូតូចមួយ។",
 "Solvers looking for a challenge.",
 "អ្នកកំពុងរកការប្រកួតប្រជែង។"),
"KC-SET-4": (
 "Four QiYi puzzles in one box: a 2x2, a 3x3, a Pyraminx and a Skewb. A way to try four different solves for one price.",
 "ល្បែង QiYi បួនក្នុងប្រអប់តែមួយ៖ 2x2, 3x3, ពីរ៉ាមីត និងស្គូប។ ជាវិធីសាកការដោះបួនបែបក្នុងតម្លៃតែមួយ។",
 "Gifts, families, and beginners who want variety from day one.",
 "កាដូ គ្រួសារ និងអ្នកចាប់ផ្ដើមដែលចង់បានច្រើនបែបតាំងពីថ្ងៃដំបូង។",
 "Solvers who want one better cube rather than four basic ones.",
 "អ្នកចង់បានគូបល្អមួយ ជាជាងគូបធម្មតាបួន។"),
"KC-A-TIMER": (
 "A QiYi speed timer. Place both hands on the pads, lift to start, press down to stop. It gives you a fair time without reaching for a phone.",
 "នាឡិកាចាប់ម៉ោង QiYi។ ដាក់ដៃទាំងពីរលើបន្ទះ លើកដៃដើម្បីចាប់ផ្ដើម ហើយសង្កត់ចុះដើម្បីបញ្ឈប់។ ផ្ដល់ពេលត្រឹមត្រូវ ដោយមិនចាំបាច់ចុចទូរស័ព្ទ។",
 "Anyone who has started timing solves and wants consistent results.",
 "អ្នកចាប់ផ្ដើមចាប់ម៉ោង ហើយចង់បានលទ្ធផលទៀងទាត់។",
 "Beginners still learning the solve: the free timer on this website is enough for now.",
 "អ្នកកំពុងរៀនដោះ៖ នាឡិកាឥតគិតថ្លៃលើវេបសាយនេះគ្រប់គ្រាន់សិនហើយ។"),
"KC-A-MAT": (
 "A 30×25 cm cube mat. It gives the cube a soft place to land, keeps it clean and cuts table noise.",
 "កម្រាលគូប ទំហំ 30×25 សម។ ធ្វើឱ្យគូបធ្លាក់លើផ្ទៃទន់ រក្សាគូបឱ្យស្អាត និងកាត់បន្ថយសំឡេងលើតុ។",
 "Anyone who practises at a desk, especially with a timer.",
 "អ្នកហាត់លើតុ ជាពិសេសពេលប្រើនាឡិកាចាប់ម៉ោង។",
 "Casual solvers who only cube in their hands.",
 "អ្នកលេងកម្សាន្តដែលកាន់គូបតែក្នុងដៃ។"),
"KC-A-LUBE": (
 "A 5 ml bottle of cube lubricant. A small amount on the inside pieces makes a dry or rough cube turn smoothly again. Start with one or two drops; too much makes a cube feel worse.",
 "ប្រេងរំអិលគូប ដប ៥ មល។ ដាក់តិចតួចលើគ្រាប់ខាងក្នុង ធ្វើឱ្យគូបដែលស្ងួត ឬរដុប បង្វិលរលូនឡើងវិញ។ ចាប់ផ្ដើមតែមួយ ឬពីរតំណក់ ព្រោះដាក់ច្រើនពេកធ្វើឱ្យគូបកាន់តែមិនល្អ។",
 "Anyone whose cube has started to feel dry, gritty or noisy.",
 "អ្នកដែលគូបចាប់ផ្ដើមស្ងួត រដុប ឬលាន់សំឡេង។",
 "A brand-new cube: most turn well out of the box. Keep away from small children; not for eating.",
 "គូបថ្មី៖ ភាគច្រើនបង្វិលល្អតាំងពីបើកប្រអប់។ ទុកឱ្យឆ្ងាយពីកុមារតូច មិនមែនសម្រាប់បរិភោគ។"),
"KC-A-BAG": (
 "A soft bag for carrying one cube. It keeps dust and scratches off when the cube rides in a school bag or pocket.",
 "ថង់ទន់សម្រាប់ដាក់គូបមួយ។ ការពារធូលី និងស្នាមឆ្កូត ពេលដាក់គូបក្នុងកាបូបសាលា ឬហោប៉ៅ។",
 "Students and anyone who carries a cube every day.",
 "សិស្ស និងអ្នកយកគូបតាមខ្លួនរាល់ថ្ងៃ។",
 "Big cubes: check the size with us first.",
 "គូបធំ៖ សូមសួរទំហំពីយើងជាមុន។"),
"KC-A-STAND": (
 "A small stand that holds a cube on one corner for display on a desk or shelf.",
 "ជើងទម្រតូចសម្រាប់ដាក់គូបឈរលើជ្រុងមួយ តាំងលម្អលើតុ ឬធ្នើ។",
 "Showing off a favourite cube; a small add-on to a gift.",
 "តាំងបង្ហាញគូបដែលអ្នកចូលចិត្ត ឬបន្ថែមលើកាដូ។",
 "Non-cube shapes such as the Pyraminx or Megaminx.",
 "ល្បែងមិនមែនរាងគូប ដូចជាពីរ៉ាមីត ឬមេហ្គាមីង។"),
}

cat = {r["SKU"]: r for r in csv.DictReader(open(os.path.join(HERE, "KBACH_CUBE_CATALOGUE_2026-12-27.csv"), encoding="utf-8"))}
missing = sorted(set(cat) - set(C)); extra = sorted(set(C) - set(cat))
assert not missing and not extra, (missing, extra)

cols = ["SKU", "Name_EN", "Name_KH", "Price_USD", "Desc_EN", "Desc_KH", "Good_For_EN", "Good_For_KH", "Not_For_EN", "Not_For_KH", "In_The_Box (founder to confirm from stock)"]
order = sorted(cat, key=lambda s: (cat[s]["Dept"], float(cat[s]["Price_USD"])))
with open(os.path.join(HERE, "PRODUCT_COPY.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh, quoting=csv.QUOTE_ALL); w.writerow(cols)
    for s in order:
        w.writerow([s, cat[s]["Name_EN"], cat[s]["Name_KH"], cat[s]["Price_USD"], *C[s], ""])

md = ["# Product page copy: 29 products on kbachcube.com", "",
      "Status: DRAFT for founder review. Not published; putting it on the live site is approval A-005.",
      "Each product has a description, who it is good for, and who should look elsewhere, in English and Khmer. The Khmer follows the words already used on the site (គូប, មេដែក, ពីរ៉ាមីត, ស្គូប, កម្រាល). It is AI-written: read each line aloud and fix anything that sounds unnatural.",
      "Nothing here claims a cube makes you faster, is suitable for a given age, is authorised, or carries a warranty. What is in each box is left blank because I have not seen the stock.", ""]
dept_names = {"C3": "3x3 cubes", "C2": "2x2 cubes", "BIG": "Big cubes 4x4 to 7x7", "WCA": "Pyraminx, Skewb, Megaminx and others", "FUN": "Shape puzzles", "ACC": "Timers, mats, lubricant", "SET": "Starter sets and gifts"}
last = None
for s in order:
    d = cat[s]["Dept"]
    if d != last:
        md += [f"## {dept_names.get(d, d)}", ""]; last = d
    e, k, ge, gk, ne, nk = C[s]
    md += [f"### {cat[s]['Name_EN']} · {cat[s]['Name_KH']} ({s}, ${float(cat[s]['Price_USD']):.2f})", "",
           f"EN: {e}", "", f"Good for: {ge}", "", f"Look elsewhere if: {ne}", "",
           f"KH: {k}", "", f"ស័ក្តិសមសម្រាប់៖ {gk}", "", f"មិនសូវសមសម្រាប់៖ {nk}", ""]
open(os.path.join(HERE, "PRODUCT_COPY.md"), "w", encoding="utf-8").write("\n".join(md))
import statistics
print(len(order), "products; EN desc words median", statistics.median(len(C[s][0].split()) for s in order),
      "max", max(len(C[s][0].split()) for s in order))
