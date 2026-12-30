"""Part 19 English A1 & A2 Master Curricula package.

Exports `PART19_EN_MASTER_CURRICULA` keyed by canonical curriculum slug:
- `en-a1-foundations`: 5 Modules, 10 Units, 50 full lessons, 10 Unit Assessments,
  5 Module Assessments, 10 Final Assessment questions.
- `en-a2-everyday-past-travel`: 5 Modules, 10 Units, 50 full lessons, 10 Unit Assessments,
  5 Module Assessments, 10 Final Assessment questions.

All legacy lesson slugs (`en-a1-greetings-to-be`, `en-a1-daily-routine-present-simple`,
`en-a1-reading-weekend`, `en-a1-listening-coffee-shop`, `en-a2-past-simple-travel`) are
preserved inside their natural pedagogical units so existing user progress and submissions
remain 100% intact.
"""

from __future__ import annotations

from app.services.curriculum_packs.part19_en_master.en_a1_part1 import EN_A1_MODULES_1_2
from app.services.curriculum_packs.part19_en_master.en_a1_part2 import EN_A1_MODULES_3_4
from app.services.curriculum_packs.part19_en_master.en_a1_part3 import (
    EN_A1_FINAL_ASSESSMENT,
    EN_A1_MODULE_5,
)
from app.services.curriculum_packs.part19_en_master.en_a2_part1 import EN_A2_MODULES_1_2
from app.services.curriculum_packs.part19_en_master.en_a2_part2 import EN_A2_MODULES_3_4
from app.services.curriculum_packs.part19_en_master.en_a2_part3 import (
    EN_A2_FINAL_ASSESSMENT,
    EN_A2_MODULE_5,
)

PART19_EN_MASTER_CURRICULA: dict[str, dict] = {
    "en-a1-foundations": {
        "title": "English A1: Nền tảng Giao tiếp Hằng ngày (Giáo trình Chuẩn 10 Unit)",
        "description": (
            "Giáo trình mẫu tiếng Anh CEFR A1 hoàn chỉnh gồm 5 Chương, 10 Unit và 50 bài học chuyên sâu "
            "(Từ vựng có IPA & lỗi thường gặp, Ngữ pháp hệ thống, Đọc hiểu, Luyện nghe TTS + transcript, "
            "Luyện nói – Viết thực tế, Kiểm tra từng Unit, từng Chương và Tổng kết cuối cấp A1)."
        ),
        "learning_goals": [
            "Giới thiệu bản thân, quốc tịch, nghề nghiệp, gia đình và thời gian bằng câu chuẩn A1 (To Be, have/has, sở hữu cách).",
            "Diễn đạt thói quen hằng ngày, gọi món, mua sắm, hỏi đường và hành động đang xảy ra (Present Simple, Present Continuous, There is/are, can/can't).",
            "Đọc hiểu và nghe hiểu hội thoại đời sống ngắn, tự tin giao tiếp sinh tồn bằng 4 kỹ năng Nghe – Nói – Đọc – Viết.",
            "Hoàn thành 10 bài đánh giá Unit, 5 bài kiểm tra Chương và đạt >= 70% bài Tổng kết CEFR A1.",
        ],
        "estimated_hours": 35,
        "prerequisites": "Không yêu cầu kiến thức đầu vào; phù hợp cho người mới bắt đầu hoặc mất gốc tiếng Anh.",
        "modules": [
            *EN_A1_MODULES_1_2,
            *EN_A1_MODULES_3_4,
            *EN_A1_MODULE_5,
        ],
        "final_assessment": EN_A1_FINAL_ASSESSMENT,
    },
    "en-a2-everyday-past-travel": {
        "title": "English A2: Giao tiếp Đời sống, Quá khứ & Tương lai (Giáo trình Chuẩn 10 Unit)",
        "description": (
            "Giáo trình mẫu tiếng Anh CEFR A2 toàn diện gồm 5 Chương, 10 Unit và 50 bài học chuyên sâu "
            "nâng cấp trực tiếp từ A1: kể chuyện quá khứ (Past Simple/Continuous), du lịch, ẩm thực, so sánh, "
            "lời khuyên sức khỏe, Present Perfect, mệnh đề quan hệ, V-ing/to V, tương lai, điều kiện loại 1 "
            "và trình bày quan điểm mạch lạc sẵn sàng lên CEFR B1."
        ),
        "learning_goals": [
            "Kể lại trải nghiệm cá nhân và chuyến du lịch mạch lạc bằng Past Simple, Past Continuous và Present Perfect (ever/never/already/yet/since/for).",
            "Xử lý thành thạo tình huống đời sống A2: sân bay – khách sạn, nấu ăn – mua sắm, khám bác sĩ, giao thông đô thị và đặt lịch hẹn xã hội.",
            "Vận dụng chính xác ngữ pháp lõi A2: quantifiers, so sánh hơn/nhất, should/have to, mệnh đề quan hệ (who/which/that/where), V-ing/to V, 3 dạng tương lai, First Conditional và liên từ (because/so/although/however).",
            "Viết email lịch sự, bài review và đoạn nêu quan điểm 80–110 từ, đạt >= 70% bài Tổng kết CEFR A2.",
        ],
        "estimated_hours": 40,
        "prerequisites": "Hoàn thành English A1 hoặc có nền tảng giao tiếp cơ bản (tương đương ~500–800 từ vựng A1).",
        "modules": [
            *EN_A2_MODULES_1_2,
            *EN_A2_MODULES_3_4,
            *EN_A2_MODULE_5,
        ],
        "final_assessment": EN_A2_FINAL_ASSESSMENT,
    },
}

