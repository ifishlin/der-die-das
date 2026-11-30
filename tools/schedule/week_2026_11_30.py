# Week of 30 Nov 2026 (from the school's taskcards board). Simple German explanations are mine, not the teacher's words.
# Same format as week_2026_11_02.py. The Infokiste is a weekend note, so it goes at the end of Friday.
from week_2026_11_02 import item, day, W, HA, LW, REL
from week_2026_11_23 import AG, KUNST_DEKO, HA_SING, TIERE_LINES, TIERE_WORDS

MO = day('2026-11-30', 'Montag, 30. November', '週一 11/30', [
  item('red', 'Adventssingen · Lernwerkstatt', '將臨期唱歌，然後學習工坊', 'Adventssingen und danach Lernwerkstatt.', '將臨期唱歌，之後是學習工坊。',
       ['das Adventssingen = 將臨期一起唱歌（動詞 singen 當名詞用，大寫，中性）。', 'danach = 之後。整句沒有動詞，是課表的簡短寫法。',
        '星期五的課表寫「montägliche Singen」，所以將臨期每個星期一應該都會一起唱歌。'],
       [('Am Montag singen alle zusammen Adventslieder.', '星期一大家一起唱將臨期的歌。', ['Am Montag 放句首，動詞排第二：singen alle。']),
        ('Danach gehen wir in die Lernwerkstatt.', '之後我們去學習工坊。', ['in die + 第4格：去到那裡（有方向）。'])],
       [W('das Adventssingen', '將臨期一起唱歌', 'atˈvɛntsˌzɪŋən', 'Advent + singen', True), W('danach', '之後', 'daˈnaːx'),
        W('die Lernwerkstatt', '學習工坊', 'ˈlɛʁnˌvɛʁkʃtat', 'Lern = 學習，Werkstatt = 工坊', True)]),
  item('blue', 'Wochenende · Zahlzerlegung', '聊週末 · 拆數', 'Wir erzählen uns vom Wochenende und machen weiter mit der Zahlzerlegung.',
       '我們互相講週末的事，然後繼續練習拆數。',
       ['vom = von dem（von + 第3格）。', 'machen weiter mit + 第3格 = 繼續做…；der Zahlzerlegung：die → der（第3格）。',
        'Zahlzerlegung = 把一個數拆成兩部分，例如 7 = 5 + 2。'],
       [('Zuerst erzählst du vom Wochenende.', '先說說你週末做了什麼。', ['Zuerst 放句首，動詞排第二：erzählst du。']),
        ('Sieben ist fünf und zwei, oder vier und drei.', '7 是 5 加 2，也可以是 4 加 3。', ['und = 加（小學口語說法）。oder = 或是。']),
        ('Wie viele Möglichkeiten findest du?', '你能找到幾種拆法？', ['wie viele = 多少個。die Möglichkeit → die Möglichkeiten（可能、方法）。'])],
       [W('die Zahlzerlegung', '拆數（把數字分成兩部分）', 'ˈtsaːltsɛɐ̯ˌleːɡʊŋ', 'Zahl = 數字，Zerlegung = 拆開', True), W('die Möglichkeit', '可能、方法', 'ˈmøːklɪçkaɪ̯t'),
        W('das Wochenende', '週末', 'ˈvɔxn̩ˌʔɛndə')]),
  item('red', 'Rutschenlesen · Nikoheft', '滑梯讀法 · 繼續寫 Niko 練習本',
       'Wir üben das "Rutschenlesen" mit allen Buchstaben, die wir gelernt haben und arbeiten weiter im Nikoheft.',
       '我們用學過的所有字母練習「滑梯讀法」，並且繼續寫 Niko 練習本。',
       ['das Rutschenlesen：die Rutsche（滑梯）+ lesen（讀）。我推測是把字母的音連起來念，像溜滑梯一樣不斷開（M-a → Ma）。',
        'die wir gelernt haben：關係子句，助動詞放最後。', 'und arbeiten weiter：前面省略了 wir。im = in dem：im Nikoheft。'],
       [('Beim Rutschenlesen ziehst du die Laute zusammen: Mmmm – aaaa: Ma!', '滑梯讀法就是把音連在一起念：Mmmm——aaaa：Ma！', ['beim = bei dem。zusammenziehen 是可分動詞：ziehst … zusammen。']),
        ('Danach arbeitest du im Nikoheft weiter.', '之後繼續寫 Niko 練習本。', ['weiterarbeiten 是可分動詞：arbeitest … weiter。'])],
       [W('das Rutschenlesen', '滑梯讀法（把音連起來念）', 'ˈʁʊtʃn̩ˌleːzn̩', 'Rutsche = 滑梯，lesen = 讀', True), W('die Rutsche', '溜滑梯', 'ˈʁʊtʃə'),
        W('das Nikoheft', 'Niko 練習本', 'ˈniːkoˌhɛft', 'Niko = 教材名，Heft = 本子', True)]),
  item('teal', 'Klassenrat', '班會（Vesper 老師）', 'Klassenrat mit Herrn Vesper.', '班會，由 Vesper 先生帶。',
       ['der Klassenrat = 班會：全班一起討論班上的事。', 'mit Herrn Vesper：mit + 第3格；Herr 在第3格變成 Herrn。'],
       [('Im Klassenrat sprechen wir über Probleme in der Klasse.', '班會時我們討論班上的問題。', ['im = in dem。sprechen über + 第4格 = 談論…。']),
        ('Jeder darf etwas sagen, die anderen hören zu.', '每個人都可以說話，其他人要聽。', ['darf = dürfen（可以）的 er 形態，後面的 sagen 用原形放句尾。', 'zuhören：hören … zu。'])],
       [W('der Klassenrat', '班會', 'ˈklasn̩ˌʁaːt', 'Klasse = 班級，Rat = 會議、建議', True), W('das Problem', '問題', 'pʁoˈbleːm'),
        W('dürfen', '可以、被允許', 'ˈdʏʁfn̩')]),
  HA()])

