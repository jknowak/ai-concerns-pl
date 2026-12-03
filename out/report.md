# What Polish internet users say and ask about AI

Corpus: **17413** AI-relevant Polish texts, of which **9015** (52%) fall into **36** clusters; the rest is HDBSCAN noise (too idiosyncratic to group).

## 1. Ranked themes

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

## 2. Questions to answer, by theme

Top 15 themes by size. Questions are inferred ("what would this person need to hear?"), not quoted. ⚠️ marks AI-safety / x-risk.

### 1. Loose cynical quips about AI — *Luźne, cyniczne riposty o AI*
A grab-bag of short, mostly flippant or cynical reply-comments about AI — dismissing fears, mocking hype and slop, joking about deepfakes — with only scattered serious worry.  
`joke_cynicism` · `other` · 1504 texts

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
`objection` · `everyday_use` · 1130 texts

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
`joke_cynicism` · `regulation_politics` · 582 texts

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
`fear` · `jobs_economy` · 508 texts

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
`fear` · `jobs_economy` · 413 texts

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
`joke_cynicism` · `capabilities_hype` · 411 texts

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
`argument_for` · `creativity_art` · 367 texts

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
`fear` · `ai_safety_xrisk` · 338 texts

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
`fear` · `misinformation_deepfakes` · 325 texts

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
`objection` · `creativity_art` · 272 texts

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
`argument_for` · `health` · 260 texts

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
`argument_for` · `jobs_economy` · 254 texts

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
`objection` · `creativity_art` · 246 texts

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
`joke_cynicism` · `misinformation_deepfakes` · 223 texts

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
`question` · `jobs_economy` · 206 texts

- **Kiedy realnie roboty z AI będą w stanie zastąpić ludzi w pracach fizycznych, takich jak hydraulik czy magazynier?** — When will AI robots realistically be able to replace people in physical jobs like plumbing or warehouse work? `jobs_economy`
- **Czy roboty humanoidalne to prawdziwy postęp, czy kolejna obietnica w stylu „za rok” jak autonomiczne auta?** — Are humanoid robots real progress or another 'next year' promise like self-driving cars? `capabilities_hype`
- **Jeśli maszyny przejmą większość pracy, to z czego ludzie będą żyć i kto będzie kupował to, co produkują?** — If machines take over most work, how will people earn a living and who will buy what is produced? `jobs_economy`

<details><summary>Representative quotes</summary>

> Ostatnio gdzieś przeczytałem o humanoidalnych robotach Tesli które mają zostać wyposażone w jakaś tam wersję ai, mają być zdolne do wykonywania podstawowych prac itp. pierwsze Optimusy, bo tak to się chyba ma nazywać, mają zacząć pracować już 2026 i naszły mnie podobne do twoich myśli pt. Jakie jeszcze niespodzianki o rewolucje technologiczne są przed nami. Skoro rynek pracy zostanie zawładnięty przez autonomiczne systemy to gdzie w tym wszystkim znajdzie się miejsce dla człowieka. Jeszcze z pa… ([link](https://www.reddit.com/r/Polska/comments/1eeyc0z/_/lfhphxu/))

> Jeszcze kilka lat popracujesz, zanim totalnie się branża zmieni a branże gdzie trzeba pracować fizycznie bedą najdłużej bezpieczne, ponieważ robotyka mimo wszystko jest w tyle za rozwojem AI. Tak samo jak AI, robotyka w tych demowych wersjach jest bardzo zaawansowana i wydawałoby sie, że już jutro można ludzi zastępować, ale tak nie jest. Masowa produkcja, robotów zdolnych zastępować ludzi jest jeszcze z 5-10 lat przed nami ze względu na koszty produkcji i wytrzymałość materiałów, bateria też m… ([link](https://www.reddit.com/r/Polska/comments/1eeyc0z/_/lfmizw8/))

> Rozwój mechanicznych robotów idzie i w tą stronę, żeby dały radę zrobić wszystkie manualne rzeczy, które ludzie robią. Zaczynali od przerzucania paczek w magazynie, skończą na chirurgach, grabarzach i hydraulikach. Ty jeszcze popracujesz manualnie, ale za 20 lat to już nie wiadomo. ([link](https://www.youtube.com/watch?v=V4VREmXMYDU&lc=UgziXKR125vQGRDNb5F4AaABAg.AP6U3hi3HnaAQM6EhH9S6S))

> Jak się technologia rozwinie to chętniej zatrudnię robota za 1.000.000 zł w swojej hipotetycznej firmie np. brukarskiej czy fabryce Amazonu, niż człowieka (który się leni, musi pić, jeść i chodzić do toalety i do tego oszukuje pracodawcę). Robot będzie pracował 24/7 i nawet nie potrzebuje okien, ani światła bo wszystko widzi w ciemności. Milion złotych podzielony na 120 miesięcy czyli 10 lat to nawet taniej niż zatrudnienie człowieka. What's not to like? ([link](https://www.reddit.com/r/Polska/comments/19f4yw0/_/kjhmrdw/))

</details>

## 3. Search questions (Google Trends)

_Not collected yet — the Trends collector is not built in this run._

## 4. Caveats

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