_PART19_LISTENING_VI_TRANSCRIPTS: dict[str, str] = {
    "en-a1-u1-l4-listening-speaking-intro": (
        "Lễ tân: Chào buổi sáng! Chào mừng đến Trung tâm Bearlingo. Xin hỏi tên bạn là gì ạ?\n"
        "Linh: Chào buổi sáng. Tên tôi là Linh Phạm.\n"
        "Lễ tân: Bạn đánh vần họ của mình như thế nào?\n"
        "Linh: P-H-A-M.\n"
        "Lễ tân: Cảm ơn Linh. Bạn học lớp A1, phòng 202. Rất vui được gặp bạn!\n"
        "Linh: Tôi cũng rất vui được gặp bạn. Cảm ơn nhé!"
    ),
    "en-a1-u2-l4-listening-speaking-registration": (
        "Người tiếp đón: Chào bạn! Hãy hoàn tất thẻ câu lạc bộ nhé. Bạn đến từ đâu?\n"
        "Mai: Tôi đến từ Đà Nẵng, Việt Nam.\n"
        "Người tiếp đón: Tuyệt vời! Nghề nghiệp của bạn là gì?\n"
        "Mai: Tôi là y tá tại một phòng khám địa phương.\n"
        "Người tiếp đón: Địa chỉ email của bạn là gì?\n"
        "Mai: Là mai.le a-còng bearlingo chấm com.\n"
        "Người tiếp đón: Cảm ơn Mai. Chào mừng bạn đến với câu lạc bộ!"
    ),
    "en-a1-u3-l4-listening-speaking-appointments": (
        "Lễ tân: Xin chào, Phòng khám Nha khoa Thành phố. Tôi có thể giúp gì cho bạn?\n"
        "Người gọi: Chào bạn, tôi muốn đặt lịch hẹn với bác sĩ Bình.\n"
        "Lễ tân: Chắc chắn rồi! Thứ Năm lúc 3 giờ rưỡi chiều có được không?\n"
        "Người gọi: Để tôi xem lại. Vâng, Thứ Năm lúc 3 giờ 30 chiều rất ổn.\n"
        "Lễ tân: Tôi có thể xin số điện thoại của bạn được không?\n"
        "Người gọi: Được chứ, số của tôi là 0912-345-678.\n"
        "Lễ tân: Cảm ơn bạn! Hẹn gặp bạn vào Thứ Năm lúc 3 giờ 30."
    ),
    "en-a1-u4-l4-listening-speaking-family-chat": (
        "Hoa: Tom ơi, gia đình bạn có đông người không?\n"
        "Tom: Không hẳn. Nhà mình có bốn người: bố mẹ mình, chị gái mình và mình.\n"
        "Hoa: Chị gái bạn tên là gì?\n"
        "Tom: Chị ấy tên là Sarah. Chị ấy 26 tuổi và là giáo viên.\n"
        "Tom: Còn bạn thì sao, Hoa? Bạn có anh chị em nào không?\n"
        "Hoa: Có chứ, mình có một em trai. Em ấy 15 tuổi."
    ),
    "en-a1-u5-l4-listening-speaking-routine-interview": (
        "Khoa: Emma ơi, ngày thường bạn hay dậy lúc mấy giờ?\n"
        "Emma: Mình thường dậy lúc bảy giờ đúng.\n"
        "Khoa: Bạn có tự lái xe đi làm không?\n"
        "Emma: Không đâu. Mình luôn đi xe buýt vì giao thông rất đông.\n"
        "Khoa: Buổi tối bạn thường làm gì?\n"
        "Emma: Mình nấu bữa tối lúc sáu giờ rưỡi, và thỉnh thoảng đi tập gym. Vào Chủ Nhật thì mình không bao giờ dậy sớm!"
    ),
    "en-a1-listening-coffee-shop": (
        "Nhân viên pha chế: Chào buổi sáng! Chào mừng đến Bear Coffee. Bạn muốn dùng gì ạ?\n"
        "Khách hàng: Chào bạn, cho tôi một ly cà phê đá cỡ vừa ít đường nhé.\n"
        "Nhân viên pha chế: Vâng ạ! Bạn có muốn dùng thêm đồ ăn gì không?\n"
        "Khách hàng: Có, cho tôi một chiếc bánh mì kẹp phô mai nhé.\n"
        "Nhân viên pha chế: Được ngay ạ. Bạn dùng tại quán hay mang đi?\n"
        "Khách hàng: Cho tôi dùng tại quán.\n"
        "Nhân viên pha chế: Tuyệt vời, tổng cộng là 7 đô la ạ.\n"
        "Khách hàng: Gửi bạn tiền. Cảm ơn nhé!"
    ),
    "en-a1-u7-l4-listening-speaking-finding-objects": (
        "Minh: Mẹ ơi, con muộn mất rồi! Chìa khóa của con ở đâu ạ?\n"
        "Mẹ: Để mẹ xem. Có phải ở trên bàn học của con không?\n"
        "Minh: Không ạ, không có ở đó.\n"
        "Mẹ: Ồ, mẹ thấy rồi! Chúng ở trên bàn bếp, ngay cạnh đĩa trái cây.\n"
        "Minh: Cảm ơn mẹ! Thế còn ba lô của con ở đâu ạ?\n"
        "Mẹ: Nó ở dưới chiếc ghế trong phòng khách ấy.\n"
        "Minh: Còn kính của con thì sao ạ?\n"
        "Mẹ: Haha, nó đang ở ngay trên đầu con kìa!"
    ),
    "en-a1-u8-l4-listening-speaking-asking-directions": (
        "Du khách: Xin lỗi! Có hiệu thuốc nào gần đây không ạ?\n"
        "Người dân: Có chứ, có một hiệu thuốc trên đường Trần Phú.\n"
        "Du khách: Tôi đi đến đó bằng cách nào ạ?\n"
        "Người dân: Bạn cứ đi thẳng rồi rẽ phải ở ngã rẽ đầu tiên. Đi qua quán cà phê là thấy hiệu thuốc ở bên tay phải, ngay cạnh ngân hàng.\n"
        "Du khách: Có xa không ạ?\n"
        "Người dân: Không, chẳng xa chút nào. Đi bộ mất khoảng bốn phút thôi.\n"
        "Du khách: Cảm ơn bạn rất nhiều!\n"
        "Người dân: Không có gì đâu!"
    ),
    "en-a1-u9-l4-listening-speaking-clothes-shop": (
        "Nhân viên: Xin chào! Tôi có thể giúp gì cho bạn hôm nay?\n"
        "Khách hàng: Vâng, tôi đang tìm một chiếc áo sơ mi màu xanh đậm.\n"
        "Nhân viên: Bạn mặc cỡ nào ạ?\n"
        "Khách hàng: Tôi mặc cỡ vừa (M).\n"
        "Nhân viên: Đây là chiếc cỡ M ạ. Bạn có muốn mặc thử không?\n"
        "Khách hàng: Có ạ. Phòng thử đồ ở đâu thế?\n"
        "Nhân viên: Ở ngay đằng kia bên tay trái ạ. ... Áo mặc có vừa không bạn?\n"
        "Khách hàng: Rất vừa vặn! Áo này bao nhiêu tiền ạ?\n"
        "Nhân viên: Dạ 25 đô la ạ.\n"
        "Khách hàng: Tuyệt, tôi lấy chiếc này. Tôi thanh toán bằng thẻ được không?\n"
        "Nhân viên: Dạ tất nhiên rồi ạ!"
    ),
    "en-a1-u10-l4-listening-speaking-weekend-plans": (
        "Bảo: Này Linh, cuối tuần này bạn có rảnh không? Sáng Thứ Bảy đi đạp xe ở công viên nhé!\n"
        "Linh: Ồ xin lỗi, sáng Thứ Bảy mình bận rồi. Mình có lớp tiếng Anh từ 9 giờ đến 11 giờ.\n"
        "Bảo: Không sao đâu! Chiều Chủ Nhật lúc 4 giờ thì sao?\n"
        "Linh: 4 giờ chiều Chủ Nhật nghe tuyệt đấy! Đạp xe xong tụi mình uống trà đá luôn được không?\n"
        "Bảo: Chắc chắn rồi! Hẹn gặp bạn ở cổng công viên vào Chủ Nhật nhé!"
    ),
    "en-a2-u1-l4-listening-speaking-sharing-experience": (
        "Ben: Này Lan, cuối tuần của bạn thế nào?\n"
        "Lan: Kịch tính lắm luôn! Chiều Thứ Bảy lúc mình đang chụp ảnh gần bờ sông thì làm rơi điện thoại xuống bãi cỏ mà không hề hay biết.\n"
        "Ben: Ôi trời ơi! Chuyện gì xảy ra tiếp theo?\n"
        "Lan: Mười phút sau tới quán cà phê, mình kiểm tra túi và hoảng hốt! Mình lập tức chạy ngược lại bờ sông.\n"
        "Ben: Bạn có tìm thấy không?\n"
        "Lan: Có! Một bạn sinh viên trẻ đang ngồi trên ghế đá cầm chiếc điện thoại chờ mình quay lại.\n"
        "Ben: May mắn quá! Bạn ấy thật tốt bụng!"
    ),
    "en-a2-u2-l4-listening-speaking-hotel-checkin": (
        "Lễ tân: Chào buổi chiều! Chào mừng đến Khách sạn Sunrise. Tôi có thể hỗ trợ gì cho quý khách?\n"
        "Khoa: Chào bạn, tôi có đặt phòng hai đêm dưới tên Khoa Trần.\n"
        "Lễ tân: Để tôi kiểm tra... Vâng, anh Trần, một phòng đôi đã bao gồm bữa sáng. Tôi có thể xem hộ chiếu của anh được không?\n"
        "Khoa: Được chứ, gửi bạn.\n"
        "Lễ tân: Cảm ơn anh. Phòng của anh là 508 trên tầng năm. Thang máy nằm ở bên tay phải anh.\n"
        "Khoa: Bữa sáng phục vụ lúc mấy giờ vậy?\n"
        "Lễ tân: Bữa sáng từ 6 giờ 30 đến 9 giờ 30 sáng ở tầng hai ạ.\n"
        "Khoa: Còn giờ trả phòng là mấy giờ?\n"
        "Lễ tân: Giờ trả phòng là 12 giờ trưa ạ. Chúc anh có kỳ nghỉ vui vẻ!"
    ),
    "en-a2-u3-l4-listening-speaking-restaurant-service": (
        "Phục vụ: Chào buổi tối! Quý khách đã sẵn sàng gọi món chưa ạ?\n"
        "Thực khách: Sắp rồi — bạn gợi ý món chính nào ngon nhất?\n"
        "Phục vụ: Món cá hồi nướng ăn kèm rau hấp tối nay rất được ưa chuộng ạ.\n"
        "Thực khách: Nghe hấp dẫn đấy! Món đó có đậu phộng hay bơ không? Tôi bị dị ứng đậu phộng.\n"
        "Phục vụ: Hoàn toàn không có đậu phộng, và bếp có thể chế biến bằng một chút dầu ô liu thay cho bơ ạ.\n"
        "Thực khách: Tuyệt vời! Cho tôi món cá hồi nướng và một ly nước khoáng có ga nhé.\n"
        "Phục vụ: Vâng ạ. Quý khách có muốn gọi thêm món khai vị không?\n"
        "Thực khách: Chỉ cần một đĩa salad xanh nhỏ thôi nhé. Cảm ơn bạn!"
    ),
    "en-a2-u4-l4-listening-speaking-returning-item": (
        "Nhân viên: Xin chào, tôi có thể giúp gì cho bạn hôm nay?\n"
        "Khách hàng: Chào bạn, hôm qua tôi mua chiếc áo khoác xanh này ở đây nhưng mặc hơi chật. Cửa hàng có cỡ lớn hơn không?\n"
        "Nhân viên: Để tôi kiểm tra... Rất tiếc, cỡ L màu xanh hiện đã hết hàng rồi ạ. Tuy nhiên bên tôi có cỡ L màu đen.\n"
        "Khách hàng: Ừm, tôi thích màu xanh hơn. Tôi có thể xin hoàn tiền được không?\n"
        "Nhân viên: Tất nhiên rồi ạ! Bạn có mang theo hóa đơn không?\n"
        "Khách hàng: Có, hóa đơn đây ạ.\n"
        "Nhân viên: Cảm ơn bạn. Tôi sẽ hoàn tiền lại vào thẻ của bạn ngay bây giờ."
    ),
}