DI = day('2026-12-01', 'Dienstag, 1. Dezember', '週二 12/01', [
  LW(),
  item('yellow', 'Weihnachtsplätzchen · Weihnachtsschmuck', '烤聖誕餅乾 · 做聖誕裝飾', 'Wir backen Weihnachtsplätzchen und basteln Weihnachtsschmuck.',
       '我們烤聖誕餅乾，還做聖誕裝飾。',
       ['backen = 烤（麵包、餅乾）。basteln = 動手做（勞作）。兩個動詞都是 wir 的現在式。',
        'Weihnachtsplätzchen = 聖誕餅乾（das Plätzchen 複數不變）。Weihnachtsschmuck = 聖誕裝飾（der Schmuck，不可數）。'],
       [('Wir rollen den Teig aus und stechen Sterne aus.', '我們把麵團擀開，壓出星星的形狀。', ['ausrollen、ausstechen 都是可分動詞：rollen … aus、stechen … aus。', 'der Stern → die Sterne。']),
        ('Die Plätzchen backen im Ofen.', '餅乾在烤箱裡烤。', ['im = in dem：im Ofen（der Ofen）。']),
        ('Danach basteln wir Sterne für den Weihnachtsbaum.', '然後我們做聖誕樹上的星星。', ['Danach 放句首，動詞排第二：basteln wir。', 'für den Weihnachtsbaum：für + 第4格。'])],
       [W('das Plätzchen', '小餅乾', 'ˈplɛtsçən', '複數 die Plätzchen'), W('backen', '烤', 'ˈbakn̩'), W('basteln', '動手做勞作', 'ˈbastl̩n'),
        W('der Weihnachtsschmuck', '聖誕裝飾', 'ˈvaɪ̯naxtsˌʃmʊk', 'Weihnachten = 聖誕節，Schmuck = 裝飾', True), W('der Teig', '麵團', 'taɪ̯k'),
        W('der Stern', '星星', 'ʃtɛʁn'), W('der Ofen', '烤箱', 'ˈoːfn̩')]),
  HA()])

