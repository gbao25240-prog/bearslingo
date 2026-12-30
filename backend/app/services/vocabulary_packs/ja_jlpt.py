"""Batch 3 (Part 27) – Curated Japanese JLPT vocabulary expansion (N5–N1, 100 entries).

Framework: Strictly JLPT N5–N1 progression.
Pronunciation rule: `kana` ALWAYS contains Hiragana/Katakana ONLY; `romaji` ALWAYS contains Hepburn Latin ONLY.
Tuple format: (level_code, word, kana, romaji, pos, meaning_vi, example, example_vi, topic)
"""

from __future__ import annotations

JA_JLPT_PACK: list[tuple[str, str, str, str, str, str, str, str, str]] = [
    # ------------------------------------------------------------------
    # JLPT N5 (20 entries)
    # ------------------------------------------------------------------
    ("N5", "友達", "ともだち", "tomodachi", "noun", "bạn bè", "週末に友達と映画を見ます。", "Cuối tuần tôi sẽ xem phim cùng bạn bè.", "people"),
    ("N5", "家族", "かぞく", "kazoku", "noun", "gia đình", "私の家族は四人です。", "Gia đình tôi có bốn người.", "family"),
    ("N5", "学校", "がっこう", "gakkou", "noun", "trường học", "毎日八時に学校へ行きます。", "Mỗi ngày tám giờ tôi đi đến trường.", "education"),
    ("N5", "会社", "かいしゃ", "kaisha", "noun", "công ty", "父は東京の会社で働いています。", "Bố tôi đang làm việc ở một công ty tại Tokyo.", "work"),
    ("N5", "病院", "びょういん", "byouin", "noun", "bệnh viện", "駅の近くに大きい病院があります。", "Gần nhà ga có một bệnh viện lớn.", "places"),
    ("N5", "時間", "じかん", "jikan", "noun", "thời gian", "今、少し時間がありますか。", "Bây giờ bạn có một chút thời gian không?", "time"),
    ("N5", "天気", "てんき", "tenki", "noun", "thời tiết", "今日はいい天気ですね。", "Hôm nay thời tiết đẹp quá nhỉ.", "weather"),
    ("N5", "料理", "りょうり", "ryouri", "noun", "món ăn, việc nấu ăn", "ベトナム料理がとても好きです。", "Tôi rất thích món ăn Việt Nam.", "food"),
    ("N5", "飲む", "のむ", "nomu", "verb", "uống", "毎朝コーヒーを飲みます。", "Mỗi sáng tôi đều uống cà phê.", "daily_life"),
    ("N5", "読む", "よむ", "yomu", "verb", "đọc", "寝る前に本を読みます。", "Trước khi ngủ tôi đọc sách.", "daily_life"),
    ("N5", "書く", "かく", "kaku", "verb", "viết", "ノートに新しい言葉を書きます。", "Tôi viết từ mới vào vở.", "education"),
    ("N5", "聞く", "きく", "kiku", "verb", "nghe; hỏi", "バスの中で音楽を聞きます。", "Tôi nghe nhạc trên xe buýt.", "daily_life"),
    ("N5", "話す", "はなす", "hanasu", "verb", "nói chuyện", "クラスメートと日本語で話します。", "Tôi nói chuyện bằng tiếng Nhật với bạn cùng lớp.", "communication"),
    ("N5", "買う", "かう", "kau", "verb", "mua", "スーパーでりんごを買いました。", "Tôi đã mua táo ở siêu thị.", "shopping"),
    ("N5", "行く", "いく", "iku", "verb", "đi", "明日、図書館へ行きます。", "Ngày mai tôi sẽ đi thư viện.", "daily_life"),
    ("N5", "来る", "くる", "kuru", "verb", "đến, tới", "何時にここへ来ますか。", "Mấy giờ bạn đến đây?", "daily_life"),
    ("N5", "高い", "たかい", "takai", "adjective", "cao; đắt", "このかばんは少し高いです。", "Chiếc túi này hơi đắt.", "shopping"),
    ("N5", "安い", "やすい", "yasui", "adjective", "rẻ", "この店のパンは安くておいしいです。", "Bánh mì ở tiệm này vừa rẻ vừa ngon.", "shopping"),
    ("N5", "新しい", "あたらしい", "atarashii", "adjective", "mới", "新しい靴を買いました。", "Tôi đã mua một đôi giày mới.", "daily_life"),
    ("N5", "忙しい", "いそがしい", "isogashii", "adjective", "bận rộn", "今週は仕事がとても忙しいです。", "Tuần này công việc rất bận rộn.", "work"),
    # ------------------------------------------------------------------
    # JLPT N4 (20 entries)
    # ------------------------------------------------------------------
    ("N4", "準備", "じゅんび", "junbi", "noun", "sự chuẩn bị", "旅行の準備はもう終わりましたか。", "Bạn đã chuẩn bị xong cho chuyến du lịch chưa?", "travel"),
    ("N4", "経験", "けいけん", "keiken", "noun", "kinh nghiệm", "アルバイトはいい経験になりました。", "Công việc làm thêm đã trở thành kinh nghiệm quý.", "work"),
    ("N4", "趣味", "しゅみ", "shumi", "noun", "sở thích", "私の趣味は写真を撮ることです。", "Sở thích của tôi là chụp ảnh.", "hobbies"),
    ("N4", "意見", "いけん", "iken", "noun", "ý kiến", "会議で自分の意見を言いました。", "Tôi đã nêu ý kiến của mình trong cuộc họp.", "communication"),
    ("N4", "理由", "りゆう", "riyuu", "noun", "lý do", "遅れた理由を説明してください。", "Xin hãy giải thích lý do đến muộn.", "communication"),
    ("N4", "文化", "ぶんか", "bunka", "noun", "văn hóa", "日本の伝統文化に興味があります。", "Tôi quan tâm đến văn hóa truyền thống Nhật Bản.", "culture"),
    ("N4", "安全", "あんぜん", "anzen", "adjective", "an toàn", "この道は夜でも明るくて安全です。", "Con đường này ban đêm vẫn sáng và an toàn.", "safety"),
    ("N4", "便利", "べんり", "benri", "adjective", "tiện lợi", "スマホの辞書はとても便利です。", "Từ điển trên điện thoại rất tiện lợi.", "technology"),
    ("N4", "複雑", "ふくざつ", "fukuzatsu", "adjective", "phức tạp", "この手続きは少し複雑ですね。", "Thủ tục này hơi phức tạp nhỉ.", "daily_life"),
    ("N4", "調べる", "しらべる", "shiraberu", "verb", "tra cứu, tìm hiểu", "分からない漢字を辞書で調べます。", "Tôi tra chữ Kanji không biết bằng từ điển.", "learning"),
    ("N4", "決める", "きめる", "kimeru", "verb", "quyết định", "次の休みにどこへ行くか決めました。", "Tôi đã quyết định kỳ nghỉ tới sẽ đi đâu.", "decision_making"),
    ("N4", "続ける", "つづける", "tsuzukeru", "verb", "tiếp tục, duy trì", "毎日少しずつ勉強を続けています。", "Tôi đang duy trì việc học mỗi ngày một chút.", "learning"),
    ("N4", "伝える", "つたえる", "tsutaeru", "verb", "truyền đạt, nhắn lại", "田中さんに明日の予定を伝えてください。", "Xin hãy nhắn lại lịch ngày mai cho anh Tanaka.", "communication"),
    ("N4", "変える", "かえる", "kaeru", "verb", "thay đổi (tha động từ)", "会議の時間を三時に変えました。", "Tôi đã đổi giờ họp sang ba giờ.", "workplace"),
    ("N4", "慣れる", "なれる", "nareru", "verb", "quen với", "ようやく新しい生活に慣れました。", "Cuối cùng tôi cũng đã quen với cuộc sống mới.", "life"),
    ("N4", "選ぶ", "えらぶ", "erabu", "verb", "chọn lựa", "メニューから好きな料理を選んでください。", "Xin hãy chọn món bạn thích từ thực đơn.", "daily_life"),
    ("N4", "間に合う", "まにあう", "maniau", "verb", "kịp giờ", "急げば九時の電車に間に合います。", "Nếu đi nhanh sẽ kịp chuyến tàu chín giờ.", "transport"),
    ("N4", "説明する", "せつめいする", "setsumei suru", "verb", "giải thích", "使い方を分かりやすく説明しました。", "Tôi đã giải thích cách sử dụng một cách dễ hiểu.", "communication"),
    ("N4", "相談する", "そうだんする", "soudan suru", "verb", "trao đổi, bàn bạc, tham khảo ý kiến", "困ったときは先輩に相談します。", "Khi gặp khó khăn tôi sẽ hỏi ý kiến tiền bối.", "workplace"),
    ("N4", "必ず", "かならず", "kanarazu", "adverb", "nhất định, chắc chắn", "出かける前に必ず鍵をかけてください。", "Trước khi ra ngoài nhất định hãy khóa cửa.", "safety"),
    # ------------------------------------------------------------------
    # JLPT N3 (20 entries)
    # ------------------------------------------------------------------
    ("N3", "環境", "かんきょう", "kankyou", "noun", "môi trường", "静かな環境で勉強すると集中できます。", "Học trong môi trường yên tĩnh sẽ tập trung được.", "environment"),
    ("N3", "影響", "えいきょう", "eikyou", "noun", "ảnh hưởng, tác động", "睡眠不足は仕事に大きな影響を与えます。", "Thiếu ngủ gây ảnh hưởng lớn đến công việc.", "health"),
    ("N3", "解決", "かいけつ", "kaiketsu", "noun", "giải quyết", "チームで協力して問題を解決しました。", "Cả nhóm đã hợp tác để giải quyết vấn đề.", "problem_solving"),
    ("N3", "責任", "せきにん", "sekinin", "noun", "trách nhiệm", "自分の発言には責任を持つべきです。", "Cần phải có trách nhiệm với phát ngôn của chính mình.", "ethics"),
    ("N3", "目的", "もくてき", "mokuteki", "noun", "mục đích", "留学の目的をはっきりさせておきましょう。", "Hãy xác định rõ mục đích du học của bạn.", "goals"),
    ("N3", "結果", "けっか", "kekka", "noun", "kết quả", "試験の結果は来週発表されます。", "Kết quả kỳ thi sẽ được công bố vào tuần tới.", "education"),
    ("N3", "変化", "へんか", "henka", "noun", "sự biến đổi, thay đổi", "この十年で町の景色が大きく変化しました。", "Trong mười năm qua, cảnh quan thành phố đã thay đổi rất lớn.", "city_life"),
    ("N3", "努力", "どりょく", "doryoku", "noun", "nỗ lực, cố gắng", "毎日の努力が少しずつ成果につながります。", "Nỗ lực mỗi ngày dần dần mang lại thành quả.", "learning"),
    ("N3", "信頼", "しんらい", "shinrai", "noun", "sự tin cậy, tín nhiệm", "約束を守ることで相手の信頼を得られます。", "Giữ lời hứa giúp bạn giành được sự tin cậy của đối phương.", "relationships"),
    ("N3", "比較", "ひかく", "hikaku", "noun", "sự so sánh", "購入前に三つの製品を比較しました。", "Trước khi mua tôi đã so sánh ba sản phẩm.", "shopping"),
    ("N3", "確認する", "かくにんする", "kakunin suru", "verb", "xác nhận, kiểm tra lại", "メールを送る前に宛先を確認してください。", "Trước khi gửi email hãy kiểm tra lại địa chỉ người nhận.", "workplace"),
    ("N3", "参加する", "さんかする", "sanka suru", "verb", "tham gia", "地域の清掃活動に参加しました。", "Tôi đã tham gia hoạt động dọn vệ sinh khu phố.", "community"),
    ("N3", "改善する", "かいぜんする", "kaizen suru", "verb", "cải thiện", "アンケートをもとにサービスを改善しました。", "Chúng tôi đã cải thiện dịch vụ dựa trên khảo sát.", "business"),
    ("N3", "集中する", "しゅうちゅうする", "shuuchuu suru", "verb", "tập trung", "通知をオフにすると作業に集中できます。", "Tắt thông báo giúp tập trung vào công việc.", "productivity"),
    ("N3", "増える", "ふえる", "fueru", "verb", "tăng lên (tự động từ)", "最近、自転車で通勤する人が増えています。", "Gần đây số người đi làm bằng xe đạp đang tăng lên.", "trends"),
    ("N3", "減る", "へる", "heru", "verb", "giảm xuống (tự động từ)", "紙の使用量が去年の半分に減りました。", "Lượng giấy sử dụng đã giảm còn một nửa so với năm ngoái.", "environment"),
    ("N3", "具体的", "ぐたいてき", "gutaiteki", "adjective", "cụ thể", "もう少し具体的な例を挙げていただけますか。", "Bạn có thể nêu ví dụ cụ thể hơn một chút không?", "communication"),
    ("N3", "重要", "じゅうよう", "juuyou", "adjective", "quan trọng", "復習は語学学習において非常に重要です。", "Ôn tập vô cùng quan trọng trong việc học ngoại ngữ.", "learning"),
    ("N3", "適切", "てきせつ", "tekisetsu", "adjective", "thích hợp, phù hợp", "場面に合った適切な言葉遣いを心がけています。", "Tôi luôn chú ý dùng cách nói phù hợp với hoàn cảnh.", "communication"),
    ("N3", "次第に", "しだいに", "shidaini", "adverb", "dần dần", "練習を重ねるうちに次第に自信がつきました。", "Càng luyện tập nhiều, tôi càng dần có thêm sự tự tin.", "learning"),
    # ------------------------------------------------------------------
    # JLPT N2 (20 entries)
    # ------------------------------------------------------------------
    ("N2", "課題", "かだい", "kadai", "noun", "thách thức, bài toán cần giải quyết", "人材育成が当社の最大の課題です。", "Đào tạo nhân lực là bài toán lớn nhất của công ty chúng tôi.", "business"),
    ("N2", "傾向", "けいこう", "keikou", "noun", "xu hướng, khuynh hướng", "若者の間ではキャッシュレス決済が広がる傾向にある。", "Trong giới trẻ có xu hướng thanh toán không tiền mặt ngày càng lan rộng.", "trends"),
    ("N2", "根拠", "こんきょ", "konkyo", "noun", "căn cứ, cơ sở", "主張には客観的なデータという根拠が必要です。", "Lập luận cần có căn cứ là dữ liệu khách quan.", "academic"),
    ("N2", "効率", "こうりつ", "kouritsu", "noun", "hiệu suất, hiệu quả", "手順を見直すことで業務の効率が上がった。", "Rà soát lại quy trình giúp hiệu suất công việc tăng lên.", "productivity"),
    ("N2", "把握する", "はあくする", "haaku suru", "verb", "nắm bắt chính xác", "現場の状況を正確に把握することが先決だ。", "Việc ưu tiên hàng đầu là nắm bắt chính xác tình hình thực tế.", "management"),
    ("N2", "維持する", "いじする", "iji suru", "verb", "duy trì", "高い品質を維持するために定期点検を行う。", "Tiến hành kiểm tra định kỳ nhằm duy trì chất lượng cao.", "operations"),
    ("N2", "検討する", "けんとうする", "kentou suru", "verb", "xem xét, cân nhắc kỹ", "ご提案いただいた件は社内で検討いたします。", "Về đề xuất của quý vị, chúng tôi sẽ xem xét trong nội bộ.", "business"),
    ("N2", "促進する", "そくしんする", "sokushin suru", "verb", "thúc đẩy", "再生可能エネルギーの導入を促進する政策が発表された。", "Chính sách thúc đẩy ứng dụng năng lượng tái tạo đã được công bố.", "policy"),
    ("N2", "対応する", "たいおうする", "taiou suru", "verb", "ứng phó, xử lý đáp ứng", "顧客からの問い合わせに迅速に対応する。", "Xử lý nhanh chóng các yêu cầu hỏi đáp từ khách hàng.", "workplace"),
    ("N2", "実施する", "じっしする", "jisshi suru", "verb", "triển khai, thực hiện", "来月から新しい研修制度を実施します。", "Từ tháng sau sẽ triển khai chế độ đào tạo mới.", "management"),
    ("N2", "明確", "めいかく", "meikaku", "adjective", "rõ ràng, rành mạch", "役割分担を明確にしておけば混乱を防げる。", "Phân công vai trò rõ ràng sẽ ngăn ngừa được sự lúng túng.", "workplace"),
    ("N2", "妥当", "だとう", "datou", "adjective", "thỏa đáng, hợp lý", "費用対効果の観点から見て妥当な判断だ。", "Xét từ góc độ chi phí - hiệu quả, đó là phán đoán thỏa đáng.", "analysis"),
    ("N2", "深刻", "しんこく", "shinkoku", "adjective", "nghiêm trọng", "地方の人口減少はますます深刻になっている。", "Tình trạng giảm dân số ở địa phương ngày càng trở nên nghiêm trọng.", "society"),
    ("N2", "柔軟", "じゅうなん", "juunan", "adjective", "linh hoạt, mềm dẻo", "変化の激しい時代には柔軟な発想が求められる。", "Trong thời đại biến động mạnh, tư duy linh hoạt rất được đề cao.", "work"),
    ("N2", "顕著", "けんちょ", "kencho", "adjective", "rõ rệt, nổi bật", "都市部と地方の格差が顕著に表れている。", "Khoảng cách giữa đô thị và địa phương thể hiện rõ rệt.", "demographics"),
    ("N2", "前提", "ぜんてい", "zentei", "noun", "tiền đề", "相互理解を前提として議論を進めたい。", "Tôi muốn tiến hành thảo luận trên tiền đề thấu hiểu lẫn nhau.", "discourse"),
    ("N2", "視点", "してん", "shiten", "noun", "góc nhìn, quan điểm", "利用者の視点に立って画面を設計すべきだ。", "Cần thiết kế giao diện đứng từ góc nhìn của người sử dụng.", "design"),
    ("N2", "配慮", "はいりょ", "hairyo", "noun", "sự quan tâm chu đáo, lưu tâm", "高齢者にも使いやすいよう細やかな配慮がなされている。", "Có sự lưu tâm tỉ mỉ để người cao tuổi cũng dễ dàng sử dụng.", "society"),
    ("N2", "なお", "なお", "nao", "conjunction", "ngoài ra, lưu ý thêm (trang trọng)", "なお、提出期限は今週金曜日の正午までです。", "Lưu ý thêm, hạn nộp là trước 12 giờ trưa thứ Sáu tuần này.", "business"),
    ("N2", "一方で", "いっぽうで", "ippou de", "conjunction", "mặt khác, trong khi đó", "利便性が高まる一方で、個人情報保護が課題となる。", "Trong khi tính tiện lợi tăng lên, bảo vệ dữ liệu cá nhân lại trở thành thách thức.", "discourse"),
    # ------------------------------------------------------------------
    # JLPT N1 (20 entries)
    # ------------------------------------------------------------------
    ("N1", "示唆する", "しさする", "shisa suru", "verb", "gợi ý, hàm ý, cho thấy dấu hiệu", "この調査結果は従来の定説に再考を促すことを示唆している。", "Kết quả khảo sát này gợi ý cần xem xét lại giả thuyết trước đây.", "academic"),
    ("N1", "網羅する", "もうらする", "moura suru", "verb", "bao quát toàn diện", "本報告書は七言語の主要語彙を体系的に網羅している。", "Báo cáo này bao quát có hệ thống vốn từ cốt lõi của bảy ngôn ngữ.", "academic"),
    ("N1", "是正する", "ぜせいする", "zesei suru", "verb", "chấn chỉnh, khắc phục sai lệch", "不公平な評価基準を早急に是正する必要がある。", "Cần khẩn trương khắc phục các tiêu chí đánh giá thiếu công bằng.", "governance"),
    ("N1", "担保する", "たんぽする", "tanpo suru", "verb", "bảo đảm, đảm bảo tính vững chắc", "第三者による監査が制度の信頼性を担保している。", "Kiểm toán độc lập từ bên thứ ba bảo đảm độ tin cậy của hệ thống.", "governance"),
    ("N1", "醸成する", "じょうせいする", "jousei suru", "verb", "nuôi dưỡng, hun đúc (văn hóa/bầu không khí)", "誰もが意見を述べやすい企業風土を醸成したい。", "Chúng tôi muốn nuôi dưỡng văn hóa doanh nghiệp nơi ai cũng dễ dàng nêu ý kiến.", "management"),
    ("N1", "払拭する", "ふっしょくする", "fusshoku suru", "verb", "xóa tan, gạt bỏ hoàn toàn (lo ngại/định kiến)", "丁寧な情報公開によって利用者の不安を払拭した。", "Công khai thông tin rõ ràng đã xóa tan nỗi lo lắng của người dùng.", "communication"),
    ("N1", "乖離", "かいり", "kairi", "noun", "sự tách rời, độ vênh xa rời thực tế", "理想論と現場の実態との乖離を埋めなければならない。", "Phải thu hẹp độ vênh giữa lý thuyết lý tưởng và thực trạng tại cơ sở.", "analysis"),
    ("N1", "妥協", "だきょう", "dakyou", "noun", "sự thỏa hiệp", "安全基準に関しては一切の妥協を許さない。", "Đối với tiêu chuẩn an toàn thì tuyệt đối không cho phép thỏa hiệp.", "ethics"),
    ("N1", "洞察", "どうさつ", "dousatsu", "noun", "sự thấu hiểu sâu sắc, cái nhìn sâu sắc", "歴史的背景に対する鋭い洞察が論文の説得力を高めている。", "Cái nhìn sắc sảo về bối cảnh lịch sử nâng cao sức thuyết phục của bài luận.", "academic"),
    ("N1", "整合性", "せいごうせい", "seigousei", "noun", "tính nhất quán, tính đồng bộ", "複数データベース間のデータ整合性を検証した。", "Đã kiểm chứng tính nhất quán dữ liệu giữa nhiều cơ sở dữ liệu.", "engineering"),
    ("N1", "喫緊", "きっきん", "kikkin", "adjective", "cấp bách, khẩn thiết", "気候変動への適応は国際社会の喫緊の課題である。", "Thích ứng biến đổi khí hậu là bài toán cấp bách của cộng đồng quốc tế.", "policy"),
    ("N1", "抜本的", "ばっぽんてき", "bapponteki", "adjective", "triệt để, tận gốc", "対症療法ではなく抜本的な構造改革が求められる。", "Cần cải cách cơ cấu tận gốc thay vì chỉ xử lý triệu chứng bề nổi.", "policy"),
    ("N1", "緻密", "ちみつ", "chimitsu", "adjective", "tinh vi, tỉ mỉ chặt chẽ", "緻密な実験計画によって誤差を最小限に抑えた。", "Nhờ kế hoạch thí nghiệm tỉ mỉ chặt chẽ, sai số đã được giảm xuống mức tối thiểu.", "research"),
    ("N1", "曖昧", "あいまい", "aimai", "adjective", "mơ hồ, không rõ ràng", "曖昧な定義のまま運用すると後々トラブルを招く。", "Vận hành với định nghĩa mơ hồ sẽ dẫn đến rắc rối về sau.", "law"),
    ("N1", "普遍的", "ふへんてき", "fuhenteki", "adjective", "phổ quát", "時代を超えて共有される普遍的な価値観がある。", "Có những giá trị phổ quát được chia sẻ vượt thời gian.", "philosophy"),
    ("N1", "一概に", "いちがいに", "ichigaini", "adverb", "vơ đũa cả nắm, kết luận chung chung (thường đi với phủ định)", "数値が高いからといって一概に優れているとは言えない。", "Không thể chỉ dựa vào con số cao mà kết luận chung chung là vượt trội.", "critical_thinking"),
    ("N1", "畢竟", "ひっきょう", "hikkyou", "adverb", "rốt cuộc, suy cho cùng", "制度の成否は畢竟、運用する人の誠実さにかかっている。", "Thành bại của một thể chế suy cho cùng phụ thuộc vào sự chính trực của người vận hành.", "discourse"),
    ("N1", "如実に", "にょじつに", "nyojitsuni", "adverb", "rõ ràng sống động, chân thực", "今回のデータは地域間の格差を如実に物語っている。", "Dữ liệu lần này phản ánh sống động sự chênh lệch giữa các vùng miền.", "analysis"),
    ("N1", "を踏まえて", "をふまえて", "o fumaete", "expression", "dựa trên cơ sở, xét tới", "過去の検証結果を踏まえて新たな指針を策定した。", "Dựa trên kết quả kiểm chứng trước đó, chúng tôi đã xây dựng định hướng mới.", "academic"),
    ("N1", "にとどまらず", "にとどまらず", "ni todomarazu", "expression", "không chỉ dừng lại ở", "その影響は国内にとどまらず世界市場にも及んだ。", "Tác động của nó không chỉ dừng ở trong nước mà còn lan ra thị trường toàn cầu.", "discourse"),
]
