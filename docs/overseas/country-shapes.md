# Characters that countries draw differently
Unicode gives China, Taiwan, Japan and Korea one code for characters that each writes a little differently. Since 2026-12-28 the Chinese preview fonts hold these forms and pick
one by the language of the text (idea 7 of the ten design ideas; Roger, 2026-12-28: "All 10 please"). **For review:** no native reader has seen them yet.

| Language of the text | Form | OpenType name |
|---|---|---|
| Mainland Chinese, or not given | China | default |
| Taiwan and Hong Kong Chinese | Taiwan | ZHT, ZHH |
| Japanese | Japan | JAN |
| Korean | Korea | KOR |

A web page says the language with `lang="ja"`, `zh-Hant`, `zh-Hans` or `ko`. An app takes it from the text's language setting.

**What is drawn:** 3,900 extra drawings for 3,413 of the 27,584 characters in Chinese 1 to 5. A country gets a form only of characters in its own standard (Big5, JIS X 0213, KS X 1001).
Before, the fonts mixed styles: 直 低 船 沿 雇 and 140 others had a neighbour's form among mainland ones. They have the mainland form now.
Also redrawn: 爲 and 21 characters that hold it, whose lower right had closed up.

**How it works**
- `tools/han/parts12.txt` holds the other forms of about 80 parts, drawn by us. `tools/han/countries.txt` says who uses which.
- `tools/han_countries.py <set>` measures Noto Sans CJK, which has a form for each country, and takes the part that lies closest. No outline is copied. It writes `tools/han/countries_<set>.txt`.
- `python3 tools/han_countries.py left 1 J` names the characters of set 1 that still lie furthest from the form of Japan.
- `python3 tools/qa_countries.py chinese_1` checks that every form comes up in text of its own country and in no other. `tools/check_script.py` runs it.
- After changing characters with `tools/han_fit.py`, run `tools/han_countries.py` on the same set again.

**Left alike on purpose.** These differences are matters of type style, and readers of every country know both:
- the dot on top of 亠 宀 广 立: upright everywhere in Arbux, slanted in China and Taiwan in many fonts;
- the small flag at the top of 八 分 公, and hooks at the ends of strokes;
- the foot of 糸, the dots of 心 and 火, and how far strokes stick out.

**Not done**
- Hong Kong has a few forms of its own. It gets those of Taiwan.
- The rare sets, Chinese 6 to 14, have one form each. No standard for daily use needs them.
- The full-width comma and full stop of Taiwan stand in the middle of the square in Kana (、。). The other full-width marks (，：；！？) are in Arbux Sans and stay as they are.

## Vertical text
Chinese, Korean, Kana, Old Kana and Bopomofo now carry the measures of vertical text (`vhea`, `vmtx`). Every character is as high as its square, 880 above the line to 120 below it.

## Which parts, for whom
How many drawings each part leads to, and some of the characters.

