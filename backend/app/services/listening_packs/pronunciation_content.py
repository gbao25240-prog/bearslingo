"""Part 29 – Curated Pronunciation Practice Drills across all 7 languages and all 41 levels.

Covers all language-specific phonetic domains:
  - English: phonemes, word_stress, connected_speech, intonation
  - Chinese (HSK 2.0): tones, initials_finals, tone_combinations
  - Japanese (JLPT): mora, long_vowels, double_consonants, pitch_accent
  - Korean (TOPIK): syllable_pronunciation, batchim, sound_changes
  - French: nasal_vowels, liaison, rhythm
  - German: vowel_length, consonants, word_stress
  - Spanish: vowels_consonants, word_stress, intonation
"""

from __future__ import annotations

from typing import Any


def _p(
    slug: str,
    lang: str,
    level: str,
    title: str,
    target_text: str,
    pron_guide: str,
    meaning_vi: str,
    focus_category: str,
    coaching_notes: str,
    common_errors: str,
    minimal_pairs: list[str],
    topic: str,
    accent: str,
) -> dict[str, Any]:
    return {
        "slug": slug,
        "language_code": lang,
        "level_code": level,
        "title": title,
        "target_text": target_text,
        "pronunciation_guide": pron_guide,
        "meaning_vi": meaning_vi,
        "focus_category": focus_category,
        "coaching_notes": coaching_notes,
        "common_errors": common_errors,
        "minimal_pairs": minimal_pairs,
        "topic": topic,
        "accent": accent,
    }


