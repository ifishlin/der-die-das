# Week of 14 Dec 2026 (from the school's taskcards board). Simple German explanations are mine, not the teacher's words.
# Same format as week_2026_11_02.py. Last school week before the Christmas holidays. The Infokiste was empty, so it is left out.
from week_2026_11_02 import item, day, W, HA, LW
from week_2026_11_23 import AG
from week_2026_12_07 import MO as MO_PREV, ADVENT, KLEIDUNG

WDH_BUCHST = MO_PREV['items'][2]  # "Wiederholung des Lesens und Schreibens der bekannten Buchstaben. Lerntheke" — same text as last Monday

KLEIDUNG_WDH = dict(KLEIDUNG, title='Helle und dunkle Kleidung · Wiederholung', zh='複習：冬天穿淺色和深色的衣服',
    original='Helle und dunkle Kleidung im Winter.Wdh', originalZh='冬天的淺色和深色衣服。（複習）',
    originalGram=['Wdh = Wiederholung（複習）的縮寫。原文句點後面沒有空格，照抄。'] + KLEIDUNG['originalGram'])

MO = day('2026-12-14', 'Montag, 14. Dezember', '週一 12/14', [
  ADVENT,
  item('blue', 'Wochenende · Zahlzerlegung · Plusrechnen', '聊週末 · 拆數 · 加法',
       'Wir erzählen uns vom Wochenende und machen weiter mit der Zahlzerlegung und dem Plusrechnen.',
       '我們互相講週末的事，繼續練習拆數和加法。',
       ['vom = von dem。machen weiter mit + 第3格：der Zahlzerlegung（陰性）、dem Plusrechnen（中性）。',
        'das Plusrechnen = 加法（plus + rechnen，動詞當名詞用，大寫）。'],
       [('Sechs ist vier und zwei.', '6 是 4 加 2。', ['und = 加（小學口語說法）。']),
        ('Fünf plus drei ist acht.', '5 加 3 等於 8。', ['plus = 加。ist = 等於。'])],
       [W('das Plusrechnen', '加法', 'ˈplʊsˌʁɛçnən', 'plus = 加，rechnen = 計算', True),
        W('die Zahlzerlegung', '拆數（把數字分成兩部分）', 'ˈtsaːltsɛɐ̯ˌleːɡʊŋ', 'Zahl = 數字，Zerlegung = 拆開', True),
        W('das Wochenende', '週末', 'ˈvɔxn̩ˌʔɛndə')]),
  WDH_BUCHST,
  KLEIDUNG_WDH,
  HA()])

DI = day('2026-12-15', 'Dienstag, 15. Dezember', '週二 12/15', [
  LW(),
  item('blue', 'Unterrichtsbesuch ISP', '實習老師來上課 / 觀課', 'Unterrichtsbesuch der ISP Studenten',
       'ISP 實習學生的觀課。',
       ['der Unterrichtsbesuch = 觀課：有人到教室裡看老師上課。der ISP Studenten：複數第2格（「ISP 學生們的」）。',
        'ISP：我推測是巴登-符騰堡邦師範學院的「Integriertes Semesterpraktikum」（整學期的教學實習）。實習學生上課，指導老師來觀課。',
        '標準寫法會加連字號：ISP-Studenten。'],
       [('Heute kommen Studenten in unsere Klasse.', '今天有大學生來我們班。', ['in unsere Klasse：in + 第4格（進到班上，有方向）。']),
        ('Sie unterrichten und lernen dabei, Lehrer zu werden.', '他們上課，同時學習怎麼當老師。', ['dabei = 同時、在這過程中。zu werden：zu + 原形動詞。'])],
       [W('der Unterrichtsbesuch', '觀課', 'ˈʊntɐʁɪçtsbəˌzuːx', 'Unterricht = 上課，Besuch = 拜訪', True), W('der Student', '大學生', 'ʃtuˈdɛnt', '複數 die Studenten'),
        W('das Praktikum', '實習', 'ˈpʁaktikʊm')]),
  item('yellow', 'Fitnesstraining · Ballspiele', '體能訓練 · 球類遊戲', 'Fitnesstraining und Ballspiele',
       '體能訓練和球類遊戲。',
       ['das Fitnesstraining = 體能訓練。das Ballspiel → die Ballspiele（球類遊戲，複數加 -e）。', '沒有動詞，是課表的簡短寫法。'],
       [('Wir laufen, springen und werfen Bälle.', '我們跑、跳、丟球。', ['werfen = 丟。der Ball → die Bälle（a 變 ä）。']),
        ('Fang den Ball!', '接住球！', ['命令句（對 du）：fangen → fang。den Ball：陽性第4格。'])],
       [W('das Fitnesstraining', '體能訓練', 'ˈfɪtnɛsˌtʁɛːnɪŋ'), W('das Ballspiel', '球類遊戲', 'ˈbalˌʃpiːl', 'Ball = 球，Spiel = 遊戲', True),
        W('fangen', '接（球）', 'ˈfaŋən'), W('werfen', '丟', 'ˈvɛʁfn̩')]),
  HA()])

