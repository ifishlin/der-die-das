# Week of 7 Dec 2026 (from the school's taskcards board). Simple German explanations are mine, not the teacher's words.
# Same format as week_2026_11_02.py. The Infokiste was empty this week, so it is left out.
# The board's Wednesday header reads "Mittwoch, . Dezember" (number missing); it is 9 Dec.
from week_2026_11_02 import item, day, W, HA, LW, KUNST, REL
from week_2026_11_23 import AG, HA_SING
from week_2026_11_30 import MO as MO_PREV

ADVENT = MO_PREV['items'][0]  # "Adventssingen und danach Lernwerkstatt." — same text as last Monday

KLEIDUNG = item('green', 'Helle und dunkle Kleidung', '冬天穿淺色和深色的衣服', 'Helle und dunkle Kleidung im Winter.',
    '冬天的淺色和深色衣服。',
    ['hell = 淺色、亮；dunkel = 深色、暗。放在名詞前要加字尾：helle、dunkle（dunkel 去掉 e 再加 -e）。',
     'die Kleidung = 衣服（不可數，陰性）。im Winter：im = in dem。整句沒有動詞，是課表的簡短寫法。',
     '我推測是常識課在講：天黑得早，穿淺色衣服或反光條，車子比較容易看到你。'],
    [('Im Winter ist es früh dunkel.', '冬天天黑得早。', ['Im Winter 放句首，動詞排第二：ist es。']),
     ('Mit heller Kleidung sehen dich die Autos besser.', '穿淺色衣服，車子比較看得到你。', ['mit heller Kleidung：mit + 第3格，沒有冠詞時形容詞加 -er。', 'dich = 你（第4格）。']),
     ('Dunkle Kleidung sieht man im Dunkeln schlecht.', '深色衣服在暗處很難看清楚。', ['im Dunkeln = 在暗處（形容詞當名詞用，大寫）。', 'man = 人們、大家。'])],
    [W('hell', '淺色的、亮的', 'hɛl'), W('dunkel', '深色的、暗的', 'ˈdʊŋkl̩'), W('die Kleidung', '衣服', 'ˈklaɪ̯dʊŋ'),
     W('der Winter', '冬天', 'ˈvɪntɐ'), W('der Reflektor', '反光片', 'ʁeˈflɛktoːɐ̯')])

MO = day('2026-12-07', 'Montag, 7. Dezember', '週一 12/07', [
  ADVENT,
  item('blue', 'Wochenende · Zahlzerlegung · Plusrechnen · Nikolaus', '聊週末 · 拆數 · 加法 · 聖尼古拉斯來了',
       'Wir erzählen uns vom Wochenende und machen weiter mit der Zahlzerlegung und dem Plusrechnen.Heute kommt auch noch der Nikolaus.',
       '我們互相講週末的事，繼續練習拆數和加法。今天聖尼古拉斯也會來。',
       ['vom = von dem。machen weiter mit + 第3格：der Zahlzerlegung（陰性）、dem Plusrechnen（中性）。',
        'das Plusrechnen = 加法（plus + rechnen，動詞當名詞用，大寫）。',
        'Heute 放句首，動詞排第二：kommt。auch noch = 還、另外還有。原文句點後面沒有空格，照抄。',
        '上週五說的「Am Montag kommt der Nikolaus」就是今天 12/7。'],
       [('Drei plus vier ist sieben.', '3 加 4 等於 7。', ['plus = 加。ist = 等於。']),
        ('Der Nikolaus bringt den Kindern kleine Geschenke.', '聖尼古拉斯帶小禮物給孩子們。', ['bringen + 第3格（給誰：den Kindern）+ 第4格（什麼：kleine Geschenke）。'])],
       [W('das Plusrechnen', '加法', 'ˈplʊsˌʁɛçnən', 'plus = 加，rechnen = 計算', True),
        W('die Zahlzerlegung', '拆數（把數字分成兩部分）', 'ˈtsaːltsɛɐ̯ˌleːɡʊŋ', 'Zahl = 數字，Zerlegung = 拆開', True),
        W('der Nikolaus', '聖尼古拉斯', 'ˈnɪkolaʊ̯s'), W('das Geschenk', '禮物', 'ɡəˈʃɛŋk', '複數 die Geschenke')]),
  item('red', 'Wiederholung Buchstaben · Lerntheke', '複習學過的字母（讀和寫）· 學習檯',
       'Wiederholung des Lesens und Schreibens der bekannten Buchstaben. Lerntheke',
       '複習讀和寫已經學過的字母。學習檯。',
       ['die Wiederholung = 複習。des Lesens und Schreibens：中性第2格，加 -s（「讀和寫的」）。',
        'der bekannten Buchstaben：複數第2格（「已經認識的字母的」）。bekannt = 認識的、熟悉的。',
        '最後的 Lerntheke 單獨一個字，表示用學習檯來練。'],
       [('Wir lesen und schreiben alle Buchstaben noch einmal.', '我們把所有字母再讀一次、寫一次。', ['noch einmal = 再一次。']),
        ('Welche Buchstaben kennst du schon?', '你已經認識哪些字母了？', ['welche = 哪些（複數）。schon = 已經。'])],
       [W('die Wiederholung', '複習', 'viːdɐˈhoːlʊŋ'), W('bekannt', '認識的、熟悉的', 'bəˈkant'),
        W('die Lerntheke', '學習檯', 'ˈlɛʁnˌteːkə', 'Lern = 學習，Theke = 櫃檯', True)]),
  KLEIDUNG,
  HA()])

