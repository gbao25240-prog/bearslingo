"""Group 8: German CEFR (A1-C2 / Goethe-Zertifikat) Core Curriculum Expansion."""

from __future__ import annotations

from app.services.curriculum_packs.part16_groups.helpers import (
    fill,
    grammar,
    lesson,
    mcq,
    order_ex,
    tf,
    vocab,
)

GROUP8_DE_CEFR: dict[str, dict] = {
    "de-a1-goethe-starter": {
        "modules": [
            {
                "title": "Chương 2: Cách Đối (Akkusativ), Mạo từ & Động từ Khuyết thiếu (German A1)",
                "description": "Phân biệt 3 giống danh từ (der/die/das), biến đổi giống đực ở Akkusativ (der→den, ein→einen) và khung câu Satzklammer với können/möchten.",
                "objectives": ["Chia đúng mạo từ Akkusativ (chỉ giống đực đổi der→den, ein→einen)", "Đặt động từ nguyên mẫu ở cuối câu với động từ khuyết thiếu (Satzklammer)"],
                "units": [
                    {
                        "title": "Unit 2.1: Akkusativ & Khung câu Modalverben",
                        "description": "Hai quy tắc cốt lõi nhất để vượt qua Goethe-Zertifikat A1.",
                        "lessons": [
                            lesson(
                                "de-a1-l01-akkusativ-modalverben",
                                "Cách Đối (Akkusativ: den/einen) & Động từ khuyết thiếu (können / möchten)",
                                "grammar",
                                "Nhận diện tân ngữ trực tiếp ở Akkusativ và tuân thủ quy tắc V2 + nguyên mẫu cuối câu.",
                                {
                                    "vocabulary": [
                                        vocab("der Kaffee", "/deːɐ̯ ˈkafe/", "noun (m)", "cà phê", "Ich trinke einen Kaffee.", "Tôi uống một ly cà phê."),
                                        vocab("möchten", "/ˈmœçtn̩/", "modal verb", "muốn (lịch sự)", "Ich möchte ein Ticket kaufen.", "Tôi muốn mua một chiếc vé."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Akkusativ & Satzklammer (A1)",
                                            "Maskulin (der): der → den, ein → einen, kein → keinen | die, das giữ nguyên | Satzklammer: S + Modal(vị trí 2) + ... + V(cuối câu)",
                                            "Trong tiếng Đức, chỉ giống đực (der) thay đổi hình thái ở Akkusativ; động từ thứ hai luôn bị đẩy về cuối câu.",
                                            ["Ich habe einen Bruder.", "Wir können morgen gut Deutsch lernen."],
                                            ["Sai: Ich möchte kaufen ein Buch → Đúng: Ich möchte ein Buch kaufen."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn mạo từ Akkusativ đúng cho 'der Tisch' (giống đực): 'Wir kaufen ___ Tisch.'", ["ein", "eine", "einen", "einem"], "einen", "'kaufen' đi với Akkusativ; danh từ giống đực 'der Tisch' đổi 'ein' → 'einen'.", "grammar_practice"),
                                    order_ex("Sắp xếp câu theo quy tắc khung câu Satzklammer:", ["kaufen", "Ich", "einen", "möchte", "Kaffee"], ["Ich", "möchte", "einen", "Kaffee", "kaufen"], "Động từ khuyết thiếu 'möchte' ở vị trí 2; động từ nguyên mẫu 'kaufen' đứng cuối câu."),
                                    fill("Er hat ______ (không có) Computer. (der Computer → Akkusativ)", ["keinen"], "Phủ định của 'einen' ở Akkusativ giống đực là 'keinen'.", "k..."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 DE A1] Ich brauche ___ neuen Stift. (der Stift)", ["ein", "einen", "eine", "einem"], "einen", "Động từ 'brauchen' + Akkusativ giống đực → einen."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final German A1] Am Wochenende ___ wir unsere Freunde besuchen.", ["können", "kann", "kannst", "könnt"], "können", "Ngôi 'wir' chia động từ khuyết thiếu 'können' là 'können'."),
        ],
    },
    "de-a2-perfekt-everyday": {
        "modules": [
            {
                "title": "Chương 2: Cách Tặng (Dativ), Giới từ Hai chiều & Perfekt với sein (German A2)",
                "description": "Làm chủ biến đổi Dativ (dem/der/den+n), giới từ Wechselpräpositionen (in/auf/an: Wo→Dativ, Wohin→Akkusativ) và Perfekt với sein.",
                "objectives": ["Phân biệt Wo (tĩnh → Dativ) và Wohin (di chuyển → Akkusativ)", "Chọn đúng trợ động từ sein cho động từ di chuyển ở Perfekt"],
                "units": [
                    {
                        "title": "Unit 2.1: Dativ & Wechselpräpositionen (A2)",
                        "description": "Điểm ngữ pháp quan trọng nhất của Goethe-Zertifikat A2.",
                        "lessons": [
                            lesson(
                                "de-a2-l01-dativ-wechselpraepositionen",
                                "Giới từ hai chiều (Wo + Dativ vs Wohin + Akkusativ) & Perfekt với sein",
                                "grammar",
                                "Chọn đúng cách sau in, auf, an, unter tùy theo trạng thái tĩnh hay có sự dịch chuyển.",
                                {
                                    "vocabulary": [
                                        vocab("fahren (ist gefahren)", "/ˈfaːʁən/", "verb", "đi (bằng phương tiện)", "Wir sind gestern nach München gefahren.", "Hôm qua chúng tôi đã đi Munich."),
                                        vocab("legen / liegen", "/ˈleːɡn̩/ /ˈliːɡn̩/", "verb", "đặt xuống (Wohin) / nằm sẵn (Wo)", "Das Buch liegt auf dem Tisch.", "Cuốn sách nằm trên bàn."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Wechselpräpositionen (Wo vs Wohin)",
                                            "Wo? (Ở đâu - tĩnh) → Dativ (dem/der/dem/den+n) | Wohin? (Đi đâu - động) → Akkusativ (den/die/das/die)",
                                            "Ví dụ: Ich bin in der Schule (Dativ - ở trường) vs Ich gehe in die Schule (Akkusativ - đi tới trường).",
                                            ["Die Lampe steht auf dem Schreibtisch.", "Ich stelle die Lampe auf den Schreibtisch."],
                                            ["Sai: Ich bin in die Stadt (ý đang ở) → Đúng: Ich bin in der Stadt."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Trả lời câu hỏi 'Wo ist das Handy?' (der Tisch): 'Das Handy liegt auf ___ Tisch.'", ["den", "dem", "der", "das"], "dem", "Hỏi vị trí tĩnh (Wo? + liegen) dùng Dativ: der Tisch → dem Tisch.", "grammar_practice"),
                                    mcq("Chọn trợ động từ Perfekt đúng cho 'fliegen' (bay): 'Letztes Jahr ___ wir nach Berlin geflogen.'", ["haben", "sind", "waren", "wurden"], "sind", "Động từ di chuyển chuyển đổi vị trí (fliegen, fahren, gehen) chia Perfekt với 'sein' → wir sind geflogen.", "grammar_practice"),
                                    fill("Ich gehe heute Abend in ______ Kino. (das Kino, Wohin → Akkusativ)", ["das", "ins"], "Wohin + das Kino ở Akkusativ giữ nguyên 'das' (hoặc rút gọn 'ins').", "das"),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 DE A2] Gestern ___ Anna sehr früh aufgestanden.", ["hat", "ist", "war", "wird"], "ist", "'aufstehen' (thức dậy - chuyển trạng thái) chia Perfekt với 'sein' → ist aufgestanden."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final German A2] Ich lege den Schlüssel auf ___ Tisch. (Wohin? – der Tisch)", ["dem", "den", "der", "des"], "den", "Động từ 'legen' chỉ hành động đặt tới vị trí (Wohin?) nên dùng Akkusativ: der → den."),
        ],
    },
    "de-b1-nebensaetze": {
        "modules": [
            {
                "title": "Chương 2: Mệnh đề Phụ (weil, obwohl, dass) & Câu Điều kiện Konjunktiv II (German B1)",
                "description": "Làm chủ quy tắc động từ chia đẩy về cuối mệnh đề phụ (Verbletztstellung) và lời khuyên/giả định với würde/hätte/wäre.",
                "objectives": ["Đặt đúng vị trí động từ chia ở cuối mệnh đề phụ sau weil, obwohl, wenn, dass", "Dùng Konjunktiv II lịch sự và giả định bậc Goethe B1"],
                "units": [
                    {
                        "title": "Unit 2.1: Verbletztstellung & Konjunktiv II cơ bản",
                        "description": "Xương sống viết thư và thảo luận Goethe-Zertifikat B1.",
                        "lessons": [
                            lesson(
                                "de-b1-l01-obwohl-weil-konjunktiv2",
                                "Mệnh đề phụ obwohl / weil & Giả định Konjunktiv II (hätte / wäre / würde)",
                                "grammar",
                                "Xây dựng câu phức chuẩn trật tự từ tiếng Đức và diễn đạt điều kiện giả định lịch sự.",
                                {
                                    "vocabulary": [
                                        vocab("obwohl", "/ɔpˈvoːl/", "conjunction", "mặc dù (+ động từ cuối câu)", "Er geht joggen, obwohl es regnet.", "Anh ấy đi chạy bộ mặc dù trời đang mưa."),
                                        vocab("trotzdem", "/ˈtʁɔtsdeːm/", "adverb", "tuy nhiên (động từ vị trí 2)", "Es regnet; trotzdem geht er joggen.", "Trời mưa; tuy nhiên anh ấy vẫn đi chạy bộ."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Obwohl (cuối câu) vs Trotzdem (vị trí 2)",
                                            "obwohl + S + ... + V(cuối) | trotzdem + V(vị trí 2) + S + ...",
                                            "Đây là cặp bẫy phổ biến nhất ở B1: 'obwohl' là liên từ phụ thuộc (đẩy V về cuối), còn 'trotzdem' là trạng từ nối (giữ V ở vị trí 2).",
                                            ["Obwohl ich müde bin, lerne ich weiter.", "Wenn ich mehr Zeit hätte, würde ich öfter reisen."],
                                            ["Sai: Obwohl ich bin müde... → Đúng: Obwohl ich müde bin..."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu có trật tự động từ đúng với 'obwohl':", ["Ich komme zur Party, obwohl ich habe wenig Zeit.", "Ich komme zur Party, obwohl ich wenig Zeit habe.", "Ich komme zur Party, obwohl habe ich wenig Zeit.", "Obwohl ich habe wenig Zeit, komme ich."], "Ich komme zur Party, obwohl ich wenig Zeit habe.", "Sau liên từ phụ thuộc 'obwohl', động từ chia 'habe' bắt buộc đứng ở cuối mệnh đề.", "grammar_practice"),
                                    mcq("Hoàn thành câu giả định Konjunktiv II: 'Wenn ich ein Auto ___, ___ ich ans Meer fahren.'", ["habe / werde", "hätte / würde", "hatte / wollte", "hätte / werde"], "hätte / würde", "Konjunktiv II của haben là 'hätte', kết hợp 'würde + Infinitiv'.", "grammar_practice"),
                                    fill("Es ist kalt; ______ (tuy nhiên) gehen wir spazieren.", ["trotzdem"], "'trotzdem' đứng đầu mệnh đề chính và kéo theo động từ 'gehen' ở vị trí 2.", "trotz..."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 DE B1] Sie lernt intensiv Deutsch, ___ sie in Hamburg studieren möchte.", ["weil", "denn", "aber", "trotzdem"], "weil", "Động từ chia 'möchte' đứng ở cuối câu nên liên từ phải là liên từ phụ thuộc 'weil' (chứ không phải 'denn')."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final German B1] Wenn ich an deiner Stelle ___, würde ich das Angebot annehmen.", ["bin", "war", "wäre", "werde"], "wäre", "Mẫu khuyên kinh điển Konjunktiv II: 'Wenn ich an deiner Stelle wäre,...'."),
        ],
    },
    "de-b2-passiv-konjunktiv": {
        "modules": [
            {
                "title": "Chương 2: Vorgangspassiv vs Zustandspassiv & Giới từ Genitiv (German B2)",
                "description": "Phân biệt bị động hành động (werden + Partizip II) với bị động trạng thái (sein + Partizip II) và dùng giới từ Genitiv (trotz, wegen, während).",
                "objectives": ["Chọn đúng werden vs sein trong câu bị động báo chí B2", "Dùng chính xác mạo từ Genitiv (des/der) sau trotz, wegen, während"],
                "units": [
                    {
                        "title": "Unit 2.1: Hai loại Bị động & Giới từ Genitiv (B2)",
                        "description": "Cấu trúc cốt lõi cho bài đọc và viết lập luận Goethe-Zertifikat B2.",
                        "lessons": [
                            lesson(
                                "de-b2-l01-passiv-genitiv-prepositions",
                                "Vorgangspassiv (werden) vs Zustandspassiv (sein) & Giới từ Genitiv",
                                "grammar",
                                "Diễn đạt quy trình (đang được làm) khác với trạng thái kết quả (đã mở/đóng) và chia chuẩn Genitiv.",
                                {
                                    "vocabulary": [
                                        vocab("trotz", "/tʁɔts/", "preposition (+ Genitiv)", "bất chấp, mặc dù", "Trotz des starken Regens fand das Konzert statt.", "Bất chấp mưa to, buổi hòa nhạc vẫn diễn ra."),
                                        vocab("während", "/ˈvɛːʁənt/", "preposition (+ Genitiv)", "trong suốt", "Während der Konferenz wurden drei Reformen diskutiert.", "Trong suốt hội nghị, ba cải cách đã được thảo luận."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Vorgangspassiv vs Zustandspassiv",
                                            "Hành động: werden + Partizip II (Die Tür wird um 8 Uhr geöffnet) | Trạng thái: sein + Partizip II (Die Tür ist geöffnet)",
                                            "Genitiv số ít giống đực/trung: des + N-(e)s (des Projekts, des Wetters); giống cái/số nhiều: der.",
                                            ["Das Museum wird gerade renoviert.", "Ab Montag ist das Museum wieder geöffnet."],
                                            ["Sai: Trotz dem Regen (văn viết B2 ưu tiên Genitiv) → Chuẩn B2: Trotz des Regens."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu dùng đúng Genitiv chuẩn văn viết B2 với 'trotz' (das Wetter):", ["Trotz das schlechte Wetter...", "Trotz des schlechten Wetters...", "Trotz dem schlechten Wetter...", "Trotz der schlechten Wetter..."], "Trotz des schlechten Wetters...", "'trotz' + Genitiv giống trung 'das Wetter' → des schlechten Wetters.", "grammar_practice"),
                                    mcq("Để nói 'Cửa hàng đang được dọn dẹp ngay lúc này' (quá trình hành động), chọn:", ["Das Geschäft ist gerade aufgeräumt.", "Das Geschäft wird gerade aufgeräumt.", "Das Geschäft hat gerade aufgeräumt.", "Das Geschäft wurde morgen aufgeräumt."], "Das Geschäft wird gerade aufgeräumt.", "Nhấn mạnh hành động đang diễn ra ('gerade') dùng Vorgangspassiv: wird + Partizip II.", "grammar_practice"),
                                    fill("______ (Trong suốt) des Studiums arbeitete sie in einem Labor.", ["Während", "während"], "Giới từ + Genitiv chỉ khoảng thời gian là 'Während'.", "Wäh..."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 DE B2] Wegen ___ Verspätung verpassten wir den Anschlusszug. (die Verspätung)", ["dem", "des", "der", "den"], "der", "'wegen' + Genitiv giống cái 'die Verspätung' → der Verspätung."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final German B2] Die neue Regelung ___ nächste Woche im Parlament beschlossen.", ["ist", "wird", "hat", "sei"], "wird", "Vorgangspassiv (quy trình sẽ được thông qua) dùng 'wird + Partizip II'."),
        ],
    },
    "de-c1-nominalisierung": {
        "modules": [
            {
                "title": "Chương 2: Định ngữ Phân từ Mở rộng (Partizipialattribute) & Nominalstil (German C1)",
                "description": "Đọc hiểu và rút gọn mệnh đề quan hệ thành định ngữ phân từ trước danh từ — đặc sản ngữ pháp học thuật Goethe C1.",
                "objectives": ["Chuyển đổi mượt mà giữa mệnh đề quan hệ (Verbalstil) và định ngữ phân từ (Partizip I / II)", "Kiểm soát danh từ hóa trong báo cáo khoa học tiếng Đức C1"],
                "units": [
                    {
                        "title": "Unit 2.1: Partizip I vs Partizip II làm Định ngữ C1",
                        "description": "Tăng mật độ thông tin trong văn bản chuyên ngành và học thuật.",
                        "lessons": [
                            lesson(
                                "de-c1-l01-partizipialattribute-nominalstil",
                                "Định ngữ Phân từ Mở rộng (Partizip I chủ động vs Partizip II bị động)",
                                "reading",
                                "Phân biệt chuẩn xác Partizip I (đang diễn ra, chủ động) với Partizip II (hoàn tất, bị động) đứng trước danh từ.",
                                {
                                    "vocabulary": [
                                        vocab("die steigenden Kosten", "/diː ˈʃtaɪ̯ɡn̩dən ˈkɔstn̩/", "noun phrase", "các chi phí đang tăng", "Die rasch steigenden Energiekosten belasten Betriebe.", "Chi phí năng lượng tăng nhanh gây gánh nặng cho doanh nghiệp."),
                                        vocab("das veröffentlichte Gutachten", "/fɛɐ̯ˈʔœfn̩tlɪçtə/", "noun phrase", "bản giám định đã được công bố", "Das gestern veröffentlichte Gutachten löste Debatten aus.", "Bản giám định được công bố hôm qua đã châm ngòi tranh luận."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Partizipialattribute (C1)",
                                            "Chủ động / đồng thời → Partizip I (Infinitiv + d + đuôi tính từ) | Bị động / hoàn tất → Partizip II + đuôi tính từ",
                                            "Mệnh đề 'die Studie, die letzte Woche durchgeführt wurde' rút gọn thành 'die letzte Woche durchgeführte Studie'.",
                                            ["Der weltweit wachsende Bedarf an Fachkräften...", "Die von der Kommission vorgeschlagenen Maßnahmen..."],
                                            ["Sai: die gestern veröffentlichende Studie (nghĩa bị động không dùng Partizip I) → Đúng: die gestern veröffentlichte Studie."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Rút gọn mệnh đề bị động 'die Maßnahmen, die vom Rat beschlossen wurden' thành định ngữ phân từ:", ["die vom Rat beschließenden Maßnahmen", "die vom Rat beschlossenen Maßnahmen", "die vom Rat beschließen Maßnahmen", "die vom Rat zu beschließende Maßnahmen"], "die vom Rat beschlossenen Maßnahmen", "Nghĩa bị động hoàn tất dùng Partizip II ('beschlossen') + đuôi tính từ số nhiều '-en'.", "grammar_practice"),
                                    mcq("Chọn Partizip đúng cho nghĩa chủ động đồng thời ('những người tham gia đang chờ đợi'): 'die ___ Teilnehmer'", ["gewarteten", "wartenden", "zu wartenden", "wartete"], "wartenden", "Hành động chủ động đang diễn ra dùng Partizip I: warten + d + en → wartenden.", "grammar_practice"),
                                    tf("Đúng hay Sai: Cấu trúc 'die noch zu prüfenden Unterlagen' (Gerundiv: zu + Partizip I) mang nghĩa bị động cần phải làm ('các hồ sơ vẫn cần phải được kiểm tra').", "Gerundiv = zu + Partizip I.", True, "Đúng — đây là điểm ngữ pháp C1 cực kỳ quan trọng trong tiếng Đức."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 DE C1] Die im Bericht ___ Zahlen müssen erneut überprüft werden. (nennen)", ["nennenden", "genannten", "zu nennende", "nannten"], "genannten", "Nghĩa bị động ('các con số được nêu trong báo cáo') → Partizip II 'genannten'."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final German C1] ___ der steigenden Nachfrage wurde die Produktion ausgeweitet.", ["Aufgrund", "Obwohl", "Damit", "Indem"], "Aufgrund", "Giới từ + Genitiv ('Do nhu cầu đang tăng') chuẩn Nominalstil C1: Aufgrund."),
        ],
    },
    "de-c2-konjunktiv1-rhetoric": {
        "modules": [
            {
                "title": "Chương 2: Tường thuật Báo chí (Konjunktiv I) & Sắc thái Modalpartikeln (German C2)",
                "description": "Làm chủ tường thuật khách quan Konjunktiv I trong báo chí/học thuật Đức (sei, habe, könne) và thay thế bằng Konjunktiv II khi trùng Indikativ.",
                "objectives": ["Chia chuẩn Konjunktiv I và áp dụng quy tắc Ersatzform (Konjunktiv II) khi Konjunktiv I trùng Indikativ", "Phân tích sắc thái lập trường trong xã luận tiếng Đức C2"],
                "units": [
                    {
                        "title": "Unit 2.1: Konjunktiv I & Ersatzregel (Goethe C2)",
                        "description": "Chuẩn mực báo chí nghiêm túc và trích dẫn học thuật bậc C2.",
                        "lessons": [
                            lesson(
                                "de-c2-l01-konjunktiv1-ersatzregel",
                                "Konjunktiv I trong Tường thuật Khách quan & Quy tắc Thay thế (Ersatzregel)",
                                "reading",
                                "Phân biệt nguồn tin trung lập (Konjunktiv I) với sự nghi ngờ và áp dụng Ersatzregel khi ngôi số nhiều trùng Indikativ.",
                                {
                                    "vocabulary": [
                                        vocab("laut Angaben", "/laʊ̯t ˈanɡaːbn̩/", "phrase", "theo thông tin/số liệu của", "Laut Angaben der Behörde sei die Lage stabil.", "Theo thông tin từ cơ quan chức năng, tình hình đang ổn định."),
                                        vocab("betonen", "/bəˈtoːnən/", "verb", "nhấn mạnh", "Die Sprecherin betonte, man habe alle Risiken geprüft.", "Người phát ngôn nhấn mạnh rằng họ đã kiểm tra mọi rủi ro."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Konjunktiv I & Quy tắc Ersatzregel (C2)",
                                            "Ngôi 3 số ít: sein → sei, haben → habe, können → könne, kommen → komme | Nếu trùng Indikativ (như ngôi 'sie' số nhiều: kommen = kommen) → đổi sang Konjunktiv II (kämen / hätten / wären)",
                                            "Giúp người đọc nhận biết ngay đây là lời tường thuật khách quan, tác giả không tự xác nhận đúng/sai.",
                                            ["Der Minister erklärte, das Gesetz trete im Mai in Kraft.", "Die Kritiker meinten, die Reformen gingen nicht weit genug. (Ersatzform cho 'gehen')"],
                                            ["Sai: Sie sagten, sie haben keine Zeit (trùng Indikativ) → Chuẩn C2: Sie sagten, sie hätten keine Zeit."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu tường thuật báo chí chuẩn C2 cho 'Die Sprecherin: Es gibt noch offene Fragen':", ["Die Sprecherin sagte, es gibt noch offene Fragen.", "Die Sprecherin sagte, es gebe noch offene Fragen.", "Die Sprecherin sagte, es gab noch offene Fragen.", "Die Sprecherin sagte, es gegeben noch offene Fragen."], "Die Sprecherin sagte, es gebe noch offene Fragen.", "Konjunktiv I ngôi 3 số ít của 'geben' là 'gebe' (tách bạch rõ với Indikativ 'gibt').", "grammar_practice"),
                                    mcq("Áp dụng Ersatzregel khi chủ ngữ số nhiều 'die Experten' tường thuật 'Wir haben neue Belege':", ["Die Experten erklärten, sie haben neue Belege.", "Die Experten erklärten, sie hätten neue Belege.", "Die Experten erklärten, sie habe neue Belege.", "Die Experten erklärten, sie gehabt neue Belege."], "Die Experten erklärten, sie hätten neue Belege.", "Vì 'sie haben' trùng Indikativ nên quy tắc C2 chuyển sang Konjunktiv II → 'sie hätten'.", "grammar_practice"),
                                    tf("Đúng hay Sai: Động từ 'sein' ở Konjunktiv I có dạng rõ ràng ở cả số ít ('er sei') và số nhiều ('sie seien') nên không cần đổi sang 'wären'.", "er sei / sie seien.", True, "Đúng — 'seien' khác với Indikativ 'sind', nên giữ nguyên Konjunktiv I."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 DE C2] Der Bericht hält fest, die Umsetzung ___ bislang planmäßig verlaufen.", ["ist", "sei", "wäre", "war"], "sei", "Tường thuật khách quan chuẩn C2 với 'sein' ở ngôi 3 số ít dùng Konjunktiv I: 'sei'."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final German C2] Die Forscher betonten, die bisherigen Daten ___ keine endgültige Aussage zu. (zulassen – Ersatzregel)", ["lassen", "ließen", "lasse", "gelassen"], "ließen", "Ngôi số nhiều 'lassen' trùng Indikativ nên áp dụng Ersatzregel sang Konjunktiv II → 'ließen'."),
        ],
    },
}