MI = day('2026-12-16', 'Mittwoch, 16. Dezember', '週三 12/16', [
  item('red', 'Keine Lernwerkstatt', '今天沒有學習工坊', 'Keine Lernwerkstatt',
       '沒有學習工坊。',
       ['kein / keine = 沒有（否定名詞）。die Lernwerkstatt 是陰性，所以用 keine。', '因為今天要去看戲。'],
       [('Heute gibt es keine Lernwerkstatt.', '今天沒有學習工坊。', ['es gibt + 第4格 = 有…。否定用 keine。'])],
       [W('kein', '沒有、不是一個', 'kaɪ̯n'), W('die Lernwerkstatt', '學習工坊', 'ˈlɛʁnˌvɛʁkʃtat', 'Lern = 學習，Werkstatt = 工坊', True)]),
  item('pink', 'Theater Heidelberg', '今天去海德堡市立劇院看戲', 'Wir gehen heute ins Theater der Stadt Heidelberg.',
       '我們今天去海德堡市立劇院。',
       ['ins = in das：去到劇院（第4格，有方向）。', 'der Stadt Heidelberg：第2格（「海德堡市的」）。',
        '德國劇院聖誕節前常演給小學生看的童話劇（Weihnachtsmärchen），我推測是去看這個。'],
       [('Wir fahren mit dem Bus ins Theater.', '我們坐巴士去劇院。', ['mit dem Bus：mit + 第3格。']),
        ('Im Theater sind wir leise und schauen zu.', '在劇院裡我們要安靜地看。', ['zuschauen 是可分動詞：schauen … zu。leise = 安靜、小聲。']),
        ('Am Ende klatschen alle.', '最後大家一起拍手。', ['am Ende = 最後。klatschen = 拍手。'])],
       [W('das Theater', '劇院、戲劇', 'teˈaːtɐ'), W('die Stadt', '城市', 'ʃtat'), W('leise', '安靜、小聲', 'ˈlaɪ̯zə'),
        W('klatschen', '拍手', 'ˈklatʃn̩'), W('das Weihnachtsmärchen', '聖誕童話劇', 'ˈvaɪ̯naxtsˌmɛːɐ̯çən', 'Weihnachten = 聖誕節，Märchen = 童話', True)]),
  AG,
  HA()])

