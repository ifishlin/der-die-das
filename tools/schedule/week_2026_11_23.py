# Week of 23 Nov 2026 (from the school's taskcards board). Simple German explanations are mine, not the teacher's words.
# Same format as week_2026_11_02.py. The Infokiste is a weekend wish, so it goes at the end of Friday.
from week_2026_11_02 import item, day, W, HA, LW, REL
from week_2026_11_09 import MI as MI_09

AG = MI_09['items'][3]  # "AG Soziale Spiele mit Herrn Vesper." — same text as before

INFO = item('teal', 'Infokiste: Adventswochenende', '資訊箱：老師的祝福（給家長）', 'Ich wünsche Ihnen ein schönes, erstes Adventswochenende.....',
       '祝您有一個美好的第一個將臨期週末。',
       ['ich wünsche Ihnen + 第4格 = 我祝您…。Ihnen（大寫）是 Sie 的第3格，老師對家長用敬語。',
        'ein schönes, erstes Adventswochenende：中性第4格，兩個形容詞都加 -es。',
        'Advent = 將臨期：聖誕節前的四個星期日。今年第一個 Advent 是 11 月 29 日（星期日）。'],
       [('Bald ist der erste Advent.', '很快就是第一個將臨期主日。', ['Bald 放句首，動詞排第二：ist。', 'der erste Advent：陽性主格，形容詞加 -e。']),
        ('Viele Familien zünden dann die erste Kerze am Adventskranz an.', '很多家庭會在將臨期花圈上點第一根蠟燭。', ['anzünden 是可分動詞：zünden … an。', 'am Adventskranz：an + 第3格（der Kranz → dem Kranz → am）。']),
        ('Die Lehrerin wünscht allen ein schönes Wochenende.', '老師祝大家週末愉快。', ['wünschen + 第3格（給誰）+ 第4格（什麼）。allen = 大家（第3格複數）。'])],
       [W('der Advent', '將臨期（聖誕節前的四週）', 'atˈvɛnt'), W('das Adventswochenende', '將臨期的週末', 'atˈvɛntsˌvɔxn̩ʔɛndə', 'Advent + Wochenende', True),
        W('wünschen', '祝、希望', 'ˈvʏnʃn̩'), W('der Adventskranz', '將臨期花圈（插四根蠟燭）', 'atˈvɛntsˌkʁants'), W('die Kerze', '蠟燭', 'ˈkɛʁtsə')])

