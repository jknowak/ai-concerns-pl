# What Polish internet users say and ask about AI

Corpus: **17413** AI-relevant Polish texts, of which **9015** (52%) fall into **36** clusters; the rest is HDBSCAN noise (too idiosyncratic to group).

## 1. Charts

![Topic shares of themed AI texts](charts/topics.png)

![Topic mix by platform](charts/platforms.png)

![All themes by size](charts/themes.png)

![Themes driven by a single thread](charts/concentration.png)

## 2. Ranked themes

Ranked by size. **Eng. rank** = rank when each text counts `1 + ln(1 + likes)`. **1 thread** = share of the cluster coming from its single biggest source video / Reddit post / Bluesky thread (high → one piece of content may be driving the theme). **Coh.** = model-judged coherence 1–5.

| # | Theme (EN / PL) | Type | Topic | Size | % corpus | Eng. rank | Sources | 1 thread | Coh. | Example quote |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **Loose cynical quips about AI**<br>Luźne, cyniczne riposty o AI | joke_cynicism | other | 1504 | 8.6% | 1 | youtube=715; reddit=641; bluesky=148 | 7% | 1 | „Zesra się a nie wykosi xd” |
| 2 | **ChatGPT in daily life: useful but unreliable**<br>ChatGPT na co dzień: przydatny, ale zawodny | objection | everyday_use | 1130 | 6.5% | 2 | bluesky=628; reddit=332; youtube=170 | 6% | 2 | „Chat gpt (i inne LLM jak gemini czy copilot) potrafi sie mylic albo wrecz zmyslac rzeczy - ostatnio byla glosna sytuacja ze zmyslal zrodla. Dlatego trzeba byc …” |
| 3 | **Poland's place in the AI race**<br>Polska w wyścigu AI: duma i sceptycyzm | joke_cynicism | regulation_politics | 582 | 3.3% | 3 | bluesky=243; youtube=177; reddit=162 | 8% | 2 | „Polska przegrała wszystko co mogła, wygoniła swoimi dotacjami dla kolegów królika, układani przy budowania u datacenter i podatkami młodych do Amerykańskich ko…” |
| 4 | **AI job loss will collapse consumer demand**<br>Masowe bezrobocie przez AI załamie gospodarkę popytu | fear | jobs_economy | 508 | 2.9% | 4 | youtube=278; reddit=223; bluesky=7 | 9% | 4 | „Hmm, myśle że jak upadną prace biurkowe które de facto są napewno bardzo wysokim % miejsc pracy w rozwinietych krajach, to czeka nas swiatowy kryzys a nie że "…” |
| 5 | **Will AI take our jobs?**<br>Czy AI zabierze nam pracę? | fear | jobs_economy | 413 | 2.4% | 5 | reddit=219; youtube=138; bluesky=56 | 8% | 4 | „Bardzo nie lubię tego cytatu o tym, że pracę zabiorą Ci programisci używający AI. Dlaczego? Bo to nie chodzi o to, że pracownicy co nie ogarniają w nowe techno…” |
| 6 | **Wordplay: artificial intelligence, natural stupidity**<br>Gry słowne: sztuczna inteligencja, naturalna głupota | joke_cynicism | capabilities_hype | 411 | 2.4% | 8 | bluesky=283; youtube=88; reddit=40 | 4% | 3 | „Niby sztuczna inteligencja a wyszła naturalna głupota” |
| 7 | **AI vs. graphic artists and real art**<br>AI a praca grafików i wartość sztuki | argument_for | creativity_art | 367 | 2.1% | 7 | reddit=313; youtube=38; bluesky=16 | 10% | 4 | „W dużej mierze owszem. Kolega niżej już super wyjaśnił, ale dopowiem swoimi słowami. Jakość pracy dobrego grafika nadal jest wyższa niż narzędzi AI, ale AI i t…” |
| 8 | **AI as atomic bomb: inevitable human doom**<br>AI jak bomba atomowa: nieuchronna zagłada ludzkości | fear | ai_safety_xrisk | 338 | 1.9% | 11 | youtube=255; bluesky=43; reddit=40 | 16% | 4 | „Za co by się człowiek nie wziął to finalnie potencjał tego wykorzysta przeciwko drugiemu człowiekowi. Te modele AI i pogoń za doskonaleniem ich jest jak kiedyś…” |
| 9 | **Dead internet: bots and AI slop**<br>Teoria martwego internetu: boty i AI slop | fear | misinformation_deepfakes | 325 | 1.9% | 6 | reddit=215; bluesky=81; youtube=29 | 8% | 4 | „Nie patrzysz jak umiera twarzoksiążka, a patrzysz jak umiera cały internet. Zalew botów w takich miejscach jak facebook jest łatwo widoczny, przez to, że nie m…” |
| 10 | **AI-generated music: quality and reception**<br>Muzyka generowana przez AI: jakość i odbiór | objection | creativity_art | 272 | 1.6% | 10 | reddit=223; bluesky=26; youtube=23 | 22% | 4 | „I tak będziesz się uczyć tego AI, więc tak, zacznij teraz a nie później. A co do muzyki to się dobrze słucha tych AI utworów, ale przynajmniej mnie męczy ich s…” |
| 11 | **AI in medicine: better than doctors or risky?**<br>AI w medycynie: lepsze od lekarzy czy ryzyko? | argument_for | health | 260 | 1.5% | 13 | reddit=159; youtube=65; bluesky=36 | 29% | 4 | „Sorry, ale porady lekarskie są obarczone większym ryzykiem błędu, np. w zestawianiu leków, niż porady AI. Takie marudzenie, jakby ludzie byli nieomylni, a tymc…” |
| 12 | **AI in programming: replacement or changed role?**<br>AI w programowaniu: zastąpi czy tylko zmieni pracę? | argument_for | jobs_economy | 254 | 1.5% | 12 | reddit=196; youtube=54; bluesky=4 | 21% | 4 | „Przykro mi ale nie wiesz o czym mówisz. Jestem programistom z 15 letnim doświadczenia, pracowałem dla dużych firm technologicznych i mam dostęp do najnowszych …” |
| 13 | **Irritation with AI-generated advertising**<br>Irytacja reklamami generowanymi przez AI | objection | creativity_art | 246 | 1.4% | 9 | reddit=232; youtube=9; bluesky=5 | 21% | 4 | „Jak płachta na byka dla mnie, gdy słyszę w radio reklamę AI to notuję w głowie, żeby unikać danej firmy. Nie kupuję od firm, które sprzedają produkty z opakowa…” |
| 14 | **Spotting AI-generated content and slop**<br>Rozpoznawanie treści AI i „AI slop” | joke_cynicism | misinformation_deepfakes | 223 | 1.3% | 14 | reddit=116; youtube=75; bluesky=32 | 4% | 2 | „Nie, no widać że to AI” |
| 15 | **Will AI robots replace physical labour?**<br>Roboty z AI zastąpią pracę fizyczną? | question | jobs_economy | 206 | 1.2% | 16 | youtube=106; reddit=87; bluesky=13 | 8% | 3 | „Ostatnio gdzieś przeczytałem o humanoidalnych robotach Tesli które mają zostać wyposażone w jakaś tam wersję ai, mają być zdolne do wykonywania podstawowych pr…” |
| 16 | **LLMs are just statistical next-token predictors**<br>LLM to tylko statystyczny przewidywacz tokenów | argument_for | capabilities_hype | 182 | 1.0% | 15 | reddit=146; youtube=28; bluesky=8 | 18% | 3 | „Robi błędy, nawet najbardziej banalne. LLM potrafi być jednocześnie geniuszem i idiotą. Może rozwiązać skomplikowane zadania i w tym samym czasie wyłożyć się n…” |
| 17 | **AI slop flooding games and Steam**<br>AI slop w grach i zalew Steama | objection | creativity_art | 149 | 0.9% | 17 | reddit=130; youtube=13; bluesky=6 | 36% | 3 | „AI nie jest problemem. AI slop już tak. Sam właśnie buduję grę za pomocą AI i patrząc na jakieś AI dev suby to jest tam mega dużo slopu. 90% to reskiny Tower D…” |
| 18 | **Technological progress: inevitable boon or harm**<br>Postęp technologiczny: nieunikniony dobrodziejstwo czy zagr… | argument_for | other | 122 | 0.7% | 22 | youtube=67; reddit=50; bluesky=5 | 9% | 2 | „Tak samo ludzie biadolili gdy pojawiły się maszyny parowe i elektryczność. Zamiast biadolić, trzeba myśleć jak optymalnie wykorzystać tę szansę, bo świat na na…” |
| 19 | **Translators displaced by machine translation**<br>Tłumacze tracą pracę przez tłumaczenia maszynowe | objection | jobs_economy | 121 | 0.7% | 18 | reddit=95; youtube=18; bluesky=8 | 12% | 4 | „Przecież AI już zastępuje. Graficy, różni tekściarze. Tłumacze też, jakoś rzadziej się o tym mówi, ale przeciętny tłumacz też zaliczył ogromny spadek jakości ż…” |
| 20 | **Can you tell AI-written text apart**<br>Czy da się wyczuć tekst napisany przez AI | argument_for | misinformation_deepfakes | 121 | 0.7% | 19 | reddit=73; youtube=35; bluesky=13 | 21% | 3 | „Nie rozpoznasz każdego tekstu wyprodukowanego przez AI, ale całą masę da się rozwiązać, szczególnie jeśli pracowałeś z chatemgpt na potrzeby generowania tekstó…” |
| 21 | **Who is really an AI expert?**<br>Kto naprawdę jest ekspertem od AI? | objection | capabilities_hype | 119 | 0.7% | 20 | youtube=93; reddit=15; bluesky=11 | 23% | 4 | „Eh, przestańcie już stawić Dragana jako autorytet w tej dziedzinie. Bez dwóch zdań, jest on ekspertem z fizyki, ale jeśli chodzi o informatykę i AI to zwyczajn…” |
| 22 | **AI replacing Google search: better or hallucinating?**<br>AI zamiast Google: lepsze wyszukiwanie czy halucynacje? | argument_for | everyday_use | 114 | 0.7% | 21 | reddit=68; bluesky=31; youtube=15 | 9% | 3 | „Ja nie wiem czy to Google tak zgłupiało, czy AI podniosło ostatnio poprzeczkę znacznie wyżej w wyszukiwaniu informacji? Częstotliwość bzdur w popularnej wyszuk…” |
| 23 | **Can AI be conscious?**<br>Czy AI może mieć świadomość? | question | capabilities_hype | 111 | 0.6% | 27 | youtube=71; reddit=27; bluesky=13 | 16% | 4 | „Sam sobie trochę przeczysz. Piszesz, że nie wiadomo czym świadomość jest, a chwilę później twierdzisz, że w AI nie może się zamanifestować. I jeszcze jedno: ws…” |
| 24 | **AI hardware: RAM/GPU prices, NPUs, local models**<br>Sprzęt pod AI: drożejący RAM, GPU i NPU | objection | big_tech_power | 103 | 0.6% | 24 | reddit=82; youtube=11; bluesky=10 | 16% | 3 | „Tutaj na X-Komie, ale na całym świecie ceny RAM rosną, ponieważ Open-AI i pozostałe firmy wykupują chore ilości pamięci. Jeden z trzech największych producentó…” |
| 25 | **AI costs: cheap replacement or subsidised bubble?**<br>Koszty AI: tanie zastępstwo czy dotowana bańka? | argument_for | jobs_economy | 99 | 0.6% | 25 | reddit=69; youtube=28; bluesky=2 | 10% | 3 | „O kosztach korzystania z modeli w praktyce. Jeśli ktokolwiek wierzy, że można mieć model klasy aktualnego GPT czy Gemini, generować miliony tokenów w tempie se…” |
| 26 | **AI is just a tool – needs skill and verification**<br>AI to tylko narzędzie – trzeba umieć i weryfikować | argument_for | jobs_economy | 96 | 0.6% | 26 | reddit=57; youtube=29; bluesky=10 | 8% | 4 | „Jako narzedzie sprawdza się poprawnie, ale zawsze trzeba pamiętać że to tylko narzędzie, z którego trzeba nauczyć się korzystać. Ktoś, kto liczy, że AI zrobi z…” |
| 27 | **AI training as copyright theft**<br>Trening AI jako kradzież praw autorskich | objection | creativity_art | 88 | 0.5% | 23 | reddit=65; youtube=15; bluesky=8 | 24% | 5 | „Parę pozwów o prawa autorskie by się przydało, bo imo nie powinno być legalne branie autorstwa za "dzieła" generatywnego AI. I to z dwóch powodów: nie ty stwor…” |
| 28 | **OpenAI as unprofitable hype bubble**<br>OpenAI: nierentowny balon, hype i PR | objection | big_tech_power | 75 | 0.4% | 28 | reddit=32; youtube=26; bluesky=17 | 11% | 3 | „OpenAI jak sama nazwa wskazuje nie jest otwarty. Bardzo logiczne, prawda? Firma powstala aby opracowywac otwarte modele AI jako fundacja non-profit, ale w 2023…” |
| 29 | **Kids, AI companions and failing parents**<br>Dzieci, AI i zawodzący rodzice | argument_for | health | 70 | 0.4% | 29 | youtube=49; reddit=17; bluesky=4 | 50% | 4 | „Myślę, że ludzie patrzący na to z tej perspektywy (poniekąd zdrowej i sensownej) są kompletnie odklejeni od realiów, w jakich żyją wspomniane dzieciaki. Ten ws…” |
| 30 | **Others don't understand what AI really is**<br>Inni nie rozumieją, czym naprawdę jest AI | argument_for | capabilities_hype | 66 | 0.4% | 32 | reddit=32; youtube=31; bluesky=3 | 5% | 3 | „problemem jest to, że ludzie nie rozumieją jak działa AI i myślą, za ono „wymyśla“ i jest samoświadome” |
| 31 | **EU AI Act vs European competitiveness**<br>Regulacje UE (AI Act) a konkurencyjność Europy | objection | regulation_politics | 63 | 0.4% | 30 | reddit=43; youtube=12; bluesky=8 | 38% | 4 | „Kapital intelektualny to mamy, i to nawet w kraju. Finansowy gorzej, ale byloby do ogarnięcia... Gdyby EU nie miala pierdolca na punkcie zostania, jak to się l…” |
| 32 | **AI in phones, assistants and hotline bots**<br>AI w telefonach, asystenci i boty na infoliniach | objection | everyday_use | 60 | 0.3% | 35 | reddit=30; bluesky=21; youtube=9 | 20% | 2 | „Nawet sobie nie wyobrażasz jak mnie denerwują te boty AI na infoliniach. Jakiś czas temu też musiałem spędzić 15 minut na infolinii firmy kurierskiej kombinują…” |
| 33 | **AI as next evolutionary stage replacing humans**<br>AI jako kolejny etap ewolucji, ludzie wyparci | argument_for | ai_safety_xrisk | 59 | 0.3% | 36 | youtube=56; reddit=3 | 20% | 4 | „Moje przemyślenie jest takie, że człowiek to tylko jedno z ogniw łańcucha ewolucji, które przeminie tak jak przeminęli neandertalczycy, denisowianie, czy inne …” |
| 34 | **AI-written books and the literary market**<br>AI a pisanie książek i rynek literacki | objection | creativity_art | 58 | 0.3% | 33 | reddit=39; youtube=17; bluesky=2 | 28% | 3 | „tylko ta książka "napisana w weekend" nie będzie zbyt lotną powieścią a zlepkiem syfu wyplutego przez ai.” |
| 35 | **AI, bots and political manipulation in democracy**<br>AI, boty i manipulacja polityczna w demokracji | fear | misinformation_deepfakes | 50 | 0.3% | 31 | reddit=30; youtube=10; bluesky=10 | 10% | 3 | „​ zobaczymy za kilka lat. Już teraz ludzie czerpią wiedzę o świecie czytając artykuły napisane przez AI z komentarzami pisanymi przez boty. Setki komentarzy po…” |
| 36 | **AI investment bubble and its bursting**<br>Bańka inwestycyjna AI i jej pęknięcie | argument_for | capabilities_hype | 50 | 0.3% | 34 | reddit=34; youtube=14; bluesky=2 | 12% | 5 | „Krypto, NFT, latające samochody, AI - kiedyś były opaski doktora Levine’a, wirujące mopy, wkładki oczyszczające z toksyn i telefony Hujer P5. Wszystko to miało…” |

## 3. Questions to answer, by theme

All 36 themes by size. Questions are inferred ("what would this person need to hear?"), not quoted. ⚠️ marks AI-safety / x-risk.

### 1. Loose cynical quips about AI — *Luźne, cyniczne riposty o AI*
A grab-bag of short, mostly flippant or cynical reply-comments about AI — dismissing fears, mocking hype and slop, joking about deepfakes — with only scattered serious worry.  
`joke_cynicism` · `other` · 1504 texts (8.6%) · engagement rank 1 · sources: youtube=715; reddit=641; bluesky=148 · 7% from one thread · coherence 1/5

- **Czy obawy przed AI to tylko hype i bańka, czy jest w nich coś realnego?** — Are fears about AI just hype and a bubble, or is there something real to them? `capabilities_hype`
- **Czy ktoś może mnie wrobić fałszywym nagraniem AI i jak się przed tym bronić?** — Can someone frame me with a fake AI video, and how can I defend myself? `misinformation_deepfakes`
- ⚠️ **Czy poważne incydenty z AI to tylko pojedyncze wpadki, czy coś, czym naprawdę warto się przejmować?** — Are serious AI incidents just occasional glitches, or something genuinely worth worrying about? `ai_safety_xrisk`