MI = day('2026-12-02', 'Mittwoch, 2. Dezember', '週三 12/02', [
  LW(),
  item('blue', 'Flex und Flo · Ziffer 9', '繼續寫 Flex und Flo · 認識數字 9', 'Weiterarbeit im Flex und Flo - wir erobern die Ziffer 9.',
       '繼續寫 Flex und Flo——我們來征服數字 9。',
       ['Weiterarbeit = 繼續做（名詞）。im = in dem。Flex und Flo 應該是數學練習冊。',
        'erobern = 攻下、征服；這裡是好玩的說法：「把數字 9 學會」。die Ziffer 9 是第4格。'],
       [('Heute lernen wir die Neun.', '今天學數字 9。', ['die Neun：把數字當名詞用，大寫，陰性。']),
        ('Du schreibst die Neun: oben ein Kreis, dann ein Strich nach unten.', '寫 9：上面一個圈，再往下一條線。', ['oben = 上面；nach unten = 往下。', 'der Kreis = 圓圈；der Strich = 一條線。']),
        ('Neun ist fünf und vier.', '9 是 5 加 4。', ['und = 加。'])],
       [W('die Ziffer', '數字（0 到 9 的符號）', 'ˈtsɪfɐ'), W('neun', '九', 'nɔɪ̯n'), W('erobern', '攻下、征服', 'ɛɐ̯ˈʔoːbɐn'),
        W('der Kreis', '圓圈', 'kʁaɪ̯s'), W('der Strich', '線、筆畫', 'ʃtʁɪç')]),
  KUNST_DEKO,
  AG,
  HA()])

DO = day('2026-12-03', 'Donnerstag, 3. Dezember', '週四 12/03', [
  LW(),
  item('red', 'Nächster Buchstabe · Nikoheft', '認識下一個字母 · 繼續寫 Niko 練習本', 'Einführung des nächsten Buchstabens und Weiterarbeit im Nikoheft.',
       '介紹下一個字母，並且繼續寫 Niko 練習本。',
       ['des nächsten Buchstabens：第2格（陽性）：「下一個字母的」。', 'Weiterarbeit im Nikoheft：im = in dem。標題式寫法，沒有動詞。'],
       [('Heute lernen wir einen neuen Buchstaben kennen.', '今天認識一個新字母。', ['kennenlernen 是可分動詞：lernen … kennen。']),
        ('Danach arbeitest du im Nikoheft weiter.', '之後繼續寫 Niko 練習本。', ['weiterarbeiten：arbeitest … weiter。'])],
       [W('der Buchstabe', '字母', 'ˈbuːxˌʃtaːbə'), W('die Einführung', '介紹、引入', 'ˈaɪ̯nˌfyːʁʊŋ'),
        W('das Nikoheft', 'Niko 練習本', 'ˈniːkoˌhɛft', 'Niko = 教材名，Heft = 本子', True)]),
  item('green', 'Tiere im Herbst und Winter · Lerntheke', '各種動物在秋天和冬天做什麼？· 學習檯', 'Was machen verschiedene Tiere im Herbst und Winter? Weiterarbeit an der Lerntheke.',
       '各種動物在秋天和冬天做什麼？繼續做學習檯。',
       ['疑問句：was 放句首，動詞排第二：machen（主詞 verschiedene Tiere 是複數）。', 'Weiterarbeit an der Lerntheke：an + 第3格。'],
       TIERE_LINES, TIERE_WORDS),
  HA_SING])