MO = day('2026-11-23', 'Montag, 23. November', '週一 11/23', [
  LW(),
  item('blue', 'Wochenende · Schüttelzahlen', '聊週末 · 搖數字（拆數）', 'Wir erzählen uns vom Wochenende und machen mit den Schüttelzahlen (Zahlzerlegung) weiter.',
       '我們互相講週末的事，然後繼續做「搖數字」（把數字拆開）。',
       ['vom = von dem（von + 第3格）。', 'weitermachen mit + 第3格 = 繼續做…；可分動詞：machen … weiter。den Schüttelzahlen 是複數第3格加 -n。',
        'Schüttelzahlen = schütteln（搖）+ Zahlen（數字）。我推測是把幾個東西放在盒子裡搖，看兩邊各有幾個，練習把一個數拆成兩個數（Zahlzerlegung），例如 6 = 4 + 2。'],
       [('Zuerst erzählst du vom Wochenende.', '先說說你週末做了什麼。', ['Zuerst 放句首，動詞排第二：erzählst du。']),
        ('Wir schütteln sechs Plättchen in einer Schachtel.', '我們把六個小圓片放在盒子裡搖。', ['schütteln = 搖。in einer Schachtel：in + 第3格（die Schachtel → einer Schachtel）。', 'das Plättchen → die Plättchen（複數不變）。']),
        ('Vier liegen links, zwei liegen rechts: Sechs ist vier und zwei.', '左邊四個、右邊兩個：6 是 4 加 2。', ['links = 左邊，rechts = 右邊。', 'und = 加（小學口語說法，也可以說 plus）。'])],
       [W('die Schüttelzahl', '搖數字（拆數練習）', 'ˈʃʏtl̩ˌtsaːl', 'schütteln = 搖，Zahl = 數字', True), W('die Zahlzerlegung', '拆數（把數字分成兩部分）', 'ˈtsaːltsɛɐ̯ˌleːɡʊŋ', 'Zahl = 數字，Zerlegung = 拆開', True),
        W('schütteln', '搖', 'ˈʃʏtl̩n'), W('das Plättchen', '小圓片', 'ˈplɛtçən'), W('die Schachtel', '盒子', 'ˈʃaxtl̩')]),
  item('red', 'Rutschenlesen', '練習「滑梯讀法」', 'Wir üben das "Rutschenlesen" mit allen buchstaben, die wir gelernt haben.',
       '我們用學過的所有字母練習「滑梯讀法」。',
       ['das Rutschenlesen：die Rutsche（滑梯）+ lesen（讀）。我推測是把字母的音連起來念，像溜滑梯一樣一路滑下去（例如 M-a → Ma），不要一個一個斷開。',
        'mit allen Buchstaben：mit + 第3格複數，all 加 -en。原文 buchstaben 是小寫，名詞應該大寫。',
        'die wir gelernt haben：關係子句，助動詞 haben 放最後。'],
       [('Beim Rutschenlesen ziehst du die Laute zusammen.', '滑梯讀法就是把音連在一起念。', ['beim = bei dem。zusammenziehen 是可分動詞：ziehst … zusammen。']),
        ('Mmmm – aaaa: Ma!', 'Mmmm——aaaa：Ma！', ['先拉長 M 的音，不停頓滑到 a，就念出 Ma。']),
        ('Wir lesen mit allen Buchstaben, die wir schon kennen.', '我們用已經認識的所有字母來念。', ['die wir schon kennen：關係子句，動詞放最後。'])],
       [W('die Rutsche', '溜滑梯', 'ˈʁʊtʃə'), W('das Rutschenlesen', '滑梯讀法（把音連起來念）', 'ˈʁʊtʃn̩ˌleːzn̩', 'Rutsche = 滑梯，lesen = 讀', True),
        W('der Laut', '音', 'laʊ̯t'), W('zusammenziehen', '連起來、拉在一起', 'tsuˈzamənˌtsiːən')]),
  HA()])

