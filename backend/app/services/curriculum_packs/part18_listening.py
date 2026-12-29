"""Part 18: Multilingual Listening Practice & Assessment Pack across all 7 BEARLINGO languages.

Audio pipeline honesty:
- Uses browser Web Speech TTS (`audio_source: "web_speech_tts"`) with explicit BCP-47 locale & adjustable speeds.
- Never fabricates audio URLs and never claims studio native-speaker recordings.
"""

from __future__ import annotations

from app.services.curriculum_packs.part16_groups.helpers import fill, lesson, mcq, tf, vocab


def _listening_block(audio_text: str, script: list[str], lang_bcp47: str, notes: str) -> dict:
    return {
        "audio_text": audio_text,
        "script": script,
        "audio_source": "web_speech_tts",
        "lang_bcp47": lang_bcp47,
        "recommended_rates": [0.75, 0.9, 1.0],
        "speaker_notes": notes,
    }


PART18_LISTENING_EXPANSION: dict[str, dict] = {
    "en-b1-work-opinions": {
        "modules": [
            {
                "title": "Chương 5: Luyện Nghe Công sở & Thông báo Thực tế (Listening B1)",
                "description": "Rèn kỹ năng nghe hiểu hội thoại dự án, chi tiết thời gian và mục đích trao đổi ở bậc B1.",
                "objectives": ["Nghe nắm ý chính và chi tiết cuộc họp công sở", "Trả lời câu hỏi trắc nghiệm, Đúng/Sai và điền từ từ bài nghe"],
                "units": [
                    {
                        "title": "Unit 5.1: Nghe hiểu Hội thoại & Lịch trình Công việc",
                        "description": "Thực hành nghe hiểu có điều chỉnh tốc độ TTS và kiểm tra chi tiết.",
                        "lessons": [
                            lesson(
                                "en-b1-p18-listening-office-schedule",
                                "Nghe hiểu B1: Đổi lịch họp & Ưu tiên dự án",
                                "listening",
                                "Nghe hiểu hội thoại công sở về việc dời lịch họp, xác định mốc giờ mới và lý do.",
                                {
                                    "listening": _listening_block(
                                        "Manager: Hi Minh, could we move tomorrow's design review from 10 a.m. to 2:30 p.m.? The client just asked for updated budget slides. Minh: Sure, 2:30 works for me. Should I also invite Lan from QA? Manager: Yes, please! Ask her to bring the mobile test report.",
                                        [
                                            "Manager: Hi Minh, could we move tomorrow's design review from 10 a.m. to 2:30 p.m.? The client just asked for updated budget slides.",
                                            "Minh: Sure, 2:30 works for me. Should I also invite Lan from QA?",
                                            "Manager: Yes, please! Ask her to bring the mobile test report.",
                                        ],
                                        "en-US",
                                        "Phát âm bằng Web Speech TTS (en-US). Có thể chọn tốc độ 0.75x khi nghe lần đầu.",
                                    ),
                                    "vocabulary": [
                                        vocab("design review", "/dɪˈzaɪn rɪˈvjuː/", "noun", "buổi duyệt thiết kế", "We moved the design review to 2:30 p.m.", "Chúng tôi đã dời buổi duyệt thiết kế sang 14:30."),
                                        vocab("budget slides", "/ˈbʌdʒɪt slaɪdz/", "noun", "slide ngân sách", "The client asked for updated budget slides.", "Khách hàng yêu cầu bản slide ngân sách cập nhật."),
                                    ],
                                },
                                [
                                    mcq("[Listening EN B1] Cuộc họp duyệt thiết kế ngày mai được dời sang mấy giờ?", ["10:00 a.m.", "12:30 p.m.", "2:30 p.m.", "4:00 p.m."], "2:30 p.m.", "Quản lý hỏi: 'could we move tomorrow's design review from 10 a.m. to 2:30 p.m.?'", "listening_comprehension"),
                                    mcq("[Listening EN B1] Vì sao quản lý muốn dời cuộc họp?", ["Minh is sick", "The client asked for updated budget slides", "Lan is on vacation", "The meeting room is closed"], "The client asked for updated budget slides", "Lý do nêu trực tiếp: 'The client just asked for updated budget slides.'", "listening_comprehension"),
                                    tf("[Listening EN B1] Đúng hay Sai: Quản lý nhờ Lan mang theo báo cáo kiểm thử trên di động (mobile test report).", "Lan should bring the mobile test report.", True, "Đúng — 'Ask her to bring the mobile test report.'"),
                                ],
                            ),
                        ],
                    },
                ],
            }
        ]
    },
    "zh-hsk2-daily-comparison": {
        "modules": [
            {
                "title": "Chương 3: Luyện Nghe Hội thoại Đời sống (Listening HSK 2)",
                "description": "Nghe hiểu hội thoại đặt món, mua sắm và hỏi giờ ở tốc độ chậm rõ chuẩn HSK 2.0.",
                "objectives": ["Nghe nhận diện món ăn, số lượng và giá tiền bằng tiếng Trung", "Trả lời câu hỏi nghe hiểu chi tiết"],
                "units": [
                    {
                        "title": "Unit 3.1: Nghe hiểu Quán ăn & Mua sắm HSK 2",
                        "description": "Luyện nghe hội thoại thực tế với giọng đọc TTS tiếng Trung phổ thông (zh-CN).",
                        "lessons": [
                            lesson(
                                "zh-hsk2-p18-listening-restaurant",
                                "Nghe hiểu HSK 2: Đặt món tại nhà hàng (点菜)",
                                "listening",
                                "Nghe hiểu hội thoại gọi món, yêu cầu không cay và tổng số tiền thanh toán.",
                                {
                                    "listening": _listening_block(
                                        "服务员：欢迎光临！请问您点什么菜？顾客：我要一碗牛肉面和一盘炒青菜。面条不要放辣，谢谢。服务员：好的，还需要饮料吗？顾客：来一杯热茶吧。一共多少钱？服务员：一共四十五块。",
                                        [
                                            "服务员：欢迎光临！请问您点什么菜？",
                                            "顾客：我要一碗牛肉面和一盘炒青菜。面条不要放辣，谢谢。",
                                            "服务员：好的，还需要饮料吗？",
                                            "顾客：来一杯热茶吧。一共多少钱？",
                                            "服务员：一共四十五块。",
                                        ],
                                        "zh-CN",
                                        "Phát âm bằng Web Speech TTS (zh-CN). Thử nghe không nhìn phụ đề trước khi đối chiếu.",
                                    ),
                                    "vocabulary": [
                                        vocab("牛肉面", "niúròumiàn", "noun", "mì thịt bò", "我要一碗牛肉面。", "Tôi gọi một bát mì thịt bò."),
                                        vocab("不要放辣", "bú yào fàng là", "phrase", "đừng cho cay", "面条不要放辣，谢谢。", "Mì đừng cho cay nhé, cảm ơn."),
                                    ],
                                },
                                [
                                    mcq("[Listening HSK 2] Khách hàng yêu cầu điều gì với bát mì thịt bò?", ["Thêm nhiều ớt", "Không cho cay", "Đổi sang cơm", "Mang về nhà"], "Không cho cay", "Khách nói rõ: '面条不要放辣' (Mì đừng cho cay).", "listening_comprehension"),
                                    mcq("[Listening HSK 2] Khách hàng gọi loại đồ uống nào?", ["Cà phê đá", "Nước cam", "Một tách trà nóng", "Không gọi đồ uống"], "Một tách trà nóng", "Khách nói: '来一杯热茶吧' (Cho một tách trà nóng).", "listening_comprehension"),
                                    fill("[Listening HSK 2] Tổng hóa đơn là bao nhiêu tệ? (nhập số, ví dụ 45)", ["45", "四十五"], "Nhân viên báo: '一共四十五块' (Tổng cộng 45 tệ).", "45"),
                                ],
                            ),
                        ],
                    },
                ],
            }
        ]
    },
    "ja-n4-te-form-daily": {
        "modules": [
            {
                "title": "Chương 3: Luyện Nghe Thông báo Nhà ga & Hẹn gặp (Listening JLPT N4)",
                "description": "Nghe hiểu thông báo sân ga, giờ tàu và hội thoại hẹn gặp bạn bè bậc JLPT N4.",
                "objectives": ["Nghe bắt được số sân ga, điểm đến và thời gian khởi hành", "Phân biệt chi tiết Đúng/Sai trong thông báo tiếng Nhật"],
                "units": [
                    {
                        "title": "Unit 3.1: Thông báo Tàu điện & Lịch hẹn N4",
                        "description": "Nghe hiểu tình huống di chuyển phổ biến tại Nhật Bản.",
                        "lessons": [
                            lesson(
                                "ja-n4-p18-listening-station",
                                "Nghe hiểu N4: Thông báo Sân ga & Chuyến tàu đi Kyoto",
                                "listening",
                                "Nghe hiểu thông báo tàu điện tại nhà ga (sân ga, giờ khởi hành, tàu nhanh hay tàu thường).",
                                {
                                    "listening": _listening_block(
                                        "まもなく二番線に、九時十五分発、京都行きの急行電車がまいります。危ないですから、黄色い線の内側にお下がりください。なお、この電車は次の駅には止まりません。",
                                        [
                                            "まもなく二番線に、九時十五分発、京都行きの急行電車がまいります。",
                                            "危ないですから、黄色い線の内側にお下がりください。",
                                            "なお、この電車は次の駅には止まりません。",
                                        ],
                                        "ja-JP",
                                        "Phát âm bằng Web Speech TTS (ja-JP). Chú ý các mốc số 二番線 (sân ga 2) và 九時十五分 (9:15).",
                                    ),
                                    "vocabulary": [
                                        vocab("急行電車", "きゅうこうでんしゃ (kyūkō densha)", "noun", "tàu tốc hành (express)", "京都行きの急行電車に乗ります。", "Tôi đi chuyến tàu tốc hành hướng Kyoto."),
                                        vocab("番線", "ばんせん (bansen)", "counter", "sân ga số...", "二番線から電車が出ます。", "Tàu khởi hành từ sân ga số 2."),
                                    ],
                                },
                                [
                                    mcq("[Listening JLPT N4] Chuyến tàu đi Kyoto sẽ đến sân ga số mấy?", ["Sân ga số 1", "Sân ga số 2", "Sân ga số 3", "Sân ga số 9"], "Sân ga số 2", "Thông báo nói: 'まもなく二番線に...' (Sắp vào sân ga số 2).", "listening_comprehension"),
                                    mcq("[Listening JLPT N4] Chuyến tàu khởi hành lúc mấy giờ?", ["9:05", "9:15", "9:50", "2:15"], "9:15", "Thông báo nêu: '九時十五分発' (Khởi hành lúc 9 giờ 15 phút).", "listening_comprehension"),
                                    tf("[Listening JLPT N4] Đúng hay Sai: Chuyến tàu này SẼ dừng ở nhà ga tiếp theo.", "この電車は次の駅に止まります。", False, "Sai — thông báo nhắc rõ: 'この電車は次の駅には止まりません' (Tàu này KHÔNG dừng ở ga kế tiếp)."),
                                ],
                            ),
                        ],
                    },
                ],
            }
        ]
    },
    "ko-topik2-past-reasons": {
        "modules": [
            {
                "title": "Chương 3: Luyện Nghe Hội thoại Hẹn gặp & Thời tiết (Listening TOPIK 2)",
                "description": "Nghe hiểu hội thoại rủ rê, đổi giờ hẹn và lý do bằng tiếng Hàn lịch sự (-아요/어요).",
                "objectives": ["Nghe hiểu địa điểm, giờ hẹn và lý do thay đổi kế hoạch", "Làm quen dạng câu hỏi nghe chi tiết TOPIK I"],
                "units": [
                    {
                        "title": "Unit 3.1: Nghe hiểu Cuộc gọi Đổi lịch hẹn TOPIK 2",
                        "description": "Tình huống nghe quen thuộc nhất trong đề TOPIK I Cấp 2.",
                        "lessons": [
                            lesson(
                                "ko-topik2-p18-listening-appointment",
                                "Nghe hiểu TOPIK 2: Đổi giờ gặp mặt vì tắc đường",
                                "listening",
                                "Nghe hiểu cuộc gọi điện thoại báo trễ hẹn, giờ gặp mới và địa điểm chờ.",
                                {
                                    "listening": _listening_block(
                                        "민수: 여보세요, 수지 씨? 지금 길이 많이 막혀서 조금 늦을 것 같아요. 수지: 괜찮아요. 몇 시쯤 도착할 수 있어요? 민수: 원래 세 시 약속이었는데 세 시 반에 도착할게요. 수지: 알겠어요. 그럼 서점 옆 카페에서 먼저 커피를 마시면서 기다릴게요.",
                                        [
                                            "민수: 여보세요, 수지 씨? 지금 길이 많이 막혀서 조금 늦을 것 같아요.",
                                            "수지: 괜찮아요. 몇 시쯤 도착할 수 있어요?",
                                            "민수: 원래 세 시 약속이었는데 세 시 반에 도착할게요.",
                                            "수지: 알겠어요. 그럼 서점 옆 카페에서 먼저 커피를 마시면서 기다릴게요.",
                                        ],
                                        "ko-KR",
                                        "Phát âm bằng Web Speech TTS (ko-KR). Chú ý mốc giờ 세 시 (3:00) vs 세 시 반 (3:30).",
                                    ),
                                    "vocabulary": [
                                        vocab("길이 막히다", "giri makhida", "verb phrase", "bị tắc đường", "퇴근 시간이라서 길이 많이 막혀요.", "Vì giờ tan tầm nên đường tắc lắm."),
                                        vocab("서점", "seojeom", "noun", "hiệu sách", "서점 옆 카페에서 만나요.", "Gặp nhau ở quán cà phê cạnh hiệu sách nhé."),
                                    ],
                                },
                                [
                                    mcq("[Listening TOPIK 2] Vì sao Minsu sẽ đến muộn?", ["Bị ốm", "Trời mưa to", "Đường đang rất tắc", "Quên ví ở nhà"], "Đường đang rất tắc", "Minsu nói: '지금 길이 많이 막혀서 조금 늦을 것 같아요.'", "listening_comprehension"),
                                    mcq("[Listening TOPIK 2] Suji sẽ chờ Minsu ở đâu?", ["Trong hiệu sách", "Tại quán cà phê cạnh hiệu sách", "Ở trạm tàu điện ngầm", "Ở nhà Minsu"], "Tại quán cà phê cạnh hiệu sách", "Suji nói: '서점 옆 카페에서 먼저 커피를 마시면서 기다릴게요.'", "listening_comprehension"),
                                    tf("[Listening TOPIK 2] Đúng hay Sai: Minsu hẹn sẽ tới nơi lúc 3 giờ 30 phút (세 시 반).", "민수 씨는 세 시 반에 도착할 거예요.", True, "Đúng — '원래 세 시 약속이었는데 세 시 반에 도착할게요.'"),
                                ],
                            ),
                        ],
                    },
                ],
            }
        ]
    },
    "fr-a2-passe-compose": {
        "modules": [
            {
                "title": "Chương 3: Luyện Nghe Nhà ga & Đời sống Pháp (Listening French A2)",
                "description": "Nghe hiểu thông báo tàu TGV và hội thoại mua vé chuẩn DELF A2.",
                "objectives": ["Nghe bắt được số hiệu tàu, sân ga (voie) và thời gian trễ", "Hiểu hướng dẫn hành khách tiếng Pháp A2"],
                "units": [
                    {
                        "title": "Unit 3.1: Thông báo Tàu TGV (SNCF) bậc A2",
                        "description": "Luyện nghe thông báo công cộng kinh điển của DELF A2.",
                        "lessons": [
                            lesson(
                                "fr-a2-p18-listening-train-station",
                                "Nghe hiểu French A2: Thông báo Tàu TGV đi Lyon",
                                "listening",
                                "Nghe hiểu thông báo giờ khởi hành, thời gian chậm chuyến và số đường ray (voie).",
                                {
                                    "listening": _listening_block(
                                        "Mesdames et messieurs, votre attention s'il vous plaît. Le TGV numéro 6612 à destination de Lyon, prévu à onze heures vingt, aura un retard de quinze minutes. Le départ s'effectuera voie quatre. Merci de votre compréhension.",
                                        [
                                            "Mesdames et messieurs, votre attention s'il vous plaît.",
                                            "Le TGV numéro 6612 à destination de Lyon, prévu à onze heures vingt, aura un retard de quinze minutes.",
                                            "Le départ s'effectuera voie quatre. Merci de votre compréhension.",
                                        ],
                                        "fr-FR",
                                        "Phát âm bằng Web Speech TTS (fr-FR). Chú ý 'un retard de quinze minutes' (trễ 15 phút) và 'voie quatre' (đường ray 4).",
                                    ),
                                    "vocabulary": [
                                        vocab("un retard", "/œ̃ ʁə.taʁ/", "noun", "sự chậm trễ", "Le train a un retard de quinze minutes.", "Chuyến tàu bị trễ 15 phút."),
                                        vocab("la voie", "/la vwa/", "noun", "đường ray / sân ga", "Le départ est voie quatre.", "Khởi hành tại đường ray số 4."),
                                    ],
                                },
                                [
                                    mcq("[Listening FR A2] Chuyến tàu TGV 6612 đi thành phố nào?", ["Paris", "Lyon", "Marseille", "Nice"], "Lyon", "Thông báo: 'à destination de Lyon'.", "listening_comprehension"),
                                    mcq("[Listening FR A2] Chuyến tàu bị trễ bao nhiêu phút?", ["5 phút", "10 phút", "15 phút", "20 phút"], "15 phút", "Thông báo: 'aura un retard de quinze minutes.'", "listening_comprehension"),
                                    fill("[Listening FR A2] Tàu khởi hành ở đường ray (voie) số mấy? (nhập số hoặc chữ tiếng Pháp)", ["4", "quatre"], "Thông báo: 'Le départ s'effectuera voie quatre.'", "4 / quatre"),
                                ],
                            ),
                        ],
                    },
                ],
            }
        ]
    },
    "de-a2-perfekt-everyday": {
        "modules": [
            {
                "title": "Chương 3: Luyện Nghe Hẹn khám bệnh & Tin nhắn thoại (Listening German A2)",
                "description": "Nghe hiểu tin nhắn trả lời tự động và đổi lịch hẹn chuẩn Goethe-Zertifikat A2.",
                "objectives": ["Nghe chính xác thứ, giờ hẹn mới và giấy tờ cần mang theo", "Rèn kỹ năng nghe chi tiết tin nhắn thoại tiếng Đức"],
                "units": [
                    {
                        "title": "Unit 3.1: Tin nhắn thoại Phòng khám (Goethe A2)",
                        "description": "Dạng bài nghe quen thuộc nhất của đề Goethe A2 Teil 1.",
                        "lessons": [
                            lesson(
                                "de-a2-p18-listening-doctor-voicemail",
                                "Nghe hiểu German A2: Tin nhắn thoại đổi lịch khám",
                                "listening",
                                "Nghe hiểu tin nhắn thoại báo đổi giờ khám bệnh và vật dụng cần mang theo.",
                                {
                                    "listening": _listening_block(
                                        "Guten Tag, Herr Nguyen, hier spricht die Praxis Doktor Weber. Leider müssen wir Ihren Termin am Donnerstag um zehn Uhr verschieben. Könnten Sie stattdessen am Freitag um vierzehn Uhr dreißig kommen? Bitte bringen Sie Ihre Gesundheitskarte mit. Vielen Dank!",
                                        [
                                            "Guten Tag, Herr Nguyen, hier spricht die Praxis Doktor Weber.",
                                            "Leider müssen wir Ihren Termin am Donnerstag um zehn Uhr verschieben.",
                                            "Könnten Sie stattdessen am Freitag um vierzehn Uhr dreißig kommen?",
                                            "Bitte bringen Sie Ihre Gesundheitskarte mit. Vielen Dank!",
                                        ],
                                        "de-DE",
                                        "Phát âm bằng Web Speech TTS (de-DE). Chú ý Donnerstag (Thứ Năm) → Freitag (Thứ Sáu), 14:30.",
                                    ),
                                    "vocabulary": [
                                        vocab("verschieben", "/fɛɐ̯ˈʃiːbn̩/", "verb", "dời lịch, hoãn lại", "Wir müssen den Termin verschieben.", "Chúng tôi phải dời cuộc hẹn."),
                                        vocab("die Gesundheitskarte", "/ɡəˈzʊnthaɪ̯tsˌkaʁtə/", "noun", "thẻ bảo hiểm y tế", "Bitte bringen Sie Ihre Gesundheitskarte mit.", "Vui lòng mang theo thẻ bảo hiểm y tế."),
                                    ],
                                },
                                [
                                    mcq("[Listening DE A2] Phòng khám đề xuất đổi lịch hẹn sang ngày nào?", ["Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy"], "Thứ Sáu", "Phòng khám đề xuất: 'am Freitag um vierzehn Uhr dreißig' (Thứ Sáu lúc 14:30).", "listening_comprehension"),
                                    mcq("[Listening DE A2] Bệnh nhân được nhắc mang theo thứ gì?", ["Hộ chiếu", "Thẻ bảo hiểm y tế (Gesundheitskarte)", "Tiền mặt", "Ảnh thẻ"], "Thẻ bảo hiểm y tế (Gesundheitskarte)", "Câu cuối: 'Bitte bringen Sie Ihre Gesundheitskarte mit.'", "listening_comprehension"),
                                    tf("[Listening DE A2] Đúng hay Sai: Lịch hẹn ban đầu là vào 10 giờ sáng Thứ Năm.", "Der ursprüngliche Termin war am Donnerstag um 10 Uhr.", True, "Đúng — 'Ihren Termin am Donnerstag um zehn Uhr verschieben.'"),
                                ],
                            ),
                        ],
                    },
                ],
            }
        ]
    },
    "es-a2-preterito-indefinido": {
        "modules": [
            {
                "title": "Chương 3: Luyện Nghe Du lịch & Khách sạn (Listening Spanish A2)",
                "description": "Nghe hiểu hội thoại nhận phòng khách sạn, giờ ăn sáng và số phòng chuẩn DELE A2.",
                "objectives": ["Nghe chính xác số phòng, giờ ăn sáng và mật khẩu/tiện ích khách sạn", "Trả lời câu hỏi nghe hiểu chi tiết tiếng Tây Ban Nha"],
                "units": [
                    {
                        "title": "Unit 3.1: Nhận phòng Khách sạn tại Madrid (DELE A2)",
                        "description": "Luyện nghe giao tiếp du lịch thực tế với giọng TTS tiếng Tây Ban Nha (es-ES).",
                        "lessons": [
                            lesson(
                                "es-a2-p18-listening-hotel-checkin",
                                "Nghe hiểu Spanish A2: Nhận phòng Khách sạn (Recepción)",
                                "listening",
                                "Nghe hiểu số phòng, vị trí thang máy và khung giờ phục vụ bữa sáng.",
                                {
                                    "listening": _listening_block(
                                        "Recepcionista: ¡Buenas tardes! Bienvenido al Hotel Sol. ¿Tiene reserva? Huésped: Sí, a nombre de Minh Tran, para tres noches. Recepcionista: Perfecto. Su habitación es la trescientos doce, en la tercera planta. El desayuno se sirve de siete a diez de la mañana en el comedor del primer piso.",
                                        [
                                            "Recepcionista: ¡Buenas tardes! Bienvenido al Hotel Sol. ¿Tiene reserva?",
                                            "Huésped: Sí, a nombre de Minh Tran, para tres noches.",
                                            "Recepcionista: Perfecto. Su habitación es la trescientos doce, en la tercera planta.",
                                            "El desayuno se sirve de siete a diez de la mañana en el comedor del primer piso.",
                                        ],
                                        "es-ES",
                                        "Phát âm bằng Web Speech TTS (es-ES). Chú ý 'trescientos doce' (312) và 'de siete a diez' (7:00–10:00).",
                                    ),
                                    "vocabulary": [
                                        vocab("la reserva", "/la reˈseɾ.βa/", "noun", "đặt phòng trước", "Tengo una reserva para tres noches.", "Tôi có đặt phòng trước cho ba đêm."),
                                        vocab("el desayuno", "/el de.saˈʝu.no/", "noun", "bữa sáng", "El desayuno se sirve de siete a diez.", "Bữa sáng phục vụ từ 7 đến 10 giờ."),
                                    ],
                                },
                                [
                                    mcq("[Listening ES A2] Phòng của anh Minh là phòng số mấy?", ["212", "302", "312", "320"], "312", "Lễ tân thông báo: 'Su habitación es la trescientos doce' (312).", "listening_comprehension"),
                                    mcq("[Listening ES A2] Bữa sáng được phục vụ trong khung giờ nào?", ["6:00 – 9:00", "7:00 – 10:00", "7:30 – 10:30", "8:00 – 11:00"], "7:00 – 10:00", "Lễ tân nói: 'de siete a diez de la mañana.'", "listening_comprehension"),
                                    tf("[Listening ES A2] Đúng hay Sai: Anh Minh đặt phòng trong 3 đêm.", "Minh reservó la habitación por tres noches.", True, "Đúng — 'para tres noches'."),
                                ],
                            ),
                        ],
                    },
                ],
            }
        ]
    },
}