DI = day('2026-12-08', 'Dienstag, 8. Dezember', '週二 12/08', [
  LW(),
  item('blue', 'Lerntheke Zahlenraum bis 10 · Lies-Mal', '10 以內的數學檯 · Lies-Mal 讀題練習',
       'Lerntheke im Zahlenraum bis 10 und Lies – Mal–Übungen.',
       '10 以內數字的學習檯，還有 Lies-Mal 練習。',
       ['der Zahlenraum bis 10 = 0 到 10 的數字範圍。im = in dem。',
        'Lies-Mal：lies = 讀（lesen 對 du 的命令式），mal = 畫（malen 對 du 的命令式）。我推測是「讀一句話，照著畫出來」的練習本。',
        'die Übung → die Übungen（練習）。'],
       [('Lies den Satz und mal das Bild.', '讀這句話，然後畫出圖來。', ['lesen → lies（e 變 ie）；malen → mal。都是對 du 的命令式。']),
        ('Male drei rote Äpfel.', '畫三顆紅蘋果。', ['der Apfel → die Äpfel（複數 a 變 ä）。'])],
       [W('der Zahlenraum', '數字範圍', 'ˈtsaːlənˌʁaʊ̯m', 'Zahlen = 數字，Raum = 空間', True), W('die Übung', '練習', 'ˈyːbʊŋ'),
        W('lesen', '讀', 'ˈleːzn̩'), W('malen', '畫畫', 'ˈmaːlən')]),
  HA()])

MI = day('2026-12-09', 'Mittwoch, 9. Dezember', '週三 12/09', [
  LW(),
  item('blue', 'größer und kleiner', '介紹「大於 >」和「小於 <」', 'Einführung größer< und >kleiner.',
       '介紹「比較大」和「比較小」的符號。',
       ['die Einführung = 介紹、引入。größer = 比較大（groß 的比較級，o 變 ö）；kleiner = 比較小（klein + -er）。',
        '原文寫「größer< und >kleiner」，符號的位置照抄。數學上 5 > 3 讀作「5 ist größer als 3」，3 < 5 讀作「3 ist kleiner als 5」。'],
       [('Fünf ist größer als drei.', '5 比 3 大。', ['größer als = 比…大。']),
        ('Zwei ist kleiner als acht.', '2 比 8 小。', ['kleiner als = 比…小。']),
        ('Das Krokodil frisst immer die größere Zahl.', '鱷魚的嘴巴永遠朝向比較大的數字。', ['德國小學常用鱷魚嘴來記 > 和 <。fressen → es frisst（動物吃東西）。'])],
       [W('größer', '比較大', 'ˈɡʁøːsɐ'), W('kleiner', '比較小', 'ˈklaɪ̯nɐ'), W('die Einführung', '介紹、引入', 'ˈaɪ̯nˌfyːʁʊŋ'),
        W('das Krokodil', '鱷魚', 'kʁokoˈdiːl')]),
  KUNST(),
  AG,
  HA()])