DI = day('2026-11-24', 'Dienstag, 24. November', '週二 11/24', [
  LW(),
  item('yellow', 'Fitnesstraining · Ballparcours', '體能訓練 · 球類障礙路線', 'Wir machen Firnesstraining und erobern einen Ballparcours.',
       '我們做體能訓練，還要闖過一條球類障礙路線。',
       ['原文的 Firnesstraining 是打錯字，應該是 Fitnesstraining（體能訓練）。',
        'erobern = 攻下、征服；這裡是「闖關完成」的意思。', 'einen Ballparcours：陽性第4格。Parcours 念 [paʁˈkuːɐ̯]，s 不發音。'],
       [('Im Sport machen wir Fitnesstraining.', '體育課做體能訓練。', ['Im Sport 放句首，動詞排第二：machen wir。']),
        ('Beim Ballparcours wirfst, fängst und prellst du Bälle.', '球類障礙路線要丟球、接球、拍球。', ['werfen → du wirfst（e 變 i）；fangen → du fängst（a 變 ä）；prellen = 拍（球）。', 'der Ball → die Bälle（a 變 ä，加 -e）。']),
        ('Wer schafft alle Stationen?', '誰能完成所有關卡？', ['schaffen = 完成、做到。die Station → die Stationen（關卡、站）。'])],
       [W('das Fitnesstraining', '體能訓練', 'ˈfɪtnɛsˌtʁɛːnɪŋ', 'Fitness + Training', True), W('erobern', '攻下、征服', 'ɛɐ̯ˈʔoːbɐn'),
        W('der Ballparcours', '球類障礙路線', 'ˈbalpaʁˌkuːɐ̯', 'Ball = 球，Parcours = 障礙路線', True), W('werfen', '丟', 'ˈvɛʁfn̩', 'du wirfst'),
        W('der Ball', '球', 'bal', '複數 die Bälle'), W('die Station', '站、關卡', 'ʃtaˈtsi̯oːn')]),
  item('blue', 'Mathetrainingsheft · Deutschlerntheke', '數學練習本 · 德文學習檯', 'Weiterarbeit im Mathetrainingsheft und an der Deutschlerntheke.',
       '繼續寫數學練習本，也繼續做德文學習檯。',
       ['Weiterarbeit = 繼續做（名詞）。im = in dem：im Mathetrainingsheft（das Heft）。', 'an der Deutschlerntheke：an + 第3格（die → der）。'],
       [('Wir arbeiten im Mathetrainingsheft weiter.', '我們繼續寫數學練習本。', ['weiterarbeiten 是可分動詞：arbeiten … weiter。']),
        ('Danach gehst du an die Deutschlerntheke.', '然後你去德文學習檯。', ['an die + 第4格：表示「去到」那裡（有方向）。比較 an der（第3格）= 在那裡。'])],
       [W('das Mathetrainingsheft', '數學練習本', 'ˈmatəˈtʁɛːnɪŋsˌhɛft', 'Mathe = 數學，Trainingsheft = 練習本', True),
        W('die Deutschlerntheke', '德文學習檯', 'ˈdɔɪ̯tʃˌlɛʁnteːkə', 'Deutsch = 德文，Lerntheke = 學習檯', True)]),
  item('white', 'Hausaufgaben: Geschenk für den Adventskalender', '回家作業：記得準備班上將臨期日曆的小禮物（給家長）',
       'Hausaufgaben: Bitte denken Sie an das Geschenkchen für den Adventskalender..:)',
       '回家作業：請記得準備給（班上）將臨期日曆的小禮物 :)',
       ['Bitte denken Sie an + 第4格 = 請您記得…。Sie（大寫）是對家長的敬語。這句是寫給家長的。',
        'das Geschenkchen = 小禮物（Geschenk + -chen，-chen 表示「小」，一律是中性 das）。',
        'für den Adventskalender：für + 第4格。Adventskalender = 將臨期日曆，12/1 到 12/24 每天打開一格；班上應該是每個孩子準備一份小禮物放進去，詳細請看老師的通知。'],
       [('Jedes Kind bringt ein kleines Geschenk mit.', '每個孩子帶一個小禮物來。', ['mitbringen 是可分動詞：bringt … mit。', 'ein kleines Geschenk：中性第4格，形容詞加 -es。']),
        ('Im Adventskalender gibt es jeden Tag ein Türchen.', '將臨期日曆每天有一個小門可以打開。', ['jeden Tag = 每天（第4格表示時間）。', 'das Türchen = 小門（Tür + -chen）。']),
        ('Vom ersten bis zum vierundzwanzigsten Dezember.', '從 12 月 1 日到 24 日。', ['vom … bis zum … = 從…到…。日期用序數：ersten、vierundzwanzigsten。'])],
       [W('das Geschenk', '禮物', 'ɡəˈʃɛŋk'), W('das Geschenkchen', '小禮物', 'ɡəˈʃɛŋkçən', 'Geschenk + -chen（小）', True),
        W('der Adventskalender', '將臨期日曆', 'atˈvɛntskaˌlɛndɐ'), W('das Türchen', '小門', 'ˈtyːɐ̯çən'), W('mitbringen', '帶來', 'ˈmɪtˌbʁɪŋən')])])

