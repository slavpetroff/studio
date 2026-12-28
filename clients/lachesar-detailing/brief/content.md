# Lachesar Detailing — what the site says

CLASS: SOURCE · Last updated: 2026-12-28

The one home of every public word of this client. A look copies from here.
The client has no live site. Every word below is ours and temporary until
the client checks it (part 8).

## 1. The business

- Name: Lachesar Detailing.
- What it is: a car detailing studio.
- City: Pernik, Bulgaria.
- People: not given yet.
- Phone, address, working hours, social links: not given yet. The site shows a marked blank, never an invented number.

## 2. The pages of the live site

There is no live site. Nothing was read.

## 3. The prices and the numbers

No price is given. Every service shows «по запитване» / «on request».
No count (cars done, years, reviews) is shown: none was given.

## 4. The links

- Main button: «Запази час» / «Book a visit». It leads to the contact part. The form sends nothing yet, and the page says so.
- Menu: Начало, Услуги, Контакт / Home, Services, Contact.
- Language switch: БГ / EN.

## 5. The photos

No photo from the client yet. Every picture on the site is generated and temporary. Each is replaced when the client gives his own.

| File | What it shows | Used in |
|---|---|---|
| `site/shared/photos/gen/svc-wash.webp` | a hand wash with foam | every look, the wash service |
| `site/shared/photos/gen/svc-interior.webp` | a seat wiped with a cloth | every look, the interior service |
| `site/shared/photos/gen/svc-polish.webp` | a polisher on a bonnet | every look, the polishing service |
| `site/shared/photos/gen/svc-ceramic.webp` | water beads on a coated bonnet | every look, the ceramic service |
| `site/shared/photos/gen/svc-ppf.webp` | clear film laid on a wing | every look, the film service |
| `site/shared/photos/gen/svc-tint.webp` | tint film fitted on a window | every look, the tinting service |
| `site/shared/photos/gen/about-studio.webp` | a studio with a dark car and a detailer seen from behind | every look, who we are or how a visit goes |
| `site/1-noir/img/hero.webp`, `band.webp` | a black car in low light | look 1 |
| `site/2-garage/img/car.webp`, `wide.webp` | a black saloon cut out; a teal coupe in daylight | look 2 |
| `site/3-exhibit/img/car.webp`, `detail.webp` | a blue classic saloon on a pale floor; a hand wiping a blue bonnet | look 3 |

Added with the rebuild from the references: look 1 `studio-tall`, `closing`, `handover`; look 2 `about-polish`, `about-handover`; look 3 `hero` (the blue saloon with its doors open), `hand`, `owner`, `wet`. All in `site/<look>/img/`.

The prompts are kept in `originals/<look>/prompts.json` (not in git).

## 6. The positioning

- For whom: a car owner in Pernik and near it who wants the car to look new and stay so.
- The first screen must say: what the studio does, where it is, and one button to book.
- Tone: calm, exact, to one person. No hype.

## 7. The job of each page

- Home: say what the studio does and send the visitor to book or to the services.
- Services: show each service, what it includes and for whom it is, and send the visitor to book.
- Later, after the pick: contact, gallery, and what the client asks for.

### The services (the usual set, no prices)

| Service (BG) | Service (EN) | What it includes |
|---|---|---|
| Външно измиване и деконтаминация | Exterior wash and decontamination | Hand wash, wheels, removal of tar and iron |
| Вътрешно почистване | Interior detailing | Vacuum, seats, plastics, glass |
| Полиране и корекция на лака | Polishing and paint correction | Removal of swirls and light scratches |
| Керамично покритие | Ceramic coating | Long protection and gloss for the paint |
| Защитно фолио (PPF) | Paint protection film | Clear film on the parts that take stone hits |
| Затъмняване на стъкла | Window tinting | Film on the glass |

## 8. What is ours

Everything in this file but the name and the city: the list of services, each line of text, the tone, both languages. The client checks each before the site stands in his name.

## 9. The texts, in both languages

Every look copies its words from this part. The Bulgarian text is the first; the English one is our translation. A look may cut a line for space; it never adds a claim.

### First screen

| Part | BG | EN |
|---|---|---|
| Label | Детайлинг студио · Перник | Detailing studio · Pernik |
| Headline | Колата ти, отново като нова. | Your car, like new again. |
| Line under it | Почистване, полиране и защита на лака. Работим на ръка, кола по кола. | Cleaning, polishing and paint protection. We work by hand, one car at a time. |
| Main button | Запази час | Book a visit |
| Second link | Виж услугите | See the services |

### Menu