_PART19_WRITING_TARGETS: dict[str, str] = {
    "en-a1-u1-l5-writing-intro-card": "30–50 từ",
    "en-a1-u2-l5-writing-personal-profile": "35–55 từ",
    "en-a1-u3-l5-writing-schedule-note": "30–50 từ",
    "en-a1-u4-l5-writing-my-family": "50–75 từ",
    "en-a1-u5-l5-writing-my-typical-day": "60–90 từ",
    "en-a1-u6-l5-writing-favorite-meal": "55–85 từ",
    "en-a1-u7-l5-writing-my-room": "65–95 từ",
    "en-a1-u8-l5-writing-neighborhood-guide": "55–85 từ",
    "en-a1-u9-l5-writing-photo-description": "60–90 từ",
    "en-a1-u10-l5-writing-a1-capstone": "90–120 từ",
    "en-a2-u1-l5-writing-memorable-experience": "90–120 từ",
    "en-a2-u2-l5-writing-travel-review": "90–125 từ",
    "en-a2-u3-l5-writing-simple-recipe": "85–115 từ",
    "en-a2-u4-l5-writing-shopping-comparison": "95–130 từ",
}


def _hydrate_part19_metadata() -> None:
    """Ensure all Part 19 A1-A2 listening & writing lessons carry uniform bilingual & TTS metadata."""
    for spec in PART19_EN_MASTER_CURRICULA.values():
        for mod in spec.get("modules", []):
            for unit in mod.get("units", []):
                for lesson in unit.get("lessons", []):
                    slug = lesson.get("slug", "")
                    content = lesson.get("content") or {}
                    lst = content.get("listening")
                    if isinstance(lst, dict):
                        lst.setdefault("audio_source", "web_speech_tts")
                        lst.setdefault("lang_bcp47", "en-US")
                        if not lst.get("transcript_vi") and slug in _PART19_LISTENING_VI_TRANSCRIPTS:
                            lst["transcript_vi"] = _PART19_LISTENING_VI_TRANSCRIPTS[slug]
                    wr = content.get("writing")
                    if isinstance(wr, dict) and not wr.get("word_count_target") and slug in _PART19_WRITING_TARGETS:
                        wr["word_count_target"] = _PART19_WRITING_TARGETS[slug]


_hydrate_part19_metadata()