| Part | Forms | Who gets it | Examples |
|---|---|---|---|
| 艹 | 1048 | Taiwan, Hong Kong 1048 | 偏備冀募匿哎嘩 |
| 言 | 372 | Japan 364, Korea 153 | 信儲獄瞻罰藷言訂唁訳証詑 |
| 辶 | 236 | Taiwan, Hong Kong 236 | 導巡槌漣篷糙縫腿 |
| 辶 | 213 | Japan 154, Korea 106 | 導巡縫蓮迅迎近返槌漣蓬褪 |
| ⺝ | 176 | Taiwan, Hong Kong 176 | 俏削厭哨啃娟婿宵 |
| 雨t | 127 | Taiwan, Hong Kong 127 | 儒嬬孺懦擂曇樗濡 |
| 穴t | 117 | Taiwan, Hong Kong 90, Japan 81, Korea 27 | 帘挖榨窖窗窿倥崆控搾究空 |
| 羽 | 102 | Japan 87, Korea 33 | 塌戳煽蹋慴挧搨栩扇曜濯羽 |
| 爫 | 100 | Japan 92, Korea 35 | 乳妥彩採浮爵菜采俘睬舀埒 |
| 匕 | 87 | Taiwan, Hong Kong 87 | 凝匙呢嘗妮尼屍態 |
| 彐 | 83 | Taiwan, Hong Kong 61, Japan 35, Korea 17 | 侵婦尋慧掃浸煞寢帚埽潯駸 |
| 今 | 80 | Taiwan, Hong Kong 65, Japan 54, Korea 19 | 今吟含念捻琴稔衿蔭焓芩侺 |
| 飠 | 77 | Japan 70, Korea 22 | 蝕飴餌飭餃餉餘餞飢飯飼飽 |
| 飠 | 75 | Taiwan, Hong Kong 75 | 蝕飢飯飲飴飼飽飾 |
| 礻 | 71 | Japan 58, Korea 28 | 榊禰祆祓祕祧禊禝社祈祉祐 |
| 戶w | 69 | Taiwan, Hong Kong 59, Korea 17 | 偏扁扇煽篇編肩遍房扉雇顧 |
| 角 | 69 | Taiwan, Hong Kong 55, Japan 46, Korea 9 | 嘴懈蟹角解斛觴觸确触埆廨 |
| 戸w | 51 | Japan 51 | 偏房扁扇扉煽篇編 |
| 者 | 47 | Japan 36, Korea 23 | 儲堵奢屠睹箸薯藷暑曙渚煮 |
| 骨 | 45 | Japan 44, Korea 6 | 滑猾骨骸體髄髓榾磆骭骯骰 |
| 䒑 | 44 | Japan 37, Korea 14 | 坪嬉平箭評禧瀜抨砰苹嗝岼 |
| 㕣 | 42 | Taiwan, Hong Kong 42 | 商橘沿船裔鉛冏攜 |
| 骨 | 41 | Taiwan, Hong Kong 41 | 滑猾骨骸髓榾骭骯 |
| 令 | 40 | Japan 40, Korea 15 | 令伶冷嶺怜玲羚鈴岭拎齢呤 |
| 月 | 40 | Taiwan, Hong Kong 40 | 望湖瑚筋糊肝肢胡 |
| 令 | 38 | Taiwan, Hong Kong 38 | 令伶冷岭嶺怜拎玲 |
| ⺌ | 38 | Japan 31, Korea 13 | 俏峭悄捎蛸霄鞘榍削宵梢消 |
| 氐 | 36 | Japan 31, Taiwan, Hong Kong 27, Korea 6 | 低底抵砥邸坻柢氐泜牴羝胝 |
| 青 | 32 | Japan 27, Korea 11 | 情晴精請靖瀞猜睛鯖菁靜錆 |
| 犮 | 32 | Taiwan, Hong Kong 22, Japan 21, Korea 4 | 拔跋魃祓茇菝冹帗柭瞂翇秡 |
| 入 | 31 | Japan 23, Taiwan, Hong Kong 21, Korea 3 | 入瞞込叺圦杁糴鳰兦扖懣蹣 |
| 刃 | 31 | Japan 17, Taiwan, Hong Kong 16 | 刃忍籾認靭剏劔扨綛荵仞涊 |
| 翏 | 31 | Japan 31, Korea 6 | 寥廖戮謬繆膠僇勠嘐摎樛瘳 |
| 俞 | 27 | Japan 23, Korea 13 | 愈逾偸喩揄楡瑜踰愉癒諭輸 |
| 酋 | 26 | Japan 23, Korea 10 | 噂蹲鱒墫撙蕕蝤躑奠楢樽猷 |
| 夋 | 25 | Japan 25, Korea 14 | 俊唆峻梭浚竣酸駿狻皴夋捘 |
| 食 | 25 | Taiwan, Hong Kong 18, Japan 17, Korea 8 | 喰鱶湌飱餈食養餐饗瀁饔癢 |
| 甚 | 23 | Japan 23, Korea 7 | 勘堪斟湛甚戡諶尠椹碪糂葚 |
| 㕣 | 23 | Japan 23, Korea 6 | 商橘裔烱譎鷸冏攜劀氄潏獝 |
| 次 | 22 | Taiwan, Hong Kong 22 | 咨姿次瓷羡茨諮資 |
| 麻w | 22 | Taiwan, Hong Kong 22, Korea 5 | 摩磨靡魔麾糜蘑嬤縻蘼麼劘 |
| 戸 | 18 | Japan 18 | 啓妒沪炉肇芦枦粐 |
| 眞 | 18 | Japan 18, Korea 4 | 滇稹闐傎寘瑱瘨磌嗔癲瞋縝 |
| 曾 | 17 | Japan 14, Korea 8 | 僧憎贈噌蹭囎嶒橧矰磳譄增 |
| 彔 | 17 | Taiwan, Hong Kong 11, Japan 11, Korea 2 | 氯逯盝睩菉邍碌簶粶龣㖨琭 |
| 直 | 13 | Japan 13, Korea 9 | 埴植殖直矗置徝憄㯰䐈 |
| 䒑八 | 13 | Japan 12, Korea 6 | 溢隘縊謚鎰益嗌蠲鷁塧搤艗 |
| 屯 | 12 | Japan 12, Korea 4 | 吨盹窀邨扽蒓豘魨屯沌鈍芚 |
| 包 | 11 | Japan 11 | 包抱泡砲胞飽萢髱 |
| 㒸 | 11 | Korea 7, Japan 6 | 墜遂隊燧邃隧璲穟繸襚 |
| 弱 | 11 | Japan 10, Korea 3 | 弱溺蒻鰯嫋嵶搦篛鶸愵榒 |
| 龹 | 11 | Japan 8, Korea 4 | 捲藤騰淃滕慻橳畻睠螣錈 |
| 吳 | 11 | Taiwan, Hong Kong 9, Korea 4 | 虞蜈誤麌噳洖澞鋘鸆筽 |
| 戶 | 10 | Taiwan, Hong Kong 6, Korea 4, Japan 3 | 啓芦妒綮戺昈肇棨闙馿 |
| 兹t | 10 | Japan 8, Korea 1, Taiwan, Hong Kong 1 | 滋孳嗞濨甆礠稵螆鰦嵫 |
| 朮 | 10 | Taiwan, Hong Kong 9, Japan 4, Korea 3 | 術述弒訹鶐怵沭秫鉥 |
| 化 | 9 | Taiwan, Hong Kong 9 | 化花貨靴囮訛錵吪 |
| 爲 | 9 | Japan 9, Korea 3 | 僞爲蔿譌嬀撝潙蘤㺔 |
| 每 | 7 | Japan 7 | 侮悔敏梅海繁蘩 |
| 冬 | 7 | Japan 5, Korea 3 | 冬終疼佟苳鼕鉖 |
| 㫐l | 7 | Japan 5, Korea 4 | 嚼櫛爵癤爝皭釂 |
| 真 | 7 | Japan 7 | 填慎槙真鎮顛鷏 |
| 㫐l | 7 | Japan 6, Korea 1 | 節鯽堲癤莭蠞㸅 |
| 半 | 6 | Korea 6 | 伴半拌畔泮絆 |
| 己 | 6 | Japan 6 | 巽异港選 |
| 呉 | 6 | Japan 6 | 虞誤茣蜈麌鋘 |
| 关 | 4 | Korea 2, Japan 2 | 朕送鎹眹 |
| 死 | 4 | Taiwan, Hong Kong 4 | 死斃薨薧 |
| 与 | 3 | Japan 3 | 与写泻 |
| 半 | 3 | Japan 3 | 判頖鵥 |
| 才 | 3 | Japan 3, Korea 1 | 才釮鼒 |
| 㦮 | 3 | Japan 3 | 残浅践 |
| 㕣 | 3 | Japan 3 | 沿船鉛 |
| 雨 | 3 | Taiwan, Hong Kong 3 | 漏雨瘺 |
| 具 | 2 | Japan 2 | 具埧 |
| 函 | 2 | Japan 2, Korea 2 | 函涵 |
| 半l | 2 | Korea 2 | 判叛 |
| 爫寸 | 2 | Japan 2 | 将蒋 |
| 戻 | 2 | Japan 2 | 戻涙 |
| 兼 | 1 | Korea 1 | 兼 |
| 所 | 1 | Japan 1 | 所 |
| 画 | 1 | Japan 1 | 画 |
| 巳 | 1 | Taiwan, Hong Kong 1 | 起 |
| 麻 | 1 | Taiwan, Hong Kong 1, Korea 1 | 麻 |
| ⺼ | 1 | Taiwan, Hong Kong 1 | 脧 |
