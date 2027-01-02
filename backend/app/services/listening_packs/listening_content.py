"""Part 29 – Curated Listening Activities across all 7 languages and all 41 proficiency levels.

Audio source classification:
  All initial seed assets are truthfully classified as `browser_tts` (`quality_status="fallback_tts"`,
  `audio_url=None`) — never misrepresented as native studio recordings.
"""

from __future__ import annotations

from typing import Any


def _q(
    qid: str,
    qtype: str,
    prompt: str,
    correct: str,
    explanation: str,
    options: list[str] | None = None,
    accepted: list[str] | None = None,
    hint: str = "",
) -> dict[str, Any]:
    return {
        "id": qid,
        "type": qtype,
        "prompt": prompt,
        "options": options or [],
        "correct_answer": correct,
        "accepted_answers": accepted or [],
        "explanation": explanation,
        "hint": hint,
    }


def _act(
    slug: str,
    lang: str,
    level: str,
    title: str,
    topic: str,
    activity_type: str,
    listening_skill: str,
    accent: str,
    transcript: str,
    transcript_vi: str,
    instructions: str,
    tips: str,
    questions: list[dict[str, Any]],
    transcript_policy: str = "after_submit",
    estimated_minutes: int = 5,
) -> dict[str, Any]:
    return {
        "slug": slug,
        "language_code": lang,
        "level_code": level,
        "title": title,
        "topic": topic,
        "activity_type": activity_type,
        "listening_skill": listening_skill,
        "accent": accent,
        "transcript": transcript,
        "transcript_translation": transcript_vi,
        "instructions": instructions,
        "listening_tips": tips,
        "questions": questions,
        "transcript_policy": transcript_policy,
        "estimated_minutes": estimated_minutes,
    }