DO = day('2026-12-17', 'Donnerstag, 17. Dezember', '週四 12/17', [
  LW(),
  item('teal', 'Schulversammlung (Eltern eingeladen)', '全校集會 10:15，在體育館（歡迎家長參加）',
       'Schulversammlung um 10.15 Uhr in der Sporthalle - Sie sind herzlich eingeladen.',
       '10:15 在體育館舉行全校集會——誠摯邀請您（家長）參加。',
       ['um 10.15 Uhr：說時間用 um。德國寫時間常用句點：10.15 = 10:15，念 zehn Uhr fünfzehn。',
        'in der Sporthalle：in + 第3格（die → der）。', 'Sie sind herzlich eingeladen：大寫 Sie = 您（這句是對家長說的）。eingeladen = einladen（邀請）的過去分詞。',
        '上週五練習的表演（Auftritt in der Schulversammlung）應該就是這一次。'],
       [('Um Viertel nach zehn treffen sich alle in der Sporthalle.', '十點十五分大家在體育館集合。', ['Viertel nach zehn = 十點十五分（十點過一刻）。sich treffen = 碰面。']),
        ('Unsere Klasse singt ein Lied.', '我們班會唱一首歌。', ['das Lied = 歌。'])],
       [W('die Schulversammlung', '全校集會', 'ˈʃuːlfɛɐ̯ˌzamlʊŋ', 'Schule = 學校，Versammlung = 集會', True), W('die Sporthalle', '體育館', 'ˈʃpɔʁtˌhalə', 'Sport = 運動，Halle = 大廳', True),
        W('einladen', '邀請', 'ˈaɪ̯nˌlaːdn̩'), W('herzlich', '誠摯地', 'ˈhɛʁtslɪç'), W('das Viertel', '四分之一、一刻鐘', 'ˈfɪʁtl̩')]),
  item('blue', 'Lesestunde · Wiederholung aller Buchstaben', '閱讀課 · 複習所有字母', 'Lesestunde und Wiederholung aller Buchstaben.',
       '閱讀時間，並且複習所有字母。',
       ['die Lesestunde = 閱讀課（lesen + Stunde）。', 'aller Buchstaben：複數第2格（「所有字母的」）。'],
       [('In der Lesestunde liest jeder ein Buch.', '閱讀課時每個人讀一本書。', ['lesen → er liest（e 變 ie）。jeder = 每個人。']),
        ('Wir wiederholen alle Buchstaben von A bis Z.', '我們從 A 到 Z 複習所有字母。', ['wiederholen = 複習（不可分）。von … bis … = 從…到…。'])],
       [W('die Lesestunde', '閱讀課', 'ˈleːzəˌʃtʊndə', 'lesen = 讀，Stunde = 一節課', True), W('wiederholen', '複習、重複', 'viːdɐˈhoːlən'),
        W('der Buchstabe', '字母', 'ˈbuːxˌʃtaːbə')]),
  HA()])

FR = day('2026-12-18', 'Freitag, 18. Dezember', '週五 12/18', [
  item('red', 'Weihnachtsgottesdienst · Weihnachtsferien', '聖誕禮拜（10:30，Bergkirche）· 放寒假',
       'Gemeinsamer Weihnachtsgottesdienst um 10.30 Uhr in der Bergkirche. Wir spielen und verabschieden uns in die Weihnachtsferien.',
       '10:30 在 Bergkirche（山上教堂）一起做聖誕禮拜。我們玩遊戲，然後互相道別，放聖誕假期。',
       ['gemeinsam = 一起的。Gemeinsamer Weihnachtsgottesdienst：陽性，沒有冠詞，形容詞加 -er。',
        'um 10.30 Uhr = 10:30（zehn Uhr dreißig 或 halb elf）。in der Bergkirche：in + 第3格。',
        'sich verabschieden = 道別。in die Weihnachtsferien：in + 第4格（進入假期，有方向）。die Ferien 只有複數。'],
       [('Wir gehen zusammen in die Kirche.', '我們一起去教堂。', ['in die Kirche：in + 第4格（有方向）。']),
        ('Frohe Weihnachten und schöne Ferien!', '聖誕快樂，假期愉快！', ['Weihnachten、Ferien 這裡都當複數用，形容詞加 -e。']),
        ('Tschüss, bis nächstes Jahr!', '再見，明年見！', ['bis = 到…（再見）。nächstes Jahr：中性第4格，表示時間。'])],
       [W('der Gottesdienst', '禮拜', 'ˈɡɔtəsˌdiːnst'), W('die Kirche', '教堂', 'ˈkɪʁçə'), W('gemeinsam', '一起的', 'ɡəˈmaɪ̯nzaːm'),
        W('sich verabschieden', '道別', 'fɛɐ̯ˈʔapʃiːdn̩'), W('die Weihnachtsferien', '聖誕假期', 'ˈvaɪ̯naxtsˌfeːʁi̯ən', 'Weihnachten = 聖誕節，Ferien = 假期', True)]),
  HA()])

DAYS_NEW = [MO, DI, MI, DO, FR]