DO = day('2026-12-10', 'Donnerstag, 10. Dezember', '週四 12/10', [
  LW(),
  item('blue', 'Nächster Buchstabe · Mathelerntheke', '認識下一個字母 · 繼續數學學習檯',
       'Einführung des nächsten Buchstaben. Weiter mit der Mathelerntheke.',
       '介紹下一個字母。繼續做數學學習檯。',
       ['des nächsten Buchstaben：第2格。課本寫法是 Buchstabens，老師寫 Buchstaben，口語兩種都常見。',
        'Weiter mit der Mathelerntheke：省略動詞的簡短寫法（= Wir machen weiter mit …）。mit + 第3格：die → der。'],
       [('Heute lernen wir einen neuen Buchstaben kennen.', '今天認識一個新字母。', ['kennenlernen 是可分動詞：lernen … kennen。']),
        ('Danach rechnen wir an der Mathelerntheke.', '之後我們在數學學習檯算數。', ['Danach 放句首，動詞排第二：rechnen wir。'])],
       [W('der Buchstabe', '字母', 'ˈbuːxˌʃtaːbə'), W('die Mathelerntheke', '數學學習檯', 'ˈmatəˌlɛʁnteːkə', 'Mathe = 數學，Lerntheke = 學習檯', True),
        W('rechnen', '計算', 'ˈʁɛçnən')]),
  KLEIDUNG,
  HA_SING])

FR = day('2026-12-11', 'Freitag, 11. Dezember', '週五 12/11', [
  item('red', 'Weihnachtstrainingsheft · Auftritt', '聖誕練習本（數學和德文）· 準備全校集會的表演',
       'Weiterarbeit mit dem Weihnachtstrainingsheft. Gemischte Aufgaben Mathe und Deutsch. Wir üben für unseren Auftritt in der Schulversammlung.',
       '繼續寫聖誕練習本，數學和德文的題目混在一起。我們練習在全校集會上的表演。',
       ['mit dem Weihnachtstrainingsheft：mit + 第3格（das Heft，中性）。',
        'gemischt = 混合的。Gemischte Aufgaben：複數，沒有冠詞，形容詞加 -e。',
        'üben für + 第4格：für unseren Auftritt（der Auftritt，陽性第4格 → unseren）。in der Schulversammlung：in + 第3格。'],
       [('In der Schulversammlung singen wir vor allen Kindern.', '全校集會時我們在所有小朋友面前唱歌。', ['vor + 第3格（在…前面，地點）：vor allen Kindern。']),
        ('Wir üben jeden Tag, damit es gut klappt.', '我們每天練習，這樣才會表演得好。', ['damit = 為了（從句，動詞放最後：klappt）。', 'klappen = 順利（口語）。'])],
       [W('das Weihnachtstrainingsheft', '聖誕練習本', 'ˈvaɪ̯naxtsˌtʁɛːnɪŋsˌhɛft', 'Weihnachten = 聖誕節，Training = 練習，Heft = 本子', True),
        W('gemischt', '混合的', 'ɡəˈmɪʃt'), W('der Auftritt', '表演、上台', 'ˈaʊ̯fˌtʁɪt'),
        W('die Schulversammlung', '全校集會', 'ˈʃuːlfɛɐ̯ˌzamlʊŋ', 'Schule = 學校，Versammlung = 集會', True), W('üben', '練習', 'ˈyːbn̩')]),
  REL(),
  HA()])

DAYS_NEW = [MO, DI, MI, DO, FR]