PRONUNCIATION_ITEMS_PACK: list[dict[str, Any]] = [
    # ==================================================================
    # ENGLISH (A1–C2)
    # ==================================================================
    _p(
        "en-a1-phonemes-short-long-i", "en", "A1", "Phân biệt /ɪ/ ngắn, /iː/ dài và âm /θ/",
        "I think this seat is free.", "/aɪ θɪŋk ðɪs siːt ɪz friː/",
        "Tôi nghĩ chỗ ngồi này còn trống.", "phonemes",
        "Đặt nhẹ đầu lưỡi giữa hai răng cho âm /θ/ trong 'think'; kéo căng môi cho /iː/ ở 'seat' và 'free', thả lỏng nhanh cho /ɪ/ ở 'this' và 'is'.",
        "Người học Việt hay đọc 'think' thành 'tinh/sinh' và đọc 'seat' giống 'sit'.",
        ["sit /sɪt/ ↔ seat /siːt/", "ship /ʃɪp/ ↔ sheep /ʃiːp/", "think /θɪŋk/ ↔ sink /sɪŋk/"],
        "phonetics", "en-US (General American)",
    ),
    _p(
        "en-a2-word-stress-record", "en", "A2", "Trọng âm danh từ vs. động từ 2 âm tiết",
        "We need to present a clear project report.", "/wiː niːd tuː prɪˈzent ə klɪr ˈprɑː.dʒekt rɪˈpɔːrt/",
        "Chúng ta cần trình bày một báo cáo dự án rõ ràng.", "word_stress",
        "Động từ 'preSENT' nhấn âm 2, còn danh từ 'PROject' nhấn âm 1. Âm không nhấn đọc ngắn và nhẹ hơn (giảm về /ə/ hoặc /ɪ/).",
        "Nhấn đều cả hai âm tiết như tiếng Việt khiến câu thiếu nhịp điệu tiếng Anh.",
        ["PREsent (n) ↔ preSENT (v)", "REcord (n) ↔ reCORD (v)", "PROject (n) ↔ proJECT (v)"],
        "work", "en-US (General American)",
    ),
    _p(
        "en-b1-connected-speech-linking", "en", "B1", "Nối âm phụ âm–nguyên âm (Connected Speech)",
        "Let us wrap up an hour early if everyone agrees.", "/ˈlet‿əs ˈræp‿ʌp ən‿ˈaʊ.ər ˈɜːr.li ɪf ˈev.ri.wʌn əˈɡriːz/",
        "Hãy kết thúc sớm hơn một tiếng nếu mọi người đồng ý.", "connected_speech",
        "Nối mượt phụ âm cuối sang nguyên âm đầu của từ tiếp theo: 'wrap‿up' (/ræpʌp/), 'an‿hour' (/ənaʊər/). Không ngắt rời từng từ cứng nhắc.",
        "Nuốt mất phụ âm cuối /p/ hoặc /t/ khiến từ bị cụt âm và khó hiểu.",
        ["wrap up → /ræp‿ʌp/", "an hour → /ən‿ˈaʊ.ər/", "check it out → /tʃek‿ɪt‿aʊt/"],
        "workplace", "en-US (General American)",
    ),
    _p(
        "en-b2-intonation-contrast", "en", "B2", "Ngữ điệu câu hỏi đuôi & nhấn tương phản",
        "The design looks polished, doesn't it, yet the data is incomplete.", "/ðə dɪˈzaɪn lʊks ˈpɑː.lɪʃt | ˈdʌz.ənt ɪt ↘ | jet ðə ˈdeɪ.tə ɪz ˌɪn.kəmˈpliːt/",
        "Thiết kế trông trau chuốt nhỉ, nhưng dữ liệu vẫn chưa đầy đủ.", "intonation",
        "Hạ giọng ở 'doesn't it ↘' khi chờ đồng tình; nâng nhẹ cao độ trên cặp từ tương phản 'polished' và 'incomplete'.",
        "Đọc phẳng đều cả câu dài làm mất sắc thái tranh luận và thái độ người nói.",
        ["doesn't it? ↗ (hỏi thật)", "doesn't it. ↘ (xác nhận đồng tình)"],
        "communication", "en-US (General American)",
    ),
    _p(
        "en-c1-academic-stress-rhythm", "en", "C1", "Trọng âm từ học thuật đa âm tiết & nối nhịp",
        "Methodological oversight prevents systemic blind spots.", "/ˌmeθ.ə.dəˈlɑː.dʒɪ.kəl ˈoʊ.vər.saɪt prɪˈvents sɪˈstem.ɪk ˈblaɪnd spɑːts/",
        "Sự giám sát phương pháp luận ngăn ngừa những điểm mù hệ thống.", "connected_speech",
        "Giữ rõ trọng âm phụ và chính ở từ dài: me-tho-do-LO-gi-cal; đọc gọn cụm phụ âm cuối /nts/ và /ts/ không thêm nguyên âm thừa.",
        "Đọc nhầm trọng âm sang âm đầu ở các tính từ đuôi '-ical' và bỏ sót đuôi số nhiều /s/.",
        ["method /ˈmeθ.əd/ → methodological /ˌmeθ.ə.dəˈlɑː.dʒɪ.kəl/", "system → systemic /sɪˈstem.ɪk/"],
        "academic", "en-US (General American)",
    ),
    _p(
        "en-c2-rhetorical-cadence", "en", "C2", "Nhịp điệu hùng biện & nhấn trọng tâm ý (Focus Stress)",
        "Metrics illuminate performance only while they remain descriptive rather than coercive.",
        "/ˈmet.rɪks ɪˈluː.mə.neɪt pərˈfɔːr.məns | ˈoʊn.li waɪl ðeɪ rɪˈmeɪn dɪˈskrɪp.tɪv ↗ | ˈræð.ər ðæn koʊˈɜːr.sɪv ↘/",
        "Thước đo chỉ soi sáng hiệu quả chừng nào chúng mang tính mô tả chứ không cưỡng ép.", "intonation",
        "Ngắt cụm ý (thought groups) tự nhiên sau 'performance' và 'descriptive'; đối lập cao độ rõ giữa 'deSCRIPtive' và 'coERcive'.",
        "Đọc liền một hơi không ngắt nhịp làm người nghe không bắt kịp cấu trúc tương phản tinh tế.",
        ["deSCRIPtive ↗ vs. coERcive ↘"],
        "rhetoric", "en-US (General American)",
    ),

    # ==================================================================
    # CHINESE — HSK 2.0 (HSK 1–6)
    # ==================================================================
    _p(
        "zh-hsk1-four-tones", "zh", "HSK 1", "Bốn thanh điệu cơ bản tiếng Trung (HSK 1)",
        "妈妈喝热茶，我吃米饭。", "Māma hē rè chá, wǒ chī mǐfàn.",
        "Mẹ uống trà nóng, tôi ăn cơm.", "tones",
        "Thanh 1 (mā, hē, chī) cao ngang đều; thanh 2 (chá) đi lên dứt khoát; thanh 3 (wǒ, mǐ) hạ trầm; thanh 4 (rè, fàn) rơi mạnh và gọn.",
        "Đọc thanh 1 bị tụt giọng hoặc nhầm thanh 2 với thanh 3 khi nói nhanh.",
        ["mā (mẹ) / má (gai) / mǎ (ngựa) / mà (mắng)", "chī (ăn) ↔ chí (trì)"],
        "phonetics", "zh-CN (Putonghua)",
    ),
    _p(
        "zh-hsk2-retroflex-vs-flat", "zh", "HSK 2", "Phân biệt âm uốn lưỡi zh/ch/sh và z/c/s (HSK 2)",
        "我早上坐车去超市买水果。", "Wǒ zǎoshang zuòchē qù chāoshì mǎi shuǐguǒ.",
        "Buổi sáng tôi đi xe đến siêu thị mua trái cây.", "initials_finals",
        "Âm z/c/s (zǎo, zuò) để đầu lưỡi thẳng chạm mặt sau răng cửa; âm zh/ch/sh (chē, chāoshì, shuǐ) cong đầu lưỡi về phía ngạc cứng.",
        "Trộn lẫn z với zh hoặc không bật hơi đủ mạnh ở âm ch (chē, chāo).",
        ["zǎo (sớm) ↔ zhǎo (tìm)", "sì (4) ↔ shì (là)", "cì (lần) ↔ chī (ăn)"],
        "daily_life", "zh-CN (Putonghua)",
    ),
    _p(
        "zh-hsk3-third-tone-sandhi", "zh", "HSK 3", "Biến điệu thanh 3 liên tiếp (HSK 3)",
        "你好，我可以买两本好书吗？", "Nǐ hǎo, wǒ kěyǐ mǎi liǎng běn hǎo shū ma? (đọc: ní hǎo, wó kéyǐ mǎi liáng běn hǎo shū ma)",
        "Xin chào, tôi có thể mua hai quyển sách hay không?", "tone_combinations",
        "Khi hai âm thanh 3 đứng cạnh nhau, âm đầu biến thành thanh 2 (nǐ hǎo → ní hǎo, kěyǐ → kéyǐ); thanh 3 đứng trước thanh 1/2/4 chỉ đọc nửa thanh 3 trầm.",
        "Đọc nguyên vẹn thanh 3 uốn cong cả hai chữ khiến câu bị giật cục, thiếu tự nhiên.",
        ["你好 nǐ hǎo → ní hǎo", "可以 kěyǐ → kéyǐ", "两本 liǎng běn → liáng běn"],
        "communication", "zh-CN (Putonghua)",
    ),
    _p(
        "zh-hsk4-yi-bu-tone-change", "zh", "HSK 4", "Biến điệu của 一 (yī) và 不 (bù) (HSK 4)",
        "这件事并不容易，但一定不要放弃。", "Zhè jiàn shì bìng bù róngyì, dàn yídìng búyào fàngqì.",
        "Việc này hoàn toàn không dễ, nhưng nhất định đừng bỏ cuộc.", "tone_combinations",
        "Trước thanh 4: 不 đọc thanh 2 (búyào), 一 đọc thanh 2 (yídìng). Trước thanh 1/2/3: 一 đọc thanh 4 (yìtiān), 不 giữ nguyên thanh 4 (bù róngyì).",
        "Giữ cứng thanh 1 cho 一 và thanh 4 cho 不 ở mọi vị trí.",
        ["一定 yídìng (trước thanh 4)", "不要 búyào (trước thanh 4)", "不容易 bù róngyì (trước thanh 2)"],
        "learning", "zh-CN (Putonghua)",
    ),
    _p(
        "zh-hsk5-jqx-and-u", "zh", "HSK 5", "Âm mặt lưỡi j/q/x và vận mẫu ü (HSK 5)",
        "绿色区域的规划需要持续评估。", "Lǜsè qūyù de guīhuà xūyào chíxù pínggū.",
        "Quy hoạch khu vực xanh cần được đánh giá liên tục.", "initials_finals",
        "Giữ môi tròn khép chặt cho âm ü trong 'lǜ, qū, yù, xū, xù' (lưu ý sau j/q/x chữ ü viết bỏ hai chấm thành u nhưng vẫn đọc /y/).",
        "Đọc 'qū' hoặc 'xū' thành âm /u/ tròn rộng giống tiếng Việt, làm sai hẳn nghĩa từ.",
        ["lǜ (xanh) ↔ lù (đường)", "qū (khu vực) ↔ chū (ra)"],
        "urban_planning", "zh-CN (Putonghua)",
    ),
    _p(
        "zh-hsk6-idiom-prosody", "zh", "HSK 6", "Nhịp điệu thành ngữ bốn chữ 2+2 (HSK 6)",
        "我们既要实事求是，又要未雨绸缪。", "Wǒmen jì yào shíshì-qiúshì, yòu yào wèiyǔ-chóumóu.",
        "Chúng ta vừa phải thực tế cầu thị, vừa phải lo xa chuẩn bị trước.", "tones",
        "Thành ngữ 4 chữ luôn ngắt nhịp 2+2 cân đối (shíshì | qiúshì; wèiyǔ | chóumóu) và giữ sắc nét chuyển thanh giữa thanh 2 và thanh 4.",
        "Đọc liền 4 âm không ngắt nhịp làm mất trọng lượng trang trọng của thành ngữ HSK 6.",
        ["实事 | 求是", "未雨 | 绸缪", "相辅 | 相成"],
        "governance", "zh-CN (Putonghua)",
    ),

    # ==================================================================
    # JAPANESE — JLPT N5–N1 (5 levels)
    # ==================================================================
    _p(
        "ja-n5-mora-timing", "ja", "N5", "Nhịp Mora đều và chữ ん (JLPT N5)",
        "わたしはベトナムじんです。にほんごをべんきょうします。", "わたしは ベトナムじんです。にほんごを べんきょうします。(watashi wa Betonamujin desu. Nihongo o benkyou shimasu.)",
        "Tôi là người Việt Nam. Tôi học tiếng Nhật.", "mora",
        "Mỗi ký tự Kana (kể cả ん) chiếm đúng 1 phách (mora) bằng nhau: に・ほ・ん・ご = 4 phách đều nhau.",
        "Nuốt âm ん hoặc đọc quá ngắn ở cuối từ khiến sai nhịp tiếng Nhật.",
        ["に・ほ・ん・ご (4 mora)", "べ・ん・きょ・う (4 mora)"],
        "phonetics", "ja-JP (Tokyo Standard)",
    ),
    _p(
        "ja-n4-long-vowels", "ja", "N4", "Trường âm dài (長音) phân biệt nghĩa (JLPT N4)",
        "おばあさんと一緒に写真を撮りました。", "おばあさん と いっしょ に しゃしん を とりました。(obaasan to issho ni shashin o torimashita.)",
        "Tôi đã chụp ảnh cùng với bà.", "long_vowels",
        "Kéo dài đúng 2 phách cho trường âm 'ああ' trong おばあさん (bà) để phân biệt với おばさん (cô/dì).",
        "Rút ngắn trường âm khiến 'bà' (obaasan) biến thành 'cô' (obasan) hoặc 'tuyết' (yuki) thành 'dũng khí' (yuuki).",
        ["おばさん (cô) ↔ おばあさん (bà)", "おじさん (chú) ↔ おじいさん (ông)", "びょういん (bệnh viện) ↔ びよういん (tiệm tóc)"],
        "family", "ja-JP (Tokyo Standard)",
    ),
    _p(
        "ja-n3-double-consonants", "ja", "N3", "Âm ngắt xúc âm っ (Sokuon) (JLPT N3)",
        "駅で切符を買ってから、ちょっと待ってください。", "えき で きっぷ を かって から、ちょっと まって ください。(eki de kippu o katte kara, chotto matte kudasai.)",
        "Sau khi mua vé ở ga, xin hãy đợi một chút.", "double_consonants",
        "Âm っ là một phách nín hơi trọn vẹn trước phụ âm p/t/k/s (き・っ・ぷ = 3 phách). Không bỏ qua khoảng dừng ngắn này.",
        "Bỏ khoảng nín hơi khiến 'chờ' (matte) nghe thành 'đến' (mate) hoặc 'mua' (katte) khó nhận diện.",
        ["きて (đến) ↔ きって (tem)", "おと (âm thanh) ↔ おっと (chồng)", "さか (dốc) ↔ さっか (tác giả)"],
        "travel", "ja-JP (Tokyo Standard)",
    ),
    _p(
        "ja-n2-pitch-accent-keigo", "ja", "N2", "Nhận thức cao độ (Pitch Accent) & Kính ngữ (JLPT N2)",
        "資料を拝見した上で、改めてご連絡いたします。", "しりょう を はいけん した うえ で、あらためて ごれんらく いたします。(shiryou o haiken shita ue de, aratamete gorenraku itashimasu.)",
        "Sau khi xem qua tài liệu, tôi sẽ liên hệ lại với quý vị.", "pitch_accent",
        "Tiếng Nhật chuẩn Tokyo dùng cao–thấp (pitch) thay vì nhấn mạnh lực như tiếng Anh; giữ giọng êm, đều và hạ gọn ở cuối câu kính ngữ.",
        "Nhấn lực quá mạnh từng từ khiến câu kính ngữ nghe cứng và thiếu tự nhiên.",
        ["はし (LH: cây cầu) ↔ はし (HL: đôi đũa)", "あめ (LH: kẹo) ↔ あめ (HL: mưa)"],
        "business", "ja-JP (Tokyo Standard)",
    ),
    _p(
        "ja-n1-academic-fluency", "ja", "N1", "Đọc mượt cụm Hán tự học thuật & trường âm (JLPT N1)",
        "データの整合性を担保することは喫緊の課題にほかならない。", "でーた の せいごうせい を たんぽ する こと は きっきん の かだい に ほかならない。(deeta no seigousei o tanpo suru koto wa kikkin no kadai ni hokanaranai.)",
        "Bảo đảm tính nhất quán dữ liệu chính là bài toán cấp bách.", "pitch_accent",
        "Giữ rõ trường âm 'せいごうせい' (6 mora) và âm ngắt 'きっきん' (4 mora) mà vẫn nối mạch câu dài trôi chảy.",
        "Đọc vội làm dính các âm tiết Hán tự dài (seigousei → segosei).",
        ["せ・い・ご・う・せ・い (6 mora)", "き・っ・き・ん (4 mora)"],
        "academic", "ja-JP (Tokyo Standard)",
    ),

    # ==================================================================
    # KOREAN — TOPIK 1–6 (6 levels)
    # ==================================================================
    _p(
        "ko-topik1-consonant-triad", "ko", "TOPIK 1", "Phân biệt âm thường – bật hơi – âm căng (TOPIK 1)",
        "친구와 카페에서 따뜻한 커피를 마셔요.", "chingu-wa kape-eseo ttatteutan keopi-reul masyeoyo.",
        "Tôi uống cà phê ấm cùng bạn ở quán cà phê.", "syllable_pronunciation",
        "Bật hơi mạnh ở ㅋ (kape, keopi) và ㅌ; căng nhẹ dây thanh không bật hơi ở ㄸ (ttatteutan).",
        "Đọc ㅋ giống ㄱ hoặc không tạo đủ độ căng ở phụ âm đôi ㄸ/ㅃ/ㄲ.",
        ["달 (mặt trăng) ↔ 탈 (mặt nạ) ↔ 딸 (con gái)", "불 (lửa) ↔ 풀 (cỏ) ↔ 뿔 (sừng)"],
        "phonetics", "ko-KR (Seoul Standard)",
    ),
    _p(
        "ko-topik2-batchim-liaison", "ko", "TOPIK 2", "Phụ âm cuối 받침 & quy tắc nối âm (TOPIK 2)",
        "도서관에서 한국어 책을 읽어요.", "doseogwan-eseo han-gugeo chaegeul ilgeoyo. [한구거 채글 일거요]",
        "Tôi đọc sách tiếng Hàn ở thư viện.", "batchim",
        "Khi phụ âm cuối (받침) đứng trước nguyên âm ㅇ, âm cuối nối sang làm phụ âm đầu của âm tiết sau: 한국어 → [한구거], 책을 → [채글].",
        "Ngắt rời từng chữ 'han-guk-eo' cứng nhắc thay vì nối mượt sang [한구거].",
        ["한국어 → [한구거]", "책을 → [채글]", "읽어요 → [일거요]"],
        "education", "ko-KR (Seoul Standard)",
    ),
    _p(
        "ko-topik3-nasalization", "ko", "TOPIK 3", "Biến âm mũi hóa 비음화 (TOPIK 3)",
        "올해는 작년보다 한국어 실력이 많이 늘었어요.", "olhae-neun jangnyeon-boda han-gugeo sillyeogi mani neureosseoyo. [장년, 실려기]",
        "Năm nay năng lực tiếng Hàn tăng nhiều hơn năm ngoái.", "sound_changes",
        "Khi 받침 ㄱ gặp ㄴ/ㅁ, âm ㄱ biến thành ㅇ: 작년 → [장년]. Tương tự 국물 → [궁물], 합니다 → [함니다].",
        "Đọc cứng theo mặt chữ 'jak-nyeon' thay vì biến âm mũi [장년].",
        ["작년 → [장년]", "국물 → [궁물]", "합니다 → [함니다]"],
        "learning", "ko-KR (Seoul Standard)",
    ),
    _p(
        "ko-topik4-palatalization-liquid", "ko", "TOPIK 4", "Âm vòm hóa 구개음화 & lưu âm hóa 유음화 (TOPIK 4)",
        "동료들과 같이 문제를 관리하고 해결했다.", "dongnyodeul-gwa gachi munje-reul gwallihago haegyeolhaetda. [가치, 관리→괄리]",
        "Đã cùng đồng nghiệp quản lý và giải quyết vấn đề.", "sound_changes",
        "ㄷ/ㅌ + 이 biến thành ㅈ/ㅊ: 같이 → [가치]. Khi ㄴ gặp ㄹ, ㄴ hóa thành ㄹ: 관리 → [괄리], 신라 → [실라].",
        "Đọc 'gat-i' hoặc 'gwan-li' theo chính tả gốc làm mất tính tự nhiên của tiếng Hàn.",
        ["같이 → [가치]", "관리 → [괄리]", "신라 → [실라]"],
        "workplace", "ko-KR (Seoul Standard)",
    ),
    _p(
        "ko-topik5-tensification", "ko", "TOPIK 5", "Âm căng hóa 경음화 trong câu trang trọng (TOPIK 5)",
        "객관적 근거를 확보해 정책 효과를 입증했다.", "gaekgwanjeok geungeo-reul hwakbohae jeongchaek hyogwa-reul ipjeunghaetda. [객꽌적, 확뽀해, 효꽈]",
        "Đã đảm bảo căn cứ khách quan để chứng minh hiệu quả chính sách.", "sound_changes",
        "Sau phụ âm tắc ㄱ/ㄷ/ㅂ, phụ âm ㄱ/ㄷ/ㅂ/ㅅ/ㅈ tiếp theo thường căng hóa: 확보 → [확뽀], 입증 → [입쯩].",
        "Đọc lỏng âm sau phụ âm tắc làm mất độ gọn và rõ trong văn phong thuyết trình.",
        ["확보 → [확뽀]", "입증 → [입쯩]", "효과 → [효꽈]"],
        "policy", "ko-KR (Seoul Standard)",
    ),
    _p(
        "ko-topik6-formal-prosody", "ko", "TOPIK 6", "Ngữ điệu học thuật & đọc cụm Hán-Hàn dài (TOPIK 6)",
        "법령 간 정합성을 면밀히 점검하고 근본적 대안을 구축해야 한다.",
        "beomnyeong gan jeonghapseong-eul myeonmilhi jeomgeomhago geunbonjeok daean-eul guchukhaeya handa. [범녕, 정합썽, 면미리]",
        "Cần kiểm tra tỉ mỉ tính nhất quán pháp lý và xây dựng giải pháp căn bản.", "syllable_pronunciation",
        "Kết hợp nhuần nhuyễn các biến âm: 법령 [범녕], 정합성 [정합썽], 면밀히 [면미리] với nhịp ngắt cụm rõ ràng trước '점검하고'.",
        "Quên biến âm ㅂ+ㄹ → ㅁ+ㄴ ([범녕]) hoặc đọc đều không phân cụm ý.",
        ["법령 → [범녕]", "면밀히 → [면미리]"],
        "governance", "ko-KR (Seoul Standard)",
    ),

    # ==================================================================
    # FRENCH — CEFR A1–C2 (6 levels)
    # ==================================================================
    _p(
        "fr-a1-nasal-vowels", "fr", "A1", "Ba nguyên âm mũi cơ bản /ɑ̃/, /ɔ̃/, /ɛ̃/ (A1)",
        "Bonjour, je prends du pain dans un bon restaurant.", "/bɔ̃.ʒuʁ | ʒə pʁɑ̃ dy pɛ̃ dɑ̃.z‿œ̃ bɔ̃ ʁɛs.to.ʁɑ̃/",
        "Xin chào, tôi dùng bánh mì ở một nhà hàng ngon.", "nasal_vowels",
        "Đẩy luồng hơi đồng thời qua mũi và miệng, KHÔNG phát âm rõ chữ 'n/m' ở cuối: bon /bɔ̃/, pain /pɛ̃/, restaurant /ʁɛs.to.ʁɑ̃/.",
        "Phát âm rõ chữ 'n' cuối như tiếng Việt ('bôn', 'pen') làm mất chất âm mũi tiếng Pháp.",
        ["bon /bɔ̃/ ↔ banc /bɑ̃/ ↔ bain /bɛ̃/", "vent /vɑ̃/ ↔ vin /vɛ̃/"],
        "phonetics", "fr-FR (Metropolitan French)",
    ),
    _p(
        "fr-a2-mandatory-liaison", "fr", "A2", "Nối âm bắt buộc (Liaison obligatoire) (A2)",
        "Nous avons un rendez-vous avec nos amis à huit heures.", "/nu.z‿a.vɔ̃ œ̃ ʁɑ̃.de.vu a.vɛk no.z‿a.mi a ɥi.t‿œʁ/",
        "Chúng tôi có cuộc hẹn với bạn bè lúc tám giờ.", "liaison",
        "Nối âm 's' thành /z/ trước nguyên âm: nous‿avons (/nu.za.vɔ̃/), nos‿amis (/no.za.mi/); nối 't' trong huit‿heures (/ɥi.tœʁ/).",
        "Bỏ nối âm bắt buộc giữa đại từ/tính từ sở hữu và danh từ mở đầu bằng nguyên âm.",
        ["nous avons → /nu.z‿a.vɔ̃/", "les amis → /le.z‿a.mi/", "un ami → /œ̃.n‿a.mi/"],
        "social", "fr-FR (Metropolitan French)",
    ),
    _p(
        "fr-b1-rhythmic-groups", "fr", "B1", "Nhóm nhịp điệu & trọng âm cuối cụm (B1)",
        "À mon avis, cette méthode efficace améliore rapidement la confiance.",
        "/a mɔ̃.n‿a.vi | sɛt me.tɔd e.fi.kas | a.me.ljɔʁ ʁa.pid.mɑ̃ la kɔ̃.fjɑ̃s/",
        "Theo tôi, phương pháp hiệu quả này nhanh chóng cải thiện sự tự tin.", "rhythm",
        "Tiếng Pháp không nhấn trọng âm mạnh giữa từ mà kéo dài nhẹ âm tiết CUỐI của mỗi nhóm nhịp điệu (aVI, effiCACE, confiANCE).",
        "Ngắt nhịp vụn từng từ hoặc nhấn âm đầu kiểu tiếng Anh.",
        ["À mon aVI | méthode effiCACE | la confiANCE"],
        "learning", "fr-FR (Metropolitan French)",
    ),
    _p(
        "fr-b2-u-vs-ou-and-r", "fr", "B2", "Phân biệt /y/ vs. /u/ và âm /ʁ/ rõ gọn (B2)",
        "Le tourisme durable favorise une démarche plus fiable pour tous.",
        "/lə tu.ʁism dy.ʁabl fa.vɔ.ʁiz yn de.maʁʃ ply fjabl puʁ tus/",
        "Du lịch bền vững thúc đẩy cách tiếp cận đáng tin cậy hơn cho tất cả.", "nasal_vowels",
        "Âm /y/ (durable, une, plus): tròn môi như huýt sáo nhưng lưỡi đẩy ra trước giống /i/. Âm /u/ (tourisme, pour, tous): lưỡi lùi sau.",
        "Đọc nhầm 'durable' (/y/) thành /u/ hoặc phát âm /ʁ/ quá gắt.",
        ["tu /ty/ ↔ tout /tu/", "sur /syʁ/ ↔ sourd /suʁ/", "vu /vy/ ↔ vous /vu/"],
        "sustainability", "fr-FR (Metropolitan French)",
    ),
    _p(
        "fr-c1-formal-liaison", "fr", "C1", "Nối âm trang trọng & Enchaînement (C1)",
        "Des essais probants ont étayé un arbitrage équitable.",
        "/de.z‿e.sɛ pʁɔ.bɑ̃ ɔ̃.t‿e.tɛ.je œ̃.n‿aʁ.bi.tʁaʒ e.ki.tabl/",
        "Các thử nghiệm thuyết phục đã củng cố một sự phân xử công bằng.", "liaison",
        "Trong văn nói học thuật C1, nối âm 'ont‿étayé' (/ɔ̃.te.tɛ.je/) tạo độ liền mạch trang trọng; giữ âm 'r' nhẹ cuối từ 'arbitrage' nối êm sang 'équitable'.",
        "Nối âm sai chỗ cấm nối (ví dụ không bao giờ nối sau từ 'et').",
        ["ont étayé → /ɔ̃.t‿e.tɛ.je/", "des essais → /de.z‿e.sɛ/"],
        "academic", "fr-FR (Metropolitan French)",
    ),
    _p(
        "fr-c2-rhetorical-register", "fr", "C2", "Kiểm soát nhịp câu dài & nhấn sắc thái (C2)",
        "Force est de constater que la probité demeure irréfutable à rebours des effets de mode.",
        "/fɔʁs ɛ də kɔ̃s.ta.te | kə la pʁɔ.bi.te də.mœʁ i.ʁe.fy.tabl | a ʁə.buʁ de.z‿e.fɛ də mɔd/",
        "Không thể không thừa nhận rằng sự liêm chính vẫn không thể bác bỏ dù đi ngược trào lưu.", "rhythm",
        "Chia 3 cụm nhịp cân đối với ngắt hơi tự nhiên; giữ rõ âm mũi /ɔ̃/ ở 'constater' và âm /œ/ ở 'demeure'.",
        "Đọc quá nhanh qua cụm 'Force est de constater' làm mờ cấu trúc trang trọng.",
        ["constater /kɔ̃s.ta.te/", "demeure /də.mœʁ/", "irréfutable /i.ʁe.fy.tabl/"],
        "rhetoric", "fr-FR (Metropolitan French)",
    ),

    # ==================================================================
    # GERMAN — CEFR A1–C2 (6 levels)
    # ==================================================================
    _p(
        "de-a1-ich-vs-ach-laut", "de", "A1", "Phân biệt Ich-Laut /ç/ và Ach-Laut /x/ (A1)",
        "Ich möchte bitte auch ein Buch auf Deutsch lesen.", "/ɪç ˈmœçtə ˈbɪtə aʊ̯x aɪ̯n buːx aʊ̯f dɔɪ̯tʃ ˈleːzn̩/",
        "Tôi cũng muốn đọc một cuốn sách bằng tiếng Đức.", "consonants",
        "Sau nguyên âm trước (i, e, ö, ü, ei, eu) đọc Ich-Laut /ç/ nhẹ ở vòm trước (ich, möchte). Sau a, o, u, au đọc Ach-Laut /x/ sâu ở vòm mềm (auch, Buch).",
        "Đọc 'ich' thành 'ích/ít' hoặc đọc 'Buch' giống 'búc' mà thiếu hơi ma sát /x/.",
        ["ich /ɪç/ ↔ ach /ax/", "nicht /nɪçt/ ↔ Nacht /naxt/", "möchte /ˈmœçtə/ ↔ Buch /buːx/"],
        "phonetics", "de-DE (Standard German)",
    ),
    _p(
        "de-a2-vowel-length", "de", "A2", "Độ dài nguyên âm dài vs. ngắn (A2)",
        "In der großen Stadt gibt es viele günstige Angebote.", "/ɪn deːɐ̯ ˈɡʁoːsn̩ ʃtat ɡiːpt ɛs ˈfiːlə ˈɡʏnstɪɡə ˈanɡəboːtə/",
        "Ở thành phố lớn có nhiều ưu đãi giá phải chăng.", "vowel_length",
        "Nguyên âm trước phụ âm đôi (Stadt, bitte) đọc ngắn và mở; nguyên âm có 'ie', 'h' câm hoặc trước 1 phụ âm đơn (viele, großen) kéo dài rõ.",
        "Không phân biệt độ dài nguyên âm khiến 'Stadt' (thành phố) nghe lẫn với 'Staat' (nhà nước).",
        ["Stadt /ʃtat/ (thành phố) ↔ Staat /ʃtaːt/ (nhà nước)", "Mitte (giữa) ↔ Miete (tiền thuê)"],
        "city_life", "de-DE (Standard German)",
    ),
    _p(
        "de-b1-separable-stress", "de", "B1", "Trọng âm tiền tố tách được vs. không tách được (B1)",
        "Wir bereiten den Vortrag vor und nehmen gern am Seminar teil.",
        "/viːɐ̯ bəˈʁaɪ̯tn̩ deːn ˈfoːɐ̯tʁaːk foːɐ̯ | ʊnt ˈneːmən ɡɛʁn am zemiˈnaːɐ̯ taɪ̯l/",
        "Chúng tôi chuẩn bị bài thuyết trình và rất vui tham gia hội thảo.", "word_stress",
        "Tiền tố không tách được (be-, ver-, er-) KHÔNG nhấn trọng âm (beREIten). Tiền tố tách được (vor-, teil-, an-) LUÔN nhấn mạnh (VORtrag, teilnehmen).",
        "Nhấn nhầm vào 'be-' trong 'bereiten' hoặc đọc mờ tiền tố 'vor' đứng cuối câu.",
        ["beREIten (không tách) ↔ VORbereiten (tách)", "verSTEhen ↔ ANfangen"],
        "workplace", "de-DE (Standard German)",
    ),
    _p(
        "de-b2-final-devoicing", "de", "B2", "Vô thanh hóa phụ âm cuối Auslautverhärtung (B2)",
        "Der nachhaltige Ansatz ist ein wichtiger Beitrag zum Klimaschutz.",
        "/deːɐ̯ ˈnaːxhaltɪɡə ˈanzats ɪst aɪ̯n ˈvɪçtɪɡɐ ˈbaɪ̯tʁaːk tsʊm ˈkliːmaʃʊts/",
        "Cách tiếp cận bền vững là đóng góp quan trọng cho bảo vệ khí hậu.", "consonants",
        "Phụ âm hữu thanh b/d/g ở cuối từ hoặc cuối âm tiết luôn đọc vô thanh thành /p, t, k/: Beitrag → /ˈbaɪ̯tʁaːk/, und → /ʊnt/. Đọc rõ cụm 'ts' (z/tz).",
        "Đọc rung /g/ ở cuối 'Beitrag' hoặc bỏ sót âm cuối /t/ trong 'ist/Ansatz'.",
        ["Beitrag /...tʁaːk/ ↔ Beiträge /...tʁɛːɡə/", "Tag /taːk/ ↔ Tage /ˈtaːɡə/"],
        "environment", "de-DE (Standard German)",
    ),
    _p(
        "de-c1-compound-stress", "de", "C1", "Trọng âm danh từ ghép dài (Komposita) (C1)",
        "Verlässliche Rahmenbedingungen erhöhen die Planungssicherheit.",
        "/fɛɐ̯ˈlɛslɪçə ˈʁaːmənbədɪŋʊŋən ɛɐ̯ˈhøːən diː ˈplaːnʊŋsˌzɪçɐhaɪ̯t/",
        "Điều kiện khung đáng tin cậy nâng cao sự an toàn trong lập kế hoạch.", "word_stress",
        "Danh từ ghép tiếng Đức đặt trọng âm CHÍNH ở thành tố đầu tiên (RAHmenbedingungen, PLAnungssicherheit) và giữ âm nối phụ âm rõ ở giữa.",
        "Nhấn sai sang thành tố sau hoặc đọc vấp ở giữa các từ ghép dài 5–6 âm tiết.",
        ["RAHmen + bedingungen", "PLAnungs + sicherheit", "QuaLITäts + sicherung"],
        "economics", "de-DE (Standard German)",
    ),
    _p(
        "de-c2-umlaut-precision", "de", "C2", "Độ chuẩn xác nguyên âm Umlaut ü/ö/ä trong diễn ngôn C2",
        "Wissenschaftliche Redlichkeit und Stringenz sind für belastbare Prüfungen unabdingbar.",
        "/ˈvɪsn̩ʃaftlɪçə ˈʁeːtlɪçkaɪ̯t ʊnt ʃtʁɪŋˈɡɛnts zɪnt fyːɐ̯ bəˈlastbaːʁə ˈpʁyːfʊŋən ˌʊnʔapˈdɪŋbaːɐ̯/",
        "Sự chính trực khoa học và tính chặt chẽ là không thể thiếu cho các kiểm định đáng tin cậy.", "vowel_length",
        "Giữ môi tròn rõ cho /yː/ dài trong 'für' và 'Prüfungen', phát âm rõ glottal stop /ʔ/ trước gốc từ 'un-abdingbar'.",
        "Đọc nhầm ü thành /u/ hoặc /i/ khiến mất rõ âm đặc trưng tiếng Đức chuẩn.",
        ["für /fyːɐ̯/ ↔ vier /fiːɐ̯/", "Prüfung /ˈpʁyːfʊŋ/", "schön /ʃøːn/ ↔ schon /ʃoːn/"],
        "academic", "de-DE (Standard German)",
    ),

    # ==================================================================
    # SPANISH — CEFR A1–C2 (6 levels)
    # ==================================================================
    _p(
        "es-a1-five-vowels-n", "es", "A1", "Năm nguyên âm thuần & phụ âm ñ (A1)",
        "Mañana estudio español con mi familia en casa.", "/maˈɲana esˈtuðjo espaˈɲol kom mi faˈmilja eŋ ˈkasa/",
        "Ngày mai tôi học tiếng Tây Ban Nha cùng gia đình ở nhà.", "vowels_consonants",
        "Năm nguyên âm a, e, i, o, u luôn đọc ngắn, tròn và rõ (không lướt về /ə/ như tiếng Anh). Âm ñ (/ɲ/) gần với 'nh' tiếng Việt.",
        "Nuốt nguyên âm cuối hoặc kéo dài nguyên âm theo thói quen tiếng Anh.",
        ["mañana /maˈɲana/", "español /espaˈɲol/", "ano ↔ año"],
        "phonetics", "es-419 (Neutral Latin American)",
    ),
    _p(
        "es-a2-tap-vs-trill-r", "es", "A2", "Phân biệt âm r đơn (vỗ) và rr rung (A2)",
        "El perro corre rápido pero el barrio es muy tranquilo.", "/el ˈpero ˈkore ˈrapiðo ˈpeɾo el ˈbarjo ez muj tɾaŋˈkilo/",
        "Chú chó chạy nhanh nhưng khu phố rất yên tĩnh.", "vowels_consonants",
        "Một chữ 'r' giữa nguyên âm (pero) chạm lưỡi 1 nhịp ngắn /ɾ/. Chữ 'rr' (perro, corre, barrio) và 'r' đầu từ (rápido) rung đầu lưỡi nhiều nhịp /r/.",
        "Đọc 'pero' (nhưng) giống 'perro' (con chó) do không phân biệt r đơn và r rung.",
        ["pero /ˈpeɾo/ (nhưng) ↔ perro /ˈpero/ (chó)", "caro (đắt) ↔ carro (xe)"],
        "daily_life", "es-419 (Neutral Latin American)",
    ),
    _p(
        "es-b1-stress-tilde-rules", "es", "B1", "Quy tắc trọng âm & dấu sắc Tilde (B1)",
        "Hablo español cada día y ayer hablé con mi profesora.", "/ˈaβlo espaˈɲol ˈkaða ˈðia j aˈʝeɾ aˈβle kom mi pɾofeˈsoɾa/",
        "Tôi nói tiếng Tây Ban Nha mỗi ngày và hôm qua tôi đã nói chuyện với cô giáo.", "word_stress",
        "Từ kết thúc bằng nguyên âm/n/s nhấn âm áp chót (HAblo); có dấu sắc tilde thì nhấn đúng âm mang dấu (haBLÉ — quá khứ đơn).",
        "Bỏ qua dấu tilde khiến thì hiện tại ('hablo' — tôi nói) nhầm thành quá khứ ('habló' — anh/chị ấy đã nói).",
        ["hablo (hiện tại ngôi 1) ↔ habló (quá khứ ngôi 3)", "esta (này) ↔ está (đang ở)"],
        "grammar", "es-419 (Neutral Latin American)",
    ),
    _p(
        "es-b2-question-intonation", "es", "B2", "Ngữ điệu câu hỏi Có/Không vs. Câu hỏi từ để hỏi (B2)",
        "¿Podemos evaluar este enfoque juntos? ¿Qué criterios propones?",
        "/poˈðemos eβaˈlwaɾ ˈeste emˈfoke ˈxuntos ↗ | ke kɾiˈteɾjos pɾoˈpones ↘/",
        "Chúng ta có thể cùng đánh giá cách tiếp cận này không? Bạn đề xuất tiêu chí nào?", "intonation",
        "Câu hỏi Có/Không ('¿Podemos...?') nâng giọng rõ ở cuối ↗; câu hỏi có từ để hỏi ('¿Qué...?') nhấn cao ở từ để hỏi rồi hạ giọng tự nhiên ở cuối ↘.",
        "Hạ giọng ở cuối câu hỏi Có/Không khiến người nghe tưởng đó là câu khẳng định.",
        ["¿Podemos evaluar...? ↗", "¿Qué criterios propones? ↘"],
        "communication", "es-419 (Neutral Latin American)",
    ),
    _p(
        "es-c1-soft-bdg", "es", "C1", "Làm mềm phụ âm b/d/g giữa nguyên âm (C1)",
        "Conviene matizar cada dato y respaldar medidas sostenibles.",
        "/komˈbjene matiˈsaɾ ˈkaða ˈðato j respalˈðaɾ meˈðiðas sosteˈniβles/",
        "Nên làm rõ sắc thái từng số liệu và củng cố các biện pháp bền vững.", "vowels_consonants",
        "Khi b/v, d, g nằm giữa hai nguyên âm, phát âm mềm có luồng khí lướt qua (/β, ð, ɣ/): cada /ˈkaða/, medidas /meˈðiðas/, thay vì bật nổ cứng.",
        "Bật nổ cứng /d/ và /b/ giữa câu khiến tiếng Tây Ban Nha nghe nặng và kém tự nhiên.",
        ["cada /ˈkaða/", "medidas /meˈðiðas/", "sostenibles /sosteˈniβles/"],
        "analysis", "es-419 (Neutral Latin American)",
    ),
    _p(
        "es-c2-discourse-cadence", "es", "C2", "Nhịp điệu diễn ngôn học thuật & nhấn trọng tâm (C2)",
        "No en vano la probidad científica exige un escrutinio riguroso e incontestable.",
        "/no em ˈbano | la pɾoβiˈðað sjentiˈfika ekˈsixe un eskɾuˈtinjo riɣuˈɾoso e inkontesˈtaβle/",
        "Không phải ngẫu nhiên mà sự liêm chính khoa học đòi hỏi kiểm định nghiêm ngặt và không thể tranh cãi.", "intonation",
        "Giữ nhịp liên kết giữa nguyên âm (sinalefa: 'riguroso e incontestable'), nhấn tự nhiên ở 'probidad' và 'escrutinio' để tạo sức nặng học thuật.",
        "Ngắt khựng trước mỗi nguyên âm hoặc nuốt âm cuối /s/ và /d/ trong văn nói học thuật.",
        ["pro-bi-DAD /pɾoβiˈðað/", "es-cru-TI-nio /eskɾuˈtinjo/", "in-con-tes-TA-ble"],
        "academic", "es-419 (Neutral Latin American)",
    ),
]
