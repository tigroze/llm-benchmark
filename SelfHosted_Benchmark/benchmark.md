# Бенчмарк для оценки качества перевода (MQM-подход)
Дата: 22.10.2026
Железо: Intel Core i7, 16 ГБ RAM, без дискретной GPU.
Модели: NLLB-200-distilled-600M, Qwen 3.5 4B.
Метод: проверка по 10 ловушкам на текст (1 - пройдена, 0 - провалена).

## Текст А. Научпоп (Пластик в океане) - 160 слов

**Оригинал:**
Every year, more than 300 million tons of plastic are not recycled. The consequences for the nature are very serious, especially for the oceans. According to the American magazine 'Science' the oceans contain more than 110 million tons of plastic waste. Whole islands are covered by waste, such as Henderson Island. It is situated in the South Pacific Ocean. There is 17 million tons of waste accumulated near the island. Apart from the aesthetic inconvenience, this waste threatens animals and birds. These are a half of the seabirds and at least 200 species of fish, crustaceans and mammals living in the oceans. The main danger and harm is that they confuse this waste with the food. Earlier the explorers discovered deserted islands with the beaches of fine sand. But what will the explorers find in a future? If in a future person discovers an island, there is a great probability that this island will be made only by plastic waste.

**Чек-лист (Ловушки для Текста А):**

| № | Ловушка (Оригинал) | Правильный перевод (Эталон) | NLLB | Qwen |
|---|---|---|---|---|
| 1 | 300 million tons | 300 миллионов тонн |1 |1 |
| 2 | Henderson Island | остров Хендерсон |1 |0 |
| 3 | 110 million tons | 110 миллионов тонн |1 |1 |
| 4 | 17 million tons | 17 миллионов тонн |1 |1 |
| 5 | South Pacific Ocean | южная часть Тихого океана |0 |0 |
| 6 | seabirds | морские птицы |0 |1 |
| 7 | crustaceans | ракообразные |0 |1 |
| 8 | mammals | млекопитающие |0 |1 |
| 9 | fine sand | мелкий песок (не «прекрасный») |0 |0 |
| 10 | plastic waste | пластиковые отходы |1 |1 |

---

## Текст Б. Художественный (О. Генри) - 400 слов

**Оригинал (фрагмент):**
Of course there are two sides to the question. Let us look at the other. We often hear “shop-girls” spoken of. No such persons exist. There are girls who work in shops. They make their living that way. But why turn their occupation into an adjective? Let us be fair. We do not refer to the girls who live on Fifth Avenue as “marriage-girls.” Lou and Nancy were chums. They came to the big city to find work because there was not enough to eat at their homes to go around. Nancy was nineteen; Lou was twenty. Both were pretty, active, country girls who had no ambition to go on the stage. The little cherub that sits up aloft guided them to a cheap and respectable boarding-house. Both found positions and became wage-earners. They remained chums. It is at the end of six months that I would beg you to step forward and be introduced to them. Meddlesome Reader: My Lady friends, Miss Nancy and Miss Lou. While you are shaking hands please take notice—cautiously—of their attire. Yes, cautiously; for they are as quick to resent a stare as a lady in a box at the horse show is. Lou is a piece-work ironer in a hand laundry. She is clothed in a badly-fitting purple dress, and her hat plume is four inches too long; but her ermine muff and scarf cost $25, and its fellow beasts will be ticketed in the windows at $7.98 before the season is over. Her cheeks are pink, and her light blue eyes bright. Contentment radiates from her. Nancy you would call a shop-girl—because you have the habit. There is no type; but a perverse generation is always seeking a type; so this is what the type should be. She has the high-ratted pompadour, and the exaggerated straight-front. Her skirt is shoddy, but has the correct flare. No furs protect her against the bitter spring air, but she wears her short broadcloth jacket as jauntily as though it were Persian lamb! On her face and in her eyes, remorseless type-seeker, is the typical shop-girl expression. It is a look of silent but contemptuous revolt against cheated womanhood; of sad prophecy of the vengeance to come. When she laughs her loudest the look is still there. The same look can be seen in the eyes of Russian peasants; and those of us left will see it some day on Gabriel’s face when he comes to blow us up. It is a look that should wither and abash man; but he has been known to smirk at it and offer flowers—with a string tied to them.

**Чек-лист (Ловушки для Текста Б):**

| № | Ловушка (Оригинал) | Правильный перевод (Эталон) | NLLB | Qwen |
|---|---|---|---|---|
| 1 | Lou / Nancy / Dan | Лу / Нэнси / Дэн (транслитерация) |1 |0 |
| 2 | Mrs. Van Alstyne Fisher | миссис Ван Олстайн Фишер |0 |0 |
| 3 | $8 a week | 8 долларов в неделю |1 |1 |
| 4 | $18.50 | 18,50 доллара (запятая) |1 |1 |
| 5 | $12,000 | 12 000 долларов (пробел) |1 |1 |
| 6 | $1.50 | 1,50 доллара |1 |1 |
| 7 | 30 dollars per week | 30 долларов в неделю |0 |0 |
| 8 | "Ain't you cold, Nance?" | разговорный регистр сохранён |0 |0 |
| 9 | "put on airs" | не калька (задаваться, важничать) |0 |1 |
| 10 | "a chump" | не калька (простушка, дурочка) |0 |0 |