<details><summary>Representative quotes</summary>

> Zesra się a nie wykosi xd ([link](https://www.reddit.com/r/Polska/comments/1wa0y4a/_/p8ewihs/))

> Bzdury… Będą jakieś „incydenty” i tyle (co jakiś czas odwala jakiś numer i tyle). Rozluźnić pośladki! ([link](https://www.youtube.com/watch?v=r_I6bfxtmLg&lc=UgziQ-p49cjZqAfiCf94AaABAg))

> Paaanie szkoda gadać, szkoda szczempic ryja. Poki bańka nie pęknie i hype nie minie to wszyscy mamy prz.... ([link](https://www.reddit.com/r/Polska/comments/1pxopom/_/nwcmq62/))

> ​ ty pierwszy będziesz skazany. Paragraf się znajdzie. Np. za wysadzenie Pałacu Kultury. To nic, że pałac będzie stał jak stoi, ale będzie filmik w necie, że twój awatar go wysadził i na tej podstawie posiedzisz dziesięć latek 😆 ([link](https://www.youtube.com/watch?v=V4VREmXMYDU&lc=UgzNaDuzQXxekQtvYGd4AaABAg.AP489aJADV7AP7vXjNXTYF))

</details>

### 2. ChatGPT in daily life: useful but unreliable — *ChatGPT na co dzień: przydatny, ale zawodny*
Commenters treat ChatGPT as a mundane everyday tool — handy for quick answers, coding help or even emotional support — while mocking its hallucinations, generic output, sycophancy and the flood of AI-generated content online.  
`objection` · `everyday_use` · 1130 texts (6.5%) · engagement rank 2 · sources: bluesky=628; reddit=332; youtube=170 · 6% from one thread · coherence 2/5

- **Dlaczego ChatGPT zmyśla fakty i źródła i jak sprawdzić, czy jego odpowiedzi są prawdziwe?** — Why does ChatGPT make up facts and sources, and how can I check whether its answers are true? `capabilities_hype`
- **Czy rozmawianie z ChatGPT jak z terapeutą jest bezpieczne, skoro potrafi tylko przytakiwać?** — Is it safe to talk to ChatGPT like a therapist when it tends to just agree with you? `health`
- **Jak odróżnić posty i odpowiedzi napisane przez AI od tych pisanych przez ludzi?** — How can I tell AI-written posts and answers apart from human-written ones? `misinformation_deepfakes`

<details><summary>Representative quotes</summary>

> Chat gpt (i inne LLM jak gemini czy copilot) potrafi sie mylic albo wrecz zmyslac rzeczy - ostatnio byla glosna sytuacja ze zmyslal zrodla. Dlatego trzeba byc piorunsko ostroznym przy "powaznych" sprawach. Ale tak jak ty czesto go uzywam. Pracuje w it i praktycznie codziennie go podpytuje. "Jak cos zrobic" - masz w 30s zamiast kopac sie z malo.porywajaca dokumentacja. "Cos nie dziala" - podpowie jak zrobic troubleshooting a ogromna zaleta jest, ze umie w tym celu przeszukac caly internet, a nie… ([link](https://www.reddit.com/r/Polska/comments/1ot7yah/_/no2obz8/))

> Chat GPT jest jak student który nie nauczył się na ustny ale coś tam wie i próbuje oszukać prowadzącego. Na pierwszy rzut oka odpowiedź jest dostateczna i 90% użytkowników to wystarczy. Tylko jak jeszcze raz zobaczę oby już nigdy pisma w postępowaniu cywilnym napisanego przez model to pojadę do ich serwerowni i dokonam takich czynów o jakich nie śniło się ustawodawcy ([link](https://www.reddit.com/r/Polska/comments/1eljxuk/_/lgtwp46/))

> Tak, chatgpt to language model, nie ma świadomości, nie "myśli". Widzi słowa napisane przez użytkownika (prompt) i wybiera te które są najbardziej prawdopodobne w odpowiedzi, tworząc zdanie. Pewnego razu, o ile do tego czasu AI się bardziej nie rozwinie, krótko mówiąc, wypierdolisz się na tym. Szczególnie w tak poważnych sprawach jak odpowiedź na pozew. Prawdę mówiąc naprawiając rzecz w swoim komputerze, chatgpt może Ci powiedzieć coś co zupełnie rozwali Ci kompa. [[link] ([link](https://www.reddit.com/r/Polska/comments/1ot7yah/_/no2r98q/))

> Z ChatGPT jest jak z innymi narzędziami. Jak korzystasz z niego bezrefleksyjnie to może być bardzo szkodliwy. Są ludzie, którzy wykorzysta go do utrwalania się w swoich "pomylonych" pomysłach. Są całe filmiki jak przedstawiają botowi swoje przemyślenia typu: "Ziemia jest płaska, a ja mam astralną duszę mogącą to potwierdzić", a chat ich w tym utwierdza, bo tylko przytakuje. Są też przypadki gdy ChatGPT namawiał, lub opisywał najbardziej skuteczne sposoby na samobójstwo. ([link](https://www.reddit.com/r/Polska/comments/1ot7yah/_/no2ogts/))

</details>

### 3. Poland's place in the AI race — *Polska w wyścigu AI: duma i sceptycyzm*
Commenters mostly debate Poland's position in AI with a mix of national pride in Polish models (Bielik, PLLuM) and cynical scepticism that the state is lagging, wasting money, or producing empty PR, though the sample also includes loosely related Polish-context AI mentions.  
`joke_cynicism` · `regulation_politics` · 582 texts (3.3%) · engagement rank 3 · sources: bluesky=243; youtube=177; reddit=162 · 8% from one thread · coherence 2/5

- **Czy Polska ma realne szanse w wyścigu AI, czy własne modele jak Bielik i PLLuM to strata pieniędzy?** — Does Poland have a real chance in the AI race, or are domestic models like Bielik and PLLuM a waste of money? `regulation_politics`
- **Po co Polsce własna sztuczna inteligencja, skoro USA i Chiny zawsze będą lepsze?** — Why does Poland need its own AI if the US and China will always be better? `big_tech_power`
- **Co konkretnie państwo robi, żeby zatrzymać polskich specjalistów od AI w kraju?** — What concretely is the state doing to keep Polish AI talent in the country? `jobs_economy`

<details><summary>Representative quotes</summary>

> Polska przegrała wszystko co mogła, wygoniła swoimi dotacjami dla kolegów królika, układani przy budowania u datacenter i podatkami młodych do Amerykańskich korporacji. Aleksander Mądry ocenił stan polskiego AI. ja dodam od siebie jak kraj w którym produkuje sie sztuczny obrót systemem kaucyjnym mając takich zdolnych inżynierów nie jest w stanie za 1 roczny obrót kupić kilka maszyn do pamięci ram albo do produkcji elektroniki dostarczanej do data center. To o czym my w ogóle rozmawiamy. Przy pr… ([link](https://www.youtube.com/watch?v=tBPQRswJPV0&lc=UgwteMHQBVrtCJVFBvV4AaABAg))

> Teraz #półprzewodniki. Kolejne lanie wody na popularny temat IT, tak jak ostatnio, że Polska jest jednym z europejskich liderów w AI. Dużo bicia piany, ale bez konkretów, byle odbyła się konferencja. ([link](https://bsky.app/profile/did:plc:beaznn3ufypenijpq4mqxq56/post/3lhivhyvjrk22))

> Przecież to gigantomania jest po co nam AI w Polsce jak za kilka lat będzie lepsze w USA... 🤣 ([link](https://www.youtube.com/watch?v=TW7g2Yj8wPQ&lc=Ugwix1BVstxjkXJL5ZF4AaABAg.AcvHGQZFhSBAd-433wokpv))

> W końcu coś drgnęło. Polska inwestuje we własny model #AI. Trzeba trzymać kciuki, żeby nie zabrakło pieniędzy na dalszy rozwój polskiego modelu. [link] ([link](https://bsky.app/profile/did:plc:ejp2az4muaubl4hoea23rein/post/3liwtc6jtmc2b))

</details>

### 4. AI job loss will collapse consumer demand — *Masowe bezrobocie przez AI załamie gospodarkę popytu*
Commenters argue that AI-driven mass layoffs of white-collar workers will not leave manual trades safe but will collapse consumer demand, flood other job markets with competition, and deepen inequality in favour of capital owners.  
`fear` · `jobs_economy` · 508 texts (2.9%) · engagement rank 4 · sources: youtube=278; reddit=223; bluesky=7 · 9% from one thread · coherence 4/5

- **Jeśli AI zastąpi dużą część pracowników biurowych, kto będzie kupował produkty i usługi — czy gospodarka się nie załamie?** — If AI replaces many office workers, who will buy goods and services — won't the economy collapse? `jobs_economy`
- **Czy przebranżowienie na hydraulika czy stolarza ma sens, skoro wszyscy zwolnieni pójdą w tę samą stronę, a robotyka też się rozwija?** — Does retraining as a plumber or carpenter make sense if everyone laid off does the same and robotics is advancing too? `jobs_economy`
- **Jakie realne plany mają państwa (np. dochód podstawowy, opodatkowanie zysków z AI), żeby korzyści z automatyzacji nie trafiły tylko do właścicieli kapitału?** — What real plans do governments have (e.g. basic income, taxing AI profits) so automation gains don't go only to capital owners? `regulation_politics`

<details><summary>Representative quotes</summary>

> Hmm, myśle że jak upadną prace biurkowe które de facto są napewno bardzo wysokim % miejsc pracy w rozwinietych krajach, to czeka nas swiatowy kryzys a nie że "biurkowcy upadną, fizyczni staną sie elitą". Fizyczni zarabiają bo biurkowcy mają kase i ją wydają, a jak kończy sie popyt a jest duża podaż to nie ma eldorado fizycznych tylko to sie nazywa kryzys światowej gospodarki i nie jest to przyjemne dla nikogo oprócz może miliarderów ([link](https://www.reddit.com/r/warszawa/comments/1rzxpv2/_/ocqm6va/))

> śmieszy mnie to jak ludzie argumentują, że ich praca hydraulika, elektryka, śmieciarza jest bezpieczna. Rzeczywiście w pierwszym rzucie oberwą wszystkie prace biurowe, ale kto będzie opłacał te usługi jeśli około 40% społeczeństwa wyląduje na bruku, do tego duża część z nich zacznie konkurować na pozostałym rynku pracy. Po pozostały rynek manualnej pracy również prędzej niż później przyjdzie robotyka, która mimo iż narazie jest w tyle to będzie wykładniczo nadganiać. ([link](https://www.youtube.com/watch?v=V4VREmXMYDU&lc=UgzKCJjCFtK2PpjH7Vp4AaABAg.AP6d2wQBc0-APEEhX2sVXV))

> Jezusie, w jakim rozkwicie? W PRLu tez miałeś te wszystkie prace w rozkwicie? Zrozum, ze jak padną „white-collar jobs” to po prostu na rynku będzie mniej kasy u ludzi. Mniej kasy, to brak extra remontów, nowych wykończeń i tak dalej. Stolarze bez klientów będą przezywali rozkwit?:-)) Pomijając, ze zwiększy się konkurencja. Cześć białych kołnierzyków również zacznie wykonywać prace manualne. Jeśli ludzie nie będą mieli kasy, a będą mieli czas to większość będą ogarniali sami. Hydraulikę, mała st… ([link](https://www.reddit.com/r/warszawa/comments/1rzxpv2/_/ocdxocq/))

> Po co są korporacje? Żeby zarabiać. Jak zarabiają korporacje? Sprzedając swój produkt (usługa, fizyczny przedmiot etc.). Komu sprzedają swój produkt? Konsumentom. Kto jest konsumentem? Ludzie. Co umożliwia ludziom konsumpcję produktów korporacji? Pieniądze. Skąd ludzie biorą pieniądze? Z pracy. Co jak ludzie nie mają pieniędzy? Nie kupują, czyli korpo nie sprzedaje, czyli korpo nie zarabia. To oczywiście bardziej skomplikowany proces, ale tak wygląda z mojego punktu widzenia. ([link](https://www.reddit.com/r/Polska/comments/1czfuix/_/l5g15fx/))

</details>

### 5. Will AI take our jobs? — *Czy AI zabierze nam pracę?*
Commenters debate AI-driven job loss, with the dominant view that AI will shrink headcount (fewer people doing more with AI), benefiting employers and capital owners and weakening workers, while a minority argues it is overhyped and too costly to fully replace people.  
`fear` · `jobs_economy` · 413 texts (2.4%) · engagement rank 5 · sources: reddit=219; youtube=138; bluesky=56 · 8% from one thread · coherence 4/5

- **Jeśli AI sprawi, że jedna osoba zrobi pracę dziesięciu, to co stanie się z pozostałą dziewiątką i kto będzie kupował produkty firm?** — If AI lets one person do the work of ten, what happens to the other nine, and who will buy companies' products? `jobs_economy`
- **Czy zyski z AI trafią tylko do właścicieli firm, czy są plany, żeby chronić pracowników i ich pozycję negocjacyjną?** — Will AI gains go only to owners, or are there plans to protect workers and their bargaining power? `regulation_politics`
- **Czy realnie AI już teraz zastępuje ludzi w pracy, czy to tylko pretekst do zwolnień i hype, skoro firmy AI nie są rentowne?** — Is AI actually replacing workers now, or is it a pretext for layoffs and hype given AI firms aren't profitable? `capabilities_hype`

<details><summary>Representative quotes</summary>

> Bardzo nie lubię tego cytatu o tym, że pracę zabiorą Ci programisci używający AI. Dlaczego? Bo to nie chodzi o to, że pracownicy co nie ogarniają w nowe technologie nie będą mieć pracy, tylko o to, że wzrost efektywności pracy jednego pracownika po prostu zmniejszy ilość pracy ogólnie. Do zrobienia ręcznie czegoś potrzebujesz kilkunastu pracowników, natomiast do nadzorowania i poprawiania po sztucznej inteligencji potrzebujesz tylko paru. I uwierz mi, nikt się przejmował jakoś nie będzie, że no… ([link](https://www.reddit.com/r/Polska/comments/1if7xdh/_/mafs0x4/))

> Warto zauważyć o czym prawie NIKT nie mówi, otóż ci którzy mają robotę, gdzie AI niby nie grozi, czy nawet robotyzacja, jak hymm wykończeniówka mieszkań, tez oberwą. Dlaczego? Ponieważ jeżeli zaraz z 20-30% osób straci pracę (a kiedyś moze i z 80%), to gdzie oni pójdą, jak nie do zawodów, gdzie AI i robotyzacja nie grozi? Pójdą do waszych zawodów i będą konkurencją na rynku pracy. Nawet jak roboty nie stracicie, to zarobki spadną, żelazne prawo podaży i popytu. Poza tym ile osób moze pracowac w… ([link](https://www.youtube.com/watch?v=NUWJufnbtjQ&lc=UgxMvsbXHrbtsMebPiN4AaABAg))

> Tu akurat niewiele odkrywczych rzeczy się pojawiło. AI może zastąpić część pracowników, nawet jeśli efekty jej działania są jakościowo gorsze niż efekty pracy ludzi. Już teraz firmy pozbywają się pracowników pod pretekstem innowacji Nawet jeśli AI nie będzie w stanie nas zastąpić w pracy, to i tak osłabi pozycję negocjacyjną pracowników, którzy będą mniej potrzebni niż wcześniej ([link](https://www.reddit.com/r/Polska/comments/1hazmi1/_/m1dpwdz/))

> AI z pewnością nie zastąpi żadnego zawodu ale w niektórych branżach drastycznie ograniczy popyt na pracowników. To co robiło 10 grafików, ogarną 2 osoby z pomocą AI. To samo z programistami. Słabsi wylecą z rynku. ([link](https://www.reddit.com/r/Polska/comments/1if7xdh/_/maftdv3/))

</details>

### 6. Wordplay: artificial intelligence, natural stupidity — *Gry słowne: sztuczna inteligencja, naturalna głupota*
Commenters mostly riff ironically on the phrase "sztuczna inteligencja", contrasting it with "natural stupidity" to mock AI's limits or, more often, mock human (often political) figures, with occasional dismissals that AI isn't real intelligence.  
`joke_cynicism` · `capabilities_hype` · 411 texts (2.4%) · engagement rank 8 · sources: bluesky=283; youtube=88; reddit=40 · 4% from one thread · coherence 3/5

- **Czy obecna sztuczna inteligencja naprawdę jest inteligentna, czy to tylko statystyczne przewidywanie słów?** — Is today's AI actually intelligent, or just statistical word prediction? `capabilities_hype`
- ⚠️ **Skoro AI popełnia głupie błędy, to dlaczego niektórzy eksperci traktują ją jako poważne zagrożenie?** — If AI makes dumb mistakes, why do some experts treat it as a serious threat? `ai_safety_xrisk`
- **Czy korzystanie z AI sprawia, że ludzie przestają samodzielnie myśleć?** — Does using AI make people stop thinking for themselves? `education`

<details><summary>Representative quotes</summary>

> Niby sztuczna inteligencja a wyszła naturalna głupota ([link](https://bsky.app/profile/did:plc:ayx3yiiglhpxugr2ez4n4vbc/post/3lrg6pdmwws2d))

> Inteligencja może i sztuczna, ale głupota naturalna ;) ([link](https://bsky.app/profile/did:plc:vt3hjepkygo6ourwnaaepr6m/post/3m7scbmwdys2a))

> inteligencja jest sztuczna, głupota jest prawdziwa ([link](https://bsky.app/profile/did:plc:7oweuggghtokjdkbzwsdzxc4/post/3lu3jk5wmrk22))

> Sztuczna inteligencja dogania naturalną, ale naturalna głupota zdaje się niezagrożona... 😆 ([link](https://www.youtube.com/watch?v=V4VREmXMYDU&lc=UgwC2J0pWnc69HDdrR94AaABAg))

</details>

### 7. AI vs. graphic artists and real art — *AI a praca grafików i wartość sztuki*
Commenters debate whether AI-generated imagery is soulless slop that kills artists' livelihoods or just another tool that only replaces routine, low-value graphic work while 'real' human art survives.  
`argument_for` · `creativity_art` · 367 texts (2.1%) · engagement rank 7 · sources: reddit=313; youtube=38; bluesky=16 · 10% from one thread · coherence 4/5

- **Czy AI naprawdę zabierze pracę grafikom i ilustratorom, czy tylko zmieni charakter ich pracy?** — Will AI really take graphic designers' and illustrators' jobs, or just change their work? `jobs_economy`
- **Czy obraz wygenerowany przez AI może być sztuką, skoro model uczył się na pracach artystów bez ich zgody?** — Can an AI-generated image be art if the model learned from artists' work without consent? `creativity_art`
- **Jak odróżnić, czy grafika w reklamie albo na produkcie została zrobiona przez człowieka czy przez AI?** — How can I tell whether a graphic in an ad or on a product was made by a human or by AI? `creativity_art`

<details><summary>Representative quotes</summary>

> W dużej mierze owszem. Kolega niżej już super wyjaśnił, ale dopowiem swoimi słowami. Jakość pracy dobrego grafika nadal jest wyższa niż narzędzi AI, ale AI i tak zaorało rynek grafików - bo dla przeciętnego konsumenta/zleceniodawcy różnica jest niewarta różnicy w cenie. Ile minęło od pierwszych modeli traktowanych jako ciekawostka do takich realnie odbierających pracę, 2-3 lata? Teraz wchodzimy w podobny etap z bardziej skomplikowanymi branżami. Jakość dobrego 3D/motion designera jest nadal o w… ([link](https://www.reddit.com/r/Polska/comments/1wa0y4a/_/p8g3z2j/))

> Skoro da się ich zastąpić programem, to co tu szanować? Tych, którzy rzeczywiście zasługują na podziw, żadne AI nie zastąpi. Tak jak wynalezienie fotografii wyrzuciło z rynku pewnie tysiące malarzy-rzemielsnikow, ale malarze-artysci nadal istnieją. ([link](https://www.reddit.com/r/Polska/comments/1efahwr/_/lfm4v99/))

> Nie jestem jakimś fundamentalnym prymitywistą, natomiast tak jak rewolucja przemysłowa zabiła rzemiosło, tak AI zabije sztukę. Nie wiem czy też tak masz, ale dla mnie rzecz wykonana ręcznie, przez wyszkolonego rzemieślnika jest wiele rzędów jakości lepsza (ładniejsza, trwalsza) od fabrycznej produkcji. Nie bez powodu ludzie mówią, że meble z Ikei nie mają duszy. Tak samo jest z obrazkami generowanymi przez AI. W dupie mam to czy ta reklama kina jest ładna, ale jednak jak byłaby to faktycznie pr… ([link](https://www.reddit.com/r/Polska/comments/1efahwr/_/lfk5fr5/))

> Jestem akurat grafikiem. Odczuwam efekty AI na tym co robię, ale nie zmienia to faktu, że ludzie dalej potrzebują grafików komputerowych. Jeśli np chciałbyś jakiś fajny obrazek czy rysunek wygenerować, to wiadomo - sam to zrobisz. Graficy są dalej jednak potrzebni, bo to oni potrafią naszykować plik do druku, potrafią go dalej dostosować wedle indywidualnych potrzeb klienta, oraz AI da ci tylko obrazek i koniec, podczas gdy grafik ma pliki które są możliwe do łatwej edycji i korekt Jedyni grafi… ([link](https://www.reddit.com/r/Polska/comments/19f4yw0/_/kjhbkwd/))

</details>

### 8. AI as atomic bomb: inevitable human doom — *AI jak bomba atomowa: nieuchronna zagłada ludzkości*
Commenters largely see AI as an unstoppable, nuclear-bomb-like threat that will end or degrade humanity—whether through loss of control to superintelligence, military weaponisation, or human greed and dependency—with a minority arguing AI is just a tool and the danger lies in human hands.  
`fear` · `ai_safety_xrisk` · 338 texts (1.9%) · engagement rank 11 · sources: youtube=255; bluesky=43; reddit=40 · 16% from one thread · coherence 4/5

- **Czy da się jeszcze zatrzymać lub spowolnić wyścig AI, skoro przypomina wyścig o bombę atomową?** — Can the AI race still be stopped or slowed, given it resembles the race for the atomic bomb? `regulation_politics`
- ⚠️ **Czy AI mądrzejsza od nas naprawdę musi wymknąć się spod kontroli i co robią naukowcy, żeby tak się nie stało?** — Must an AI smarter than us inevitably slip out of control, and what are researchers doing to prevent it? `ai_safety_xrisk`
- ⚠️ **Co jest większym zagrożeniem: sama AI czy ludzie, którzy użyją jej do broni i wojny?** — What is the bigger danger: AI itself or people who use it for weapons and war? `ai_safety_xrisk`

<details><summary>Representative quotes</summary>

> Za co by się człowiek nie wziął to finalnie potencjał tego wykorzysta przeciwko drugiemu człowiekowi. Te modele AI i pogoń za doskonaleniem ich jest jak kiedyś pogoń za bombą atomową. Tego już nikt nie zatrzyma. ([link](https://www.youtube.com/watch?v=Ke1wYfi6xJs&lc=UgxgagDNgN_1wiU5M0R4AaABAg))

> Prof Mądry trafnie diagnozuje rozmaite niebezpieczeństwa, ale wydaje się je bagatelizować. "Damy radę", zdaje się mówić. Jeśli nawet osoby widzące giga ryzyka związane z AI mają takie podejście, to marny nasz los. Sami tworzymy na siebie pułapkę, która MUSI się zatrzasnąć niejako z definicji. Bo jeśli poszukujemy jakiejś nadświadomości, która wynajdzie panaceum na problemy ludzkości, to znaczy, że karmimy coś, co z samego swojego założenia ma nas przerastać. A gdy już nas przerośnie, stracimy n… ([link](https://www.youtube.com/watch?v=qaT3MXdBXDo&lc=UgxyMNMM1nLmtiGSixN4AaABAg))

> AI pokazuje jak słabi jesteśmy jako cywilizacja, na jak wczesnym etapie rozwoju jesteśmy. Toczymy wojny między sobą, zwalczamy się, każdy chce być przywódcą. Tworzymy coś mądrzejszego od nas co może nas zniszczyć i nie umiemy tego wyłączyć, nie potrafimy się powstrzymać. Chęć posiadania przewagi, zysków, dowodzenia zniszczy nas wszystkich. Ktoś powiedział, że nawet jeśli jest 1 % szans na zniszczenie cywilizacji.. Jeśli miałbyś przed sobą 100 przycisków, gdyby jeden z nich oznaczał, że zostanie… ([link](https://www.youtube.com/watch?v=Ke1wYfi6xJs&lc=UgyJoxcd0z5Fdd40v2V4AaABAg))

> Skrajna przesada. Nawet dostęp do guzika atomowego "nie wykasuje" całej planety, bo co najwyżej może spowodować wielkie zniszczenia, lecz nawet wtedy jakaś garstka ludzi przeżyje. Nawet świr naukowiec ni wyprodukuje wirusa, który zniszczy dokładnie wszystkich ludzi. Jeżeli jednak stworzysz Super AI, które będzie miało "władzę" to po kilkunastu latach, ludzkość zostanie wymazana z powierzchni Ziemi całkowicie, bo będzie jedynym realnym zagrożeniem dla tego Super AI. ([link](https://www.youtube.com/watch?v=Ke1wYfi6xJs&lc=UgwtlBSS5LvrlrfqVOZ4AaABAg.AaHhxLUA2E0AaIMgbm1y0D))

</details>

### 9. Dead internet: bots and AI slop — *Teoria martwego internetu: boty i AI slop*
Commenters largely believe the internet, especially Facebook and social media, is being overrun by bots, fake profiles and AI-generated slop that degrades content, manipulates opinion and fools older users, with many treating the 'dead internet theory' as fact rather than conspiracy and responding by leaving platforms.  
`fear` · `misinformation_deepfakes` · 325 texts (1.9%) · engagement rank 6 · sources: reddit=215; bluesky=81; youtube=29 · 8% from one thread · coherence 4/5

- **Jaka część ruchu i treści w internecie to naprawdę boty i AI, a ile to przesada?** — How much internet traffic and content is really bots and AI, and how much is exaggeration? `misinformation_deepfakes`
- **Jak mogę rozpoznać, czy rozmawiam z człowiekiem, czy z botem, i jak chronić starszych bliskich przed oszustwami z AI?** — How can I tell whether I'm talking to a human or a bot, and how can I protect older relatives from AI scams? `misinformation_deepfakes`
- **Czy platformy jak Facebook mają obowiązek oznaczać treści AI i usuwać farmy botów, i kto to egzekwuje?** — Are platforms like Facebook required to label AI content and remove bot farms, and who enforces it? `regulation_politics`

<details><summary>Representative quotes</summary>

> Nie patrzysz jak umiera twarzoksiążka, a patrzysz jak umiera cały internet. Zalew botów w takich miejscach jak facebook jest łatwo widoczny, przez to, że nie ma przypływy nowych użytkowników, ale od upublicznienia Chatu GPT i dalle do generowania obrazków cały internet jest zalany botami w znacznie większym stopniu niż wcześniej i wykorzystują to zarówno rządy (przyjazne i nieprzyjazne nam) jak i korporacje, często próbując wpłynąc na opinię o swoich produktach sztucznymi opiniami. ([link](https://www.reddit.com/r/Polska/comments/1gxykj6/_/lyl5na9/))

> Abstrahując od tej całej terminologii, na chwilę wrzućmy wszystko do worka AI. "Bunt maszyn" raczej jest literacką mrzonką. Ale to nie znaczy że AI nie namiesza w naszych życiach. "Teoria martwego internetu" już teraz staje się prawdą, internet staje się coraz gorszy i mniej transparentny. Za chwilę Facebook i inne serwisy stworzą sztuczne profile które będą miały za zadanie przyciąganie ruchu na platformę (a co najbardziej aktywizuje ludzi? Podziały społeczne, polityka, kontrowersje). Spójrz t… ([link](https://www.reddit.com/r/Polska/comments/1hty2f0/_/m5jwrdw/))

> Większość komentarzy i interakcji to też boty. Martwy internet. Niedługo będzie trzeba tworzyć zamknięte fora z weryfikacją użytkowników jeśli chcemy rozmawiać z ludźmi przez internet. ([link](https://www.reddit.com/r/Polska/comments/1mmim0l/_/n7xsxe7/))

> Moim zdaniem: Slop "AI" zaleje internet totalnie. Będzie wszędzie 90% slopu I 10% treści "ludzkich". Większości ludzi to nie będzie przeszkadzało bo i tak nie potrzebują nic więcej. Ci co potrzebują albo zrezygnują z SM albo będą szukać platform "no AI". Niektóre modele będą na tyle dobre, że już się nie będzie dało odrożnić od prawdziwości. Ludzie przestaną w cokolwiek wierzyć, trzeba będzie nagrywać proces twórczy lub robić live stream, a i tak ludzie będą nieufni. Oczywiście przyczyni się to… ([link](https://www.reddit.com/r/Polska/comments/1pxopom/_/nwdk1jb/))

</details>

### 10. AI-generated music: quality and reception — *Muzyka generowana przez AI: jakość i odbiór*
Commenters argue over AI-generated music, with many dismissing it as monotonous, soulless slop that only undiscerning listeners fail to notice, while others counter that mainstream music was already shallow, that AI tracks are becoming indistinguishable, and that if it sounds good it doesn't matter.  
`objection` · `creativity_art` · 272 texts (1.6%) · engagement rank 10 · sources: reddit=223; bluesky=26; youtube=23 · 22% from one thread · coherence 4/5

- **Jak rozpoznać, czy piosenka na Spotify czy YouTube została wygenerowana przez AI, i czy platformy muszą to oznaczać?** — How can I tell if a song on Spotify or YouTube was AI-generated, and are platforms required to label it? `creativity_art`
- **Czy muzycy i twórcy na zlecenie, np. reklam i podkładów, mają jeszcze szansę utrzymać się z muzyki w czasach AI?** — Do musicians and commissioned composers, e.g. for ads and backing tracks, still have a chance to make a living from music in the AI era? `jobs_economy`
- **Na czyich utworach uczono generatory muzyki i czy artyści dostają za to jakiekolwiek wynagrodzenie?** — Whose songs were music generators trained on, and do artists get any compensation for it? `creativity_art`

<details><summary>Representative quotes</summary>

> I tak będziesz się uczyć tego AI, więc tak, zacznij teraz a nie później. A co do muzyki to się dobrze słucha tych AI utworów, ale przynajmniej mnie męczy ich specyficzna monotonia. Odsluchane kilka razy szybko się nudzą, bo nie ma w nich głębi, nie można tam za dużo odkryć. Do tego podejrzewam że słuchane na tym czy na tamtym brzmią bardzo podobnie. No i przez świadomość że są tworzone przez technologię sprawia że raczej nie chce się do nich wracać, bo nie ma żadnego połączenia emocjonalnego z … ([link](https://www.reddit.com/r/warszawa/comments/1t5ezg6/_/okc1zmd/))

> Okazuje się, że większość ludzi to jednak ma wyjebane na to, co leci z głośników. Tak jak disco polo było najpopularniejszym gatunkiem choć uszy od tego więdną, tak teraz muzyka AI. Ludzie mają wyjebane na to, że muzyka albo reklama albo menu jest wygenerowane przez AI. To nie pierwszy raz, jak wsiadłem do taksówki, a tam leciała jakaś guma balonowa dla uszu. AI w tej kwestii niczego nie zmieniło. ([link](https://www.reddit.com/r/Polska/comments/1xu7dxr/_/19sj9eitqz16t/))

> Też ostatnio odczuwam taki lęk. Sam z ciekawości korzystałem z AI do tworzenia muzyki i niestety, ku mojemu przerażeniu, staje się ona prawie nieodróżnialna od prawdziwej twórczości. ([link](https://www.reddit.com/r/Polska/comments/1pallqv/_/nrlv4uh/))

> Moja mama słucha religijnych piosenek z AI. Absolutnie nie obchodzi jej to że to AI, bo przecież religijne treści i ”ładne dla pana boga”. AI przemawia do gustu przeciętnego mieszkańca planety, bo jest średnią z wszystkiego co stworzono. Przeciętny mieszkaniec planety nie ma wyrobionego gustu, poczucia estetyki itd. Wiele lat niszczono zajęcia plastyczne i muzyczne, na okrągło obraża się artystów i sztukę, pogardza się nią jako „niepotrzebną”, „niezrozumiałą” i „brzydką”. Dlaczego więc ktokolwi… ([link](https://www.reddit.com/r/Polska/comments/1xu7dxr/_/19sil8obqgaf7/))

</details>

### 11. AI in medicine: better than doctors or risky? — *AI w medycynie: lepsze od lekarzy czy ryzyko?*
Commenters debate doctors using AI, with a dominant view that AI already diagnoses better than many careless or overloaded doctors and is fine as a checking tool, countered by distrust of doctors blindly typing symptoms into general chatbots that hallucinate, plus worries about chatbots as therapists.  
`argument_for` · `health` · 260 texts (1.5%) · engagement rank 13 · sources: reddit=159; youtube=65; bluesky=36 · 29% from one thread · coherence 4/5

- **Czy AI naprawdę stawia lepsze diagnozy niż lekarze i na jakich badaniach to się opiera?** — Does AI really diagnose better than doctors, and what evidence supports that? `health`
- **Czy powinienem ufać lekarzowi, który w trakcie wizyty wpisuje moje objawy do ogólnego czatu typu Gemini lub ChatGPT?** — Should I trust a doctor who types my symptoms into a general chatbot like Gemini or ChatGPT during a visit? `health`
- **Czy chatbot może bezpiecznie zastąpić terapeutę, skoro zwykle przytakuje użytkownikowi?** — Can a chatbot safely replace a therapist if it tends to agree with the user? `health`

<details><summary>Representative quotes</summary>

> Sorry, ale porady lekarskie są obarczone większym ryzykiem błędu, np. w zestawianiu leków, niż porady AI. Takie marudzenie, jakby ludzie byli nieomylni, a tymczasem bredzą jak potłuczeni. Który lekarz, codziennie ran, do kawusi, czyta najnowsze badania naukowe z zakresu medycyny i nauk pokrewnych? Po prostu fizycznie jest to niemożliwe, a dla AI, to jest żaden problem. ([link](https://www.youtube.com/watch?v=ri-fv-6FSxY&lc=UgxKzXgCGYG2IVkO_FB4AaABAg))

> już od jakiegoś czasu udowodniono, że AI stawia lepsze diagnozy niż lekarze. W Stanach bardzo popularne i używane przez 2/3 lekarzy jest AI specjalnie do medycyny — Open Evidence. No więc nie dziwmy się lekarzom, że chcą wspierać się AI. W dzisiejszych czasach to może byłoby nieodpowiedzialnie nie skonsultować jeszcze diagnozy z AI. ([link](https://www.reddit.com/r/Polska/comments/1xih6xk/_/19rtu1566k3cz/))

> Nie uważam że samo używanie przez nich AI to problem, myślę że jest to nawet plus. Problem tylko w tym jak jest używane. Jeżeli lekarz szuka jakichś faktów o lekach czy chorobach których nie zna na pamięć albo sam stawia diagnozę ale sprawdza to jeszcze z AI czy nie popełnił błędu albo o czymś nie zapomniał to jest to duży plus, żaden człowiek nie jest nieomylny i nie zawsze pamięta się wszystko. Jeżeli całą pracę robi za niego AI i on tego nie wspomaga i nie weryfikuje swoją wiedzą w żaden spo… ([link](https://www.reddit.com/r/Polska/comments/1xih6xk/_/19ru12wy4gf0l/))

> Lekarze i AI Ostatnio byłem na trzech lub czterech wizytach u internisty w przychodni i za każdym razem spotykam się z tym, że wklepują wszystko w AI, najczęściej Gemini w google. Pomierzą ciśnienie, osłuchają, popytają co Ci jest, po czym wklepują to w czata i wyciągają wnioski. Nie wiem jak mam brać na poważnie taką wizytę, skoro to samo narzędzie, którym diagnozuje mnie lekarz mam w domu. Nie wzbudza to kompletnie mojego zaufania ani do lekarza ani do porad, które wystawia. Czy ktoś leczy si… ([link](https://www.reddit.com/r/Polska/comments/1xih6xk/))

</details>

### 12. AI in programming: replacement or changed role? — *AI w programowaniu: zastąpi czy tylko zmieni pracę?*
Polish programmers debate whether AI will replace developers, with the dominant view being that AI already writes much of the code and transforms the job into reviewing/architecting, while many insist it remains a flawed tool that cannot replace experienced mid/senior developers on complex systems.  
`argument_for` · `jobs_economy` · 254 texts (1.5%) · engagement rank 12 · sources: reddit=196; youtube=54; bluesky=4 · 21% from one thread · coherence 4/5

- **Czy AI faktycznie zastąpi programistów, czy tylko zmieni charakter ich pracy — i w jakim horyzoncie czasowym?** — Will AI actually replace programmers or just change their work — and on what timeline? `jobs_economy`
- **Czy juniorzy i osoby zaczynające naukę programowania mają jeszcze sens wchodzić do branży IT?** — Does it still make sense for juniors and learners to enter the IT industry? `jobs_economy`
- **Jak bezpiecznie korzystać z kodu generowanego przez AI, skoro ludzie przestają go dokładnie sprawdzać?** — How can AI-generated code be used safely when people stop reviewing it carefully? `everyday_use`

<details><summary>Representative quotes</summary>

> Przykro mi ale nie wiesz o czym mówisz. Jestem programistom z 15 letnim doświadczenia, pracowałem dla dużych firm technologicznych i mam dostęp do najnowszych modeli. Aktualnie kodu prawie nie piszę bo robi to za mnie AI, a ja mu mówię co ma robić, sprawdzam, poprawiam. Jeżeli AI na początku swojego rozwoju ogarnia już tak złożone zagadnienia jak rozumienie i efektywne modyfikowanie kodu złożonych aplikacji, to większość zadań w pracy statystycznego Kowalskiego to jest dla niego pryszcz. Ludzie… ([link](https://www.reddit.com/r/warszawa/comments/1rzxpv2/_/oc9l7h7/))

> Co do programowania to nadal nikt nie stworzył rozwiązania, które jakkolwiek zastąpi programistów. AI ci może wygeneruje jakąś konkretną metodę lub sprobóje wytłumaczyć jak działa kod, ale nie napisze Ci programu od 0. Środowisko programistyczne jest często zbyt złożone, porozrzucane w wielu miejscach, używa wielu libek (często wewnętrznych) i zwyczajnie żaden model nie jest nawet blisko zabrania pracy midom-seniorom. Zabierze ją co najwyżej Juniorom, a midom-seniorom co najwyżej usprawnia prac… ([link](https://www.reddit.com/r/Polska/comments/1czfuix/_/l5g3vim/))

> Jako team leader ktory utylizuje w swojej pracy nirktore toole powiem jedno - zastąpienie programistów przez AI to obecnie mrzonka i daleka przyszlosc. Wystarczy wejsc w jakiekolwiek kompleksowe systemy ktore maja rozbudowana infrastrukture back-endowa i mase gadajacych ze soba aplikacji i tutaj nie za bardzo jest mozliwosc utylizacji AI. AI nadaje sie swietnie do rozwiazywania bardzo atomowych problemow z dobrze zadanymi parametrami - ale przepisywanie/aktualizacja rozbudoeanych systemow jest … ([link](https://www.reddit.com/r/Polska/comments/1i4h1ce/_/m7v3znb/))

> 100+ osób coś między software house a consultingiem. Robimy soft. Ludzi nie zwolnili ale totalnie zmieniło się flow. Wymagane jest używanie Claude Code i nie pisanie kodu ręcznie. Workflow to napisanie numeru zadania z Jiry i patrzenie jak AI mieli. W tym czasie mogę np. sprzątać kuchnie czy myć kibel (bo co innego mam robić?). Jak AI skończy to review i leci na maina. Nawet nie wiem jak to nazwać... Absolutnie bez sensu, ale za coś żyć trzeba. ([link](https://www.reddit.com/r/Polska/comments/1y0gzrs/_/19svu161ztkkk/))

</details>

### 13. Irritation with AI-generated advertising — *Irytacja reklamami generowanymi przez AI*
Most commenters are disgusted by cheap, low-quality AI-generated ads, read them as a signal of a stingy or scammy company and say they boycott such brands, while a minority shrug that ads were always junk and people must get used to it.  
`objection` · `creativity_art` · 246 texts (1.4%) · engagement rank 9 · sources: reddit=232; youtube=9; bluesky=5 · 21% from one thread · coherence 4/5

- **Skąd mam wiedzieć, że reklama została wygenerowana przez AI, i czy firmy mają obowiązek to oznaczać?** — How can I tell an ad was AI-generated, and are companies required to label it? `regulation_politics`
- **Czy reklamy robione przez AI to znak, że firma jest oszustem albo oszczędza na jakości produktu?** — Are AI-made ads a sign that a company is a scam or skimps on product quality? `misinformation_deepfakes`
- **Co stanie się z grafikami, lektorami i twórcami reklam, jeśli firmy masowo przejdą na AI?** — What will happen to graphic designers, voice actors and ad creatives if companies switch to AI en masse? `jobs_economy`

<details><summary>Representative quotes</summary>

> Jak płachta na byka dla mnie, gdy słyszę w radio reklamę AI to notuję w głowie, żeby unikać danej firmy. Nie kupuję od firm, które sprzedają produkty z opakowaniami z grafiką AI. I tak jak Ty uważam, że skoro januszują na reklamę, to ich produkt też jest słabej jakości. ([link](https://www.reddit.com/r/Polska/comments/1xu57qj/_/19sif7927yadc/))

> To że jedna sztuczność miała zachowe standardy a z AI mamy durne ujęcia, podwójne słońca czy oszukana anatomie i puszczają takie reklamy. Jak korpo wychodzi do mnie z takich szambem to zakładam że na jakości produktu też oszczędzają ([link](https://www.reddit.com/r/Polska/comments/1on9jhz/_/nmvh0vx/))

> Mnie osobiście odrzuca strasznie widok AI w reklamie. Strasznie (negatywnie) rzuciła mi się w oczy reklama bodajże plusa, mam tu na myśli billboardy z grafikami generowanymi przez AI. Z perspektywy klienta - jak zobaczę produkt który kupuję używający ai w reklamie, pewnie z niego zrezygnuje, chociaż zakładam że jestem mniejszością z takim podejściem. Na koniec dnia dla korpo ma się zgadzać hajs. A AI jest kurewnie tanie ([link](https://www.reddit.com/r/Polska/comments/1on9jhz/_/nmv4mz7/))

> Pamiętacie Serce i Rozum? To były prawdziwe reklamy, cudna animacja, kreatywne pomysły, używano tekstów z grą słów i wszystko było przemyślane. Teraz poziom reklam AI, to poziom piekła i tandety. Ja staram się bojkotować marki, które przesadzają z AI w reklamach, ale co mi da mój bojkot, jeśli większość ludzi ma to w d... . ([link](https://www.reddit.com/r/Polska/comments/1xu57qj/_/19sih2om79pfm/))

</details>

### 14. Spotting AI-generated content and slop — *Rozpoznawanie treści AI i „AI slop”*
Commenters mostly point out, mock or complain about AI-generated images, videos and bot content flooding the internet, often with irony about whether something is 'obviously AI', though the sample also includes many short off-topic remarks.  
`joke_cynicism` · `misinformation_deepfakes` · 223 texts (1.3%) · engagement rank 14 · sources: reddit=116; youtube=75; bluesky=32 · 4% from one thread · coherence 2/5

- **Jak rozpoznać, że zdjęcie albo filmik zostały wygenerowane przez AI, skoro coraz trudniej to zobaczyć gołym okiem?** — How can I tell if a photo or video is AI-generated when it's getting harder to see with the naked eye? `misinformation_deepfakes`
- **Czy platformy takie jak YouTube czy Instagram mają obowiązek oznaczać treści i kanały tworzone przez AI i boty?** — Are platforms like YouTube or Instagram required to label content and channels made by AI and bots? `regulation_politics`
- **Jak wytłumaczyć starszym bliskim, że filmik z politykiem może być fałszywką zrobioną przez AI?** — How do I explain to older relatives that a video of a politician may be an AI fake? `misinformation_deepfakes`

<details><summary>Representative quotes</summary>

> Nie, no widać że to AI ([link](https://bsky.app/profile/did:plc:4e5h7lpnj5wiafkjybriozzt/post/3lg6cllwb3k2m))

> AI YouTube slop Od kilku miesięcy zauważyłem ogromną ilość już nie filmików ale kanałów w YouTube które stworzone i zarządzane są przez ai boty. Jestem przekonany że część komentarzy do filmów też tworzą boty. Podam przykład kanału [link] totalny AI video Ai audio Ai plus Ai komentujące boty. Nawet tłumaczenie jest Ai, nawet nie wiadomo czy prawdziwe. Ostatnio widziałem jak filmik o mieście Łódź ten sam pojawił na kilkunastu kanałach o różnych nazwach. Ai video plus Ai audio. Widziałem że insta… ([link](https://www.reddit.com/r/Polska/comments/1ogfxr4/))

> Dla mnie największą abstrakcją z ostatnich 2 lat to nagminne używanie AI do tworzenia contentu i filmików. O ile jakieś tam „głupio śmieszne” filmiki są ok raz na jakiś czas, tak coraz częściej jest je trudno zwyczajnie odróżnić od prawdziwego nagrania. Absurdem jest, że ktoś tworzy sobie jakiś profil stewardesy czy innej osoby, leci w kulki, ludzie klikają i monetyzują coś takiego XD ([link](https://www.reddit.com/r/Polska/comments/1rp760d/_/o9ixern/))

> Nie mogę patrzeć na te abominacje AI. Wszystkie dają mi takie uczucie "uncanny valley" ([link](https://www.reddit.com/r/Polska/comments/1efahwr/_/lfm9dy8/))

</details>

### 15. Will AI robots replace physical labour? — *Roboty z AI zastąpią pracę fizyczną?*
Commenters debate whether and when AI-powered humanoid robots will take over manual and physical jobs, split between those who see it as inevitable within 5–20 years and skeptics citing cost, hype and practical limits.  
`question` · `jobs_economy` · 206 texts (1.2%) · engagement rank 16 · sources: youtube=106; reddit=87; bluesky=13 · 8% from one thread · coherence 3/5

- **Kiedy realnie roboty z AI będą w stanie zastąpić ludzi w pracach fizycznych, takich jak hydraulik czy magazynier?** — When will AI robots realistically be able to replace people in physical jobs like plumbing or warehouse work? `jobs_economy`
- **Czy roboty humanoidalne to prawdziwy postęp, czy kolejna obietnica w stylu „za rok” jak autonomiczne auta?** — Are humanoid robots real progress or another 'next year' promise like self-driving cars? `capabilities_hype`
- **Jeśli maszyny przejmą większość pracy, to z czego ludzie będą żyć i kto będzie kupował to, co produkują?** — If machines take over most work, how will people earn a living and who will buy what is produced? `jobs_economy`

<details><summary>Representative quotes</summary>

> Ostatnio gdzieś przeczytałem o humanoidalnych robotach Tesli które mają zostać wyposażone w jakaś tam wersję ai, mają być zdolne do wykonywania podstawowych prac itp. pierwsze Optimusy, bo tak to się chyba ma nazywać, mają zacząć pracować już 2026 i naszły mnie podobne do twoich myśli pt. Jakie jeszcze niespodzianki o rewolucje technologiczne są przed nami. Skoro rynek pracy zostanie zawładnięty przez autonomiczne systemy to gdzie w tym wszystkim znajdzie się miejsce dla człowieka. Jeszcze z pa… ([link](https://www.reddit.com/r/Polska/comments/1eeyc0z/_/lfhphxu/))

> Jeszcze kilka lat popracujesz, zanim totalnie się branża zmieni a branże gdzie trzeba pracować fizycznie bedą najdłużej bezpieczne, ponieważ robotyka mimo wszystko jest w tyle za rozwojem AI. Tak samo jak AI, robotyka w tych demowych wersjach jest bardzo zaawansowana i wydawałoby sie, że już jutro można ludzi zastępować, ale tak nie jest. Masowa produkcja, robotów zdolnych zastępować ludzi jest jeszcze z 5-10 lat przed nami ze względu na koszty produkcji i wytrzymałość materiałów, bateria też m… ([link](https://www.reddit.com/r/Polska/comments/1eeyc0z/_/lfmizw8/))

> Rozwój mechanicznych robotów idzie i w tą stronę, żeby dały radę zrobić wszystkie manualne rzeczy, które ludzie robią. Zaczynali od przerzucania paczek w magazynie, skończą na chirurgach, grabarzach i hydraulikach. Ty jeszcze popracujesz manualnie, ale za 20 lat to już nie wiadomo. ([link](https://www.youtube.com/watch?v=V4VREmXMYDU&lc=UgziXKR125vQGRDNb5F4AaABAg.AP6U3hi3HnaAQM6EhH9S6S))

> Jak się technologia rozwinie to chętniej zatrudnię robota za 1.000.000 zł w swojej hipotetycznej firmie np. brukarskiej czy fabryce Amazonu, niż człowieka (który się leni, musi pić, jeść i chodzić do toalety i do tego oszukuje pracodawcę). Robot będzie pracował 24/7 i nawet nie potrzebuje okien, ani światła bo wszystko widzi w ciemności. Milion złotych podzielony na 120 miesięcy czyli 10 lat to nawet taniej niż zatrudnienie człowieka. What's not to like? ([link](https://www.reddit.com/r/Polska/comments/19f4yw0/_/kjhmrdw/))

</details>

### 16. LLMs are just statistical next-token predictors — *LLM to tylko statystyczny przewidywacz tokenów*
Commenters, often with a technical lean, argue that LLMs are merely statistical next-token predictors that don't truly reason or understand, hallucinate frequently, and are useful tools only for those who know how to prompt and verify them — with hype about 'real intelligence' dismissed as marketing.  
`argument_for` · `capabilities_hype` · 182 texts (1.0%) · engagement rank 15 · sources: reddit=146; youtube=28; bluesky=8 · 18% from one thread · coherence 3/5

- **Czy skoro LLM tylko przewiduje kolejne słowo, to może kiedykolwiek naprawdę rozumować albo stać się groźny?** — If an LLM only predicts the next word, can it ever genuinely reason or become dangerous? `capabilities_hype`
- **Dlaczego ChatGPT halucynuje i jak mogę sprawdzić, czy jego odpowiedź jest prawdziwa?** — Why does ChatGPT hallucinate and how can I check whether its answer is true? `everyday_use`
- **Czy rozwój modeli językowych dochodzi do ściany, czy wciąż szybko przybywa im możliwości?** — Are language models hitting a wall, or are their capabilities still growing quickly? `capabilities_hype`

<details><summary>Representative quotes</summary>

> Robi błędy, nawet najbardziej banalne. LLM potrafi być jednocześnie geniuszem i idiotą. Może rozwiązać skomplikowane zadania i w tym samym czasie wyłożyć się na banałach Wszystko zależy od ilości dobrych jakościowo danych w zbiorach, na których były "trenowane" modele statystyczne będące podstawą LLM. Opierają się na funkcjach optymalizacyjnych i poszukują prawdopodobnych odpowiedzi, przy czym ich "inteligencja" ogranicza się do poprawności syntaktycznej i nieco semantycznej. Dlatego potrafi ni… ([link](https://www.reddit.com/r/Polska/comments/1i4h1ce/_/mi8d0a5/))

> Za dużo emocji - wyluzuj OP-ie. LLM są imponujące głównie dzięki skali: ogromnej liczbie parametrów i olbrzymim zbiorom danych treningowych. Fundamenty ich działania jednak niewiele różnią się od pierwszych sztucznych sieci neuronowych. LLM to zaawansowane interpolatory, które generują najbardziej prawdopodobne wyjście na podstawie kontekstu i wyuczonego modelu. **Tylko tyle i aż tyle.** Jak każda interpolacja, modele te mają ograniczenia – nie tworzą nowej wiedzy ani nie "rozumieją" w ludzkim … ([link](https://www.reddit.com/r/Polska/comments/1hty2f0/_/m5ifwbt/))

> LLM to narzędzie. Jak każde narzędzie może być źle i dobrze użyte. Jak "wbijasz" młotkiem wkręt w ścianę to nie oczekuj dobrych rezultatów. Sam używam LLM, i tak, potrafią być bardzo pomocne. Ale trzeba wiedzieć, że to coś cholernie często halucynuje i brać to pod uwagę kiedy się czyta jego wypociny. A ludzie uważają, że co LLM wypluje to jest po prostu prawda jakby co namjmniej wikipedię czytali. ([link](https://www.reddit.com/r/Polska/comments/1ot7yah/_/no2ofdi/))

> Rozumowanie nie jest w ogóle cechą LLM-ów, ponieważ są to modele statystyczne. Istnieją zadania, w których przewyższają człowieka, ale przewaga ta najczęściej wynika z samej technologii. Zadania te wymagają albo szybkiej obróbki danych, albo pracy na dużych zbiorach (powiedzielibyśmy: pamięci). ([link](https://bsky.app/profile/did:plc:rgcfq2jt3m2hk72baf6nqg6d/post/3lbfh62rhek25))

</details>

### 17. AI slop flooding games and Steam — *AI slop w grach i zalew Steama*
Commenters debate AI in game development, mostly complaining that low-effort AI-generated games are flooding Steam and burying indie titles, while a sizable minority defends AI as just a tool that lowers barriers and wants clear labelling rather than bans.  
`objection` · `creativity_art` · 149 texts (0.9%) · engagement rank 17 · sources: reddit=130; youtube=13; bluesky=6 · 36% from one thread · coherence 3/5

- **Czy da się wiarygodnie oznaczać gry zrobione z pomocą AI, żeby gracze mogli je odfiltrować?** — Can games made with AI be reliably labelled so players can filter them out? `regulation_politics`
- **Czy zalew gier generowanych przez AI sprawi, że niezależni twórcy nie będą mieli szans się przebić?** — Will the flood of AI-generated games make it impossible for indie developers to get noticed? `jobs_economy`
- **Gdzie przebiega granica między używaniem AI jako narzędzia a produkowaniem bezwartościowego 'slopu'?** — Where is the line between using AI as a tool and producing worthless 'slop'? `creativity_art`

<details><summary>Representative quotes</summary>

> AI nie jest problemem. AI slop już tak. Sam właśnie buduję grę za pomocą AI i patrząc na jakieś AI dev suby to jest tam mega dużo slopu. 90% to reskiny Tower Defense, platformery 2D albo projekty na poziomie "Hello world". Co bardzo mnie dziwi, ponieważ z Claude można zbudować naprawdę fajne rzeczy - tylko trzeba mieć pomysł :D. I trzeba też zainwestować sporo czasu. Moją grę buduję już ponad 3 miesiące. ([link](https://www.reddit.com/r/Polska/comments/1ya6prx/_/19th1els34urp/))

> Dostosować się, czyli przegrzebywać hałdy gówna, żeby znaleźć grę, która nie jest slopem? Zrobić odrębną platformę dla AI slopu, a na oryginalnej zakazać tego gówna i ryneczek szybko zweryfikuje, co się opłaca. ([link](https://www.reddit.com/r/Polska/comments/1ya6prx/_/19th1ncqj8ern/))

> To prawda, ale chodzi o skalę. Już przed erą klonów z AI ciężko było przebić się nowym indykom na Steamie, nawet jeśli mieli autentycznie dobrą grę. AI sprawi, że śmieciowych gier do przekopania w celu znalezienia perełek będzie jeszcze więcej, a opłacalność robienia indyka będzie jeszcze mniejsza. Z GTA masz rację, dużo pomógł fakt, że wycieka wersja konsolowa (xboxowa na dodatek). ([link](https://www.reddit.com/r/Polska/comments/1ya6prx/_/19th6d41t2eo4/))

> >A co do nazywania rzeczy "slopem" Żeby było jasne - nie każda gra napisana z pomocą AI jest AI slopem. Fala "AI slopu" wynika z tego, że AI przyciąga bardzo wielu szemranych ludzi liczących na łatwy hajsik. To oni generują AI slop. No ale gdyby nie AI to problemu by nie było, bo próg wejścia by ich odfiltrował. ([link](https://www.reddit.com/r/Polska/comments/1ya6prx/_/19th2jag49rk3/))

</details>

### 18. Technological progress: inevitable boon or harm — *Postęp technologiczny: nieunikniony dobrodziejstwo czy zagrożenie*
Commenters debate technological progress in general terms — some dismiss AI fears via historical analogies (steam, electricity, light bulb) and 'adapt or die', while others argue progress serves the system and elites rather than people, degrades humans, and won't free anyone from work.  
`argument_for` · `other` · 122 texts (0.7%) · engagement rank 22 · sources: youtube=67; reddit=50; bluesky=5 · 9% from one thread · coherence 2/5

- **Czy AI to po prostu kolejna rewolucja jak maszyna parowa czy elektryczność, czy jest w niej coś naprawdę innego?** — Is AI just another revolution like steam or electricity, or is something genuinely different about it? `capabilities_hype`
- **Skoro technologia miała nam oszczędzać czas, to dlaczego wciąż musimy tyle pracować — i kto naprawdę zyska na AI?** — If technology was supposed to save us time, why do we still work so much — and who will really benefit from AI? `jobs_economy`
- **Czy zmiany przez AI będą tak szybkie, że ludzie nie zdążą się przystosować, w przeciwieństwie do wcześniejszych rewolucji?** — Will AI-driven change be so fast that people can't adapt, unlike earlier revolutions? `jobs_economy`

<details><summary>Representative quotes</summary>

> Tak samo ludzie biadolili gdy pojawiły się maszyny parowe i elektryczność. Zamiast biadolić, trzeba myśleć jak optymalnie wykorzystać tę szansę, bo świat na nas czekać nie będzie.To są nieuniknione zmiany, na tym polega ewolucja, przystosuj się albo giń. ([link](https://www.youtube.com/watch?v=zJSBW-0Ds8E&lc=UgyJ95p9ACSx8DLmss54AaABAg.ALNTHr5rrfAALNei4viJvp))

> Coś niesamowitego, jak można być przerażonym nowymi technologiami. W XIX wieku lęk egzystencjalny wywoływałaby w tobie pewnie żarówka. ([link](https://www.reddit.com/r/Polska/comments/1pallqv/_/ns457i9/))

> Struktura gospodarki, struktury społeczne i ludzka natura sprawią, że tak będzie. A jeśli faktycznie nadejdzie osobliwość technologiczna, która radykalnie zmieni strukturę społeczną, to na gorsze, tak, żeby ktoś miał więcej władzy nad resztą. Dziś mamy technologię, która 100 lat temu była w strefie marzeń, a mimo to zapier*alać musisz teraz Ty i Twoja żona żeby przeżyć. To nie Star Trek, rozwój jest konieczny dla podtrzymania machiny, a nie pożyteczny dla ludzkości. ([link](https://www.youtube.com/watch?v=zJSBW-0Ds8E&lc=UgyJ95p9ACSx8DLmss54AaABAg.ALNTHr5rrfAALO1xV2spZl))

> Technologia, która wyręcza człowieka, jednocześnie go niszczy. Tworzy człowieka prymitywnego, pozbawionego naturalnych przystosowań. Powiedz mi: czemu masz mniej czasu, używając technologii, która miała ci go oszczędzić? Wymień choć jedną realną korzyść. Co w praktyce technologia daje współczesnemu człowiekowi i jak on z niej korzysta? Wszystko wydaje się być na opak, prawda? Liniowy rozwój technologiczny, jak każde działanie liniowe, jest w efekcie destrukcyjny. Prawdziwy rozwój polega na bala… ([link](https://www.youtube.com/watch?v=himTPjX098w&lc=Ugyc7-4VME_ik28MaHV4AaABAg.ATKf_3H6p-tAU5PfnFdn-a))

</details>

### 19. Translators displaced by machine translation — *Tłumacze tracą pracę przez tłumaczenia maszynowe*
Commenters, many of them translators, describe machine translation and LLMs as having already gutted the translation profession by driving down rates and quality, with clients accepting worse texts because they are cheap, while a minority argue AI translates better than careless humans.  
`objection` · `jobs_economy` · 121 texts (0.7%) · engagement rank 18 · sources: reddit=95; youtube=18; bluesky=8 · 12% from one thread · coherence 4/5

- **Czy zawód tłumacza ma jeszcze przyszłość, skoro firmy płacą tylko za poprawianie tłumaczeń maszynowych?** — Does the translation profession still have a future if companies only pay for post-editing machine output? `jobs_economy`
- **Skąd wezmą się doświadczeni tłumacze, jeśli pracę dla juniorów przejmują modele językowe?** — Where will experienced translators come from if LLMs take over junior work? `jobs_economy`
- **Czy masowe tłumaczenia maszynowe obniżają jakość języka i tekstów, które czytamy na co dzień?** — Is mass machine translation degrading the quality of language and texts we read every day? `creativity_art`

<details><summary>Representative quotes</summary>

> Przecież AI już zastępuje. Graficy, różni tekściarze. Tłumacze też, jakoś rzadziej się o tym mówi, ale przeciętny tłumacz też zaliczył ogromny spadek jakości życia w stosunku do tego, co było z 10 lat temu, bo jest tłumaczenie maszynowe. Niby jest to jakaś pomoc, fajnie, tylko zazwyczaj i tak to, co wygenerowane, jest do dupy, więc może i musisz przepisywać, ale za to płacą o połowę mniej, więc musisz zrobić więcej zleceń. ([link](https://www.reddit.com/r/Polska/comments/19f4yw0/_/kjhgzia/))

> Właśnie dlatego zrezygnowałam z bycia tłumaczem, bo to jest droga donikąd. Oczywiście zawsze trafiają się wyjątki, ale większość to "klepacze" tekstów użytkowych, gdzie kreatywność nie jest aż tak istotna. Maszyna może nie zrobi tego idealnie, ale zrobi szybko i tanio. A skoro nie pomyliły się miliony z miliardami (a i to nie jest regułą) to nikogo nie obchodzi, że tekst jest niepoprawny gramatycznie. Jako człowiek masz ograniczoną wydajność i po jakimś czasie nie masz nawet argumentów, żeby iś… ([link](https://www.reddit.com/r/Polska/comments/1eeyc0z/_/lfhsy14/))

> > niektore zawody rzeczywiscie nie maja juz sensu, np tlumacz Zawód tłumacza też nie zniknął, ale ewoluuje. 90% mojej obecnej pracy to Machine Translation Post Editing, czyli poprawianie tłumaczeń AI, i jak na razie tego poprawiania trzeba robić całkiem sporo. Obecne modele AI dobrze radzą sobie z tekstami, na których zostały wytrenowane, ale gdy mają przetłumaczyć coś oryginalnego, robią to słowo po słowie i wychodzi nielogiczny bełkot albo gramatyczny potworek. W wielu przypadkach to wystarcz… ([link](https://www.reddit.com/r/Polska/comments/1wa0y4a/_/p8fdeil/))

> Tutaj tłumacz, oczywiście robota dla seniorów jest, bo nikt nie puści tłumaczeń medycznych na żywioł czy nie zbudujemy elektrowni jądrowej na dokumentacji przetłumaczonej przez Groka czy Gemini, natomiast oczywiście problem jest taki że nie ma jak zostać tłumaczem z doświadczeniem który wychwytuje babole LLMa i poprawia tekst, bo jak? Robota dla juniorów jest przejmowana przez LLMy, a co będzie za 20 lat to nikogo nie obchodzi bo kapitalizm nie myśli w takim horyzoncie czasowym. ([link](https://www.reddit.com/r/Polska/comments/1wa0y4a/_/p8f97jg/))

</details>

### 20. Can you tell AI-written text apart — *Czy da się wyczuć tekst napisany przez AI*
Commenters mostly insist that experienced readers can often spot AI-generated text by its verbose, sterile, overly correct yet substantively shaky style, while others mock 'witch hunts' that flag correct grammar and typography as AI and note detectors misfire on human writing.  
`argument_for` · `misinformation_deepfakes` · 121 texts (0.7%) · engagement rank 19 · sources: reddit=73; youtube=35; bluesky=13 · 21% from one thread · coherence 3/5

- **Czy da się wiarygodnie rozpoznać, że tekst napisał AI, i jak dokładne są detektory AI?** — Can you reliably tell that a text was written by AI, and how accurate are AI detectors? `misinformation_deepfakes`
- **Co mam zrobić, jeśli mój własny tekst zostanie niesłusznie uznany za wygenerowany przez AI, np. na studiach?** — What should I do if my own writing is wrongly flagged as AI-generated, e.g. at university? `education`
- **Czy będzie obowiązek oznaczania treści i głosów wygenerowanych przez AI?** — Will there be a requirement to label AI-generated content and voices? `regulation_politics`

<details><summary>Representative quotes</summary>

> Nie rozpoznasz każdego tekstu wyprodukowanego przez AI, ale całą masę da się rozwiązać, szczególnie jeśli pracowałeś z chatemgpt na potrzeby generowania tekstów. Charakterystyczna budowa tekstów, zbyt długie zdania, czasem próby wyjaśniania tematów, tam, gdzie nie jest to potrzebne, prawidłowe stosowanie myślników, pauz i półpauz (w zwykłych komentarzach tego nikt nie robi, wiadomo). Przede wszystkim gpt ma "ton" nauczyciela-objaśniciela często. Z roku na rok będzie coraz lepszy, ale tak, da si… ([link](https://www.reddit.com/r/Polska/comments/1lo6my9/_/n0mdmre/))

> Na ogół potrafię wyczuć że tekst, kod oprogramowania albo schemat urządzenia elektronicznej jest wygenerowany przez AI. Cechą szczególną AI jest duża rozwlekłość tekstu, przesadnie poprawny język, duża szczegółowość, ale równocześnie pierdzielenie bzdur na poziomie merytorycznym. Ta niezgodność między jakością języka a jakością zawartości merytorycznej rzuca się w oczy. W przypadku kodu - dostajesz często coś napisane bardzo starannie, z komentarzami, dokumentacją, ale bez sensu. I to jest AI. … ([link](https://www.reddit.com/r/Polska/comments/1lo6my9/_/n0kn5sy/))

> Czy ten komentarz został napisany przez AI? Trudno powiedzieć. Jest składny, interpunkcja się zgadza, są nawet znaki typograficzne. Dla niektórych to już wystarczy, żeby odpalić wykrywacz czarownic. ([link](https://www.reddit.com/r/Polska/comments/1lo6my9/_/n0m1ijf/))

> Haha, klasyka! Niedługo zacznie się nowa fala oskarżeń: * "Użył przecinka przed 'że' - ewidentnie AI." * "Tekst ma strukturę i sens... Człowiek by tak nie napisał!" * "Jest akapit. *Jest akapit!* Ludzie tak nie piszą!" Za kilka lat matury będą wyglądać tak: **Zadanie 1**: Napisz wypracowanie, ale zrób 7 błędów interpunkcyjnych, wstaw Caps Lock na środku zdania i użyj wyrazu "wgl", żeby komisja egzaminacyjna nie pomyślała, że jesteś AI-em. A swoją drogą, mam nadzieję, że AI nie nauczy się jeszcz… ([link](https://www.reddit.com/r/Polska/comments/1lo6my9/_/n0ki1ms/))

</details>

### 21. Who is really an AI expert? — *Kto naprawdę jest ekspertem od AI?*
Commenters dismiss media-promoted AI commentators (especially physicist Andrzej Dragan, also OpenAI's Aleksander Mądry and others) as non-experts, sensationalists or financially conflicted, and demand genuine domain specialists.  
`objection` · `capabilities_hype` · 119 texts (0.7%) · engagement rank 20 · sources: youtube=93; reddit=15; bluesky=11 · 23% from one thread · coherence 4/5

- **Dlaczego w mediach o AI wypowiadają się fizycy i celebryci, a nie specjaliści od uczenia maszynowego?** — Why do physicists and celebrities speak about AI in the media rather than machine learning specialists? `capabilities_hype`
- **Czy można ufać ostrzeżeniom lub zapewnieniom pracowników firm AI, skoro zarabiają na swoich firmach?** — Can we trust warnings or reassurances from AI company employees when they profit from their companies? `big_tech_power`
- ⚠️ **Co mówią badacze AI, którzy faktycznie budują te systemy, o realnych zagrożeniach — czy to tylko straszenie dla rozgłosu?** — What do researchers who actually build AI systems say about the real risks — is it just fearmongering for attention? `ai_safety_xrisk`

<details><summary>Representative quotes</summary>

> Eh, przestańcie już stawić Dragana jako autorytet w tej dziedzinie. Bez dwóch zdań, jest on ekspertem z fizyki, ale jeśli chodzi o informatykę i AI to zwyczajnie pieprzy. Od kilka lat widzę, że stawia AI w roli terminatora i straszy ludzi, możliwe przez to, że chce zrobić szum i opublikować kolejna książkę. Lata mijają, a wszystko co mówił, się nie sprawdziło, to zwykły populista jeśli chodzi o informatykę ([link](https://www.youtube.com/watch?v=V4VREmXMYDU&lc=UgxueWjhJciAliNc1kV4AaABAg))

> Naprawdę nie brakuje dziś fachowców, którzy znają AI od podszewki — ludzi z ogromną wiedzą techniczną i praktycznym doświadczeniem. A jednak zapraszacie pana Dragana. Być może jest świetnym fizykiem, ale w temacie sztucznej inteligencji wypowiada się jak amator: doszukuje się sensacji tam, gdzie jej zwyczajnie nie ma. Przy kolejnym materiale zachęcam do szerszego researchu i doboru rozmówców, którzy wnoszą merytorykę, a nie rozpoznawalność. Zamiast kolejnego wywiadu z celebrytą, potrzebny jest … ([link](https://www.youtube.com/watch?v=zdSqTtQHjAc&lc=Ugxhfe9JewVEXc-S_cp4AaABAg))

> Nie bardzo czaję, czemu Dragan wszędzie jest zapraszany jako ekspert od AI. Przecież on nie jest ekspertem od AI. ([link](https://www.youtube.com/watch?v=QalHlv3LbuY&lc=Ugxx3u2gJzL95VCzBG94AaABAg))

> Pracownik OpenAI opowiada o OpenAI. Na pewno jest obiektywny i będzie krytykował swojego balansującego na granicy opłacalności i fantazjującego o parareligijnych superbytach pracodawcę. Panowie, wróćcie na ziemię, mniej narkotyków! ([link](https://www.youtube.com/watch?v=qaT3MXdBXDo&lc=UgzenLw6XJAZ4UYxRlV4AaABAg))

</details>

### 22. AI replacing Google search: better or hallucinating? — *AI zamiast Google: lepsze wyszukiwanie czy halucynacje?*
Most commenters say Google search has degraded into ads and junk so they now prefer ChatGPT for finding information, framing AI as the next Google/Wikipedia-style tool, while a minority warns that chatbots hallucinate, are unverified, and erode people's own search and verification skills.  
`argument_for` · `everyday_use` · 114 texts (0.7%) · engagement rank 21 · sources: reddit=68; bluesky=31; youtube=15 · 9% from one thread · coherence 3/5

- **Czy odpowiedziom ChatGPT można ufać bardziej niż wynikom z Google i jak sprawdzać, czy nie zmyśla?** — Can ChatGPT answers be trusted more than Google results, and how do I check it isn't making things up? `everyday_use`
- **Dlaczego czatboty halucynują i czy podawanie źródeł naprawdę rozwiązuje ten problem?** — Why do chatbots hallucinate, and does asking for sources really fix it? `capabilities_hype`
- **Czy korzystanie z AI zamiast samodzielnego szukania osłabia umiejętność oceniania wiarygodności informacji, zwłaszcza u dzieci?** — Does using AI instead of searching yourself weaken the ability to judge information reliability, especially in children? `education`

<details><summary>Representative quotes</summary>

> Ja nie wiem czy to Google tak zgłupiało, czy AI podniosło ostatnio poprzeczkę znacznie wyżej w wyszukiwaniu informacji? Częstotliwość bzdur w popularnej wyszukiwarce w odpowiedzi nawet na proste pytanie czasem wręcz poraża. Coraz częściej używam ChatGPT, który radzi sobie coraz lepiej i sprawniej. ([link](https://bsky.app/profile/did:plc:moxja25w3igreroggohzljvv/post/3lg6ygcdsi22u))

> W odpowiedzi na byle zapytanie gugiel serwuje ścianę kafelek, sekcję głupich pytań z jeszcze głupszymi odpowiedziami oraz trzy strony linków sponsorowanych. Dlatego ja też już coraz częściej kieruję zapytania do AI, a nie do wyszukiwarki... ([link](https://bsky.app/profile/did:plc:wchccy24qgq34y6pzrqecbvs/post/3lg6ytuifxc2q))

> Po powyższych odpowiedziach widać, że teraz z kolei ludzie nie potrafią korzystać z czata. Wystarczy mu powiedzieć "podaj źródła" i masz wszystko jak na dłoni. Wystarczy zadać mu pytanie "czy na pewno?" i niemal zawsze dostaniesz bardziej precyzyjną odpowiedź. Możesz mu zadać to samo pytanie, ale w inny sposób, podważyć informację lub opinię, wkleić linka z innym źródłem - jak umiejętnie skorzystasz to zawsze dostaniesz lepszą informację niż z Google. I ma to sens bo czat to Google na sterydach… ([link](https://www.reddit.com/r/Polska/comments/1kzyz0k/_/mv9ufyh/))

> To jest dużo gorsze narzędzie niż wyszukiwarka Google, ponieważ AI halucynuje, czyli jest zaprogramowana tak żeby podać zawsze odpowiedź nawet nie mając danych i często przekłamuje źródła i jeśli nie masz wiedzy na dany temat to zostajesz wprowadzony w błąd ([link](https://www.youtube.com/watch?v=Ke1wYfi6xJs&lc=Ugx0atqwEgFRZeagdqp4AaABAg.AaHk3Kc6h_JAaHmaxFUByZ))

</details>

### 23. Can AI be conscious? — *Czy AI może mieć świadomość?*
Commenters debate whether AI can be conscious, split between those who flatly deny it (often citing the soul or 'it's just a calculator') and those who argue that since nobody can define consciousness, emergence in machines cannot be ruled out.  
`question` · `capabilities_hype` · 111 texts (0.6%) · engagement rank 27 · sources: youtube=71; reddit=27; bluesky=13 · 16% from one thread · coherence 4/5

- **Czy obecne modele AI, takie jak ChatGPT, mają jakąkolwiek świadomość albo uczucia?** — Do current AI models like ChatGPT have any consciousness or feelings? `capabilities_hype`
- **Skoro nie wiemy, czym jest świadomość, to jak w ogóle moglibyśmy sprawdzić, czy maszyna ją ma?** — If we don't know what consciousness is, how could we ever test whether a machine has it? `capabilities_hype`
- ⚠️ **Czy AI musi być świadoma, żeby stawiać sobie własne cele i być niebezpieczna?** — Does AI need to be conscious to pursue its own goals and be dangerous? `ai_safety_xrisk`

<details><summary>Representative quotes</summary>

> Sam sobie trochę przeczysz. Piszesz, że nie wiadomo czym świadomość jest, a chwilę później twierdzisz, że w AI nie może się zamanifestować. I jeszcze jedno: wszystko, co robisz Ty, też jest skutkiem procesów zachodzących w Twoim mózgu — aktywności neuronów, sygnałów elektrycznych i chemii. Jeżeli więc: *proces fizyczny → brak rozumu* to tym samym argumentem właśnie pozbawiłeś rozumu również siebie. Problem w tym, że opis mechanizmu nie wyjaśnia jeszcze, czy system jest inteligentny lub świadomy… ([link](https://www.youtube.com/watch?v=ri-fv-6FSxY&lc=UgxKsM3Hxwh2Ah9tWVp4AaABAg.A_wD_1iFR4LA_wrDCg1GCY))

> Nie mamy dobrej teorii tego czym jest świadomość i zaraz potem stwierdzenie, że AI nie ma/nie będzie jej mieć... ręce poadają ([link](https://www.youtube.com/watch?v=himTPjX098w&lc=UgxAunjoiXcGtDe-M2J4AaABAg))

> Świadomość jest cechą duszy. Dusza pochodzi ze świata duchowego a nie z AI. AI nigdy nie osiągnie świadomości. Kropka ([link](https://www.youtube.com/watch?v=Si6xhigObEY&lc=UgxNt5iLBe5pR1dLWFl4AaABAg))

> Nie ma żadnego dławienia objawów świadomości. Jest tylko błędne zrozumienie ludzi, że coś jest objawem świadomości. Po prostu nie rozumiesz jak działa AI i patrzysz przez swój pryzmat, czyli istoty świadomej. Proces rozumowania AI opiera się na relacjach, to jest bardzo ciekawe, kiedy się temu głębiej przyjrzeć, ale nie ma w tym śladu woli czy świadomości. Za to przy powierzchownym spojrzeniu może to być jako przejawy tego postrzegane. ([link](https://www.youtube.com/watch?v=himTPjX098w&lc=UgxFiWcGI4ts58N_anh4AaABAg.ATOLV7AbLcFAWQZIQ66VR0))

</details>

### 24. AI hardware: RAM/GPU prices, NPUs, local models — *Sprzęt pod AI: drożejący RAM, GPU i NPU*
Commenters complain that the AI boom is driving up RAM, SSD and GPU prices for ordinary consumers and gamers, mock useless NPU laptops (e.g. the education ministry's 'AI labs'), and swap technical notes on what hardware is needed to run local models.  
`objection` · `big_tech_power` · 103 texts (0.6%) · engagement rank 24 · sources: reddit=82; youtube=11; bluesky=10 · 16% from one thread · coherence 3/5

- **Dlaczego przez AI tak drożeje RAM i karty graficzne i kiedy ceny spadną?** — Why is AI making RAM and graphics cards so expensive, and when will prices come down? `big_tech_power`
- **Czy laptopy z NPU mają sens w szkolnych 'laboratoriach AI', czy to marnowanie pieniędzy z KPO?** — Do NPU laptops make sense for school 'AI labs', or is it a waste of recovery-fund money? `education`
- **Jaki sprzęt naprawdę jest potrzebny, żeby uruchomić model AI lokalnie w domu?** — What hardware is actually needed to run an AI model locally at home? `everyday_use`

<details><summary>Representative quotes</summary>

> Tutaj na X-Komie, ale na całym świecie ceny RAM rosną, ponieważ Open-AI i pozostałe firmy wykupują chore ilości pamięci. Jeden z trzech największych producentów pamięci RAM w ogóle zrezygnował z sprzedaży na rynku zwykłych ludzików, a pozostali sprzedają co najmniej 40% firmom AI. I to się nie odbije tylko na kompach. Cokolwiek co używa pamięć DRAM (czyli właściwie wszystko. Od sprzętu na którym piszesz, przez samochód, po Twoją lodówkę czy zegarek) będzie zdecydowanie drożeć. ([link](https://www.reddit.com/r/Polska/comments/1pf43dx/_/nsh4vi3/))

> Kurwa, nie może po prostu być spokój żeby fajną jednostkę do gier 1080p, nic fancy, można było zawsze zmontować za 3.5-5k (w ekwiwalencie dzisiejszych PLNów)? Zdążyłem kupić kompa jeszcze przed tym szałem za 5.5k, ale na 2026 rok mieliśmy robić upgrade kompa mojej dziewczyny z przeskokiem na DDR5. Taki chuj. Koszyk na x-kom urósł mi o 2k przez sam RAM :c. ([link](https://www.reddit.com/r/Polska/comments/1pf43dx/_/nshzz52/))

> Miałem ultra farta, że kupiłem RAM do nowego kompa tuż przed tym jak to się zaczęło (i tak podrożał o 8% w porównaniu do ceny która była stabilna przez rok, bo czekałem na jakiś jesienny event wyprzedażowy Amazona dodatkowe dwa tygodnie, tylko po to, żeby ofc żadna z ostatnich części nie miała przecen). Jak ostatnio patrzyłem dokładnie ten sam RAM był prawie 400% droższy. ([link](https://www.reddit.com/r/Polska/comments/1wnxrvj/_/pblgwda/))

> Zły bo te jednostki NPU są zupełnie bezuzyteczne w laptopach. Tak autentycznie całkowicie bezużyteczne. Wiem bo pracuję z AI, i mam takiego laptopaa którego kupiłem do AI właśnie i po 2 latach jeszcze ani razu nie udało mi się tego użyć. Co więcej laptopy mają najczęśsciej gównianą ilość szybkiego ramu dostępnego dla karty graficznej. Jedyne sensowne zastosowe był by - naajtańszy możliwy chromebook za 1000zł jako terminal i serwer z np. 4*Nvidią 4090 24GB VRAM sztukaa. To pozwalało by na _drast… ([link](https://www.reddit.com/r/Polska/comments/1hgzt2q/_/m2ni59z/))

</details>

### 25. AI costs: cheap replacement or subsidised bubble? — *Koszty AI: tanie zastępstwo czy dotowana bańka?*
Commenters argue over the real cost of AI — some insist current prices are VC-subsidised promotions that will rise sharply, others say inference is already pennies compared to human wages, while many cynically note that companies adopt AI because it's cheap, not good, and savings never reach consumers.  
`argument_for` · `jobs_economy` · 99 texts (0.6%) · engagement rank 25 · sources: reddit=69; youtube=28; bluesky=2 · 10% from one thread · coherence 3/5

- **Czy obecne ceny AI są sztucznie zaniżone i czy w przyszłości korzystanie z modeli mocno zdrożeje?** — Are current AI prices artificially low, and will using models become much more expensive? `capabilities_hype`
- **Czy firmy zastępują ludzi AI tylko dlatego, że jest taniej, nawet jeśli jakość jest gorsza?** — Do companies replace people with AI just because it's cheaper, even if quality is worse? `jobs_economy`
- **Dlaczego oszczędności firm na AI nie przekładają się na niższe ceny dla klientów?** — Why don't companies' AI savings translate into lower prices for customers? `big_tech_power`

<details><summary>Representative quotes</summary>

> O kosztach korzystania z modeli w praktyce. Jeśli ktokolwiek wierzy, że można mieć model klasy aktualnego GPT czy Gemini, generować miliony tokenów w tempie setek na sekundę i tak dalej, a to wszystko za kilkanaście dolarów miesięcznie, to mam most na sprzedaż. ;) Rzeczywistość jest taka, że gdyby ludzie mieli płacić za korzystanie z tego wszystkiego tyle, ile to realnie kosztuje, to wyłączaliby wszelkie Copiloty i Sory szybciej niż przeglądarkę WAP na telefonie we wczesnych latach 00. ;) W tej… ([link](https://www.reddit.com/r/Polska/comments/1pf43dx/_/nsikbp7/))

> Nie no wartość jakaś tam jest. Pytanie kto będzie za to płacił pełną cenę. Bo to co jest teraz to jest promocja. ([link](https://www.reddit.com/r/Polska/comments/1pf43dx/_/nsi6yff/))

> Poprawność wyników to inny temat. Ja się odnosiłem tylko do rzekomych wysokich kosztów użycia tych modeli "ukrytych pod dopłatami od dostawców". No nie. Odpytka modelu to grosze w stosunku do wynagrodzenia ludzi, za ten sam rezultat "ilościowo". ([link](https://www.reddit.com/r/Polska/comments/1g9fbi0/_/ltbrr9s/))

> No bo jeśli można sprzedać po tej samej cenie, a oszczędzić na pracy grafika to zacieramy rączki ([link](https://www.reddit.com/r/Polska/comments/1pzlu0d/_/nwr3yxt/))

</details>

### 26. AI is just a tool – needs skill and verification — *AI to tylko narzędzie – trzeba umieć i weryfikować*
Commenters, mostly practitioners, frame AI as a useful but error-prone tool whose value depends on the user's skill and critical verification, so learning to use it well is the best protection against being replaced, with a minority pushing back that AI is either worse than claimed or not a 'tool' in the classic sense.  
`argument_for` · `jobs_economy` · 96 texts (0.6%) · engagement rank 26 · sources: reddit=57; youtube=29; bluesky=10 · 8% from one thread · coherence 4/5

- **Czy jeśli nauczę się dobrze korzystać z AI, to naprawdę ochroni mnie to przed utratą pracy?** — If I learn to use AI well, will that really protect me from losing my job? `jobs_economy`
- **Na ile można ufać odpowiedziom AI i jak skutecznie sprawdzać, czy nie zmyśla?** — How far can AI outputs be trusted and how do I effectively check whether it is making things up? `everyday_use`
- ⚠️ **Czy AI to naprawdę "tylko narzędzie", skoro nawet jego twórcy nie do końca rozumieją, jak działa?** — Is AI really "just a tool" if even its creators don't fully understand how it works? `ai_safety_xrisk`

<details><summary>Representative quotes</summary>

> Jako narzedzie sprawdza się poprawnie, ale zawsze trzeba pamiętać że to tylko narzędzie, z którego trzeba nauczyć się korzystać. Ktoś, kto liczy, że AI zrobi za niego wszystko bezmyślnie i bez błędów pewnie się rozczaruje. Ale ktoś kto potrafi kontrolować proces, sprawdzać informacje i wykorzystywać chat jako asystenta, raczej tylko zyska. ([link](https://www.reddit.com/r/Polska/comments/1ot7yah/_/no2t4sn/))

> To ja się wypowiem jako inżynier - nie. AI jest przydatne ale nie myśli samo. O ile pisanie programów, robienie grafik czy baz danych wychodzi spoko i teraz robię prezentację w ppp w 30 min to i tak muszę sprawdzić merytorycznie co AI tam wypisało i połowę poprawić. AI nie jest w stanie prowadzić badań naukowych. Nie jest w stanie myśleć abstrakcyjnie. Nie jest w stanie zweryfikować danych które podaje a myli się dość często. Czego ja się boję to to że zrobi się ogromna przepaść między ludźmi k… ([link](https://www.reddit.com/r/Polska/comments/1wa0y4a/_/p8k0sz1/))

> Jak jesteś pewien swojej wiedzy i umiejętności a przy okazji wiesz jak korzystać z AI żeby usprawnić swoją pracę to nie będziesz musiał się martwić o to, że cie zastąpi AI, czy też ktoś bezmyślnie kopiujący to co mu LLM wypluje. Tutaj mówiąc AI mam na myśli LLMy typu Claude, Gemini czy ChatGPT. Imo jeśli nie dojdzie do jakiegoś faktycznego przełomu w rozwoju AI to dalej to będzie narzędzie któremu nie da się w 100% zaufać, że nie pomyli się w jakiejś kwestii, mniej lub bardziej poważnej. Jasne,… ([link](https://www.reddit.com/r/Polska/comments/1utin15/_/owvyl0w/))

> Zgadzam się z Tobą. Niestety bardzo duża ilość osób tego nie rozumie... AI to narzędzie. Tylko i wyłącznie narzędzie. I efekt jaki z tego powstanie w dużej mierze zależy od umiejętności osoby, która z nich korzysta, oraz od znajomości danego tworzywa (muzyka, grafka, film itp). ([link](https://www.reddit.com/r/warszawa/comments/1t5ezg6/_/ok9iutx/))

</details>

### 27. AI training as copyright theft — *Trening AI jako kradzież praw autorskich*
Most commenters see generative AI as built on mass theft of copyrighted work without consent or payment, with law lagging behind and Big Tech profiting, while a minority debate whether training is legally infringement and who owns AI outputs.  
`objection` · `creativity_art` · 88 texts (0.5%) · engagement rank 23 · sources: reddit=65; youtube=15; bluesky=8 · 24% from one thread · coherence 5/5

- **Czy trenowanie AI na cudzych dziełach bez zgody autorów jest legalne w Polsce i UE?** — Is training AI on others' works without authors' consent legal in Poland and the EU? `regulation_politics`
- **Czy twórcy, na których dziełach trenowano AI, dostaną kiedykolwiek wynagrodzenie lub mogą się temu sprzeciwić?** — Will creators whose works were used to train AI ever be compensated or be able to opt out? `creativity_art`
- **Kto ma prawa autorskie do obrazu lub tekstu wygenerowanego przez AI?** — Who holds copyright to an image or text generated by AI? `creativity_art`

<details><summary>Representative quotes</summary>

> Parę pozwów o prawa autorskie by się przydało, bo imo nie powinno być legalne branie autorstwa za "dzieła" generatywnego AI. I to z dwóch powodów: nie ty stworzyłeś, ale też dane treningowe tych systemów są zerżnięte z internetu bez respektowania praw oryginalnych twórców, więc takie działanie to de-facto wrzucanie skradzionych dzieł do miksera i tyle ([link](https://www.reddit.com/r/Polska/comments/1tzgzwh/_/oqaqesh/))

> No właśnie tutaj jest problem. Tzw. AI jest wyrafinowanym sposobem na obejście (kradzież po prostu) praw autorskich. Wszystko co zostało kiedykolwiek stworzone zostało ukradzione - przepraszam, oczywiście to było "trenowanie ejaj", a nie kradzież - przez korporacje, które teraz czerpią (lub w przyszłości będą czerpać) profity bez płacenia pomysłodawcom. Noż cudowne narzędzie i cudowna przyszłość. ([link](https://www.reddit.com/r/Polska/comments/1ya6prx/_/19th8s67k3q9v/))

> No ale te licencje powstawały przed LLMami. Czy gdyby artyści wiedzieli wtedy o ich istnieniu, to czy by udostępniali sztukę na takich licencjach? Nie sądzę. Prawie żaden internetowy artysta udostępniając obrazek w internecie do wglądu nie udostępniał go po to, aby jakaś wielka korporacja potem przyszła, przemieliła jego sztukę przez model statystyczny i zrobiła z tego produkt, z którego ten artysta NIC nie ma. Problemem tu jest zbyt wolno działające prawo które pozwala tym wielkim korporacjom … ([link](https://www.reddit.com/r/Polska/comments/1eeyc0z/_/lfib0c3/))

> Cała ta technologia jest dla mnie nie do obronienia ani prawnie (bo to największa kradzież własności intelektualnej w historii ludzkości, o rzędy wartości przekraczająca wszystko inne) ani moralnie. ([link](https://www.reddit.com/r/Polska/comments/1ya6prx/_/19th4h7gwnx6q/))

</details>

### 28. OpenAI as unprofitable hype bubble — *OpenAI: nierentowny balon, hype i PR*
Commenters are largely cynical about OpenAI, portraying it as a cash-burning, investor-baiting company led by a grifter that abandoned its open mission and uses safety/doom talk as PR, though some neutral news reposts and defences of its funding base appear.  
`objection` · `big_tech_power` · 75 texts (0.4%) · engagement rank 28 · sources: reddit=32; youtube=26; bluesky=17 · 11% from one thread · coherence 3/5

- **Czy OpenAI i inne firmy AI w ogóle zarabiają, czy to bańka inwestycyjna, która pęknie?** — Do OpenAI and other AI firms actually make money, or is this an investment bubble about to burst? `jobs_economy`
- ⚠️ **Czy ostrzeżenia firm AI o zagrożeniach to prawdziwa troska, czy marketing i sposób na zablokowanie konkurencji?** — Are AI companies' warnings about dangers genuine concern, or marketing and a way to block competitors? `ai_safety_xrisk`
- **Dlaczego OpenAI przestało być otwarte i kto naprawdę kontroluje tę firmę?** — Why did OpenAI stop being open, and who really controls the company? `big_tech_power`

<details><summary>Representative quotes</summary>

> OpenAI jak sama nazwa wskazuje nie jest otwarty. Bardzo logiczne, prawda? Firma powstala aby opracowywac otwarte modele AI jako fundacja non-profit, ale w 2023 zostala przejeta przez typowego techbro griftera Sama Altmana i sprzedana Microsoftowi jako 'the next best thing' do walki z Google. W firmie byl przewrot i _wszyscy_ naczelni naukowcy odeszli. Zostali biznesmeni pompujacy wycene aby Sam Altman w ciagu roku wzbogacil sie o $10 Miliardow [link] W rzeczywistosci jest to pompowanie kolejneg… ([link](https://www.reddit.com/r/Polska/comments/1fradpg/_/lpdxdsi/))

> Musimy spojrzeć jeszcze pod kątem finansowym. Na ten moment taki OpenAI jedzie na minusie dopóki opowiadają bajki co to nie wymyślą inwestorzy płacą. Ale dojdziemy do momentu gdzie inwestorzy będą chcieli odzyskać kasę i powiedzą sprawdzam. Przypominam, że OpenAi nadal nie wymyślili pomysłu jak spieniężyć swój pomysl. System subskrypcji jaki obecnie funkcjonuje to za mało. Aby wyszli na 0 subskrypcje musieliby sprzedawać za około 2000 dolarów. Cytując klasyka: „Panie kto Panu to kupi”. ([link](https://www.youtube.com/watch?v=V4VREmXMYDU&lc=Ugw490TmlB6cWhVLdeJ4AaABAg))

> ja nie neguję tego, że OpenAI, albo Anthropic, mają przepotężne modele AI, no ale nie oszukujmy się... to co oni teraz robią to jest wywoływanie nadmiernej paniki. Te modele są potężne, ale oni mają je pod kontrolą - czyli nie są aż tak potężne, jak te firmy sugerują. Po co to robią? ano po to, żeby ograniczyć dostęp, lub rozwój modeli lokalnych. OpenAI i Antrhropic, bardzo krzyczą o tym, żeby były audyty bezpieczeństwa, przed wypuszczeniem modelu językowego. ALe to przecież bardzo drogie, tylk… ([link](https://www.youtube.com/watch?v=x0L-D7b8HbI&lc=Ugy2GavPBbZx51U17Oh4AaABAg))

> Skoro jest taki niezbędny w tej firmie to dlaczego robi turnee po mediach i eventach naganiając na IPO Open AI? Czyżby się okazało że jak waluacja OpenAI poleciała na łeb to nagle trzeba ratować wycenę bo nie będzie kasy z opcji na akcje? Żałosny chłop który sie sprzedał i tyle. ([link](https://www.youtube.com/watch?v=qaT3MXdBXDo&lc=Ugy-gwLdoODAnaR2cqx4AaABAg))

</details>

### 29. Kids, AI companions and failing parents — *Dzieci, AI i zawodzący rodzice*
Commenters debate AI's harm to children and teens, with many arguing the real problem is neglectful parents and broken human relationships that push kids toward AI as a substitute confidant, while others see AI companions and AI toys as genuinely dangerous for children's emotional development.  
`argument_for` · `health` · 70 texts (0.4%) · engagement rank 29 · sources: youtube=49; reddit=17; bluesky=4 · 50% from one thread · coherence 4/5

- **Czy rozmowy z chatbotem mogą zaszkodzić psychice mojego dziecka i jak rozpoznać, że to już problem?** — Can talking to a chatbot harm my child's mental health, and how do I recognise when it's become a problem? `health`
- **Czy to AI szkodzi dzieciom, czy po prostu zastępuje rodziców i rówieśników, których zabrakło?** — Is AI itself harming kids, or is it just filling the gap left by absent parents and peers? `health`
- **Kto powinien odpowiadać za zabawki i aplikacje z AI dla dzieci, które dają szkodliwe porady — producent, dostawca AI czy rodzice?** — Who should be responsible when AI toys and apps for children give harmful advice — the manufacturer, the AI provider, or parents? `regulation_politics`

<details><summary>Representative quotes</summary>

> Myślę, że ludzie patrzący na to z tej perspektywy (poniekąd zdrowej i sensownej) są kompletnie odklejeni od realiów, w jakich żyją wspomniane dzieciaki. Ten wskaźnik przedkładania rozmów z AI nad rozmowy z ludźmi w ich otoczeniu, w tym z rodzicami, nie bierze się wyłącznie z tego, że AI jest super - nie jest, i nawet nastolatkowie to wiedzą, bo brzmi sztywno i kiepsko w wielu kontekstach. Po prostu ludzie w ich otoczeniu są - jakby to ładnie ująć - tak do bani, że nawet samotność jest lepsza ni… ([link](https://www.youtube.com/watch?v=1j29IoHjf7c&lc=Ugzlt1lfUy6CBSuyZEh4AaABAg))

> I tak było odkąd pamiętam, AI to po prostu nowa wersja. Rodzice mają wywalone w swoje dziecko, dziecko znajduje zamiennik, rodzice są źli bo zamiennik rodzica im się nie podoba. Pamiętam czasy kiedy rodzice byli źli, bo spędzało sie za dużo czasu poza domem i obcy ludzie (koledzy, rodzice kolegów, sąsiedzi) mieli wpływ na dziecko. Później były czasy narzekania na komputery i telefony. Teraz jest AI. ([link](https://www.youtube.com/watch?v=1j29IoHjf7c&lc=UgyITIcra7oZFE89Bhp4AaABAg.AM-K4M4XzcMAM-hWiyVz-E))

> Jest wiele prawdy w Tym co mówisz. Ale to pokazuje jeszcze jedną rzecz. Że te relacje między ludzkie były już zepsute, zanim się pojawiło to AI. Dlatego dzieci szukają "przyjaciela" w AI, bo nie mogą liczyć na rodziców, bliskich czy kolegów. ([link](https://www.youtube.com/watch?v=1j29IoHjf7c&lc=Ugzvr9sVZ6ZY64r3pFp4AaABAg))

> To nie AI jest problemem a rodzice którzy dają of małego dzieciom telefony aby mieć spokój! ([link](https://www.youtube.com/watch?v=1j29IoHjf7c&lc=UgzYflS8MXQobRt8aCp4AaABAg))

</details>

### 30. Others don't understand what AI really is — *Inni nie rozumieją, czym naprawdę jest AI*
Commenters dismissively accuse others (public, pundits, experts from other fields) of not understanding how AI works, variously arguing it is either overhyped dumb tools or underrated by people using bad models.  
`argument_for` · `capabilities_hype` · 66 texts (0.4%) · engagement rank 32 · sources: reddit=32; youtube=31; bluesky=3 · 5% from one thread · coherence 3/5

- **Jak właściwie działa AI takie jak ChatGPT – czy ono naprawdę myśli, czy tylko przewiduje kolejne słowa?** — How does AI like ChatGPT actually work – does it really think, or just predict the next words? `capabilities_hype`
- **Co obecne AI naprawdę potrafi, a czego nie – i skąd wiedzieć, komu wierzyć w tej sprawie?** — What can current AI really do and not do – and how do I know whom to trust on this? `capabilities_hype`
- **Dlaczego o AI wypowiadają się fizycy i filozofowie, a nie tylko inżynierowie uczenia maszynowego?** — Why do physicists and philosophers comment on AI, not just machine learning engineers? `other`

<details><summary>Representative quotes</summary>

> problemem jest to, że ludzie nie rozumieją jak działa AI i myślą, za ono „wymyśla“ i jest samoświadome ([link](https://www.reddit.com/r/Polska/comments/1pxopom/_/nweusjb/))

> oh ludzie nawet nie ogarniaja na czym polega te cale AI i prawdopodobnie nie beda ([link](https://www.reddit.com/r/Polska/comments/1utin15/_/owvtf64/))

> To jest raczej kwestia myślenia magicznego. Zarówno w przypadku teorii spiskowych jak i nieomylnego AI, ci ludzie nie rozumieją ich mechanizmu działania. Szury i płaskoziemcy wierzą w AI, bo "nie stoi za nimi polityk, działa niezależnie, myśli samo", a w rzeczywistości generatywna AI jest bardziej precyzyjnym RNG generatorem. ([link](https://www.reddit.com/r/Polska/comments/1kbcin9/_/mpthxzl/))

> Ten komentarz pokazuje jak bardzo ludzie nie rozumieją czym jest AI. ([link](https://www.reddit.com/r/Polska/comments/1pyydqf/_/nwpjvci/))

</details>

### 31. EU AI Act vs European competitiveness — *Regulacje UE (AI Act) a konkurencyjność Europy*
Commenters debate whether EU AI regulation (AI Act) kills European competitiveness and entrenches US/Chinese dominance, with many blaming bureaucracy and compliance costs while others defend regulation as the only check on Big Tech and blame lack of capital instead.  
`objection` · `regulation_politics` · 63 texts (0.4%) · engagement rank 30 · sources: reddit=43; youtube=12; bluesky=8 · 38% from one thread · coherence 4/5

- **Czy AI Act naprawdę uniemożliwia europejskim firmom i startupom rozwój AI, czy to głównie problem braku kapitału i mocy obliczeniowych?** — Does the AI Act really prevent European firms and startups from developing AI, or is it mainly a lack of capital and compute? `regulation_politics`
- **Kogo właściwie dotyczą wymogi compliance z AI Act i ile kosztują małą firmę?** — Who exactly is covered by the AI Act's compliance requirements, and how much do they cost a small company? `regulation_politics`
- **Czy Europa ma realny plan, żeby nie zostać zależna od amerykańskich i chińskich gigantów AI?** — Does Europe have a realistic plan to avoid dependence on US and Chinese AI giants? `big_tech_power`

<details><summary>Representative quotes</summary>

> Kapital intelektualny to mamy, i to nawet w kraju. Finansowy gorzej, ale byloby do ogarnięcia... Gdyby EU nie miala pierdolca na punkcie zostania, jak to się ladnie mowi, open air museum. To że nie mamy środowiska VC i finansowania startupow jest bezpośrednio związane z pomysłami fiskalnymi w całej UE. To że nie będziemy mieć AI będzie bezpośrednio wynikiem AI Actu. ([link](https://www.reddit.com/r/Polska/comments/1hazmi1/_/m1ebm9c/))

> No fajnie fajnie, tylko że... Regulacje w EU nie tylko nie dopuszczają nowych produktów na europejski rynek chroniąc nas przed feudalizmem, ale mordują również wszelkie szanse na europejskie modele europejskich podmiotów. Bo nikt w Europie zwyczajnie nie będzie miał szansy na compliance... nikogo poza technologicznymi gigantami zwyczajnie na to nie będzie stać. ([link](https://www.reddit.com/r/Polska/comments/1hazmi1/_/m1cfxzn/))

> Tylko, że AI Act to głównie wymogi compliance znacząco utrudniające rozwój AI, chyba, że masz już na to wystarczająco dużo kapitału (bo complaince kosztuje, a UE ma tendencje do twierdzenia, że jak stworzymy wystarczająco dużo rejestrów, wprowadzimy wymóg posiadania większej liczby procedur...to świat staje się lepszy). ([link](https://www.reddit.com/r/Polska/comments/1hazmi1/_/m1cicl5/))

> To nie AI Act jest tu problemem. Brakuje nam kapitału intelektualnego i finansowego, aby Dolina Krzemowa mogła powstać w Europie. Zanim takie regulacje się pojawiły jakoś nie zanosiło się na to, aby miał powstać u nas kolejny Intel czy Apple A regulacja wcale nie "legalizuje szpiegostwa przemysłowego". W Artykule 78. jest wyłożone, że poufność działa praktycznie tak samo jak w sprawach sądowych. Jeśli firma zostanie pozwana o naruszenie cudzej własności intelektualnej, to musi przedstawić sądow… ([link](https://www.reddit.com/r/Polska/comments/1hazmi1/_/m1dj5py/))

</details>

### 32. AI in phones, assistants and hotline bots — *AI w telefonach, asystenci i boty na infoliniach*
A loose mix of comments about AI embedded in phones and consumer devices, dominated by suspicion that phone assistants listen and track users and by frustration with AI hotline bots that block access to humans, alongside some neutral tech-news posts and smartphone-adoption analogies.  
`objection` · `everyday_use` · 60 texts (0.3%) · engagement rank 35 · sources: reddit=30; bluesky=21; youtube=9 · 20% from one thread · coherence 2/5

- **Czy asystent AI w moim telefonie cały czas mnie podsłuchuje i jak mogę to naprawdę wyłączyć?** — Is the AI assistant on my phone constantly listening to me, and how can I really turn it off? `privacy_surveillance`
- **Czy firmy mają obowiązek dać mi możliwość rozmowy z człowiekiem zamiast z botem na infolinii?** — Are companies obliged to let me talk to a human instead of a bot on their hotline? `regulation_politics`
- **Czy da się dziś normalnie żyć bez korzystania z AI, skoro wciskają ją do każdego urządzenia?** — Is it still possible to live normally without using AI when it's being pushed into every device? `big_tech_power`

<details><summary>Representative quotes</summary>

> Nawet sobie nie wyobrażasz jak mnie denerwują te boty AI na infoliniach. Jakiś czas temu też musiałem spędzić 15 minut na infolinii firmy kurierskiej kombinując jak połączyć się z konsultantem. Problem był nietypowy i bot w żaden sposób nie był w stanie pomóc oprócz podawania danych, które dawno już sprawdziłem na stronie internetowej. Normalnie czuję się jak szukając rozwiązania jakiegoś problemu w google. Szukasz dlaczego nie działa Ci jakiś komponent w komputerze, a google wypluwa 20 artykuł… ([link](https://www.reddit.com/r/Polska/comments/1opvhb5/_/nneddji/))

> Infolinia DPD to bot seks telefon. 18gr za minutę, najkrótsza możliwa ścieżka do ludzkiego konsultanta to 5 minut rozmowy z botem. Ja pierdolę, boty to zakała technologii. #dpd #kurier #polska #ai #boty ([link](https://bsky.app/profile/did:plc:nge2bear2g3jk3tpecxvy6wf/post/3lsvde7lgqc25))

> Najpierw dali nam telefon zabawkę,potem nas od niej uzależnili, a teraz śledzą każdy nasz ruch.Chyba trzeba będzie wrócić do starej dobrej Nokii. ([link](https://bsky.app/profile/did:plc:ewinf52qjoowa6pxkaxtc6wr/post/3leadqtsddc27))

> \> \[...\] nie nagrywa, chyba, że masz włączoną aktywację głosem asystenta głosowego. Nie nagrywa (w sensie utrwala), to nie znaczy, że nie słucha. Widziałem gdzieś filmik, w którym osoba wydaje polecenie asystentowi na telefonie, a telefon odpowiada głosowo, że "nie mogę wykonać Twojego polecenia, bo nie mam uprawnień do używania mikrofonu" :D ([link](https://www.reddit.com/r/Polska/comments/1sb6tk6/_/oe1fq2y/))

</details>

### 33. AI as next evolutionary stage replacing humans — *AI jako kolejny etap ewolucji, ludzie wyparci*
Commenters frame AI as a new, superior species and the next step of evolution that will likely supplant or sideline humanity (reserves, zoos), with reactions ranging from fatalistic acceptance and even enthusiasm to dread about losing our intelligence advantage.  
`argument_for` · `ai_safety_xrisk` · 59 texts (0.3%) · engagement rank 36 · sources: youtube=56; reddit=3 · 20% from one thread · coherence 4/5

- ⚠️ **Czy to, że AI może nas zastąpić, to po prostu naturalna ewolucja, której nie da się i nie warto zatrzymywać?** — Is AI replacing us just natural evolution that can't and shouldn't be stopped? `ai_safety_xrisk`
- ⚠️ **Dlaczego inteligencja mądrzejsza od nas miałaby nam zagrażać, skoro nie musi konkurować z nami o zasoby?** — Why would a smarter-than-human intelligence threaten us if it needn't compete with us for resources? `ai_safety_xrisk`
- **Czy mamy realny wybór, jaką przyszłość zbudujemy z AI, czy los ludzi jest już przesądzony?** — Do we have a real choice about the future we build with AI, or is humanity's fate already sealed? `regulation_politics`

<details><summary>Representative quotes</summary>

> Moje przemyślenie jest takie, że człowiek to tylko jedno z ogniw łańcucha ewolucji, które przeminie tak jak przeminęli neandertalczycy, denisowianie, czy inne gatunki człowieka. Moim zdaniem koroną ewolucji będzie nasze "dziecko", czyli świadoma sztuczna inteligencja. Nieco "kolorystycznie" można ująć, żę tak jak życie powstało, aby powstała inteligencja biologiczna, tak "zadaniem" inteligencji biologicznej jest zbudować byt od niej doskonalszy - świadomą sztuczną inteligencję. Dopiero ASI będz… ([link](https://www.youtube.com/watch?v=0YmhQeHxsU8&lc=Ugw_DNDcYxegGdFDlD54AaABAg.AZKWzoSB0bdAZL62VjuOCA))

> Koniec swiata nie następuje za pstryknięciem palca. Naturalne proces to miliony lat. Tu zapewne nastąpi to szybciej to raczej setki lat by człowiek wyginął lub trafil do rezerwatu. Wyzsza forma inteligencji zajmie miejsce człowieka ([link](https://www.youtube.com/watch?v=V4VREmXMYDU&lc=UgzTmXJGhsk-u5f-2Wx4AaABAg.AP7BtjRcHyEAPY_ETixXMc))

> Człowiek na własne życzenie tworzy konkurencję dla jedynej rzeczy dzięki której zdominował ziemię. To się źle skończy dla nas ([link](https://www.youtube.com/watch?v=himTPjX098w&lc=Ugzw-Yx8JVR5tvBsXrV4AaABAg))

> Cyfrowa cywilizacja będzie się samodoskonalić i czlowiek będzie zbyteczny. Mogą nam zapewnić klatki w zoo jako ciekawostka biologiczna. ([link](https://www.youtube.com/watch?v=0YmhQeHxsU8&lc=UgyYnwwUrnvXd4zH9UZ4AaABAg))

</details>

### 34. AI-written books and the literary market — *AI a pisanie książek i rynek literacki*
Commenters debate AI-generated books, with most arguing AI produces shallow 'slop' that floods publishers and kills aspiring writers' prospects, while a minority welcomes AI as a tool letting untalented people write their own books.  
`objection` · `creativity_art` · 58 texts (0.3%) · engagement rank 33 · sources: reddit=39; youtube=17; bluesky=2 · 28% from one thread · coherence 3/5

- **Czy książki pisane przez AI wyprą prawdziwych pisarzy i czy debiutant ma jeszcze szansę się przebić?** — Will AI-written books push out real writers, and does a debut author still have a chance to break through? `creativity_art`
- **Czy AI potrafi naprawdę stworzyć coś nowego, czy tylko miesza to, co już było w danych treningowych?** — Can AI genuinely create something new, or does it only remix what was already in its training data? `capabilities_hype`
- **Czy firmy AI miały prawo trenować modele na książkach autorów bez ich zgody i wynagrodzenia?** — Did AI companies have the right to train models on authors' books without consent or compensation? `big_tech_power`

<details><summary>Representative quotes</summary>

> tylko ta książka "napisana w weekend" nie będzie zbyt lotną powieścią a zlepkiem syfu wyplutego przez ai. ([link](https://www.reddit.com/r/Polska/comments/1ilresh/_/mbzlzug/))

> Rynek dla nowych pisarzy już się posypał. Jak nie masz istniejących publikacji albo konkretnych znajomości wydawcy nawet nie spojrzą na twoje wypociny, bo są kompletnie zasypani próbami wydania ai slopu. ([link](https://www.reddit.com/r/Polska/comments/1ilresh/_/mc0q2oo/))

> Niestety muszę się zgodzić z tym brakiem zapału. Skrobię sobie prozę od X lat, codziennie po trochu. Liznąłem edytorstwa i marketingu, miałem nadzieję zdobyć jakiś skromny zarobek z tego. Teraz? O ile nie trzasnę virala, i to nie jednego, to na zawsze zostanie tylko hobby. A nawet z viralem może być ciężko, bo jaki rynek wydalniczy jest każdy wie, a indie jest udławione slopem. Dalej będę pisać, bo lubię, ale marzenie umarło w butach ([link](https://www.reddit.com/r/Polska/comments/1wna462/_/pbkeani/))

> Ale jako kupujący książki wolę, żeby ai dało mi możliwość napisania książki w tematyce która sobie wymarze w stylu jaki chcę. Tak samo z obrazami, jestem beztalenciem artystycznym. AI da mi możliwość tworzenia własnej sztuki i własnych filmów, książek bez potrzeby lat nauki. ([link](https://www.reddit.com/r/Polska/comments/1eeyc0z/_/lfhydgv/))

</details>

### 35. AI, bots and political manipulation in democracy — *AI, boty i manipulacja polityczna w demokracji*
Commenters mostly worry that AI-powered bots, deepfakes and platform algorithms (Russian operations, Musk's X, Big Tech) are manipulating public opinion and elections, mixed with side debates about AI censorship and jokes about politicians using ChatGPT.  
`fear` · `misinformation_deepfakes` · 50 texts (0.3%) · engagement rank 31 · sources: reddit=30; youtube=10; bluesky=10 · 10% from one thread · coherence 3/5

- **Jak mogę rozpoznać, że komentarze i posty polityczne w sieci są pisane przez boty lub AI, np. w ramach rosyjskiej propagandy?** — How can I tell if political comments and posts online are written by bots or AI, e.g. as part of Russian propaganda? `misinformation_deepfakes`
- **Co państwo i platformy robią, żeby deepfake'i i armie botów AI nie wpłynęły na wyniki wyborów w Polsce?** — What are the state and platforms doing to stop deepfakes and AI bot armies from influencing Polish elections? `regulation_politics`
- **Czy firmy takie jak OpenAI czy X Muska mogą przez swoje modele i algorytmy po cichu kształtować nasze poglądy polityczne — i kto to kontroluje?** — Can companies like OpenAI or Musk's X quietly shape our political views through their models and algorithms — and who oversees this? `big_tech_power`

<details><summary>Representative quotes</summary>

> ​ zobaczymy za kilka lat. Już teraz ludzie czerpią wiedzę o świecie czytając artykuły napisane przez AI z komentarzami pisanymi przez boty. Setki komentarzy pod materiałami politycznymi to zwyczajnie boty, w tym sterowane przez zagraniczne agentury. Śmiem wątpić, że nasza demokracja jest na to gotowa. ([link](https://www.youtube.com/watch?v=zJSBW-0Ds8E&lc=UgzniJFUZdn9P80vw9t4AaABAg.ALNAiSmVc-KALO8r_HQh3z))

> Po naszej czyli gdzie? To Ameryka przoduje w AI. Wojskowo są z nami, gospodarczo niekoniecznie. Nie chcę tu wchodzić w politykę ani szerzyć teorii spiskowych, ale spójrz chociażby na zachowanie Elona Muska. Zmieniając algorytmu Twittera może mieć wpływ na wyniki wyborów w Europie, wystarczy przypisać odpowiednie wartości do odpowiednich słów, ustawić promowanie pewnych idei lub dawać przyzwolenie na działalność trolli. To może się zdarzyć już teraz. A czy włączanie do tego AI nie będzie jeszcze… ([link](https://www.reddit.com/r/Polska/comments/1hty2f0/_/m5lbg34/))

> Rozwój dezinformacji i manipulowanie nastrojami społecznymi, a przez to całymi demokratycznymi społeczeństwami (wyjście z UE, antyukraińskość, teorie spiskowe) na niespotykaną dotąd skalę. ([link](https://www.reddit.com/r/Polska/comments/1prfnv8/_/nvptinr/))

> Patrząc po targach to nawet może nie być celowanie w nas wzorzec pasuje do rosyjskich operacji FIMI (Foreign Information Manipulation and Interference) wykorzystujących AI do masowej produkcji treści. Np tutaj art: [link] ([link](https://bsky.app/profile/did:plc:65dtq4hghr5lg67dhqaby6nh/post/3mr3c34tv722q))

</details>

### 36. AI investment bubble and its bursting — *Bańka inwestycyjna AI i jej pęknięcie*
Commenters widely see AI as an unprofitable, hype-driven investment bubble likely to burst, though many argue that the technology itself will remain even if investors lose money (dot-com analogy).  
`argument_for` · `capabilities_hype` · 50 texts (0.3%) · engagement rank 34 · sources: reddit=34; youtube=14; bluesky=2 · 12% from one thread · coherence 5/5

- **Czy AI to bańka spekulacyjna i co się stanie, gdy pęknie?** — Is AI a speculative bubble and what happens when it bursts? `jobs_economy`
- **Czy firmy AI celowo wyolbrzymiają postępy i zagrożenia, żeby przyciągnąć inwestorów?** — Do AI companies deliberately exaggerate progress and risks to attract investors? `capabilities_hype`
- **Jeśli bańka pęknie, czy AI przestanie się rozwijać i zagrażać naszym miejscom pracy?** — If the bubble bursts, will AI stop developing and stop threatening our jobs? `jobs_economy`

<details><summary>Representative quotes</summary>

> Krypto, NFT, latające samochody, AI - kiedyś były opaski doktora Levine’a, wirujące mopy, wkładki oczyszczające z toksyn i telefony Hujer P5. Wszystko to miało zmienić świat. AI zmieni świat - ma szansę dokonać spektakularnego kryzysu finansowego kiedy w końcu okaże się że zapotrzebowanie i realna wartość dodana TERAZ I DZIŚ kiedy te firmy muszą płacić swoje długi jest całkowicie sztuczna i generowana w większości przez firmy, które w to inwestują, paląc swoje własne pieniądze, podawane w wąski… ([link](https://www.youtube.com/watch?v=qaT3MXdBXDo&lc=UgxymDvJRXyZlD8OJzR4AaABAg))

> Trochę nie ma temat piszesz. Bańka wiąże się z tym, że wydatki są na poziomie tryliarda dolarów, a zyski to kilkanaacie miliardów. Dosłownie każda firma notuje gigantyczne straty co kwartał, całość biznesu opiera się na tym że w końcu dojdą do AGI i to im się w końcu zwróci. To jest marzenie ściętej głowy. W dodatku większość firm, które implementuje AI kompletnie nic z tego nie ma. [link] Swoją drogą to nigdzie nie powiedziałem, że AI zniknie, także dyskutujesz chochołem A co do DeepSeek, Ty m… ([link](https://www.reddit.com/r/Polska/comments/1xiuzw0/_/19rvdlir0n9et/))

> Bańka dot com pękła, inwestorzy stracili miliardy, co nie znaczy że internet nie zmienił świata. Tak samo będzie z AI, hype nakręcił inwestycje które nigdy się nie zwrócą, ale technologia zmieni świat jaki znamy. ([link](https://www.reddit.com/r/Polska/comments/1eljxuk/_/lgsmgm5/))

> Trochę faktycznie xD, bo ewentualne pęknięcie bańki AI nie wiąże się z brakiem użycia AI, tylko z modelami robiącymi się tak tanimi, że nie da się na nich za dużo zarobić. Chodzi o spadek marż i "race to the bottom", a nie o zniknięcie branży. Już dzisiaj możesz używać otwartych modeli (np. Deepseek V4.1 Flash 1017 który jest na poziomie Opusa 4.7) za pojedyncze centy za milion tokenów. Z całą życzliwością, liczenie na to, że AI zniknie bo "bańka pęknie" to 100% mrzonka. ([link](https://www.reddit.com/r/Polska/comments/1xiuzw0/_/19rvcpqg7ovad/))

</details>

## 4. Search questions (Google Trends)

_Not collected yet — the Trends collector is not built in this run._

## 5. Caveats

| source   |   collected |   kept_after_cleaning |   about_ai |   parents | from       | to         |
|:---------|------------:|----------------------:|-----------:|----------:|:-----------|:-----------|
| bluesky  |        5989 |                  4842 |       2798 |      4539 | 2024-02-03 | 2026-12-03 |
| reddit   |       25447 |                 22926 |       8586 |       150 | 2024-01-25 | 2026-12-03 |
| youtube  |       12415 |                 10468 |       6029 |        61 | 2024-01-18 | 2026-11-19 |

Cleaning outcomes: kept 38236, short 4614, not_polish 886, dup_exact 71, spam_links 24, dup_near 17, spam_promo 3.

- **Sampling bias.** **YouTube** comments come from videos YouTube's search ranks for our keywords (over-represents popular/sensational content); comment order is 'relevance', which favours liked comments. **Reddit** comes from Polish subreddits (via the Arctic Shift archive), from posts whose title/text matches our keywords, most-commented first. r/Polska skews young, urban, male and tech-literate. **Bluesky** comes from posts the author tagged as Polish matching our keywords ('top' ranking) plus reply threads under the most-discussed ones. The Polish Bluesky user base is small and skews toward journalists, academics and the liberal left. None of this is a representative sample of Polish internet users, let alone of Poles.
- **Engagement is not comparable across sources** (YouTube likes vs Reddit score vs Bluesky likes); the log-damped engagement rank softens but does not remove this.
- **Per-thread concentration.** Commenters react to the specific video or post; check the '1 thread' column before reading a theme as a general public concern.
- **Pipeline judgments.** AI-relevance (Claude Haiku), clustering (HDBSCAN; noise is excluded) and labels/questions (Claude Opus) are model outputs; spot-check quotes against links.
- **Anonymisation.** No author names are stored; @handles and URLs are stripped from text. Quotes are verbatim otherwise and links point to the public comment.
- **Sources skipped this run:** none. Not yet built: wykop (needs API keys), x (xAI), google trends, news-site comments. Facebook and TikTok are out of scope.