KUNST_DEKO = item('pink', 'Kunst · Fensterdeko', '美術課：把窗戶裝飾做完（Scheldt 老師）', 'Kunst mit Frau Scheldt - Fertigstellung der Fensterdeko.',
       '美術課（Scheldt 老師）——完成窗戶裝飾。',
       ['Kunst mit Frau Scheldt：mit + 第3格。', 'die Fertigstellung = 完成（名詞）。der Fensterdeko 是第2格：「窗戶裝飾的」。',
        'Fensterdeko = Fenster（窗戶）+ Deko（Dekoration 的簡稱，裝飾）。'],
       [('Im Kunstunterricht machen wir die Fensterdeko fertig.', '美術課我們把窗戶裝飾做完。', ['fertig machen = 做完。', 'im Kunstunterricht = 在美術課上。']),
        ('Dann hängen wir sie ans Fenster.', '然後把它掛到窗戶上。', ['sie = 它（die Fensterdeko）。ans = an das（第4格，有方向）。'])],
       [W('die Fensterdeko', '窗戶裝飾', 'ˈfɛnstɐˌdeːko', 'Fenster = 窗戶，Deko = 裝飾', True), W('das Fenster', '窗戶', 'ˈfɛnstɐ'),
        W('die Fertigstellung', '完成', 'ˈfɛʁtɪçˌʃtɛlʊŋ'), W('fertig', '完成的', 'ˈfɛʁtɪç')])

MI = day('2026-11-25', 'Mittwoch, 25. November', '週三 11/25', [
  LW(),
  item('blue', 'Flex und Flo · Nikoheft', '繼續寫 Flex und Flo 和 Niko 練習本', 'Weiterarbeit im Flex und Flo und im Nikoheft.', '繼續寫 Flex und Flo 和 Niko 練習本。',
       ['Weiterarbeit = 繼續做（名詞）。im = in dem。', 'Flex und Flo 應該是數學練習冊，Nikoheft 是德文的 Niko 練習本。'],
       [('Wir arbeiten in zwei Heften weiter.', '我們繼續寫兩本練習本。', ['in zwei Heften：in + 第3格複數（das Heft → die Hefte → den Heften，加 -n）。']),
        ('Erst rechnest du im Flex und Flo, dann liest du im Nikoheft.', '先在 Flex und Flo 算數學，再在 Niko 練習本讀德文。', ['Erst … dann … = 先…再…。', 'lesen → du liest（e 變 ie）。'])],
       [W('das Nikoheft', 'Niko 練習本', 'ˈniːkoˌhɛft', 'Niko = 教材名，Heft = 本子', True), W('das Heft', '本子', 'hɛft', '複數 die Hefte')]),
  KUNST_DEKO,
  AG,
  HA()])

HA_SING = item('white', 'Hausaufgabe', '回家作業', 'Hausaufgabe:', '回家作業：（欄位目前是空的）',
       ['這次老師寫單數 Hausaufgabe（一項作業）；平常寫複數 Hausaufgaben。', '冒號後面本來要填內容，現在是空的。'],
       [('Bei der Hausaufgabe steht noch nichts im Plan.', '行程表上回家作業那一欄還沒有寫。', ['bei der Hausaufgabe：bei + 第3格（die → der）。', 'noch nichts = 還沒有任何東西。'])],
       [W('die Hausaufgabe', '回家作業（一項）', 'ˈhaʊ̯sʔaʊ̯fˌɡaːbə', '複數 die Hausaufgaben')])

TIERE_LINES = [('Der Igel hält Winterschlaf.', '刺蝟會冬眠。', ['halten → er hält（a 變 ä）。Winterschlaf halten = 冬眠。']),
        ('Das Eichhörnchen sammelt Nüsse.', '松鼠收集堅果。', ['die Nuss → die Nüsse。']),
        ('Viele Vögel fliegen in den Süden.', '很多鳥飛到南方去。', ['der Vogel → die Vögel（o 變 ö）。', 'in den Süden：in + 第4格（有方向，去到南方）。'])]
TIERE_WORDS = [W('das Tier', '動物', 'tiːɐ̯', '複數 die Tiere'), W('verschieden', '不同的、各種的', 'fɛɐ̯ˈʃiːdn̩'), W('der Vogel', '鳥', 'ˈfoːɡl̩', '複數 die Vögel'),
        W('der Süden', '南方', 'ˈzyːdn̩'), W('der Winterschlaf', '冬眠', 'ˈvɪntɐˌʃlaːf', '', True)]