| BG | EN |
|---|---|
| Начало | Home |
| Услуги | Services |
| Контакт | Contact |

### Who we are

| Part | BG | EN |
|---|---|---|
| Heading | Работим бавно и внимателно. | We work slowly and with care. |
| Text | Преди да докоснем колата, я оглеждаме. Казваме ти какво ще направим и какво не може да се оправи. После работим по ред: измиване, корекция, защита. | Before we touch the car, we inspect it. We tell you what we will do and what cannot be fixed. Then we work in order: wash, correction, protection. |
| Fact 1 | Оглед преди работа | Inspection before work |
| Fact 2 | Работа на ръка | Work by hand |
| Fact 3 | Ясна оферта преди старт | A clear quote before we start |
| Fact 4 | Съвети за поддръжка при предаване | Care advice at handover |

### The services

Heading: «Шест услуги, една грижа.» / «Six services, one standard of care.»
Price line for each: «Цена: по запитване» / «Price: on request».

| # | BG name | EN name | BG line | EN line | BG includes | EN includes |
|---|---|---|---|---|---|---|
| 01 | Външно измиване и деконтаминация | Exterior wash and decontamination | Чиста основа преди всяка друга работа. | A clean base before any other work. | Ръчно измиване; джанти и арки; премахване на катран и метални частици | Hand wash; wheels and arches; removal of tar and iron particles |
| 02 | Вътрешно почистване | Interior detailing | Салонът, почистен до шевовете. | The cabin, cleaned down to the seams. | Прахосмукачка; седалки и тапицерия; пластмаси и стъкла | Vacuum; seats and upholstery; plastics and glass |
| 03 | Полиране и корекция на лака | Polishing and paint correction | Маха холограмите и леките драскотини. | It removes swirls and light scratches. | Оглед на лака; корекция на етапи; финално полиране | Paint inspection; correction in stages; final polish |
| 04 | Керамично покритие | Ceramic coating | Дълга защита и дълбок блясък. | Long protection and deep gloss. | Подготовка на лака; нанасяне на покритието; съвети за поддръжка | Paint preparation; application of the coating; care advice |
| 05 | Защитно фолио (PPF) | Paint protection film (PPF) | Прозрачно фолио там, където удрят камъчета. | Clear film where the stones hit. | Предна броня и капак; прагове и огледала; по желание цяла кола | Front bumper and bonnet; sills and mirrors; the whole car on request |
| 06 | Затъмняване на стъкла | Window tinting | По-малко жега и повече спокойствие в колата. | Less heat and more privacy in the car. | Избор на фолио; чист монтаж; обяснение за първите дни | Choice of film; clean fitting; advice for the first days |

### How a visit goes

Heading: «Как минава едно посещение.» / «How a visit goes.»

| # | BG step | EN step | BG text | EN text |
|---|---|---|---|---|
| 1 | Запитване | Request | Пишеш ни каква е колата и какво искаш. | You tell us the car and what you want. |
| 2 | Оглед | Inspection | Гледаме лака и салона на място и даваме оферта. | We look at the paint and the cabin on site and give a quote. |
| 3 | Работа | Work | Работим по договореното. Ако открием нещо, ти се обаждаме, преди да продължим. | We do the agreed work. If we find something, we call you before we go on. |
| 4 | Предаване | Handover | Показваме ти резултата и как да го пазиш. | We show you the result and how to keep it. |

### Contact and booking

| Part | BG | EN |
|---|---|---|
| Heading | Запази час за оглед. | Book an inspection. |
| Line | Остави име и телефон. Ще ти се обадим, за да уговорим ден. | Leave your name and phone. We will call you to set a day. |
| Field: name | Име | Name |
| Field: phone | Телефон | Phone |
| Field: car | Кола (марка и модел) | Car (make and model) |
| Field: service | Услуга | Service |
| Field: message | Съобщение | Message |
| Button | Изпрати запитване | Send the request |
| Demo note | Формата още не изпраща нищо. Това е демо. | This form does not send anything yet. This is a demo. |
| Phone | Телефон: предстои | Phone: to be added |
| Address | Адрес: Перник, точният адрес предстои | Address: Pernik, the exact address to be added |
| Hours | Работно време: предстои | Working hours: to be added |
| Footer | © Lachesar Detailing, Перник | © Lachesar Detailing, Pernik |
| Picture note | Снимките са временни и генерирани. | The pictures are temporary and generated. |

## 10. Sample content for sections the references show

The references show sections the client has no content for yet. The section and its layout stay. Its content is a sample from us and the page says so. The client replaces it or the section goes, by his word. No price is shown: the price line stays «по запитване».

