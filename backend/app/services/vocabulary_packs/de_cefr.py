"""Batch 6 (Part 27) – Curated German CEFR vocabulary expansion (A1–C2, 120 entries).

Framework: CEFR A1–C2 (aligned with Goethe-Zertifikat progression), Standard German IPA.
Nouns preserve German capitalization and definite articles (der/die/das) for grammatical gender clarity.
Tuple format: (level_code, word, ipa, pos, meaning_vi, example, example_vi, topic)
"""

from __future__ import annotations

DE_CEFR_PACK: list[tuple[str, str, str, str, str, str, str, str]] = [
    # ------------------------------------------------------------------
    # CEFR A1 (20 entries)
    # ------------------------------------------------------------------
    ("A1", "die Familie", "/diː faˈmiːli̯ə/", "noun", "gia đình", "Meine Familie wohnt in Hamburg.", "Gia đình tôi sống ở Hamburg.", "family"),
    ("A1", "der Freund", "/deːɐ̯ fʁɔɪ̯nt/", "noun", "người bạn", "Am Samstag treffe ich einen Freund.", "Thứ Bảy tôi gặp một người bạn.", "people"),
    ("A1", "die Arbeit", "/diː ˈaʁbaɪ̯t/", "noun", "công việc", "Die Arbeit beginnt um acht Uhr.", "Công việc bắt đầu lúc tám giờ.", "work"),
    ("A1", "die Schule", "/diː ˈʃuːlə/", "noun", "trường học", "Die Schule ist nicht weit von hier.", "Trường học không xa đây.", "education"),
    ("A1", "das Wasser", "/das ˈvasɐ/", "noun", "nước", "Ich trinke gern stilles Wasser.", "Tôi thích uống nước lọc không ga.", "food"),
    ("A1", "das Brot", "/das bʁoːt/", "noun", "bánh mì", "Zum Frühstück essen wir frisches Brot.", "Bữa sáng chúng tôi ăn bánh mì tươi.", "food"),
    ("A1", "die Zeit", "/diː tsaɪ̯t/", "noun", "thời gian", "Hast du morgen Nachmittag Zeit?", "Chiều mai bạn có thời gian không?", "time"),
    ("A1", "der Bahnhof", "/deːɐ̯ ˈbaːnhoːf/", "noun", "nhà ga tàu hỏa", "Der Bahnhof liegt direkt im Zentrum.", "Nhà ga nằm ngay ở trung tâm.", "transport"),
    ("A1", "lernen", "/ˈlɛʁnən/", "verb", "học tập", "Ich lerne jeden Tag zwanzig Minuten Deutsch.", "Mỗi ngày tôi học tiếng Đức hai mươi phút.", "education"),
    ("A1", "sprechen", "/ˈʃpʁɛçən/", "verb", "nói", "Sprechen Sie bitte etwas langsamer.", "Xin vui lòng nói chậm hơn một chút.", "communication"),
    ("A1", "lesen", "/ˈleːzn̩/", "verb", "đọc", "Abends lese ich gern kurze Geschichten.", "Buổi tối tôi thích đọc truyện ngắn.", "daily_life"),
    ("A1", "schreiben", "/ˈʃʁaɪ̯bn̩/", "verb", "viết", "Ich schreibe meiner Schwester eine Nachricht.", "Tôi viết một tin nhắn cho chị gái tôi.", "communication"),
    ("A1", "essen", "/ˈɛsn̩/", "verb", "ăn", "Wir essen mittags oft in der Kantine.", "Buổi trưa chúng tôi hay ăn ở căng-tin.", "daily_life"),
    ("A1", "trinken", "/ˈtʁɪŋkn̩/", "verb", "uống", "Morgens trinke ich eine Tasse Tee.", "Buổi sáng tôi uống một tách trà.", "daily_life"),
    ("A1", "wohnen", "/ˈvoːnən/", "verb", "sinh sống, ở", "Seit zwei Jahren wohne ich in Berlin.", "Tôi sống ở Berlin được hai năm rồi.", "housing"),
    ("A1", "arbeiten", "/ˈaʁbaɪ̯tn̩/", "verb", "làm việc", "Sie arbeitet als Ingenieurin.", "Cô ấy làm kỹ sư.", "work"),
    ("A1", "neu", "/nɔɪ̯/", "adjective", "mới", "Ich habe ein neues Wörterbuch gekauft.", "Tôi đã mua một cuốn từ điển mới.", "daily_life"),
    ("A1", "wichtig", "/ˈvɪçtɪç/", "adjective", "quan trọng", "Regelmäßiges Üben ist sehr wichtig.", "Luyện tập đều đặn rất quan trọng.", "learning"),
    ("A1", "schnell", "/ʃnɛl/", "adjective", "nhanh", "Mit der U-Bahn sind wir sehr schnell dort.", "Đi tàu điện ngầm chúng ta tới đó rất nhanh.", "transport"),
    ("A1", "heute", "/ˈhɔɪ̯tə/", "adverb", "hôm nay", "Heute scheint die Sonne den ganzen Tag.", "Hôm nay nắng suốt cả ngày.", "time"),
    # ------------------------------------------------------------------
    # CEFR A2 (20 entries)
    # ------------------------------------------------------------------
    ("A2", "der Termin", "/deːɐ̯ tɛʁˈmiːn/", "noun", "lịch hẹn", "Ich habe am Dienstag einen Arzttermin.", "Thứ Ba tôi có lịch hẹn khám bác sĩ.", "daily_life"),
    ("A2", "die Gesundheit", "/diː ɡəˈzʊnthaɪ̯t/", "noun", "sức khỏe", "Ausreichend Schlaf schützt die Gesundheit.", "Ngủ đủ giấc giúp bảo vệ sức khỏe.", "health"),
    ("A2", "der Urlaub", "/deːɐ̯ ˈuːɐ̯laʊ̯p/", "noun", "kỳ nghỉ phép, du lịch nghỉ dưỡng", "Im August machen wir Urlaub in den Bergen.", "Tháng Tám chúng tôi đi nghỉ ở vùng núi.", "travel"),
    ("A2", "die Wohnung", "/diː ˈvoːnʊŋ/", "noun", "căn hộ", "Unsere Wohnung hat einen hellen Balkon.", "Căn hộ của chúng tôi có ban công sáng sủa.", "housing"),
    ("A2", "das Wetter", "/das ˈvɛtɐ/", "noun", "thời tiết", "Bei schönem Wetter fahren wir mit dem Fahrrad.", "Khi trời đẹp chúng tôi đi xe đạp.", "weather"),
    ("A2", "die Fahrkarte", "/diː ˈfaːɐ̯kaʁtə/", "noun", "vé tàu/xe", "Man kann die Fahrkarte bequem per App kaufen.", "Có thể mua vé tiện lợi qua ứng dụng.", "transport"),
    ("A2", "erklären", "/ɛɐ̯ˈklɛːʁən/", "verb", "giải thích", "Der Lehrer erklärt die Grammatik an Beispielen.", "Thầy giáo giải thích ngữ pháp qua các ví dụ.", "education"),
    ("A2", "vorbereiten", "/ˈfoːɐ̯bəʁaɪ̯tn̩/", "verb", "chuẩn bị", "Ich bereite mich gründlich auf die Prüfung vor.", "Tôi chuẩn bị kỹ lưỡng cho kỳ thi.", "education"),
    ("A2", "entscheiden", "/ɛntˈʃaɪ̯dn̩/", "verb", "quyết định", "Wir müssen uns bis Freitag entscheiden.", "Chúng ta phải quyết định trước thứ Sáu.", "decision_making"),
    ("A2", "helfen", "/ˈhɛlfn̩/", "verb", "giúp đỡ", "Kannst du mir kurz mit dem Koffer helfen?", "Bạn có thể giúp tôi xách vali một chút không?", "social"),
    ("A2", "verstehen", "/fɛɐ̯ˈʃteːən/", "verb", "hiểu", "Nach dem zweiten Hören habe ich alles verstanden.", "Sau lần nghe thứ hai tôi đã hiểu hết.", "communication"),
    ("A2", "warten", "/ˈvaʁtn̩/", "verb", "chờ đợi", "Ich warte seit zehn Minuten auf den Bus.", "Tôi đã đợi xe buýt mười phút rồi.", "transport"),
    ("A2", "vergessen", "/fɛɐ̯ˈɡɛsn̩/", "verb", "quên", "Vergiss bitte deinen Regenschirm nicht.", "Xin đừng quên chiếc ô của bạn nhé.", "daily_life"),
    ("A2", "auswählen", "/ˈaʊ̯svɛːlən/", "verb", "chọn lựa", "Wählen Sie Ihr Sprachniveau im Menü aus.", "Hãy chọn trình độ ngôn ngữ của bạn trong menu.", "technology"),
    ("A2", "praktisch", "/ˈpʁaktɪʃ/", "adjective", "thiết thực, tiện dụng", "Lernkarten sind unterwegs sehr praktisch.", "Thẻ từ vựng rất tiện dụng khi đi trên đường.", "learning"),
    ("A2", "günstig", "/ˈɡʏnstɪç/", "adjective", "giá phải chăng, thuận lợi", "Die Jahreskarte ist auf Dauer deutlich günstiger.", "Vé năm về lâu dài rẻ hơn hẳn.", "shopping"),
    ("A2", "bequem", "/bəˈkveːm/", "adjective", "thoải mái", "Im neuen Zug sind die Sitze sehr bequem.", "Ghế trên chuyến tàu mới rất thoải mái.", "travel"),
    ("A2", "oft", "/ɔft/", "adverb", "thường xuyên", "Wir kochen am Wochenende oft zusammen.", "Cuối tuần chúng tôi thường nấu ăn cùng nhau.", "habits"),
    ("A2", "deshalb", "/ˈdɛshalp/", "adverb", "vì vậy, do đó", "Es regnet stark, deshalb nehme ich die Bahn.", "Trời mưa to, vì vậy tôi đi tàu.", "discourse"),
    ("A2", "zusammen", "/tsuˈzamən/", "adverb", "cùng nhau", "Im Kurs üben wir Dialoge zusammen.", "Trong lớp chúng tôi cùng nhau luyện hội thoại.", "learning"),
    # ------------------------------------------------------------------
    # CEFR B1 (20 entries)
    # ------------------------------------------------------------------
    ("B1", "die Gewohnheit", "/diː ɡəˈvoːnhaɪ̯t/", "noun", "thói quen", "Eine gute Lerngewohnheit hilft mehr als seltene Marathons.", "Một thói quen học tốt hiệu quả hơn những buổi học dồn hiếm hoi.", "habits"),
    ("B1", "die Umwelt", "/diː ˈʊmvɛlt/", "noun", "môi trường", "Weniger Plastik schont die Umwelt spürbar.", "Giảm nhựa giúp bảo vệ môi trường rõ rệt.", "environment"),
    ("B1", "die Erfahrung", "/diː ɛɐ̯ˈfaːʁʊŋ/", "noun", "kinh nghiệm, trải nghiệm", "Das Praktikum war eine wertvolle berufliche Erfahrung.", "Kỳ thực tập là một trải nghiệm nghề nghiệp quý giá.", "career"),
    ("B1", "die Verantwortung", "/diː fɛɐ̯ˈʔantvɔʁtʊŋ/", "noun", "trách nhiệm", "Jedes Teammitglied trägt Verantwortung für die Qualität.", "Mỗi thành viên nhóm đều chịu trách nhiệm về chất lượng.", "workplace"),
    ("B1", "das Vertrauen", "/das fɛɐ̯ˈtʁaʊ̯ən/", "noun", "niềm tin, sự tin cậy", "Ehrliche Rückmeldungen stärken das Vertrauen im Team.", "Phản hồi trung thực củng cố niềm tin trong nhóm.", "relationships"),
    ("B1", "die Lösung", "/diː ˈløːzʊŋ/", "noun", "giải pháp", "Gemeinsam fanden wir eine faire Lösung für alle.", "Cùng nhau chúng tôi đã tìm ra giải pháp công bằng cho tất cả.", "problem_solving"),
    ("B1", "verbessern", "/fɛɐ̯ˈbɛsɐn/", "verb", "cải thiện, nâng cao", "Lautes Lesen verbessert die Aussprache deutlich.", "Đọc thành tiếng cải thiện phát âm rõ rệt.", "learning"),
    ("B1", "vergleichen", "/fɛɐ̯ˈɡlaɪ̯çən/", "verb", "so sánh", "Vor dem Kauf vergleiche ich immer mehrere Angebote.", "Trước khi mua tôi luôn so sánh nhiều mức giá.", "shopping"),
    ("B1", "teilnehmen", "/ˈtaɪ̯lneːmən/", "verb", "tham gia", "Über achtzig Personen nahmen an dem Seminar teil.", "Hơn tám mươi người đã tham gia buổi hội thảo.", "events"),
    ("B1", "überprüfen", "/yːbɐˈpʁyːfn̩/", "verb", "kiểm tra lại, xác minh", "Bitte überprüfen Sie die Angaben vor dem Absenden.", "Vui lòng kiểm tra lại thông tin trước khi gửi.", "workplace"),
    ("B1", "sich anpassen", "/zɪç ˈanpasn̩/", "verb", "thích nghi", "Nach einigen Wochen passte sie sich gut an das Klima an.", "Sau vài tuần cô ấy thích nghi tốt với khí hậu.", "life"),
    ("B1", "überzeugen", "/yːbɐˈtsɔɪ̯ɡn̩/", "verb", "thuyết phục", "Seine klaren Beispiele überzeugten die Zuhörer.", "Những ví dụ rõ ràng của anh ấy đã thuyết phục người nghe.", "communication"),
    ("B1", "lösen", "/ˈløːzn̩/", "verb", "giải quyết", "Durch gute Planung lassen sich viele Konflikte früh lösen.", "Nhờ lập kế hoạch tốt có thể giải quyết sớm nhiều xung đột.", "problem_solving"),
    ("B1", "unterstützen", "/ʊntɐˈʃtʏtsn̩/", "verb", "hỗ trợ, ủng hộ", "Die Kolleginnen unterstützen neue Mitarbeiter sehr hilfsbereit.", "Các đồng nghiệp hỗ trợ nhân viên mới rất tận tình.", "workplace"),
    ("B1", "zuverlässig", "/ˈtsuːfɛɐ̯lɛsɪç/", "adjective", "đáng tin cậy", "Eine zuverlässige Datenquelle spart viel Zeit bei der Recherche.", "Nguồn dữ liệu đáng tin cậy giúp tiết kiệm nhiều thời gian tra cứu.", "research"),
    ("B1", "selbstständig", "/ˈzɛlpstʃtɛndɪç/", "adjective", "tự lập, chủ động", "Im Homeoffice muss man sehr selbstständig arbeiten.", "Khi làm việc tại nhà phải làm việc rất tự chủ.", "work"),
    ("B1", "sinnvoll", "/ˈzɪnfɔl/", "adjective", "hợp lý, có ý nghĩa", "Kurze Pausen sind für die Konzentration absolut sinnvoll.", "Những khoảng nghỉ ngắn hoàn toàn có ích cho sự tập trung.", "productivity"),
    ("B1", "allerdings", "/ˌalɐˈdɪŋs/", "adverb", "tuy nhiên, dẫu vậy", "Die App ist kostenlos, allerdings braucht man ein Konto.", "Ứng dụng miễn phí, tuy nhiên cần tạo một tài khoản.", "discourse"),
    ("B1", "außerdem", "/ˈaʊ̯sɐdeːm/", "adverb", "ngoài ra, hơn nữa", "Das Hotel liegt zentral; außerdem ist das Frühstück inklusive.", "Khách sạn nằm ở trung tâm; ngoài ra còn bao gồm bữa sáng.", "discourse"),
    ("B1", "regelmäßig", "/ˈʁeːɡl̩mɛːsɪç/", "adverb", "đều đặn, thường kỳ", "Wer regelmäßig wiederholt, vergisst deutlich weniger Vokabeln.", "Người ôn đều đặn sẽ quên ít từ vựng hơn hẳn.", "learning"),
    # ------------------------------------------------------------------
    # CEFR B2 (20 entries)
    # ------------------------------------------------------------------
    ("B2", "die Herausforderung", "/diː hɛˈʁaʊ̯sfɔʁdəʁʊŋ/", "noun", "thách thức", "Der Klimawandel ist eine globale Herausforderung.", "Biến đổi khí hậu là một thách thức toàn cầu.", "environment"),
    ("B2", "die Voraussetzung", "/diː foˈʁaʊ̯szɛtsʊŋ/", "noun", "điều kiện tiên quyết", "Gegenseitiger Respekt ist die Voraussetzung für konstruktive Debatten.", "Tôn trọng lẫn nhau là điều kiện tiên quyết cho tranh luận mang tính xây dựng.", "communication"),
    ("B2", "die Auswirkung", "/diː ˈaʊ̯svɪʁkʊŋ/", "noun", "tác động, hệ quả", "Die Studie untersucht die langfristigen Auswirkungen von Schichtarbeit.", "Nghiên cứu xem xét tác động dài hạn của làm việc theo ca.", "research"),
    ("B2", "der Ansatz", "/deːɐ̯ ˈanzats/", "noun", "cách tiếp cận, hướng giải quyết", "Dieser praxisnahe Ansatz motiviert Lernende spürbar stärker.", "Cách tiếp cận sát thực tế này tạo động lực rõ rệt hơn cho người học.", "education"),
    ("B2", "die Transparenz", "/diː tʁanspaˈʁɛnts/", "noun", "sự minh bạch", "Mehr Transparenz im Budget stärkt das Vertrauen der Bevölkerung.", "Tăng tính minh bạch ngân sách củng cố niềm tin của người dân.", "governance"),
    ("B2", "bewerten", "/bəˈveːɐ̯tn̩/", "verb", "đánh giá", "Man sollte eine Maßnahme anhand konkreter Ergebnisse bewerten.", "Nên đánh giá một biện pháp dựa trên kết quả cụ thể.", "evaluation"),
    ("B2", "fördern", "/ˈfœʁdɐn/", "verb", "thúc đẩy, khuyến khích", "Das Programm fördert den Austausch zwischen Schulen und Betrieben.", "Chương trình thúc đẩy trao đổi giữa nhà trường và doanh nghiệp.", "education"),
    ("B2", "gewährleisten", "/ɡəˈvɛːɐ̯laɪ̯stn̩/", "verb", "bảo đảm, cam kết duy trì", "Strenge Kontrollen gewährleisten die Sicherheit der Daten.", "Kiểm soát nghiêm ngặt bảo đảm an toàn dữ liệu.", "security"),
    ("B2", "berücksichtigen", "/bəˈʁʏkzɪçtɪɡn̩/", "verb", "tính đến, cân nhắc đến", "Bei der Planung müssen wir verschiedene Lernstile berücksichtigen.", "Khi lập kế hoạch chúng ta phải cân nhắc các phong cách học khác nhau.", "design"),
    ("B2", "hinterfragen", "/hɪntɐˈfʁaːɡn̩/", "verb", "đặt câu hỏi phản biện", "Reißerische Schlagzeilen sollte man stets kritisch hinterfragen.", "Luôn nên đặt câu hỏi phản biện trước các tiêu đề giật gân.", "media"),
    ("B2", "nachhaltig", "/ˈnaːxhaltɪç/", "adjective", "bền vững", "Nachhaltige Stadtplanung verbindet Mobilität mit Klimaschutz.", "Quy hoạch đô thị bền vững kết nối giao thông với bảo vệ khí hậu.", "urban_planning"),
    ("B2", "angemessen", "/ˈanɡəmɛsn̩/", "adjective", "phù hợp, thỏa đáng", "Der Zeitrahmen erscheint für diese Aufgabe vollkommen angemessen.", "Khung thời gian này có vẻ hoàn toàn phù hợp cho nhiệm vụ.", "management"),
    ("B2", "erheblich", "/ɛɐ̯ˈheːplɪç/", "adjective", "đáng kể, lớn", "Die neue Technik senkt den Energieverbrauch erheblich.", "Công nghệ mới giúp giảm đáng kể mức tiêu thụ năng lượng.", "technology"),
    ("B2", "flexibel", "/flɛˈksiːbl̩/", "adjective", "linh hoạt", "Flexible Arbeitszeiten erleichtern die Vereinbarkeit von Beruf und Familie.", "Giờ làm việc linh hoạt giúp dễ cân bằng giữa công việc và gia đình.", "work"),
    ("B2", "widersprüchlich", "/ˈviːdɐʃpʁʏçlɪç/", "adjective", "mâu thuẫn nhau", "Zu diesem Thema liegen derzeit widersprüchliche Studien vor.", "Hiện có những nghiên cứu mâu thuẫn nhau về chủ đề này.", "research"),
    ("B2", "der Schwerpunkt", "/deːɐ̯ ˈʃveːɐ̯pʊŋkt/", "noun", "trọng tâm", "Der Kurs legt seinen Schwerpunkt auf berufliche Kommunikation.", "Khóa học đặt trọng tâm vào giao tiếp nghề nghiệp.", "education"),
    ("B2", "die Maßnahme", "/diː ˈmaːsnaːmə/", "noun", "biện pháp", "Welche Maßnahmen sind am wirksamsten gegen Hitze in der Stadt?", "Những biện pháp nào hiệu quả nhất để chống nắng nóng đô thị?", "policy"),
    ("B2", "der Kompromiss", "/deːɐ̯ kɔmpʁoˈmɪs/", "noun", "sự thỏa hiệp", "Nach langen Verhandlungen einigten sich beide Seiten auf einen Kompromiss.", "Sau thời gian dài đàm phán, hai bên đã đi đến một thỏa hiệp.", "negotiation"),
    ("B2", "hingegen", "/hɪnˈɡeːɡn̩/", "adverb", "trái lại, ngược lại", "Im Norden regnet es oft; im Süden hingegen bleibt es trocken.", "Miền Bắc thường có mưa; trái lại miền Nam vẫn khô ráo.", "discourse"),
    ("B2", "folglich", "/ˈfɔlklɪç/", "adverb", "do đó, hệ quả là", "Die Stichprobe war zu klein; folglich sind die Ergebnisse nicht repräsentativ.", "Cỡ mẫu quá nhỏ; do đó kết quả không mang tính đại diện.", "academic"),
    # ------------------------------------------------------------------
    # CEFR C1 (20 entries)
    # ------------------------------------------------------------------
    ("C1", "die Rahmenbedingungen", "/diː ˈʁaːmənbədɪŋʊŋən/", "noun", "các điều kiện khung, bối cảnh thể chế", "Verlässliche Rahmenbedingungen sind entscheidend für langfristige Investitionen.", "Điều kiện khung ổn định mang tính quyết định đối với đầu tư dài hạn.", "economics"),
    ("C1", "der Stellenwert", "/deːɐ̯ ˈʃtɛlənveːɐ̯t/", "noun", "vị thế, tầm quan trọng", "Lebenslanges Lernen gewinnt auf dem Arbeitsmarkt einen immer höheren Stellenwert.", "Học tập suốt đời ngày càng giữ vị thế cao trên thị trường lao động.", "education"),
    ("C1", "die Diskrepanz", "/diː dɪskʁeˈpants/", "noun", "sự chênh lệch, độ vênh", "Zwischen Anspruch und Wirklichkeit besteht oft eine merkliche Diskrepanz.", "Giữa kỳ vọng và thực tế thường tồn tại một độ vênh rõ rệt.", "analysis"),
    ("C1", "die Tragweite", "/diː ˈtʁaːkvaɪ̯tə/", "noun", "tầm ảnh hưởng sâu rộng", "Die volle Tragweite dieser Reform wird erst in einigen Jahren sichtbar.", "Tầm ảnh hưởng trọn vẹn của cuộc cải cách này vài năm nữa mới hiện rõ.", "policy"),
    ("C1", "der Engpass", "/deːɐ̯ ˈɛŋpas/", "noun", "điểm nghẽn, tình trạng tắc nghẽn nguồn cung", "Fachkräftemangel verursacht spürbare Engpässe im Gesundheitswesen.", "Thiếu nhân lực chuyên môn gây ra điểm nghẽn rõ rệt trong ngành y tế.", "economics"),
    ("C1", "differenzieren", "/dɪfəʁɛnˈtsiːʁən/", "verb", "phân biệt tinh tế, tách bạch rõ", "Ein seriöser Bericht muss zwischen Ursache und Korrelation differenzieren.", "Một báo cáo nghiêm túc phải tách bạch rõ giữa nhân quả và tương quan.", "research"),
    ("C1", "untermauern", "/ʊntɐˈmaʊ̯ɐn/", "verb", "củng cố vững chắc bằng bằng chứng", "Sie untermauerte ihre These mit aktuellen Daten aus drei Ländern.", "Cô ấy củng cố luận điểm của mình bằng dữ liệu mới từ ba quốc gia.", "academic"),
    ("C1", "beeinträchtigen", "/bəˈʔaɪ̯ntʁɛçtɪɡn̩/", "verb", "làm suy giảm, ảnh hưởng xấu", "Dauerhafte Ablenkungen beeinträchtigen das tiefgehende Textverständnis.", "Sự xao nhãng kéo dài làm suy giảm khả năng đọc hiểu sâu.", "psychology"),
    ("C1", "abwägen", "/ˈapvɛːɡn̩/", "verb", "cân nhắc kỹ lưỡng giữa các phương án", "Wir müssen Nutzen und Risiken sorgfältig gegeneinander abwägen.", "Chúng ta phải cân nhắc cẩn thận giữa lợi ích và rủi ro.", "decision_making"),
    ("C1", "verankern", "/fɛɐ̯ˈʔaŋkɐn/", "verb", "neo giữ vững chắc, luật hóa/thể chế hóa", "Datenschutzrechte sind in der europäischen Gesetzgebung fest verankert.", "Quyền bảo vệ dữ liệu được quy định vững chắc trong luật pháp châu Âu.", "law"),
    ("C1", "stichhaltig", "/ˈʃtɪçhaltɪç/", "adjective", "vững chắc, có sức thuyết phục cao", "Für diese Behauptung wurden bislang keine stichhaltigen Belege vorgelegt.", "Cho đến nay chưa có bằng chứng vững chắc nào được đưa ra cho nhận định này.", "critical_thinking"),
    ("C1", "ambivalent", "/ambivaˈlɛnt/", "adjective", "hai mặt, mâu thuẫn vừa tích cực vừa tiêu cực", "Die Bevölkerung beurteilt den Einsatz automatisierter Systeme eher ambivalent.", "Người dân đánh giá việc ứng dụng hệ thống tự động theo chiều hướng hai mặt.", "technology"),
    ("C1", "einschlägig", "/ˈaɪ̯nʃlɛːɡɪç/", "adjective", "chuyên ngành, liên quan trực tiếp", "Für die Stelle werden einschlägige Erfahrungen in der Qualitätssicherung erwartet.", "Vị trí này đòi hỏi kinh nghiệm chuyên môn trực tiếp về đảm bảo chất lượng.", "career"),
    ("C1", "tragfähig", "/ˈtʁaːkfɛːɪç/", "adjective", "vững bền, đủ sức vận hành lâu dài", "Das Komitee erarbeitet ein finanziell tragfähiges Konzept für den Nahverkehr.", "Ủy ban đang xây dựng phương án khả thi tài chính lâu dài cho giao thông công cộng.", "finance"),
    ("C1", "prägnant", "/pʁɛˈɡnant/", "adjective", "súc tích, sắc gọn", "Ihre Zusammenfassung brachte das Kernproblem äußerst prägnant auf den Punkt.", "Bản tóm tắt của cô ấy nêu trúng vấn đề cốt lõi cực kỳ súc tích.", "style"),
    ("C1", "die Resilienz", "/diː ʁeziˈli̯ɛnts/", "noun", "khả năng chống chịu và phục hồi", "Dezentrale Strukturen erhöhen die Resilienz kritischer Infrastruktur.", "Cấu trúc phi tập trung nâng cao khả năng chống chịu của hạ tầng thiết yếu.", "systems_thinking"),
    ("C1", "die Plausibilität", "/diː plaʊ̯zibiliˈtɛːt/", "noun", "tính hợp lý khả tín", "Vor der Veröffentlichung prüft die Redaktion die Plausibilität aller Zahlen.", "Trước khi xuất bản, tòa soạn kiểm tra tính hợp lý của mọi số liệu.", "media"),
    ("C1", "insofern", "/ɪnˈzoːfɛʁn/", "adverb", "xét ở khía cạnh đó, theo nghĩa đó", "Der Vergleich ist insofern hilfreich, als er strukturelle Unterschiede zeigt.", "Phép so sánh hữu ích ở chỗ nó cho thấy các khác biệt cấu trúc.", "discourse"),
    ("C1", "nichtsdestotrotz", "/nɪçtsdɛstoˈtʁɔts/", "adverb", "dẫu vậy, bất chấp điều đó", "Die Umsetzung erfordert Geduld; nichtsdestotrotz überwiegen die Vorteile.", "Việc triển khai đòi hỏi kiên nhẫn; dẫu vậy lợi ích vẫn vượt trội.", "discourse"),
    ("C1", "angesichts", "/ˈanɡəzɪçts/", "preposition", "trước bối cảnh, xét trước tình hình (+ Genitiv)", "Angesichts steigender Temperaturen investieren Städte stärker in Begrünung.", "Trước tình hình nhiệt độ gia tăng, các thành phố đầu tư mạnh hơn vào mảng xanh.", "urban_planning"),
    # ------------------------------------------------------------------
    # CEFR C2 (20 entries)
    # ------------------------------------------------------------------
    ("C2", "die Kausalität", "/diː kaʊ̯zaliˈtɛːt/", "noun", "mối quan hệ nhân quả", "Aus einer bloßen Korrelation lässt sich noch keine Kausalität ableiten.", "Từ một mối tương quan đơn thuần chưa thể suy ra quan hệ nhân quả.", "science"),
    ("C2", "die Stringenz", "/diː ʃtʁɪŋˈɡɛnts/", "noun", "tính chặt chẽ lô-gic nghiêm ngặt", "Die Stringenz der Beweisführung überzeugt auch skeptische Fachleute.", "Tính chặt chẽ trong lập luận thuyết phục cả những chuyên gia hoài nghi.", "academic"),
    ("C2", "der Paradigmenwechsel", "/deːɐ̯ paʁaˈdɪɡmənˌvɛksl̩/", "noun", "sự chuyển dịch hệ hình tư duy", "Die Energiewende markiert einen tiefgreifenden Paradigmenwechsel in der Industrie.", "Chuyển dịch năng lượng đánh dấu một sự thay đổi hệ hình sâu rộng trong công nghiệp.", "energy"),
    ("C2", "die Redlichkeit", "/diː ˈʁeːtlɪçkaɪ̯t/", "noun", "sự chính trực, trung thực học thuật", "Wissenschaftliche Redlichkeit gebietet es, auch negative Befunde offenzulegen.", "Sự trung thực khoa học đòi hỏi công bố cả những kết quả không như kỳ vọng.", "ethics"),
    ("C2", "die Aporie", "/diː apoˈʁiː/", "noun", "bế tắc lô-gic, nan đề khó gỡ", "Die Debatte gerät in eine Aporie, sobald Freiheit und Sicherheit absolut gesetzt werden.", "Cuộc tranh luận rơi vào bế tắc khi tự do và an ninh đều bị tuyệt đối hóa.", "philosophy"),
    ("C2", "konterkarieren", "/kɔntɐkaˈʁiːʁən/", "verb", "làm phản tác dụng, đi ngược lại mục tiêu", "Unbedachte Fehlanreize können das eigentliche Reformziel konterkarieren.", "Các cơ chế khuyến khích sai lệch có thể làm phản tác dụng mục tiêu cải cách.", "governance"),
    ("C2", "relativieren", "/ʁelatiˈviːʁən/", "verb", "đặt vào tương quan, giảm nhẹ tính tuyệt đối", "Ein historischer Rückblick relativiert manche kurzfristige Aufregung.", "Nhìn lại lịch sử giúp đặt những xôn xao ngắn hạn vào đúng tương quan.", "analysis"),
    ("C2", "präzisieren", "/pʁɛtsiˈziːʁən/", "verb", "làm rõ chính xác hơn, cụ thể hóa", "Der Ausschuss bat die Autoren, die Methodik im Anhang zu präzisieren.", "Ủy ban đề nghị các tác giả làm rõ chi tiết phương pháp luận trong phụ lục.", "academic"),
    ("C2", "implizieren", "/ɪmpliˈtsiːʁən/", "verb", "hàm ý, bao hàm hệ quả ngầm", "Diese Formulierung impliziert eine deutlich strengere Haftung.", "Cách diễn đạt này hàm ý trách nhiệm pháp lý nghiêm ngặt hơn nhiều.", "law"),
    ("C2", "nivellieren", "/nivɛˈliːʁən/", "verb", "san bằng, làm mờ khác biệt", "Einheitliche Kennzahlen dürfen lokale Besonderheiten nicht nivellieren.", "Các chỉ số đồng loạt không được san bằng những đặc thù địa phương.", "sociology"),
    ("C2", "evident", "/eviˈdɛnt/", "adjective", "hiển nhiên, rõ ràng không thể chối cãi", "Die Notwendigkeit verlässlicher Datenprüfungen ist angesichts der Fehlerquote evident.", "Sự cần thiết của kiểm chứng dữ liệu là hiển nhiên trước tỷ lệ sai sót đó.", "research"),
    ("C2", "fadenscheinig", "/ˈfaːdn̩ʃaɪ̯nɪç/", "adjective", "mỏng manh, gượng gạo thiếu thuyết phục (lý do)", "Der Konzern wies die Kritik mit fadenscheinigen Argumenten zurück.", "Tập đoàn bác bỏ lời phê bình bằng những lý lẽ gượng gạo thiếu thuyết phục.", "rhetoric"),
    ("C2", "subtil", "/zʊpˈtiːl/", "adjective", "tinh vi, tế nhị khó nhận ra ngay", "Subtile Sprachmuster können die Wahrnehmung einer Nachricht stark lenken.", "Những mẫu ngôn ngữ tinh vi có thể định hướng mạnh cách tiếp nhận một bản tin.", "linguistics"),
    ("C2", "unabdingbar", "/ˌʊnʔapˈdɪŋbaːɐ̯/", "adjective", "tuyệt đối không thể thiếu", "Unabhängige Kontrollinstanzen sind für demokratische Verfahren unabdingbar.", "Các cơ quan kiểm soát độc lập là điều kiện tuyệt đối không thể thiếu cho quy trình dân chủ.", "governance"),
    ("C2", "kontraproduktiv", "/kɔntʁapʁodʊkˈtiːf/", "adjective", "phản tác dụng", "Übermäßiger Zeitdruck erweist sich bei kreativen Aufgaben oft als kontraproduktiv.", "Áp lực thời gian quá mức thường tỏ ra phản tác dụng với các nhiệm vụ sáng tạo.", "management"),
    ("C2", "das Korrektiv", "/das kɔʁɛkˈtiːf/", "noun", "cơ chế hiệu chỉnh cân bằng", "Eine freie Presse wirkt als unverzichtbares Korrektiv gegenüber Machtmissbrauch.", "Báo chí tự do đóng vai trò cơ chế hiệu chỉnh không thể thiếu trước sự lạm quyền.", "politics"),
    ("C2", "die Zäsur", "/diː tsɛˈzuːɐ̯/", "noun", "bước ngoặt lịch sử, dấu mốc phân kỳ", "Die Einführung offener Bildungsstandards bildete eine spürbare Zäsur.", "Việc áp dụng chuẩn giáo dục mở đã tạo nên một bước ngoặt rõ rệt.", "history"),
    ("C2", "mithin", "/mɪtˈhɪn/", "adverb", "do đó, vì thế (trang trọng học thuật)", "Die Datenbasis ist unvollständig und mithin nicht belastbar.", "Cơ sở dữ liệu chưa đầy đủ và do đó không đủ độ tin cậy để kết luận.", "academic"),
    ("C2", "wenngleich", "/vɛnˈɡlaɪ̯ç/", "conjunction", "dẫu rằng, mặc dù (văn viết cao cấp)", "Der Ansatz überzeugt, wenngleich seine Skalierung noch erprobt werden muss.", "Cách tiếp cận rất thuyết phục, dẫu rằng khả năng mở rộng vẫn cần kiểm chứng thêm.", "discourse"),
    ("C2", "ins Feld führen", "/ɪns fɛlt ˈfyːʁən/", "idiom", "đưa ra (luận cứ/bằng chứng) để bảo vệ quan điểm", "Gegen das Vorhaben wurden vor allem fiskalische Bedenken ins Feld geführt.", "Chủ yếu những quan ngại về ngân sách đã được đưa ra để phản biện dự án.", "rhetoric"),
]