DO = day('2026-11-26', 'Donnerstag, 26. November', '週四 11/26', [
  LW(),
  item('blue', 'Nächster Buchstabe · nächste Ziffer', '認識下一個字母和下一個數字', 'Einführung des nächsten Buchstabens und der nächsten Ziffer.',
       '介紹下一個字母和下一個數字。',
       ['des nächsten Buchstabens：第2格（陽性）。這次老師寫 Buchstabens（字尾 -ns），之前寫 Buchstaben，兩種都看得到。',
        'der nächsten Ziffer：第2格（陰性，die → der）。', '標題式寫法，沒有動詞。'],
       [('Heute lernen wir einen neuen Buchstaben und eine neue Ziffer kennen.', '今天認識一個新字母和一個新數字。', ['kennenlernen 是可分動詞：lernen … kennen。', 'einen neuen Buchstaben（陽性第4格）；eine neue Ziffer（陰性第4格）。'])],
       [W('der Buchstabe', '字母', 'ˈbuːxˌʃtaːbə'), W('die Ziffer', '數字（0 到 9 的符號）', 'ˈtsɪfɐ'), W('nächste', '下一個的', 'ˈnɛːçstə')]),
  item('green', 'Tiere im Herbst und Winter', '各種動物在秋天和冬天做什麼？', 'Was machen verschiedene Tiere im Herbst und Winter?',
       '各種動物在秋天和冬天做什麼？',
       ['疑問句：was 放句首，動詞排第二：machen（主詞 verschiedene Tiere 是複數）。', 'verschiedene Tiere：沒有冠詞的複數，形容詞加 -e。'],
       TIERE_LINES, TIERE_WORDS),
  HA_SING])

FR = day('2026-11-27', 'Freitag, 27. November', '週五 11/27', [
  item('red', 'Lerntheken · Advents- und Weihnachtslieder', '數學和德文學習檯 · 開始唱將臨期和聖誕歌',
       'Weiterarbeit an den Lerntheken in Mathe und Deutsch. Wir beginnen mit dein Advents - und Weihnachtsliedern.',
       '繼續做數學和德文的學習檯。我們開始唱將臨期和聖誕節的歌。',
       ['an den Lerntheken：an + 第3格複數。in Mathe und Deutsch：科目名稱不加冠詞。',
        'beginnen mit + 第3格 = 開始做…。原文 mit dein 應該是打錯字，正確是 mit den（複數第3格）。',
        'Advents- und Weihnachtsliedern：連字號表示前面省略了 -liedern（= Adventsliedern und Weihnachtsliedern）。das Lied → die Lieder → den Liedern（第3格加 -n）。'],
       [('Wir arbeiten an den Lerntheken weiter.', '我們繼續在學習檯做。', ['weiterarbeiten 是可分動詞：arbeiten … weiter。']),
        ('Bald ist Advent, darum singen wir jetzt Weihnachtslieder.', '快到將臨期了，所以我們現在開始唱聖誕歌。', ['darum = 所以。放在第二句開頭，動詞排第二：singen wir。']),
        ('Kennst du „O Tannenbaum“?', '你知道〈聖誕樹〉這首歌嗎？', ['疑問句：動詞 Kennst 放句首。', '„O Tannenbaum“ 是很有名的德國聖誕歌。'])],
       [W('das Weihnachtslied', '聖誕歌', 'ˈvaɪ̯naxtsˌliːt', 'Weihnachten = 聖誕節，Lied = 歌', True), W('das Adventslied', '將臨期的歌', 'atˈvɛntsˌliːt', 'Advent + Lied', True),
        W('beginnen', '開始', 'bəˈɡɪnən'), W('das Weihnachten', '聖誕節', 'ˈvaɪ̯naxtn̩'), W('der Tannenbaum', '冷杉、聖誕樹', 'ˈtanənˌbaʊ̯m')]),
  REL(),
  HA(),
  INFO])

DAYS_NEW = [MO, DI, MI, DO, FR]