FR = day('2026-12-04', 'Freitag, 4. Dezember', '週五 12/04', [
  item('red', 'Rutschenlesen · Buchstabenkönige · Adventslieder', '滑梯讀法 · 字母國王 · 練將臨期的歌',
       'Weiterarbeit mit dem Rutschenlesen und den Buchstabenkönigen. Außerdem üben wir die Adventslieder für das montägliche Singen.',
       '繼續練滑梯讀法和「字母國王」。另外我們練習將臨期的歌，準備星期一的唱歌。',
       ['mit dem Rutschenlesen（中性第3格）und den Buchstabenkönigen（複數第3格加 -n）。',
        'Buchstabenkönige：我推測是指母音 a e i o u（德國小學常把母音叫做「國王」，每個音節都要有一個）。',
        'außerdem = 另外。放句首，動詞排第二：üben wir。für das montägliche Singen：montäglich = 每週一的。'],
       [('Die Buchstabenkönige sind a, e, i, o und u.', '字母國王就是 a、e、i、o、u。', ['der König → die Könige（o 變 ö，加 -e）。']),
        ('In jeder Silbe wohnt ein König.', '每個音節裡都住著一個國王。', ['in jeder Silbe：in + 第3格。wohnen = 住。']),
        ('Am Montag singen wir die Adventslieder zusammen.', '星期一我們一起唱將臨期的歌。', ['Am Montag 放句首，動詞排第二：singen wir。'])],
       [W('der Buchstabenkönig', '字母國王（母音）', 'ˈbuːxʃtaːbn̩ˌkøːnɪç', 'Buchstabe = 字母，König = 國王', True), W('außerdem', '另外', 'ˈaʊ̯sɐdeːm'),
        W('montäglich', '每週一的', 'ˈmoːnˌtɛːklɪç', 'Montag + -lich', True), W('das Adventslied', '將臨期的歌', 'atˈvɛntsˌliːt', 'Advent + Lied', True),
        W('die Silbe', '音節', 'ˈzɪlbə')]),
  REL(),
  HA(),
  item('pink', 'Infokiste: Nikolaus', '資訊箱：聖尼古拉斯要來了（給家長）', 'Am Montag kommt der Nikolaus......schönes Wochenende:)',
       '星期一聖尼古拉斯會來……祝週末愉快 :)',
       ['Am Montag 放句首，動詞排第二：kommt der Nikolaus。這是週五寫的，所以「星期一」應該是指 12/7（週一）。聖尼古拉斯節是 12/6（今年是星期日）。',
        'der Nikolaus = 聖尼古拉斯：12 月 6 日前後會來給孩子小禮物（放在靴子裡）。', 'schönes Wochenende：省略了 Ich wünsche Ihnen ein …（祝您有個…）。中性第4格，形容詞加 -es。'],
       [('Am sechsten Dezember ist Nikolaustag.', '12 月 6 日是聖尼古拉斯節。', ['am sechsten Dezember：日期用 am + 序數。']),
        ('Die Kinder stellen ihre Stiefel vor die Tür.', '孩子們把靴子放在門口。', ['vor die Tür：vor + 第4格（放到門前，有方向）。', 'der Stiefel → die Stiefel（複數不變）。']),
        ('Am Morgen sind Süßigkeiten im Stiefel.', '早上靴子裡會有糖果。', ['die Süßigkeiten = 糖果、甜食（常用複數）。'])],
       [W('der Nikolaus', '聖尼古拉斯', 'ˈnɪkolaʊ̯s'), W('der Nikolaustag', '聖尼古拉斯節（12/6）', 'ˈnɪkolaʊ̯sˌtaːk', 'Nikolaus + Tag', True),
        W('der Stiefel', '靴子', 'ˈʃtiːfl̩'), W('die Süßigkeit', '糖果', 'ˈzyːsɪçkaɪ̯t', '複數 die Süßigkeiten')])])

DAYS_NEW = [MO, DI, MI, DO, FR]