LISTENING_ACTIVITIES_PACK: list[dict[str, Any]] = [
    # ==================================================================
    # ENGLISH — CEFR A1–C2 (6 levels)
    # ==================================================================
    _act(
        "en-a1-coffee-order", "en", "A1", "Ordering Coffee & Pastries", "daily_life",
        "dialogue_comprehension", "detail", "en-US (General American)",
        "Barista: Good morning! What can I get for you today?\nCustomer: Hi, I would like one medium iced coffee and a cheese croissant, please.\nBarista: Sure. That comes to six dollars and fifty cents.\nCustomer: Here you go. Thank you!",
        "Nhân viên: Chào buổi sáng! Hôm nay tôi có thể lấy gì cho bạn?\nKhách: Chào bạn, cho tôi một ly cà phê đá cỡ vừa và một bánh sừng bò phô mai nhé.\nNhân viên: Vâng. Tổng cộng là sáu đô la năm mươi xu.\nKhách: Gửi bạn. Cảm ơn nhé!",
        "Nghe đoạn hội thoại ngắn tại quán cà phê rồi trả lời 3 câu hỏi (lời thoại sẽ mở sau khi nộp bài).",
        "Tập trung nghe kích cỡ đồ uống, tên món ăn và con số giá tiền.",
        [
            _q("q1", "multiple_choice", "Khách gọi cỡ cà phê nào?", "Medium", "Khách nói: 'one medium iced coffee'.", ["Small", "Medium", "Large"]),
            _q("q2", "word_recognition", "Khách gọi loại bánh nào cùng cà phê?", "cheese croissant", "Khách yêu cầu 'a cheese croissant'.", ["chocolate cake", "cheese croissant", "apple pie"]),
            _q("q3", "fill_blank", "Điền giá tiền: That comes to six dollars and ___ cents.", "fifty", "Nhân viên báo tổng tiền 'six dollars and fifty cents'.", accepted=["50"], hint="Con số bằng chữ hoặc số"),
        ],
    ),
    _act(
        "en-a2-train-platform", "en", "A2", "Catching the Morning Express Train", "travel",
        "dialogue_comprehension", "detail", "en-US (General American)",
        "Passenger: Excuse me, does the express train to Boston leave from platform four?\nStaff: No, it moved to platform seven today because of track repairs.\nPassenger: What time does it depart?\nStaff: It leaves sharply at eight fifteen, so you have twelve minutes.",
        "Hành khách: Xin lỗi, tàu tốc hành đi Boston có khởi hành từ sân ga số 4 không?\nNhân viên: Không, hôm nay tàu chuyển sang sân ga số 7 do sửa đường ray.\nHành khách: Tàu khởi hành lúc mấy giờ?\nNhân viên: Tàu rời ga đúng 8:15, nên bạn còn 12 phút nữa.",
        "Nghe thông báo và hội thoại tại nhà ga để nắm đúng số sân ga và giờ khởi hành.",
        "Chú ý thông tin thay đổi ('moved to...') — đáp án đúng thường đứng sau từ phủ định 'No'.",
        [
            _q("q1", "multiple_choice", "Tàu đi Boston hôm nay khởi hành ở sân ga nào?", "Platform 7", "Nhân viên nói tàu đã chuyển sang platform seven.", ["Platform 4", "Platform 7", "Platform 12"]),
            _q("q2", "multiple_choice", "Vì sao tàu đổi sân ga?", "Track repairs", "Lý do được nêu là 'because of track repairs'.", ["Bad weather", "Track repairs", "Late driver"]),
            _q("q3", "fill_blank", "Điền từ nghe được: It leaves sharply at eight ___.", "fifteen", "Giờ khởi hành là 'eight fifteen'.", accepted=["15"], hint="Số phút"),
        ],
    ),
    _act(
        "en-b1-meeting-wrapup", "en", "B1", "Team Stand-Up & Action Items", "workplace",
        "short_passage", "gist", "en-US (General American)",
        "Thanks everyone for keeping today's stand-up short. Before we wrap up, let us confirm two action items. First, Maya will finish testing the checkout page by Thursday noon. Second, David will send the updated client budget before Friday's call so we stay on schedule.",
        "Cảm ơn mọi người đã giữ cuộc họp ngắn gọn. Trước khi kết thúc, hãy chốt hai đầu việc. Thứ nhất, Maya sẽ kiểm thử xong trang thanh toán trước trưa thứ Năm. Thứ hai, David sẽ gửi ngân sách khách hàng cập nhật trước cuộc gọi thứ Sáu để kịp tiến độ.",
        "Nghe bản tóm tắt cuối cuộc họp nhóm và xác định người phụ trách từng đầu việc.",
        "Bắt các từ khóa đánh dấu thứ tự ('First', 'Second') cùng tên người và mốc thời gian.",
        [
            _q("q1", "multiple_choice", "Maya phụ trách việc gì trước trưa thứ Năm?", "Testing the checkout page", "Người nói giao: 'Maya will finish testing the checkout page by Thursday noon.'", ["Updating the client budget", "Testing the checkout page", "Hosting Friday's call"]),
            _q("q2", "multiple_choice", "Ai sẽ gửi bản ngân sách cập nhật?", "David", "David sẽ gửi 'the updated client budget'.", ["Maya", "David", "The client"]),
            _q("q3", "fill_blank", "Điền cụm từ bị thiếu: Before we ___ up, let us confirm two action items.", "wrap", "'wrap up' nghĩa là tóm gọn và kết thúc cuộc họp.", hint="Động từ 4 chữ cái"),
        ],
    ),
    _act(
        "en-b2-lateral-reading", "en", "B2", "Checking Online News Credibility", "media",
        "short_passage", "inference", "en-US (General American)",
        "A polished website with charts and formal language can still publish misleading claims. Professional fact-checkers rarely stay on one page to judge its reliability. Instead, they practice lateral reading: they open new tabs to see what independent outlets say about the author and funding behind the site.",
        "Một trang web trau chuốt có biểu đồ và ngôn từ trang trọng vẫn có thể đăng tải thông tin sai lệch. Người kiểm chứng chuyên nghiệp hiếm khi chỉ ở lại một trang để đánh giá độ tin cậy. Thay vào đó, họ dùng kỹ thuật đọc ngang: mở tab mới xem các nguồn độc lập nói gì về tác giả và nguồn tài trợ đứng sau trang đó.",
        "Nghe đoạn phân tích kỹ năng đọc tin tức và trả lời câu hỏi suy luận & điền từ.",
        "Chú ý sự đối lập sau từ 'Instead' để nắm thông điệp cốt lõi của tác giả.",
        [
            _q("q1", "multiple_choice", "Vì sao tác giả nhắc đến 'polished website'?", "To warn that professional design does not guarantee accuracy", "Đoạn nghe cảnh báo trang web trông trau chuốt vẫn có thể đưa tin sai lệch.", ["To recommend using more charts", "To warn that professional design does not guarantee accuracy", "To explain web design costs"]),
            _q("q2", "multiple_choice", "Fact-checkers làm gì khi áp dụng lateral reading?", "Check independent sources in new tabs", "Họ mở tab mới để kiểm tra đánh giá độc lập về tác giả và nguồn tài trợ.", ["Read every footer link on the same site", "Check independent sources in new tabs", "Avoid online articles completely"]),
            _q("q3", "fill_blank", "Điền từ còn thiếu: Instead, they practice ___ reading.", "lateral", "Kỹ thuật được nêu tên là 'lateral reading'.", hint="Tính từ chỉ hướng ngang"),
        ],
    ),
    _act(
        "en-c1-policy-voltage-drop", "en", "C1", "Why Pilot Programs Lose Impact at Scale", "policy",
        "short_passage", "inference", "en-US (General American)",
        "When a local tutoring pilot succeeds in ten schools, ministries often rush to expand it nationwide. Yet researchers frequently observe a 'voltage drop' during rollout. Small pilots rely on enthusiastic early adopters and close coaching, whereas nationwide programs face implementation drift and uneven staffing.",
        "Khi một chương trình gia sư thí điểm thành công ở mười trường, các bộ ngành thường vội nhân rộng toàn quốc. Tuy nhiên giới nghiên cứu hay ghi nhận hiện tượng 'sụt áp hiệu quả' khi mở rộng. Thí điểm nhỏ dựa vào những người tiên phong tâm huyết và kèm cặp sát, còn chương trình toàn quốc lại gặp tình trạng lệch chuẩn thực thi và nhân sự không đồng đều.",
        "Nghe đoạn bình luận chính sách học thuật C1 và xác định lập luận chính.",
        "Phân biệt hai vế so sánh được nối bằng 'whereas'.",
        [
            _q("q1", "multiple_choice", "Khái niệm 'voltage drop' trong đoạn nghe chỉ hiện tượng nào?", "Reduced effectiveness when scaling a pilot nationally", "Hiện tượng giảm hiệu quả khi nhân rộng mô hình thí điểm ra quy mô lớn.", ["Power outages in rural schools", "Reduced effectiveness when scaling a pilot nationally", "Lower funding for teachers"]),
            _q("q2", "multiple_choice", "Yếu tố nào giúp các dự án thí điểm nhỏ thường thành công hơn?", "Enthusiastic early adopters and close coaching", "Đoạn nghe nêu rõ 'enthusiastic early adopters and close coaching'.", ["Mandatory nationwide exams", "Enthusiastic early adopters and close coaching", "Automated grading tools"]),
            _q("q3", "fill_blank", "Điền từ nghe được: nationwide programs face implementation ___.", "drift", "'implementation drift' chỉ sự trượt/lệch khỏi quy trình chuẩn khi triển khai thực tế.", hint="Danh từ 5 chữ cái"),
        ],
    ),
    _act(
        "en-c2-goodhart-metrics", "en", "C2", "Goodhart's Law & Institutional Metrics", "economics",
        "short_passage", "inference", "en-US (General American)",
        "Metrics illuminate performance only so long as they remain descriptive rather than coercive. The moment an administrative proxy becomes a high-stakes target, actors optimize for the ledger rather than the underlying mission—a dynamic encapsulated in Goodhart's Law. True stewardship therefore pairs quantitative indicators with qualitative scrutiny.",
        "Các thước đo chỉ soi sáng hiệu quả khi chúng còn mang tính mô tả chứ không mang tính cưỡng ép. Ngay khoảnh khắc một chỉ số đại diện hành chính trở thành chỉ tiêu thưởng phạt sống còn, các chủ thể sẽ tối ưu cho sổ sách thay vì sứ mệnh thực chất—động lực được đúc kết trong Định luật Goodhart. Do đó quản trị đúng nghĩa kết hợp chỉ số định lượng với thẩm định định tính.",
        "Nghe bài phân tích cấp độ C2 về rủi ro chỉ số quản trị và rút ra lập luận sắc thái.",
        "Chú ý cặp đối lập 'descriptive vs. coercive' và giải pháp sau từ 'therefore'.",
        [
            _q("q1", "multiple_choice", "Theo đoạn nghe, điều gì làm mất giá trị đo lường của một chỉ số?", "Turning a descriptive proxy into a high-stakes target", "Khi chỉ số đại diện thành mục tiêu thưởng phạt sống còn, người ta sẽ tối ưu cho sổ sách.", ["Publishing data publicly", "Turning a descriptive proxy into a high-stakes target", "Using qualitative interviews"]),
            _q("q2", "multiple_choice", "Tác giả đề xuất giải pháp nào cho 'true stewardship'?", "Combining quantitative indicators with qualitative scrutiny", "Câu kết nêu rõ kết hợp chỉ số định lượng với thẩm định định tính.", ["Eliminating all numerical indicators", "Combining quantitative indicators with qualitative scrutiny", "Increasing financial penalties"]),
            _q("q3", "fill_blank", "Điền từ học thuật nghe được: pairs quantitative indicators with qualitative ___.", "scrutiny", "'qualitative scrutiny' là sự soi xét thẩm định định tính kỹ lưỡng.", hint="Danh từ bắt đầu bằng s-"),
        ],
    ),

    # ==================================================================
    # CHINESE — HSK 2.0 Levels 1–6 (6 levels)
    # ==================================================================
    _act(
        "zh-hsk1-tea-and-time", "zh", "HSK 1", "Hỏi giờ và đồ uống (HSK 1)", "daily_life",
        "dialogue_comprehension", "detail", "zh-CN (Putonghua)",
        "A: 请问，现在几点？\nB: 现在下午三点半。\nA: 你想喝茶还是喝咖啡？\nB: 我想喝热茶，谢谢。",
        "A: Xin hỏi, bây giờ mấy giờ rồi?\nB: Bây giờ là ba giờ rưỡi chiều.\nA: Bạn muốn uống trà hay cà phê?\nB: Tôi muốn uống trà nóng, cảm ơn.",
        "Nghe đoạn hội thoại ngắn HSK 1 và chọn đáp án đúng (chữ giản thể).",
        "Chú ý thanh điệu của 三点半 (sān diǎn bàn) và 热茶 (rè chá).",
        [
            _q("q1", "multiple_choice", "Bây giờ là mấy giờ?", "3:30 chiều", "Người B trả lời: 现在下午三点半。", ["3:00 chiều", "3:30 chiều", "4:30 chiều"]),
            _q("q2", "word_recognition", "Người B muốn uống gì?", "热茶", "Người B nói: 我想喝热茶。", ["咖啡", "热茶", "冷水"]),
        ],
    ),
    _act(
        "zh-hsk2-airport-plan", "zh", "HSK 2", "Đi sân bay cuối tuần (HSK 2)", "travel",
        "dialogue_comprehension", "detail", "zh-CN (Putonghua)",
        "A: 你明天怎么去机场？\nB: 我打算坐地铁去，又快又便宜。\nA: 几点出发？\nB: 早上七点，因为要提前两个小时到机场。",
        "A: Ngày mai bạn đi sân bay bằng cách nào?\nB: Tôi định đi tàu điện ngầm, vừa nhanh vừa rẻ.\nA: Mấy giờ xuất phát?\nB: Bảy giờ sáng, vì phải đến sân bay sớm hai tiếng.",
        "Nghe hội thoại HSK 2 về kế hoạch ra sân bay và trả lời câu hỏi.",
        "Nghe rõ cấu trúc 又…又… (vừa... vừa...) và lý do sau 因为.",
        [
            _q("q1", "multiple_choice", "Người B chọn phương tiện nào đi sân bay?", "Tàu điện ngầm (地铁)", "Người B nói: 我打算坐地铁去。", ["Xe buýt", "Tàu điện ngầm (地铁)", "Taxi"]),
            _q("q2", "fill_blank", "Điền từ tiếng Trung nghe được: 又快又___。", "便宜", "Câu gốc là 又快又便宜 (vừa nhanh vừa rẻ).", accepted=["piányi", "pianyi"], hint="Nghĩa là 'rẻ'"),
        ],
    ),
    _act(
        "zh-hsk3-study-habit", "zh", "HSK 3", "Thói quen học ngoại ngữ (HSK 3)", "learning",
        "short_passage", "gist", "zh-CN (Putonghua)",
        "以前我觉得记汉字很难，但是今年我养成了一个好习惯。每天早上坐车的时候，我都会听十分钟中文录音，晚上再复习十五个生词。坚持了三个月以后，我的听力清楚多了。",
        "Trước đây tôi thấy nhớ chữ Hán rất khó, nhưng năm nay tôi đã tạo được một thói quen tốt. Mỗi sáng khi đi xe tôi đều nghe mười phút ghi âm tiếng Trung, tối ôn lại mười lăm từ mới. Sau khi kiên trì ba tháng, kỹ năng nghe của tôi rõ hơn hẳn.",
        "Nghe đoạn chia sẻ HSK 3 và xác định thói quen học của người nói.",
        "Chú ý thời lượng nghe buổi sáng và số từ mới ôn buổi tối.",
        [
            _q("q1", "multiple_choice", "Mỗi sáng trên xe người nói làm gì?", "Nghe ghi âm tiếng Trung 10 phút", "Câu gốc: 每天早上坐车的时候，我都会听十分钟中文录音。", ["Viết chữ Hán 30 phút", "Nghe ghi âm tiếng Trung 10 phút", "Xem phim"]),
            _q("q2", "fill_blank", "Người nói đã kiên trì bao lâu? 坚持了___个月以后。", "三", "Câu gốc: 坚持了三个月以后。", accepted=["3", "san"], hint="Con số (chữ Hán hoặc số)"),
        ],
    ),
    _act(
        "zh-hsk4-team-trust", "zh", "HSK 4", "Phân công & trách nhiệm nhóm (HSK 4)", "workplace",
        "short_passage", "detail", "zh-CN (Putonghua)",
        "在一个项目团队里，光有技术还不够，沟通态度同样关键。合理安排任务并且仔细核对细节，才能避免返工，赢得客户的长期信任。",
        "Trong một nhóm dự án, chỉ có kỹ thuật thôi chưa đủ, thái độ giao tiếp cũng quan trọng không kém. Sắp xếp nhiệm vụ hợp lý và kiểm tra kỹ chi tiết mới tránh phải làm lại và giành được sự tin tưởng lâu dài của khách hàng.",
        "Nghe đoạn nhận định công sở HSK 4 và trả lời 2 câu hỏi.",
        "Chú ý cụm 同样关键 (quan trọng không kém) và 才能 (mới có thể).",
        [
            _q("q1", "multiple_choice", "Ngoài kỹ thuật, yếu tố nào được nhấn mạnh là quan trọng không kém?", "Thái độ giao tiếp (沟通态度)", "Đoạn nghe nói: 沟通态度同样关键。", ["Ngân sách lớn", "Thái độ giao tiếp (沟通态度)", "Làm thêm giờ"]),
            _q("q2", "fill_blank", "Điền từ khóa HSK 4 nghe được: 赢得客户的长期___。", "信任", "Câu kết là 赢得客户的长期信任 (giành được sự tin tưởng lâu dài).", accepted=["xìnrèn", "xinren"], hint="Nghĩa là 'sự tin tưởng'"),
        ],
    ),
    _act(
        "zh-hsk5-green-city", "zh", "HSK 5", "Đánh giá không gian xanh đô thị (HSK 5)", "environment",
        "short_passage", "inference", "zh-CN (Putonghua)",
        "近年来，多个城市通过扩建公园和绿化带显著改善了空气质量。然而，专家评估指出，如果忽视后期维护机制，新建绿地的生态效益将难以长期维持。",
        "Những năm gần đây, nhiều thành phố đã cải thiện rõ rệt chất lượng không khí nhờ mở rộng công viên và dải cây xanh. Tuy nhiên, đánh giá của chuyên gia chỉ ra rằng nếu xem nhẹ cơ chế bảo trì về sau, lợi ích sinh thái của mảng xanh mới khó duy trì lâu dài.",
        "Nghe bản tin phân tích HSK 5 và xác định cảnh báo của chuyên gia.",
        "Chú ý chuyển ý sau liên từ 然而 (tuy nhiên).",
        [
            _q("q1", "multiple_choice", "Chuyên gia cảnh báo điều gì nếu xem nhẹ cơ chế bảo trì?", "Lợi ích sinh thái khó duy trì lâu dài", "Câu gốc: 如果忽视后期维护机制，新建绿地的生态效益将难以长期维持。", ["Chi phí vé công viên sẽ tăng", "Lợi ích sinh thái khó duy trì lâu dài", "Người dân sẽ ít đi công viên"]),
            _q("q2", "fill_blank", "Điền động từ HSK 5 nghe được: 如果___后期维护机制。", "忽视", "Động từ 'xem nhẹ, bỏ qua' là 忽视 (hūshì).", accepted=["hūshì", "hushi"], hint="Nghĩa là 'xem nhẹ'"),
        ],
    ),
    _act(
        "zh-hsk6-risk-preparedness", "zh", "HSK 6", "Quản trị rủi ro và sự đồng thuận (HSK 6)", "governance",
        "short_passage", "inference", "zh-CN (Putonghua)",
        "面对不确定的市场环境，决策者既要实事求是地剖析潜在瓶颈，又要未雨绸缪，在多轮协商中凝聚各方共识，才能避免制度流于形式。",
        "Trước môi trường thị trường bất định, người ra quyết định vừa phải thực tế cầu thị mổ xẻ các nút thắt tiềm ẩn, vừa phải lo xa chuẩn bị trước, quy tụ sự đồng thuận các bên qua nhiều vòng thương lượng thì mới tránh thể chế rơi vào hình thức.",
        "Nghe đoạn bình luận học thuật HSK 6 và nhận diện thành ngữ trọng tâm.",
        "Tập trung vào hai thành ngữ 4 chữ 实事求是 và 未雨绸缪.",
        [
            _q("q1", "multiple_choice", "Thành ngữ '未雨绸缪' trong đoạn nghe khuyên người ra quyết định điều gì?", "Chủ động chuẩn bị phòng ngừa trước khi sự cố xảy ra", "未雨绸缪 nghĩa là lo xa, chuẩn bị trước khi mưa đến.", ["Chỉ dựa vào trực giác", "Chủ động chuẩn bị phòng ngừa trước khi sự cố xảy ra", "Cắt bỏ toàn bộ quy định"]),
            _q("q2", "fill_blank", "Điền danh từ HSK 6 nghe được: 在多轮协商中凝聚各方___。", "共识", "Câu gốc: 凝聚各方共识 (quy tụ sự đồng thuận của các bên).", accepted=["gòngshí", "gongshi"], hint="Nghĩa là 'sự đồng thuận'"),
        ],
    ),

    # ==================================================================
    # JAPANESE — JLPT N5–N1 (5 levels)
    # ==================================================================
    _act(
        "ja-n5-weekend-plan", "ja", "N5", "Kế hoạch cuối tuần (JLPT N5)", "daily_life",
        "dialogue_comprehension", "detail", "ja-JP (Tokyo Standard)",
        "A: 土曜日に何をしますか。\nB: 午前は図書館で日本語を勉強します。午後は友達と映画を見ます。\nA: いいですね。",
        "A: Thứ Bảy bạn làm gì?\nB: Buổi sáng tôi học tiếng Nhật ở thư viện. Buổi chiều tôi xem phim cùng bạn.\nA: Hay quá nhỉ.",
        "Nghe hội thoại ngắn N5 về lịch ngày thứ Bảy và trả lời 2 câu hỏi.",
        "Phân biệt hoạt động buổi sáng (午前) và buổi chiều (午後).",
        [
            _q("q1", "multiple_choice", "Buổi sáng thứ Bảy người B làm gì?", "Học tiếng Nhật ở thư viện", "Người B nói: 午前は図書館で日本語を勉強します。", ["Xem phim cùng bạn", "Học tiếng Nhật ở thư viện", "Đi mua sắm"]),
            _q("q2", "word_recognition", "Buổi chiều người B đi xem gì cùng bạn?", "映画", "Câu gốc: 午後は友達と映画を見ます。", ["本", "映画", "テレビ"], accepted=["えいが", "eiga"]),
        ],
    ),
    _act(
        "ja-n5-kana-cafe-order", "ja", "N5", "Gọi món tại quán cà phê — Kana hỗn hợp (JLPT N5)", "daily_life",
        "dialogue_comprehension", "detail", "ja-JP (Tokyo Standard)",
        "店員：いらっしゃいませ。ご注文は？\n客：ホットコーヒーをひとつと、チーズケーキをひとつください。\n店員：全部で八百円です。",
        "Nhân viên: Kính chào quý khách. Quý khách gọi gì ạ?\nKhách: Cho tôi một cà phê nóng và một bánh phô mai.\nNhân viên: Tổng cộng là 800 yên ạ.",
        "Nghe hội thoại gọi món bằng Hiragana–Katakana kết hợp và xác định đồ gọi cùng tổng tiền.",
        "Bắt nhanh tên món Katakana (ホットコーヒー, チーズケーキ) và biến âm giá tiền (はっぴゃくえん).",
        [
            _q("q1", "multiple_choice", "Khách hàng gọi đồ uống và món bánh nào?", "Cà phê nóng và bánh phô mai", "Khách nói: ホットコーヒーをひとつと、チーズケーキをひとつください。", ["Trà xanh và bánh mì kẹp", "Cà phê nóng và bánh phô mai", "Nước cam và kem"]),
            _q("q2", "fill_blank", "Tổng số tiền nhân viên báo là bao nhiêu yên? (nhập số)", "800", "Nhân viên báo: 全部で八百円 (はっぴゃくえん) です。", accepted=["はっぴゃく", "八百", "800円"], hint="Con số hàng trăm"),
        ],
    ),
    _act(
        "ja-n5-library-hours", "ja", "N5", "Hỏi giờ mở cửa thư viện & tìm ví tiền (JLPT N5)", "daily_life",
        "dialogue_comprehension", "detail", "ja-JP (Tokyo Standard)",
        "客：すみません、図書館は何時から何時までですか。\n係員：午前九時から午後六時までです。月曜日は休みです。\n客：あ、さいふがありません。机の上にありますか。\n係員：いいえ、いすの下にありますよ。",
        "Khách: Xin lỗi, thư viện mở cửa từ mấy giờ đến mấy giờ?\nNhân viên: Từ 9 giờ sáng đến 6 giờ chiều. Thứ Hai nghỉ.\nKhách: À, không thấy ví tiền của tôi. Có trên bàn không?\nNhân viên: Không, nó ở dưới ghế đấy.",
        "Nghe thông tin giờ mở cửa, ngày nghỉ và vị trí chiếc ví thất lạc.",
        "Loại phương án phủ định (いいえ) để chọn đúng vị trí thật của đồ vật.",
        [
            _q("q1", "multiple_choice", "Thư viện nghỉ vào thứ mấy trong tuần?", "Thứ Hai (月曜日)", "Nhân viên nói: 月曜日は休みです。", ["Thứ Hai (月曜日)", "Thứ Bảy (土曜日)", "Chủ nhật (日曜日)"]),
            _q("q2", "multiple_choice", "Chiếc ví tiền thực sự nằm ở đâu?", "Dưới ghế (いすの下)", "Nhân viên chỉ: いいえ、いすの下にありますよ。", ["Trên bàn (机の上)", "Dưới ghế (いすの下)", "Trong cặp (かばんの中)"]),
        ],
    ),
    _act(
        "ja-n5-directions-post-office", "ja", "N5", "Hỏi đường đến bưu điện (JLPT N5)", "travel",
        "dialogue_comprehension", "detail", "ja-JP (Tokyo Standard)",
        "女：すみません、郵便局はどこですか。\n男：この道をまっすぐ行って、一つ目の信号を左へ曲がってください。右側にありますよ。\n女：ありがとうございます。",
        "Nữ: Xin lỗi, bưu điện ở đâu ạ?\nNam: Đi thẳng đường này, rẽ trái ở đèn giao thông đầu tiên nhé. Nó ở phía bên phải đấy.\nNữ: Cảm ơn anh nhiều.",
        "Nghe hướng dẫn chỉ đường N5 và theo dõi đúng hướng rẽ trái/phải.",
        "Ghi nhớ thứ tự: đi thẳng (まっすぐ) → đèn đỏ 1 rẽ trái (左) → nằm bên phải (右側).",
        [
            _q("q1", "multiple_choice", "Ở đèn giao thông đầu tiên cần rẽ hướng nào?", "Rẽ trái (左)", "Người đàn ông nói: 一つ目の信号を左へ曲がってください。", ["Rẽ phải (右)", "Rẽ trái (左)", "Quay ngược lại"]),
            _q("q2", "multiple_choice", "Bưu điện nằm ở phía nào của con đường?", "Bên phải (右側)", "Câu kết nêu: 右側にありますよ。", ["Bên trái (左側)", "Bên phải (右側)", "Phía sau nhà ga"]),
        ],
    ),
    _act(
        "ja-n4-train-advice", "ja", "N4", "Hỏi đường đi tàu kịp giờ (JLPT N4)", "travel",
        "dialogue_comprehension", "detail", "ja-JP (Tokyo Standard)",
        "A: すみません、十時の急行電車に間に合いますか。\nB: 今九時五十分ですから、急げば間に合いますよ。三番線から出ます。\nA: ありがとうございます。切符はもう買いました。",
        "A: Xin lỗi, tôi có kịp chuyến tàu tốc hành lúc 10 giờ không?\nB: Bây giờ là 9 giờ 50 nên nếu đi nhanh thì kịp đấy. Tàu xuất phát ở đường ray số 3.\nA: Cảm ơn nhiều. Tôi đã mua vé rồi.",
        "Nghe hội thoại tại nhà ga N4 và nắm thông tin giờ và đường ray.",
        "Nghe rõ thể điều kiện 急げば (nếu đi nhanh) và số đường ray (番線).",
        [
            _q("q1", "multiple_choice", "Tàu tốc hành lúc 10 giờ xuất phát ở đường ray số mấy?", "Số 3 (三番線)", "Nhân viên báo: 三番線から出ます。", ["Số 1", "Số 3 (三番線)", "Số 10"]),
            _q("q2", "fill_blank", "Điền từ còn thiếu: 急げば___ますよ。", "間に合い", "Câu gốc là 間に合いますよ (sẽ kịp giờ).", accepted=["まにあい", "maniai"], hint="Động từ 'kịp giờ'"),
        ],
    ),
    _act(
        "ja-n4-casual-camera-chat", "ja", "N4", "Hội thoại thân mật: Máy ảnh mới & Mệnh đề định ngữ (JLPT N4)", "daily_life",
        "dialogue_comprehension", "detail", "ja-JP (Tokyo Standard)",
        "健太：そのカメラ、新しいの？\nミン：うん、この間バイトのお金で買ったカメラなんだ。\n健太：あそこで写真を撮ってる人、同じクラスの人？\nミン：ううん、白いシャツを着てるのは兄の友達だよ。",
        "Kenta: Máy ảnh đó mới à?\nMinh: Ừ, là máy ảnh hôm nọ tớ mua bằng tiền làm thêm đấy.\nKenta: Người đang chụp ảnh đằng kia là bạn cùng lớp à?\nMinh: Không, người mặc áo sơ mi trắng đó là bạn của anh trai tớ.",
        "Nghe hội thoại Thể thông thường có dạng rút gọn 〜てる và mệnh đề định ngữ.",
        "Phân biệt うん (ừ) với ううん (không) và chú ý mệnh đề đứng trước danh từ.",
        [
            _q("q1", "multiple_choice", "Minh mua máy ảnh mới bằng tiền từ đâu?", "Tiền đi làm thêm (バイト)", "Minh nói: バイトのお金で買ったカメラなんだ。", ["Tiền học bổng", "Tiền đi làm thêm (バイト)", "Tiền anh trai tặng"]),
            _q("q2", "multiple_choice", "Người mặc áo sơ mi trắng đang chụp ảnh là ai?", "Bạn của anh trai Minh", "Minh giải thích: 白いシャツを着てるのは兄の友達だよ。", ["Bạn cùng lớp", "Bạn của anh trai Minh", "Giáo viên tiếng Nhật"]),
        ],
    ),
    _act(
        "ja-n4-clinic-post-service", "ja", "N4", "Khám bệnh & Lời dặn của bác sĩ (JLPT N4)", "health",
        "dialogue_comprehension", "detail", "ja-JP (Tokyo Standard)",
        "医者：どうしましたか。\n患者：きのうからのどが痛くて、少し熱もあります。\n医者：かぜですね。薬を出しておきます。一日三回、食後に飲んでください。きょうはお風呂に入らないほうがいいですよ。お大事に。",
        "Bác sĩ: Bạn bị sao vậy?\nBệnh nhân: Từ hôm qua tôi đau họng và hơi sốt.\nBác sĩ: Bị cảm rồi. Tôi kê sẵn thuốc nhé. Uống ngày 3 lần sau bữa ăn. Hôm nay không nên tắm bồn nhé. Chúc mau khỏe.",
        "Nghe hướng dẫn uống thuốc của bác sĩ và chọn đúng liều lượng cùng điều cần kiêng.",
        "Bắt 3 thông tin chính: số lần uống (一日三回), thời điểm (食後に), lời khuyên (入らないほうがいい).",
        [
            _q("q1", "multiple_choice", "Bác sĩ dặn uống thuốc khi nào?", "Ngày 3 lần sau bữa ăn (食後)", "Bác sĩ nói: 一日三回、食後に飲んでください。", ["Ngày 2 lần trước bữa ăn", "Ngày 3 lần sau bữa ăn (食後)", "Ngày 1 lần trước khi ngủ"]),
            _q("q2", "multiple_choice", "Hôm nay bác sĩ khuyên bệnh nhân KHÔNG nên làm gì?", "Tắm bồn (お風呂に入る)", "Bác sĩ khuyên: きょうはお風呂に入らないほうがいいですよ。", ["Uống nước ấm", "Tắm bồn (お風呂に入る)", "Nghỉ ở nhà"]),
        ],
    ),
    _act(
        "ja-n4-keigo-reception", "ja", "N4", "Kính ngữ cơ bản tại quầy lễ tân công ty (JLPT N4)", "workplace",
        "dialogue_comprehension", "inference", "ja-JP (Tokyo Standard)",
        "受付：いらっしゃいませ。ご用件をお伺いいたします。\n客：ミンと申します。十時に山田部長とお約束があります。\n受付：山田は今会議室におりますので、ご案内いたします。お飲み物はコーヒーとお茶、どちらを召し上がりますか。\n客：お茶をいただきます。",
        "Lễ tân: Kính chào quý khách. Xin hỏi quý khách cần liên hệ việc gì ạ?\nKhách: Tôi tên là Minh, có hẹn với Trưởng phòng Yamada lúc 10 giờ.\nLễ tân: Anh Yamada hiện đang ở phòng họp nên tôi xin phép dẫn quý khách đi ạ. Quý khách dùng cà phê hay trà ạ?\nKhách: Tôi xin dùng trà ạ.",
        "Nghe hội thoại công sở dùng Tôn kính ngữ (召し上がる) và Khiêm nhường ngữ (申す・おります・いただく).",
        "Chú ý quy tắc Trong–Ngoài: lễ tân nói về sếp công ty mình với khách dùng Khiêm nhường 「おります」.",
        [
            _q("q1", "multiple_choice", "Khách hàng chọn đồ uống nào?", "Trà (お茶)", "Khách trả lời: お茶をいただきます。", ["Cà phê (コーヒー)", "Trà (お茶)", "Nước ép cam"]),
            _q("q2", "multiple_choice", "Vì sao lễ tân dùng 「おります」 khi nói về Trưởng phòng Yamada với khách ngoài?", "Vì người cùng công ty mình cần hạ khiêm nhường trước khách ngoài", "Theo quy tắc ウチ・ソト, nhân viên dùng Khiêm nhường ngữ cho người trong công ty mình trước khách hàng.", ["Vì Yamada là nhân viên mới", "Vì người nói đang dùng thể thông thường", "Vì người cùng công ty mình cần hạ khiêm nhường trước khách ngoài"]),
        ],
    ),
    _act(
        "ja-n3-focus-habit", "ja", "N3", "Cải thiện sự tập trung khi học (JLPT N3)", "learning",
        "short_passage", "gist", "ja-JP (Tokyo Standard)",
        "最近、スマホの通知をオフにしてから、勉強に集中できるようになりました。静かな環境で毎日少しずつ続けることで、次第に語彙力がついてきたと感じます。",
        "Gần đây, từ sau khi tắt thông báo điện thoại, tôi đã có thể tập trung học bài. Nhờ duy trì mỗi ngày một chút trong môi trường yên tĩnh, tôi cảm thấy vốn từ vựng dần tăng lên.",
        "Nghe đoạn chia sẻ N3 về thói quen tập trung và trả lời câu hỏi.",
        "Chú ý mẫu câu ～てから (sau khi làm...) và phó từ 次第に (dần dần).",
        [
            _q("q1", "multiple_choice", "Người nói đã làm gì để tập trung học hơn?", "Tắt thông báo điện thoại", "Câu đầu: スマホの通知をオフにしてから、勉強に集中できるようになりました。", ["Đổi trường học", "Tắt thông báo điện thoại", "Học vào nửa đêm"]),
            _q("q2", "fill_blank", "Điền danh từ N3 nghe được: 静かな___で毎日少しずつ続ける。", "環境", "Từ 'môi trường' là 環境 (かんきょう).", accepted=["かんきょう", "kankyou"], hint="Nghĩa là 'môi trường'"),
        ],
    ),
    _act(
        "ja-n2-cashless-trend", "ja", "N2", "Xu hướng thanh toán không tiền mặt (JLPT N2)", "trends",
        "short_passage", "inference", "ja-JP (Tokyo Standard)",
        "若者の間ではキャッシュレス決済が広がる傾向にある。会計の効率が上がる一方で、個人情報保護や災害時の通信障害への対応が新たな課題となっている。",
        "Trong giới trẻ có xu hướng thanh toán không tiền mặt ngày càng lan rộng. Trong khi hiệu suất thanh toán tăng lên, bảo vệ thông tin cá nhân và ứng phó sự cố mất mạng khi thiên tai lại trở thành thách thức mới.",
        "Nghe bản tin kinh tế - xã hội N2 và nhận diện hai mặt của vấn đề.",
        "Chú ý mẫu tương phản 一方で (mặt khác / trong khi đó).",
        [
            _q("q1", "multiple_choice", "Thách thức mới nào được nêu cùng với bảo vệ dữ liệu cá nhân?", "Ứng phó sự cố liên lạc khi có thiên tai", "Câu hai: 個人情報保護や災害時の通信障害への対応が新たな課題となっている。", ["Thiếu tiền xu", "Ứng phó sự cố liên lạc khi có thiên tai", "Giá điện thoại tăng"]),
            _q("q2", "fill_blank", "Điền danh từ N2 nghe được: 会計の___が上がる一方で。", "効率", "Từ 'hiệu suất' là 効率 (こうりつ).", accepted=["こうりつ", "kouritsu"], hint="Nghĩa là 'hiệu suất'"),
        ],
    ),
    _act(
        "ja-n1-data-governance", "ja", "N1", "Tính nhất quán dữ liệu & kiểm toán độc lập (JLPT N1)", "governance",
        "short_passage", "inference", "ja-JP (Tokyo Standard)",
        "複数のシステムを統合する際には、単なる移行速度にとどまらず、データの整合性をいかにして担保するかが喫緊の課題となる。第三者による検証を踏まえて、曖昧な運用基準を抜本的に是正すべきだ。",
        "Khi tích hợp nhiều hệ thống, bài toán cấp bách không chỉ dừng ở tốc độ chuyển đổi mà là làm sao bảo đảm tính nhất quán dữ liệu. Dựa trên kiểm chứng của bên thứ ba, cần chấn chỉnh triệt để các tiêu chuẩn vận hành mơ hồ.",
        "Nghe đoạn bình luận học thuật N1 và xác định trọng tâm lập luận.",
        "Chú ý các cấu trúc N1: ～にとどまらず (không chỉ dừng ở) và ～を踏まえて (dựa trên).",
        [
            _q("q1", "multiple_choice", "Theo tác giả, điều gì cần được đặt lên hàng đầu ngoài tốc độ chuyển đổi?", "Bảo đảm tính nhất quán của dữ liệu", "Câu gốc: データの整合性をいかにして担保するかが喫緊の課題となる。", ["Cắt giảm nhân sự kiểm thử", "Bảo đảm tính nhất quán của dữ liệu", "Giữ nguyên quy chuẩn mơ hồ"]),
            _q("q2", "fill_blank", "Điền động từ Hán tự N1 nghe được: 曖昧な運用基準を抜本的に___すべきだ。", "是正", "Động từ 'chấn chỉnh, khắc phục sai lệch' là 是正 (ぜせい).", accepted=["ぜせい", "zesei"], hint="Nghĩa là 'chấn chỉnh'"),
        ],
    ),

    # ==================================================================
    # KOREAN — TOPIK 1–6 (6 levels)
    # ==================================================================
    _act(
        "ko-topik1-library-study", "ko", "TOPIK 1", "Học ở thư viện cùng bạn (TOPIK 1)", "daily_life",
        "dialogue_comprehension", "detail", "ko-KR (Seoul Standard)",
        "A: 오늘 오후에 어디에 가요?\nB: 도서관에 가요. 친구하고 같이 한국어 책을 읽어요.\nA: 몇 시에 만나요?\nB: 두 시에 만나요.",
        "A: Chiều nay bạn đi đâu?\nB: Tôi đi thư viện. Tôi đọc sách tiếng Hàn cùng với bạn.\nA: Mấy giờ gặp nhau?\nB: Gặp nhau lúc hai giờ.",
        "Nghe đoạn hội thoại ngắn TOPIK 1 và trả lời câu hỏi địa điểm và thời gian.",
        "Nghe kỹ tiểu từ địa điểm 에 và số đếm giờ thuần Hàn 두 시 (2 giờ).",
        [
            _q("q1", "multiple_choice", "Chiều nay người B đi đâu?", "Thư viện (도서관)", "Người B nói: 도서관에 가요.", ["Chợ", "Thư viện (도서관)", "Bệnh viện"]),
            _q("q2", "fill_blank", "Hai người gặp nhau lúc mấy giờ? ___ 시에 만나요.", "두", "Câu cuối: 두 시에 만나요 (2 giờ).", accepted=["2", "du"], hint="Số giờ (tiếng Hàn hoặc số)"),
        ],
    ),
    _act(
        "ko-topik2-subway-umbrella", "ko", "TOPIK 2", "Thời tiết và đi tàu điện ngầm (TOPIK 2)", "daily_life",
        "dialogue_comprehension", "detail", "ko-KR (Seoul Standard)",
        "A: 오늘 오후에 비가 온다고 해서 우산을 준비했어요.\nB: 잘했어요. 출근 시간에는 길이 막혀서 지하철을 타는 게 더 빨라요.\nA: 맞아요, 그래서 십 분 일찍 출발할 거예요.",
        "A: Nghe nói chiều nay có mưa nên tôi đã chuẩn bị ô.\nB: Tốt quá. Giờ đi làm đường kẹt nên đi tàu điện ngầm nhanh hơn.\nA: Đúng vậy, vì thế tôi sẽ xuất phát sớm hơn mười phút.",
        "Nghe hội thoại TOPIK 2 về thời tiết và phương tiện đi lại.",
        "Chú ý nguyên nhân -아서/어서 (길이 막혀서: vì kẹt đường).",
        [
            _q("q1", "multiple_choice", "Vì sao người B khuyên đi tàu điện ngầm?", "Vì giờ đi làm đường bị kẹt xe", "Câu gốc: 출근 시간에는 길이 막혀서 지하철을 타는 게 더 빨라요.", ["Vì vé tàu miễn phí", "Vì giờ đi làm đường bị kẹt xe", "Vì không có xe buýt"]),
            _q("q2", "word_recognition", "Người A đã chuẩn bị vật gì vì trời sắp mưa?", "우산", "Câu đầu: 우산을 준비했어요 (đã chuẩn bị ô).", ["여권", "우산", "시계"], accepted=["usan"]),
        ],
    ),
    _act(
        "ko-topik3-reading-habit", "ko", "TOPIK 3", "Thói quen đọc sách trước khi ngủ (TOPIK 3)", "habits",
        "short_passage", "gist", "ko-KR (Seoul Standard)",
        "예전에는 잠들기 전까지 스마트폰을 보다가 늦게 자곤 했다. 하지만 두 달 전부터 종이책을 이십 분씩 읽는 습관을 들였다. 그 결과 수면의 질이 좋아지고 아침 집중력도 높아졌다.",
        "Trước đây tôi hay xem điện thoại đến tận lúc ngủ rồi ngủ muộn. Nhưng từ hai tháng trước tôi đã tập thói quen đọc sách giấy mỗi tối hai mươi phút. Kết quả là chất lượng giấc ngủ tốt hơn và sự tập trung buổi sáng cũng tăng lên.",
        "Nghe đoạn kể chuyện TOPIK 3 về thay đổi thói quen sinh hoạt.",
        "Chú ý từ chuyển ý 하지만 (nhưng) và kết quả sau 그 결과.",
        [
            _q("q1", "multiple_choice", "Người nói đã duy trì thói quen mới gì từ hai tháng trước?", "Đọc sách giấy 20 phút trước khi ngủ", "Câu hai: 종이책을 이십 분씩 읽는 습관을 들였다.", ["Chạy bộ ban đêm", "Đọc sách giấy 20 phút trước khi ngủ", "Nghe tin tức trên điện thoại"]),
            _q("q2", "fill_blank", "Điền danh từ TOPIK 3 nghe được: 그 결과 아침 ___도 높아졌다.", "집중력", "Câu kết: 아침 집중력도 높아졌다 (khả năng tập trung buổi sáng).", accepted=["jipjungnyeok"], hint="Nghĩa là 'khả năng tập trung'"),
        ],
    ),
    _act(
        "ko-topik4-work-life-balance", "ko", "TOPIK 4", "Cân bằng công việc và hiệu suất (TOPIK 4)", "workplace",
        "short_passage", "inference", "ko-KR (Seoul Standard)",
        "장시간 야근이 성과를 높인다고 믿는 경우가 많지만, 최근 조사에 따르면 무리한 근무는 오히려 업무 효율을 떨어뜨린다. 충분한 휴식을 통해 일과 삶의 균형을 유지하는 것이 장기 생산성에 도움이 된다.",
        "Nhiều người tin làm thêm giờ kéo dài sẽ tăng thành tích, nhưng theo khảo sát gần đây, làm việc quá sức trái lại làm giảm hiệu suất công việc. Duy trì cân bằng công việc và cuộc sống qua nghỉ ngơi đầy đủ mới có ích cho năng suất lâu dài.",
        "Nghe đoạn phân tích TOPIK 4 và xác định quan điểm chính.",
        "Chú ý phó từ 오히려 (trái lại) làm nổi bật lập luận đảo chiều.",
        [
            _q("q1", "multiple_choice", "Theo khảo sát gần đây, làm việc quá sức gây ra tác động gì?", "Trái lại làm giảm hiệu suất công việc", "Câu gốc: 무리한 근무는 오히려 업무 효율을 떨어뜨린다.", ["Tăng gấp đôi năng suất", "Trái lại làm giảm hiệu suất công việc", "Không ảnh hưởng gì"]),
            _q("q2", "fill_blank", "Điền từ TOPIK 4 nghe được: 일과 삶의 ___을 유지하는 것.", "균형", "Từ 'sự cân bằng' là 균형 (gyunhyeong).", accepted=["gyunhyeong"], hint="Nghĩa là 'sự cân bằng'"),
        ],
    ),
    _act(
        "ko-topik5-sustainable-policy", "ko", "TOPIK 5", "Tính bền vững và nguồn lực dài hạn (TOPIK 5)", "policy",
        "short_passage", "inference", "ko-KR (Seoul Standard)",
        "친환경 전환은 초기 설비 투자가 크다는 부담을 수반한다. 그럼에도 불구하고 안정적인 재원을 확보해 제도를 유연하게 설계한다면, 장기적인 지속 가능성과 지역 경제 활성화라는 두 목표를 동시에 달성할 수 있다.",
        "Chuyển đổi xanh kéo theo gánh nặng đầu tư thiết bị ban đầu lớn. Mặc dù vậy, nếu đảm bảo nguồn tài chính ổn định và thiết kế thể chế linh hoạt, có thể đồng thời đạt hai mục tiêu là tính bền vững dài hạn và kích thích kinh tế địa phương.",
        "Nghe bản tin chính sách TOPIK 5 và xác định điều kiện thành công.",
        "Chú ý cấu trúc chuyển ý 그럼에도 불구하고 (mặc dù vậy) và điều kiện -(으)ㄴ다면.",
        [
            _q("q1", "multiple_choice", "Hai mục tiêu nào được nêu có thể đạt đồng thời?", "Tính bền vững dài hạn và kích thích kinh tế địa phương", "Câu hai: 장기적인 지속 가능성과 지역 경제 활성화라는 두 목표를 동시에 달성할 수 있다.", ["Giảm đầu tư và đóng cửa nhà máy", "Tính bền vững dài hạn và kích thích kinh tế địa phương", "Tăng thuế và giảm nhân sự"]),
            _q("q2", "fill_blank", "Điền động từ TOPIK 5 nghe được: 안정적인 재원을 ___해 제도를 설계한다면.", "확보", "Từ 'đảm bảo (nguồn lực)' là 확보 (hwakbo).", accepted=["확보하다", "hwakbo"], hint="Nghĩa là 'đảm bảo nguồn tài chính'"),
        ],
    ),
    _act(
        "ko-topik6-policy-reality-gap", "ko", "TOPIK 6", "Khoảng cách giữa chính sách và thực tiễn (TOPIK 6)", "governance",
        "short_passage", "inference", "ko-KR (Seoul Standard)",
        "단기 수치 개선에만 매몰되면 구조적 위험을 간과하기 쉽다. 정책 목표와 현장 체감 사이의 괴리를 줄이려면, 법령 간 정합성을 면밀히 점검하고 현장의 목소리를 반영하는 상시 환류 체계를 구축해야 한다.",
        "Nếu chỉ sa vào cải thiện con số ngắn hạn thì rất dễ bỏ sót rủi ro cấu trúc. Để thu hẹp độ vênh giữa mục tiêu chính sách và thực tế tại cơ sở, cần kiểm tra tỉ mỉ tính nhất quán pháp lý và xây dựng hệ thống phản hồi thường trực lắng nghe thực tế.",
        "Nghe bài luận học thuật TOPIK 6 và phân tích giải pháp cốt lõi.",
        "Tập trung vào cặp từ khóa chuyên sâu: 간과하다 (bỏ sót), 괴리 (độ vênh), 정합성 (tính nhất quán).",
        [
            _q("q1", "multiple_choice", "Rủi ro nào xảy ra khi chỉ tập trung vào con số ngắn hạn?", "Dễ bỏ sót các rủi ro mang tính cấu trúc", "Câu đầu: 단기 수치 개선에만 매몰되면 구조적 위험을 간과하기 쉽다.", ["Thiếu dữ liệu thống kê", "Dễ bỏ sót các rủi ro mang tính cấu trúc", "Chi phí truyền thông giảm"]),
            _q("q2", "fill_blank", "Điền danh từ TOPIK 6 nghe được: 정책 목표와 현장 체감 사이의 ___를 줄이려면.", "괴리", "Từ 'sự xa rời, độ vênh' là 괴리 (goeri).", accepted=["goeri"], hint="Nghĩa là 'độ vênh'"),
        ],
    ),

    # ==================================================================
    # FRENCH — CEFR A1–C2 (6 levels)
    # ==================================================================
    _act(
        "fr-a1-bakery-morning", "fr", "A1", "À la boulangerie le matin (DELF A1)", "daily_life",
        "dialogue_comprehension", "detail", "fr-FR (Metropolitan French)",
        "Vendeuse : Bonjour ! Vous désirez ?\nClient : Bonjour madame. Je voudrais une baguette et deux croissants, s'il vous plaît.\nVendeuse : Très bien, ça fait trois euros quarante.\nClient : Merci beaucoup, bonne journée !",
        "Người bán: Xin chào! Quý khách muốn mua gì?\nKhách: Chào bà. Cho tôi một ổ bánh mì baguette và hai bánh sừng bò.\nNgười bán: Vâng, hết ba euro bốn mươi xu.\nKhách: Cảm ơn nhiều, chúc bà một ngày tốt lành!",
        "Nghe hội thoại A1 tại tiệm bánh Pháp và chọn thông tin chính xác.",
        "Nghe kỹ số lượng món (une / deux) và giá tiền (trois euros quarante).",
        [
            _q("q1", "multiple_choice", "Khách hàng mua bao nhiêu chiếc bánh sừng bò (croissants)?", "2", "Khách nói: 'une baguette et deux croissants'.", ["1", "2", "3"]),
            _q("q2", "word_recognition", "Ngoài bánh sừng bò, khách mua thêm gì?", "une baguette", "Khách mua 'une baguette'.", ["un gâteau", "une baguette", "du café"], accepted=["baguette"]),
        ],
    ),
    _act(
        "fr-a2-train-delay", "fr", "A2", "Annonce en gare (DELF A2)", "travel",
        "short_passage", "detail", "fr-FR (Metropolitan French)",
        "Attention s'il vous plaît. Le train à destination de Lyon, prévu à quatorze heures, aura un retard de quinze minutes. Il partira finalement de la voie six. Merci de votre compréhension.",
        "Xin chú ý. Chuyến tàu đi Lyon dự kiến lúc 14 giờ sẽ bị trễ 15 phút. Cuối cùng tàu sẽ khởi hành từ đường ray số 6. Cảm ơn sự thông cảm của quý khách.",
        "Nghe thông báo nhà ga A2 và nắm thời gian trễ cùng số đường ray.",
        "Nghe rõ các con số: quatorze heures (14h), quinze minutes (15 phút), voie six (đường ray 6).",
        [
            _q("q1", "multiple_choice", "Chuyến tàu đi Lyon bị trễ bao nhiêu phút?", "15 phút", "Thông báo nói: 'un retard de quinze minutes'.", ["10 phút", "15 phút", "20 phút"]),
            _q("q2", "fill_blank", "Tàu sẽ khởi hành từ đường ray số mấy? De la voie ___.", "six", "Thông báo: 'de la voie six'.", accepted=["6"], hint="Con số bằng tiếng Pháp hoặc số"),
        ],
    ),
    _act(
        "fr-b1-work-habits", "fr", "B1", "Organiser son apprentissage quotidien (DELF B1)", "learning",
        "short_passage", "gist", "fr-FR (Metropolitan French)",
        "Beaucoup d'apprenants abandonnent parce qu'ils veulent tout maîtriser en une semaine. À mon avis, la régularité reste beaucoup plus efficace : écouter dix minutes chaque matin et vérifier le vocabulaire le soir donne rapidement plus de confiance.",
        "Nhiều người học bỏ cuộc vì muốn nắm hết trong một tuần. Theo tôi, sự đều đặn hiệu quả hơn nhiều: nghe mười phút mỗi sáng và ôn từ vựng buổi tối nhanh chóng mang lại sự tự tin hơn.",
        "Nghe đoạn nêu quan điểm B1 và xác định lời khuyên của người nói.",
        "Chú ý cụm nêu quan điểm 'À mon avis' và tính từ so sánh 'plus efficace'.",
        [
            _q("q1", "multiple_choice", "Vì sao nhiều người học dễ bỏ cuộc theo người nói?", "Họ muốn làm chủ tất cả chỉ trong một tuần", "Câu đầu: 'parce qu'ils veulent tout maîtriser en une semaine'.", ["Tài liệu quá đắt", "Họ muốn làm chủ tất cả chỉ trong một tuần", "Họ không thích nghe nhạc"]),
            _q("q2", "fill_blank", "Điền danh từ B1 nghe được: la ___ reste beaucoup plus efficace.", "régularité", "Danh từ 'sự đều đặn' là régularité.", accepted=["regularite"], hint="Nghĩa là 'sự đều đặn'"),
        ],
    ),
    _act(
        "fr-b2-telework-cities", "fr", "B2", "L'essor du télétravail et les villes (DELF B2)", "work",
        "short_passage", "inference", "fr-FR (Metropolitan French)",
        "L'essor du télétravail transforme profondément les rythmes urbains. En revanche, bien qu'il réduise les trajets quotidiens, il pose de nouveaux enjeux pour la cohésion d'équipe et l'équilibre entre vie privée et professionnelle.",
        "Sự phát triển mạnh mẽ của làm việc từ xa đang biến đổi sâu sắc nhịp sống đô thị. Ngược lại, mặc dù nó giảm việc đi lại hằng ngày, nó lại đặt ra các thách thức mới cho sự gắn kết nhóm và cân bằng đời sống riêng - công việc.",
        "Nghe bài phân tích B2 về làm việc từ xa và nhận diện hai khía cạnh đối lập.",
        "Chú ý cặp cấu trúc tương phản 'En revanche' và 'bien que' (+ subjonctif).",
        [
            _q("q1", "multiple_choice", "Lợi ích nào của làm việc từ xa được nhắc đến?", "Giảm quãng đường đi lại hằng ngày", "Đoạn nghe nêu: 'bien qu'il réduise les trajets quotidiens'.", ["Tăng diện tích văn phòng", "Giảm quãng đường đi lại hằng ngày", "Loại bỏ nhu cầu họp nhóm"]),
            _q("q2", "fill_blank", "Điền danh từ B2 nghe được: il pose de nouveaux ___ pour la cohésion d'équipe.", "enjeux", "Danh từ 'thách thức / vấn đề trọng tâm' là enjeux.", accepted=["enjeu"], hint="Nghĩa là 'các thách thức trọng tâm'"),
        ],
    ),
    _act(
        "fr-c1-public-arbitrage", "fr", "C1", "Arbitrages budgétaires et financements pérennes (DALF C1)", "policy",
        "short_passage", "inference", "fr-FR (Metropolitan French)",
        "Toute politique publique suppose un arbitrage délicat entre urgences immédiates et investissements structurants. Néanmoins, en dépit de contraintes fiscales réelles, seul un financement pérenne permet d'éviter l'écueil de réformes inachevées.",
        "Mọi chính sách công đều đòi hỏi sự đánh đổi tinh tế giữa nhu cầu cấp bách trước mắt và đầu tư nền tảng. Tuy nhiên, bất chấp ràng buộc ngân sách thực tế, chỉ nguồn tài chính lâu bền mới tránh được cạm bẫy của những cải cách dang dở.",
        "Nghe đoạn bình luận chính sách DALF C1 và xác định điều kiện then chốt.",
        "Chú ý các từ nối học thuật 'Néanmoins' và 'en dépit de'.",
        [
            _q("q1", "multiple_choice", "Theo tác giả, yếu tố nào giúp tránh cải cách dang dở?", "Nguồn tài chính ổn định lâu bền (financement pérenne)", "Câu kết: 'seul un financement pérenne permet d'éviter l'écueil de réformes inachevées'.", ["Giảm toàn bộ thuế", "Nguồn tài chính ổn định lâu bền (financement pérenne)", "Tăng số lượng báo cáo"]),
            _q("q2", "fill_blank", "Điền danh từ C1 nghe được: permet d'éviter l'___ de réformes inachevées.", "écueil", "Danh từ 'cạm bẫy / chướng ngại' là écueil.", accepted=["ecueil"], hint="Nghĩa là 'cạm bẫy cần tránh'"),
        ],
    ),
    _act(
        "fr-c2-intellectual-probity", "fr", "C2", "Probité intellectuelle et vérification (DALF C2)", "academic",
        "short_passage", "inference", "fr-FR (Metropolitan French)",
        "Force est de constater que la vitesse de circulation des discours simplistes exacerbe la défiance envers l'expertise. Au demeurant, la probité intellectuelle impose de circonscrire rigoureusement la portée de chaque preuve avant de conclure.",
        "Không thể không thừa nhận rằng tốc độ lan truyền của các diễn ngôn đơn giản hóa khoét sâu sự hoài nghi giới chuyên môn. Xét cho cùng, sự liêm chính học thuật đòi hỏi phải khoanh vùng chặt chẽ phạm vi của mỗi bằng chứng trước khi kết luận.",
        "Nghe bài bình luận DALF C2 và nắm sắc thái lập luận cao cấp.",
        "Chú ý mở đầu 'Force est de constater' và động từ học thuật 'exacerber' / 'circonscrire'.",
        [
            _q("q1", "multiple_choice", "Sự liêm chính học thuật (probité intellectuelle) yêu cầu điều gì?", "Khoanh vùng chặt chẽ phạm vi giá trị của bằng chứng trước khi kết luận", "Câu kết: 'impose de circonscrire rigoureusement la portée de chaque preuve'.", ["Tránh xuất bản nghiên cứu", "Khoanh vùng chặt chẽ phạm vi giá trị của bằng chứng trước khi kết luận", "Rút ngắn mọi bài báo"]),
            _q("q2", "fill_blank", "Điền động từ C2 nghe được: impose de ___ rigoureusement la portée de chaque preuve.", "circonscrire", "Động từ 'khoanh vùng phạm vi' là circonscrire.", hint="Động từ bắt đầu bằng cir-"),
        ],
    ),

    # ==================================================================
    # GERMAN — CEFR A1–C2 (6 levels)
    # ==================================================================
    _act(
        "de-a1-cafe-greeting", "de", "A1", "Im Café bestellen (Goethe A1)", "daily_life",
        "dialogue_comprehension", "detail", "de-DE (Standard German)",
        "Kellner: Guten Tag! Was möchten Sie trinken?\nGast: Guten Tag. Ich möchte bitte einen Kaffee und ein Glas Wasser.\nKellner: Kommt sofort. Möchten Sie auch ein Stück Kuchen?\nGast: Nein, danke, nur die Getränke.",
        "Phục vụ: Xin chào! Quý khách muốn uống gì?\nKhách: Xin chào. Cho tôi một ly cà phê và một ly nước lọc.\nPhục vụ: Có ngay ạ. Quý khách có muốn thêm một miếng bánh ngọt không?\nKhách: Không, cảm ơn, chỉ đồ uống thôi.",
        "Nghe hội thoại A1 trong quán cà phê và chọn đáp án đúng.",
        "Chú ý mẫu câu lịch sự 'Ich möchte...' và lời từ chối 'Nein, danke'.",
        [
            _q("q1", "multiple_choice", "Khách gọi những gì?", "Cà phê và một ly nước", "Khách nói: 'einen Kaffee und ein Glas Wasser'.", ["Trà và bánh ngọt", "Cà phê và một ly nước", "Nước cam và bánh mì"]),
            _q("q2", "multiple_choice", "Khách có gọi bánh ngọt không?", "Không", "Khách trả lời: 'Nein, danke, nur die Getränke.'", ["Có", "Không"]),
        ],
    ),
    _act(
        "de-a2-doctor-appointment", "de", "A2", "Einen Termin verschieben (Goethe A2)", "health",
        "dialogue_comprehension", "detail", "de-DE (Standard German)",
        "Patient: Guten Tag, ich habe morgen um zehn Uhr einen Arzttermin, aber ich muss ihn leider verschieben.\nPraxis: Kein Problem. Passt Ihnen Donnerstag um vierzehn Uhr?\nPatient: Ja, wunderbar. Muss ich meine Gesundheitskarte mitbringen?\nPraxis: Ja, bitte unbedingt.",
        "Bệnh nhân: Xin chào, ngày mai lúc 10 giờ tôi có lịch khám bác sĩ, nhưng tiếc là tôi phải dời lịch.\nPhòng khám: Không vấn đề gì. Thứ Năm lúc 14 giờ có hợp với bạn không?\nBệnh nhân: Vâng, tuyệt vời. Tôi có cần mang thẻ bảo hiểm y tế không?\nPhòng khám: Có, vui lòng nhất định mang theo.",
        "Nghe hội thoại A2 dời lịch khám bệnh và điền thông tin chính xác.",
        "Nghe rõ ngày giờ mới (Donnerstag, vierzehn Uhr) và giấy tờ cần mang.",
        [
            _q("q1", "multiple_choice", "Lịch hẹn mới được chuyển sang khi nào?", "Thứ Năm lúc 14:00", "Phòng khám đề xuất: 'Donnerstag um vierzehn Uhr'.", ["Thứ Ba lúc 10:00", "Thứ Năm lúc 14:00", "Thứ Sáu lúc 16:00"]),
            _q("q2", "fill_blank", "Điền động từ A2 nghe được: ich muss ihn leider ___.", "verschieben", "'verschieben' nghĩa là dời lịch / hoãn sang lúc khác.", hint="Nghĩa là 'dời lịch'"),
        ],
    ),
    _act(
        "de-b1-learning-routine", "de", "B1", "Regelmäßig Deutsch üben (Goethe B1)", "learning",
        "short_passage", "gist", "de-DE (Standard German)",
        "Obwohl ich im Beruf sehr beschäftigt bin, übe ich jeden Morgen fünfzehn Minuten Deutsch. Weil ich laut lese und neue Wörter sofort wiederhole, hat sich meine Aussprache spürbar verbessert.",
        "Mặc dù rất bận rộn trong công việc, mỗi sáng tôi vẫn luyện tiếng Đức mười lăm phút. Vì tôi đọc to và ôn ngay từ mới nên phát âm của tôi đã cải thiện rõ rệt.",
        "Nghe đoạn chia sẻ B1 và nắm mối quan hệ nhượng bộ - nguyên nhân.",
        "Chú ý mệnh đề phụ với Obwohl và Weil (động từ chia đẩy xuống cuối câu).",
        [
            _q("q1", "multiple_choice", "Người nói dành bao nhiêu thời gian mỗi sáng để luyện tiếng Đức?", "15 phút", "Câu đầu: 'jeden Morgen fünfzehn Minuten Deutsch'.", ["5 phút", "15 phút", "45 phút"]),
            _q("q2", "fill_blank", "Điền động từ B1 nghe được: hat sich meine Aussprache spürbar ___.", "verbessert", "'verbessern' nghĩa là cải thiện (phân từ quá khứ: verbessert).", hint="Phân từ của 'cải thiện'"),
        ],
    ),
    _act(
        "de-b2-urban-mobility", "de", "B2", "Nachhaltige Stadtplanung (Goethe B2)", "urban_planning",
        "short_passage", "inference", "de-DE (Standard German)",
        "Trotz begrenzter Budgets setzen immer mehr Städte auf geschützte Radwege und zuverlässige Buslinien. Solche Maßnahmen senken den Verkehrslärm erheblich und fördern zugleich eine nachhaltige Mobilität.",
        "Bất chấp ngân sách hạn hẹp, ngày càng nhiều thành phố đầu tư vào làn xe đạp an toàn và tuyến xe buýt đáng tin cậy. Các biện pháp như vậy giảm đáng kể tiếng ồn giao thông đồng thời thúc đẩy di chuyển bền vững.",
        "Nghe đoạn bình luận B2 về quy hoạch đô thị bền vững.",
        "Chú ý giới từ 'Trotz' (+ Genitiv) và cặp động từ 'senken' / 'fördern'.",
        [
            _q("q1", "multiple_choice", "Lợi ích nào được nhắc đến bên cạnh di chuyển bền vững?", "Giảm đáng kể tiếng ồn giao thông", "Câu hai: 'senken den Verkehrslärm erheblich'.", ["Tăng chỗ đậu ô tô", "Giảm đáng kể tiếng ồn giao thông", "Miễn phí xăng dầu"]),
            _q("q2", "fill_blank", "Điền tính từ B2 nghe được: fördern zugleich eine ___ Mobilität.", "nachhaltige", "'nachhaltig' nghĩa là bền vững.", accepted=["nachhaltig"], hint="Nghĩa là 'bền vững'"),
        ],
    ),
    _act(
        "de-c1-cause-vs-correlation", "de", "C1", "Ursache und Korrelation unterscheiden (Goethe C1)", "research",
        "short_passage", "inference", "de-DE (Standard German)",
        "Angesichts der Flut an Online-Statistiken muss ein seriöser Bericht klar zwischen Ursache und Korrelation differenzieren. Nur wenn Behauptungen mit stichhaltigen Belegen untermauert werden, bleiben sie wissenschaftlich tragfähig.",
        "Trước làn sóng số liệu trực tuyến, một báo cáo nghiêm túc phải tách bạch rõ giữa nhân quả và tương quan. Chỉ khi nhận định được củng cố bằng bằng chứng vững chắc thì mới đứng vững về mặt khoa học.",
        "Nghe bài phân tích khoa học C1 và xác định yêu cầu phương pháp luận.",
        "Chú ý các động từ học thuật 'differenzieren' và 'untermauern'.",
        [
            _q("q1", "multiple_choice", "Một báo cáo nghiêm túc cần tách bạch rõ hai khái niệm nào?", "Nhân quả (Ursache) và tương quan (Korrelation)", "Câu đầu: 'klar zwischen Ursache und Korrelation differenzieren'.", ["Chi phí và doanh thu", "Nhân quả (Ursache) và tương quan (Korrelation)", "Lý thuyết và dịch thuật"]),
            _q("q2", "fill_blank", "Điền tính từ C1 nghe được: mit ___ Belegen untermauert werden.", "stichhaltigen", "'stichhaltig' nghĩa là vững chắc, có sức thuyết phục.", accepted=["stichhaltig"], hint="Nghĩa là 'vững chắc'"),
        ],
    ),
    _act(
        "de-c2-institutional-corrective", "de", "C2", "Fehlanreize und demokratische Korrektive (Goethe C2)", "governance",
        "short_passage", "inference", "de-DE (Standard German)",
        "Wenngleich einfache Kennzahlen Transparenz versprechen, können unbedachte Fehlanreize das eigentliche Reformziel konterkarieren. Unabhängige Prüfinstanzen sind mithin als Korrektiv unabdingbar.",
        "Dẫu rằng các chỉ số đơn giản hứa hẹn tính minh bạch, những cơ chế khuyến khích sai lệch có thể làm phản tác dụng mục tiêu cải cách thực chất. Do đó các cơ quan kiểm định độc lập là cơ chế hiệu chỉnh tuyệt đối không thể thiếu.",
        "Nghe đoạn bình luận học thuật C2 và rút ra kết luận chính.",
        "Chú ý liên từ 'Wenngleich' (dẫu rằng) và phó từ kết luận 'mithin' (do đó).",
        [
            _q("q1", "multiple_choice", "Điều gì có thể làm phản tác dụng mục tiêu cải cách?", "Các cơ chế khuyến khích sai lệch (Fehlanreize)", "Câu đầu: 'können unbedachte Fehlanreize das eigentliche Reformziel konterkarieren'.", ["Kiểm định độc lập", "Các cơ chế khuyến khích sai lệch (Fehlanreize)", "Quá nhiều minh bạch"]),
            _q("q2", "fill_blank", "Điền tính từ C2 nghe được: sind mithin als Korrektiv ___.", "unabdingbar", "'unabdingbar' nghĩa là tuyệt đối không thể thiếu.", hint="Nghĩa là 'tuyệt đối không thể thiếu'"),
        ],
    ),

    # ==================================================================
    # SPANISH — CEFR A1–C2 (6 levels)
    # ==================================================================
    _act(
        "es-a1-cafe-intro", "es", "A1", "Presentarse en clase de español (DELE A1)", "daily_life",
        "dialogue_comprehension", "detail", "es-419 (Neutral Latin American)",
        "A: ¡Hola! Soy Carlos. ¿De dónde eres?\nB: ¡Hola, Carlos! Soy Linh, de Vietnam. Estudio español todos los días.\nA: ¡Qué bien! ¿Te gusta leer en español?\nB: Sí, leo historias cortas por la mañana.",
        "A: Xin chào! Mình là Carlos. Bạn đến từ đâu?\nB: Chào Carlos! Mình là Linh, từ Việt Nam. Mình học tiếng Tây Ban Nha mỗi ngày.\nA: Tuyệt quá! Bạn có thích đọc bằng tiếng Tây Ban Nha không?\nB: Có, buổi sáng mình đọc truyện ngắn.",
        "Nghe hội thoại làm quen A1 và trả lời 2 câu hỏi.",
        "Chú ý động từ 'ser' (soy/eres) và thời điểm đọc truyện (por la mañana).",
        [
            _q("q1", "multiple_choice", "Linh đọc truyện ngắn tiếng Tây Ban Nha vào lúc nào?", "Buổi sáng", "Linh nói: 'leo historias cortas por la mañana'.", ["Buổi sáng", "Buổi trưa", "Ban đêm"]),
            _q("q2", "word_recognition", "Linh đến từ quốc gia nào?", "Vietnam", "Linh giới thiệu: 'Soy Linh, de Vietnam.'", ["España", "México", "Vietnam"]),
        ],
    ),
    _act(
        "es-a2-hotel-booking", "es", "A2", "Confirmar una reserva de hotel (DELE A2)", "travel",
        "dialogue_comprehension", "detail", "es-419 (Neutral Latin American)",
        "Recepción: Buenas tardes, Hotel Sol. ¿En qué puedo ayudarle?\nCliente: Hola, tengo una reserva para dos noches desde el viernes. ¿El desayuno está incluido?\nRecepción: Sí, el desayuno se sirve de siete a diez en el primer piso.",
        "Lễ tân: Chào buổi chiều, Khách sạn Sol. Tôi có thể giúp gì?\nKhách: Xin chào, tôi có đặt phòng hai đêm từ thứ Sáu. Bữa sáng có bao gồm không?\nLễ tân: Có ạ, bữa sáng phục vụ từ 7 giờ đến 10 giờ ở tầng một.",
        "Nghe hội thoại A2 tại khách sạn và xác nhận thông tin đặt phòng.",
        "Nghe rõ số đêm (dos noches) và khung giờ ăn sáng (de siete a diez).",
        [
            _q("q1", "multiple_choice", "Khách đặt phòng cho bao nhiêu đêm?", "2 đêm", "Khách nói: 'una reserva para dos noches'.", ["1 đêm", "2 đêm", "3 đêm"]),
            _q("q2", "fill_blank", "Điền danh từ A2 nghe được: ¿El ___ está incluido?", "desayuno", "'el desayuno' nghĩa là bữa sáng.", hint="Nghĩa là 'bữa sáng'"),
        ],
    ),
    _act(
        "es-b1-fact-check-habit", "es", "B1", "Comprobar fuentes fiables (DELE B1)", "media",
        "short_passage", "gist", "es-419 (Neutral Latin American)",
        "Muchas personas comparten noticias en redes sociales sin leer el artículo completo. Sin embargo, conviene comprobar siempre si la fuente es fiable antes de reenviar cualquier mensaje.",
        "Nhiều người chia sẻ tin tức trên mạng xã hội mà không đọc hết bài báo. Tuy nhiên, luôn nên kiểm tra xem nguồn có đáng tin cậy hay không trước khi chuyển tiếp bất kỳ tin nhắn nào.",
        "Nghe đoạn khuyên về kiểm chứng tin tức B1 và trả lời câu hỏi.",
        "Chú ý cụm chuyển ý 'Sin embargo' và động từ 'comprobar' (kiểm chứng).",
        [
            _q("q1", "multiple_choice", "Lời khuyên chính của đoạn nghe là gì?", "Luôn kiểm tra độ tin cậy của nguồn trước khi chia sẻ", "Câu hai: 'conviene comprobar siempre si la fuente es fiable'.", ["Xóa mạng xã hội", "Luôn kiểm tra độ tin cậy của nguồn trước khi chia sẻ", "Chỉ đọc tiêu đề"]),
            _q("q2", "fill_blank", "Điền tính từ B1 nghe được: si la fuente es ___.", "fiable", "'fiable' nghĩa là đáng tin cậy.", hint="Nghĩa là 'đáng tin cậy'"),
        ],
    ),
    _act(
        "es-b2-sustainable-tourism", "es", "B2", "Turismo sostenible y consenso local (DELE B2)", "sustainability",
        "short_passage", "inference", "es-419 (Neutral Latin American)",
        "El turismo genera ingresos importantes; en cambio, sin medidas claras puede encarecer la vivienda local. Por lo tanto, resulta imprescindible fomentar un modelo sostenible construido mediante consenso con los vecinos.",
        "Du lịch tạo nguồn thu quan trọng; trái lại nếu thiếu biện pháp rõ ràng có thể đẩy giá nhà địa phương lên cao. Do đó, việc thúc đẩy mô hình bền vững xây dựng qua đồng thuận với cư dân là điều thiết yếu.",
        "Nghe đoạn phân tích B2 về du lịch bền vững và rút ra kết luận.",
        "Chú ý cặp nối tương phản - hệ quả: 'en cambio' và 'Por lo tanto'.",
        [
            _q("q1", "multiple_choice", "Rủi ro nào có thể xảy ra nếu du lịch thiếu biện pháp điều tiết?", "Làm tăng giá nhà ở của người dân địa phương", "Câu đầu: 'sin medidas claras puede encarecer la vivienda local'.", ["Giảm số chuyến bay", "Làm tăng giá nhà ở của người dân địa phương", "Đóng cửa bảo tàng"]),
            _q("q2", "fill_blank", "Điền danh từ B2 nghe được: construido mediante ___ con los vecinos.", "consenso", "'consenso' nghĩa là sự đồng thuận.", hint="Nghĩa là 'sự đồng thuận'"),
        ],
    ),
    _act(
        "es-c1-digital-gap", "es", "C1", "Cerrar la brecha digital (DELE C1)", "society",
        "short_passage", "inference", "es-419 (Neutral Latin American)",
        "Si bien la digitalización agiliza los servicios públicos, también puede profundizar la brecha entre zonas urbanas y rurales. Asimismo, conviene matizar las estadísticas nacionales con datos regionales para respaldar inversiones justas.",
        "Tuy số hóa giúp dịch vụ công nhanh gọn hơn, nó cũng có thể khoét sâu khoảng cách giữa thành thị và nông thôn. Đồng thời, nên làm rõ sắc thái thống kê quốc gia bằng dữ liệu từng vùng để củng cố các khoản đầu tư công bằng.",
        "Nghe đoạn phân tích xã hội C1 và nắm sắc thái lập luận.",
        "Chú ý cấu trúc nhượng bộ 'Si bien' và động từ học thuật 'matizar' / 'respaldar'.",
        [
            _q("q1", "multiple_choice", "Vì sao cần bổ sung dữ liệu theo từng vùng bên cạnh thống kê quốc gia?", "Để làm rõ sắc thái và củng cố phân bổ đầu tư công bằng", "Câu hai: 'matizar las estadísticas nacionales con datos regionales para respaldar inversiones justas'.", ["Để giảm chi phí khảo sát", "Để làm rõ sắc thái và củng cố phân bổ đầu tư công bằng", "Để thay thế dịch vụ công"]),
            _q("q2", "fill_blank", "Điền danh từ C1 nghe được: profundizar la ___ entre zonas urbanas y rurales.", "brecha", "'la brecha' nghĩa là khoảng cách chênh lệch.", hint="Nghĩa là 'khoảng cách chênh lệch'"),
        ],
    ),
    _act(
        "es-c2-scientific-scrutiny", "es", "C2", "Causalidad y escrutinio riguroso (DELE C2)", "research",
        "short_passage", "inference", "es-419 (Neutral Latin American)",
        "Cabe destacar que confundir correlación con causalidad conduce con frecuencia a decisiones contraproducentes. No en vano la probidad científica exige someter cada hipótesis a un escrutinio independiente antes de darla por incontestable.",
        "Đáng chú ý là nhầm lẫn giữa tương quan và nhân quả thường dẫn tới các quyết định phản tác dụng. Không phải ngẫu nhiên mà sự liêm chính khoa học đòi hỏi mọi giả thuyết phải qua kiểm định độc lập trước khi coi là không thể tranh cãi.",
        "Nghe đoạn diễn ngôn học thuật C2 và xác định chuẩn mực khoa học được nhấn mạnh.",
        "Chú ý mở đầu 'Cabe destacar que' và cụm 'No en vano' (không phải ngẫu nhiên mà).",
        [
            _q("q1", "multiple_choice", "Hệ quả của việc nhầm tương quan với nhân quả là gì?", "Thường dẫn đến các quyết định phản tác dụng", "Câu đầu: 'conduce con frecuencia a decisiones contraproducentes'.", ["Giúp nghiên cứu nhanh hơn", "Thường dẫn đến các quyết định phản tác dụng", "Loại bỏ nhu cầu kiểm định"]),
            _q("q2", "fill_blank", "Điền danh từ C2 nghe được: someter cada hipótesis a un ___ independiente.", "escrutinio", "'escrutinio' nghĩa là sự soi xét kiểm định kỹ lưỡng.", hint="Nghĩa là 'sự kiểm định kỹ lưỡng'"),
        ],
    ),
]