Sample mark, shown once in each such section: «Примерно съдържание» / «Sample content».

### Numbers (taken from the positioning, not invented)

| Number | BG | EN |
|---|---|---|
| 6 | услуги | services |
| 4 | стъпки до предаване | steps to handover |
| 1 | кола наведнъж | car at a time |
| 100% | работа на ръка | work by hand |

### Three packages (no prices)

Heading: «Избери ниво на грижа.» / «Choose your level of care.» Price line: «Цена: по запитване» / «Price: on request». Button: «Запази» / «Book».

| # | BG name | EN name | BG line | EN line | BG includes | EN includes |
|---|---|---|---|---|---|---|
| 1 | Основен | Essential | Чиста кола отвън и отвътре. | A clean car outside and inside. | Външно измиване и деконтаминация; джанти и арки; вътрешно почистване; стъкла | Exterior wash and decontamination; wheels and arches; interior detailing; glass |
| 2 | Блясък | Gloss | Основен и полиран лак. | Essential and polished paint. | Всичко от Основен; оглед на лака; едностъпково или двустъпково полиране; защитен слой | Everything in Essential; paint inspection; one- or two-stage polishing; a protective layer |
| 3 | Защита | Protection | Блясък и дълга защита. | Gloss and long protection. | Всичко от Блясък; керамично покритие; защитно фолио по избор; съвети за поддръжка | Everything in Gloss; ceramic coating; protection film on request; care advice |

### Before and after (three cases)

Heading: «Виж разликата на светло.» / «See the difference in the light.» Labels: «Преди» / «Before», «След» / «After».

| # | BG | EN |
|---|---|---|
| 1 | Тъмен лак с холограми — полиране | Dark paint with swirls — polishing |
| 2 | Нова кола — керамично покритие | A new car — ceramic coating |
| 3 | Преден капак — защитно фолио | A bonnet — protection film |

### Reviews (samples, marked)

| # | BG | EN | Signed |
|---|---|---|---|
| 1 | „Показаха ми лака преди и след. Никой друг не го беше правил.“ | "They showed me the paint before and after. Nobody else had done that." | Примерен клиент · седан / Sample client · saloon |
| 2 | „Казаха ми какво може и какво не може да се оправи. Точно така стана.“ | "They told me what can and what cannot be fixed. It went exactly so." | Примерен клиент · джип / Sample client · SUV |
| 3 | „Колата изглежда по-добре, отколкото когато я купих.“ | "The car looks better than the day I bought it." | Примерен клиент · купе / Sample client · coupe |

Heading where the reference has one: «Какво казват хората.» / «What people say.»

### Notes (three, to be written)

Heading: «Бележки от студиото.» / «Notes from the studio.» Under each: «Статията предстои» / «The article is to come».

| # | BG | EN | Label |
|---|---|---|---|
| 1 | Какво пази керамичното покритие и какво не | What a ceramic coating protects and what it does not | Покрития / Coatings |
| 2 | Кога една кола има нужда от полиране | When a car needs polishing | Лак / Paint |
| 3 | Как да миеш колата между две посещения | How to wash the car between two visits | Поддръжка / Care |

### Short booking row (where the reference has a one-line form)

| Part | BG | EN |
|---|---|---|
| Heading | Остави телефон. Ще ти се обадим. | Leave your phone. We will call you. |
| Field | Телефон | Phone |
| Button | Запази час | Book a visit |

### Small lines

| Where | BG | EN |
|---|---|---|
| Closing band | Твоята кола. Нашето студио. Един час за оглед. | Your car. Our studio. One visit to inspect. |
| Welcome line | Добре дошъл в Lachesar Detailing! | Welcome to Lachesar Detailing! |
| Result heading | Колата ти може да изглежда така. | Your car can look like this. |
| Result label | Виж резултата | See the result |
| Card on the first screen | Върни блясъка. Пази го. | Bring the gloss back. Keep it. |
| Why us heading | Детайлът не е екстра. Той е стандартът ни. | Detail is not an extra. It is our standard. |
| Why us line | Грижа за най-малките детайли. | Care for the smallest details. |
| Closing heading | Готов ли си да се погрижим за колата ти? | Ready for us to care for your car? |
| Footer line | Детайлинг студио в Перник. Почистване, полиране и защита на лака. | A detailing studio in Pernik. Cleaning, polishing and paint protection. |
| Social | Instagram: предстои · Facebook: предстои | Instagram: to be added · Facebook: to be added |
| Full list link | Всички услуги | All services |
| More | Виж повече | See more |
