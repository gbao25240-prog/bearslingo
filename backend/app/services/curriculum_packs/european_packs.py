"""Authentic Part 16 curriculum packs for French (A2-C2), German (A2-C2), and Spanish (A2-C2)."""

from __future__ import annotations

from app.services.curriculum_packs.asian_packs import _pack

EUROPEAN_CURRICULA_SEED: list[dict] = [
    # ── FRENCH CEFR A2 -> C2 (DELF/DALF) ──────────────────────────────────────
    _pack(
        slug="fr-a2-passe-compose",
        lang="fr",
        level="A2",
        title="Tiếng Pháp A2 (DELF A2): Passé composé & Chuyến đi",
        desc="Kể lại sự kiện quá khứ bằng Passé composé (trợ động từ avoir và être).",
        hours=20,
        prereq="Hoàn thành Tiếng Pháp A1.",
        goals=["Phân biệt động từ đi với avoir và être trong Passé composé", "Hợp giống/số quá khứ phân từ với être"],
        mod_title="Chương 1: Raconter un voyage (Kể lại chuyến đi)",
        unit_title="Unit 1.1: Passé composé (avoir / être)",
        lesson_slug="fr-a2-passe-compose-voyage",
        lesson_title="Thì quá khứ Passé composé với Avoir và Être",
        objective="Kể lại các hoạt động đã xảy ra và chia đúng trợ động từ avoir/être.",
        vocab=[
            {"word": "voyager", "reading": "/vwa.ja.ʒe/", "pos": "verb", "meaning": "đi du lịch", "example": "J'ai voyagé à Lyon le mois dernier.", "example_vi": "Tháng trước tôi đã đi du lịch Lyon."},
            {"word": "aller", "reading": "/a.le/", "pos": "verb", "meaning": "đi (dùng với être)", "example": "Elle est allée au musée.", "example_vi": "Cô ấy đã đi bảo tàng."},
            {"word": "hier", "reading": "/jɛʁ/", "pos": "adverb", "meaning": "hôm qua", "example": "Hier, nous avons visité la ville.", "example_vi": "Hôm qua chúng tôi đã tham quan thành phố."},
        ],
        grammar=[
            {
                "title": "Passé composé: Avoir vs Être",
                "formula": "S + avoir/être (hiện tại) + Participe passé",
                "usage": "Phần lớn động từ dùng avoir; 14 động từ chuyển động (aller, venir, arriver, partir...) và động từ phản thân dùng être (có hợp giống/số).",
                "examples": ["J'ai mangé un croissant.", "Elles sont arrivées tôt."],
                "common_mistakes": ["Sai: J'ai allé à Paris → Đúng: Je suis allé(e) à Paris."],
            }
        ],
        reading={"passage": "Le week-end dernier, Claire est allée à Bordeaux en train. Elle a visité le centre historique et a goûté des spécialités locales.", "translation_hint": "Cuối tuần trước Claire đi Bordeaux bằng tàu, thăm khu phố cổ và thưởng thức đặc sản địa phương."},
        listening={"audio_text": "Tu es allée où pendant les vacances ? Je suis allée à Nice et j'ai pris beaucoup de photos.", "script": ["A: Tu es allée où pendant les vacances ?", "B: Je suis allée à Nice et j'ai pris beaucoup de photos."], "speaker_notes": "Chú ý nối âm ở 'est allée' và 'vous avez'."},
        speaking={"topic": "Kể lại kỳ nghỉ gần nhất", "prompts": ["Où êtes-vous allé(e) récemment ?", "Qu'avez-vous visité ?"], "sample_dialogue": ["A: Qu'as-tu fait dimanche ?", "B: Je suis allé au parc et j'ai lu un livre."], "tips": "Kiểm tra xem động từ có nằm trong nhóm chuyển động đi với être không."},
        writing={"prompt": "Viết 4 câu kể về cuối tuần vừa qua bằng Passé composé.", "instructions": "Dùng ít nhất 1 động từ với être và 2 động từ với avoir.", "sample_answer": "Samedi matin, je suis allé au marché. J'ai acheté des fruits frais et j'ai préparé le déjeuner pour ma famille.", "rubric": ["Chọn đúng avoir/être", "Chia đúng participe passé"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn trợ động từ đúng: Elle ___ allée à Paris.", "payload": {"options": ["a", "est", "sont", "as"]}, "correct_answer": {"value": "est"}, "explanation": "Động từ chuyển động 'aller' luôn dùng trợ động từ 'être' → Elle est allée."},
            {"exercise_type": "fill_blank", "prompt": "Điền quá khứ phân từ của 'visiter': Nous avons ___ le musée.", "payload": {"hint": "visité"}, "correct_answer": {"value": "visité"}, "explanation": "Động từ nhóm 1 đuôi -er đổi thành -é: visiter → visité."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Với trợ động từ être, quá khứ phân từ phải hợp giống và số với chủ ngữ.", "payload": {"statement": "Hợp giống/số với être"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — ví dụ: Elles sont arrivées (thêm -es)."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final French A2] Chọn câu đúng chuẩn Passé composé:", "payload": {"options": ["Je suis allé au cinéma hier.", "J'ai allé au cinéma hier.", "Je suis mangé une pomme.", "Nous sommes visité Lyon."]}, "correct_answer": {"value": "Je suis allé au cinéma hier."}, "explanation": "Aller đi với être; manger/visiter đi với avoir."},
        ],
    ),
    _pack(
        slug="fr-b1-imparfait-opinions",
        lang="fr",
        level="B1",
        title="Tiếng Pháp B1 (DELF B1): Imparfait vs Passé composé",
        desc="Kể chuyện sinh động bằng Imparfait kết hợp Passé composé và trình bày quan điểm cá nhân.",
        hours=24,
        prereq="Hoàn thành Tiếng Pháp A2.",
        goals=["Phân biệt bối cảnh/thói quen (Imparfait) với sự kiện đột xuất (Passé composé)", "Trình bày quan điểm bằng À mon avis / Je pense que"],
        mod_title="Chương 1: Récits & Opinions (DELF B1)",
        unit_title="Unit 1.1: Imparfait vs Passé composé",
        lesson_slug="fr-b1-imparfait-pc",
        lesson_title="Phân biệt Imparfait (bối cảnh/thói quen) và Passé composé (sự kiện)",
        objective="Kể câu chuyện quá khứ có chiều sâu bối cảnh và nêu ý kiến cá nhân mạch lạc.",
        vocab=[
            {"word": "autrefois", "reading": "/o.tʁə.fwa/", "pos": "adverb", "meaning": "ngày xưa, trước đây", "example": "Autrefois, j'habitais à la campagne.", "example_vi": "Trước đây tôi sống ở nông thôn."},
            {"word": "soudain", "reading": "/su.dɛ̃/", "pos": "adverb", "meaning": "bỗng nhiên", "example": "Il pleuvait quand soudain le soleil est apparu.", "example_vi": "Trời đang mưa thì bỗng nhiên mặt trời ló dạng."},
            {"word": "à mon avis", "reading": "/a mɔ̃.n‿a.vi/", "pos": "phrase", "meaning": "theo ý kiến tôi", "example": "À mon avis, lire aide beaucoup.", "example_vi": "Theo tôi, đọc sách giúp ích rất nhiều."},
        ],
        grammar=[
            {
                "title": "Imparfait vs Passé composé",
                "formula": "Imparfait (bối cảnh, mô tả, thói quen) + quand + Passé composé (hành động cắt ngang)",
                "usage": "Imparfait vẽ khung cảnh; Passé composé kể hành động chính đã xảy ra.",
                "examples": ["Je lisais un livre quand le téléphone a sonné.", "Quand j'étais petit, je jouais au football."],
                "common_mistakes": ["Không dùng Passé composé cho mô tả thời tiết/cảm xúc nền kéo dài."],
            }
        ],
        reading={"passage": "Quand j'avais dix ans, nous passions chaque été chez mes grands-parents. Un jour, pendant qu'il faisait très chaud, nous avons découvert une petite rivière.", "translation_hint": "Khi 10 tuổi chúng tôi đều nghỉ hè ở nhà ông bà; một ngày trời rất nóng, chúng tôi đã phát hiện ra một con suối nhỏ."},
        listening={"audio_text": "Que faisais-tu quand l'orage a commencé ? Je rentrais du bureau à vélo.", "script": ["A: Que faisais-tu quand l'orage a commencé ?", "B: Je rentrais du bureau à vélo."], "speaker_notes": "Chú ý đuôi -ais của Imparfait đồng âm với -ait."},
        speaking={"topic": "Kể lại một kỷ niệm tuổi thơ", "prompts": ["Où passiez-vous vos vacances autrefois ?", "Que faisiez-vous le week-end ?"], "sample_dialogue": ["A: Tu aimais l'école ?", "B: Oui, j'aimais surtout les cours de musique."], "tips": "Bắt đầu bằng bối cảnh ở Imparfait trước khi kể sự kiện bất ngờ ở Passé composé."},
        writing={"prompt": "Viết đoạn 60–80 từ kể lại một kỷ niệm đáng nhớ.", "instructions": "Kết hợp ít nhất 2 động từ Imparfait và 2 động từ Passé composé.", "sample_answer": "Il faisait beau et les rues étaient calmes. Je marchais près du lac quand j'ai rencontré un ancien ami d'université.", "rubric": ["Phân biệt đúng Imparfait / Passé composé", "Mạch truyện tự nhiên"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Je ___ (lire) tranquillement quand mon ami est arrivé.", "payload": {"options": ["lisais", "ai lu", "liras", "lis"]}, "correct_answer": {"value": "lisais"}, "explanation": "Hành động đang diễn ra làm nền dùng Imparfait: 'Je lisais'."},
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Imparfait dùng để mô tả thói quen lặp lại trong quá khứ.", "payload": {"statement": "Imparfait cho thói quen quá khứ"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — ví dụ: Chaque été, nous allions à la mer."},
        ],
        unit_assessment=[
            {"exercise_type": "fill_blank", "prompt": "Chia Imparfait cho 'être' ở ngôi 'il': Il ___ tard quand nous sommes rentrés.", "payload": {"hint": "était"}, "correct_answer": {"value": "était"}, "explanation": "Gốc Imparfait của être là ét- + ait → était."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final French B1] Chọn câu kết hợp đúng Imparfait và Passé composé:", "payload": {"options": ["Il pleuvait quand je suis sorti.", "Il a plu quand je sortais toujours.", "Il pleut quand je suis sorti hier.", "Il pleuvait quand je sors."]}, "correct_answer": {"value": "Il pleuvait quand je suis sorti."}, "explanation": "Thời tiết làm nền (Il pleuvait) + sự kiện cắt ngang (je suis sorti)."},
        ],
    ),
    _pack(
        slug="fr-b2-subjonctif-debate",
        lang="fr",
        level="B2",
        title="Tiếng Pháp B2 (DELF B2): Subjonctif présent & Tranh luận",
        desc="Diễn đạt yêu cầu, cảm xúc và quan điểm phản biện bằng thức Subjonctif présent.",
        hours=28,
        prereq="Hoàn thành Tiếng Pháp B1.",
        goals=["Dùng chuẩn Subjonctif sau Il faut que / Bien que", "Lập luận phản biện mạch lạc bậc DELF B2"],
        mod_title="Chương 1: Argumenter avec le Subjonctif",
        unit_title="Unit 1.1: Subjonctif présent & Concession",
        lesson_slug="fr-b2-subjonctif-bienque",
        lesson_title="Thức Subjonctif présent với Il faut que & Bien que",
        objective="Chia và vận dụng Subjonctif présent trong các mệnh đề yêu cầu, nghi ngờ và nhượng bộ.",
        vocab=[
            {"word": "bien que", "reading": "/bjɛ̃ kə/", "pos": "conjunction", "meaning": "mặc dù (+ subjonctif)", "example": "Bien qu'il soit tard, nous continuons.", "example_vi": "Mặc dù đã muộn, chúng tôi vẫn tiếp tục."},
            {"word": "il faut que", "reading": "/il fo kə/", "pos": "expression", "meaning": "cần phải (+ subjonctif)", "example": "Il faut que nous agissions vite.", "example_vi": "Chúng ta cần hành động nhanh."},
            {"word": "enjeu", "reading": "/ɑ̃.ʒø/", "pos": "noun", "meaning": "vấn đề cốt lõi / thách thức", "example": "C'est un enjeu majeur.", "example_vi": "Đó là một thách thức lớn."},
        ],
        grammar=[
            {
                "title": "Subjonctif présent",
                "formula": "Il faut que / Bien que / Je souhaite que + S + V(subjonctif)",
                "usage": "Bắt buộc sau diễn đạt nghĩa vụ (il faut que), nhượng bộ (bien que), cảm xúc (je suis ravi que).",
                "examples": ["Il faut que tu fasses attention.", "Bien que ce projet soit complexe, il avance bien."],
                "common_mistakes": ["Sau 'bien que' luôn dùng Subjonctif (soit), không dùng Indicatif (est)."],
            }
        ],
        reading={"passage": "Bien que la transition numérique présente des défis, il faut que les établissements forment mieux les enseignants afin que chaque élève en bénéficie.", "translation_hint": "Dù chuyển đổi số có thách thức, các trường cần đào tạo giáo viên tốt hơn để mọi học sinh đều hưởng lợi."},
        listening={"audio_text": "Bien que le budget soit limité, il faut que nous maintenions la qualité pédagogique.", "script": ["Directrice: Bien que le budget soit limité, il faut que nous maintenions la qualité pédagogique."], "speaker_notes": "Chú ý hai dạng Subjonctif: 'soit' và 'maintenions'."},
        speaking={"topic": "Tranh luận về giáo dục số", "prompts": ["Que faut-il faire pour améliorer l'apprentissage en ligne ?"], "sample_dialogue": ["A: Qu'en pensez-vous ?", "B: Bien que ce soit exigeant, il faut que l'on investisse dans les contenus."], "tips": "Sử dụng 'Bien que + subjonctif' mở đầu câu để tạo giọng văn B2 thuyết phục."},
        writing={"prompt": "Viết đoạn lập luận 90 từ đề xuất giải pháp bảo vệ môi trường đô thị.", "instructions": "Dùng ít nhất 2 mệnh đề Subjonctif (il faut que, bien que).", "sample_answer": "Bien que les transports en commun soient déjà présents, il faut que la ville élargisse le réseau afin que les habitants réduisent l'usage de la voiture.", "rubric": ["Chia đúng Subjonctif", "Lập luận logic, từ vựng B2"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Bien que ce travail ___ difficile, elle réussit.", "payload": {"options": ["est", "soit", "sera", "était"]}, "correct_answer": {"value": "soit"}, "explanation": "Sau 'Bien que' luôn chia Subjonctif: être → soit."},
            {"exercise_type": "fill_blank", "prompt": "Chia Subjonctif của 'faire' với 'tu': Il faut que tu ___ cet exercice.", "payload": {"hint": "fasses"}, "correct_answer": {"value": "fasses"}, "explanation": "Subjonctif của faire (ngôi tu) là 'fasses'."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: 'Bien que' đi với Indicatif.", "payload": {"statement": "Bien que + Indicatif"}, "correct_answer": {"value": "false"}, "explanation": "Sai — 'Bien que' bắt buộc đi với Subjonctif."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final French B2] Chọn câu dùng đúng Subjonctif:", "payload": {"options": ["Il faut que nous soyons prêts.", "Il faut que nous sommes prêts.", "Bien qu'il est fatigué, il vient.", "Je souhaite que tu viens."]}, "correct_answer": {"value": "Il faut que nous soyons prêts."}, "explanation": "Sau 'Il faut que', être chia ngôi nous ở Subjonctif là 'soyons'."},
        ],
    ),
    _pack(
        slug="fr-c1-synthesis-connectors",
        lang="fr",
        level="C1",
        title="Tiếng Pháp C1 (DALF C1): Tổng hợp Văn bản & Liên kết Học thuật",
        desc="Phát triển năng lực tổng hợp (synthèse de documents) và liên từ lập luận cao cấp bậc C1.",
        hours=32,
        prereq="Hoàn thành Tiếng Pháp B2.",
        goals=["Sử dụng liên từ học thuật néanmois, en revanche, dès lors", "Tóm tắt khách quan không đưa ý kiến chủ quan vào synthèse"],
        mod_title="Chương 1: Synthèse & Articulation Logique (DALF C1)",
        unit_title="Unit 1.1: Connecteurs avancés",
        lesson_slug="fr-c1-connecteurs-synthese",
        lesson_title="Liên từ học thuật (Néanmoins, Dès lors, En revanche) trong Synthèse C1",
        objective="Liên kết luận điểm chặt chẽ và diễn đạt lại ý tác giả (reformulation) đúng chuẩn DALF C1.",
        vocab=[
            {"word": "néanmoins", "reading": "/ne.ɑ̃.mwɛ̃/", "pos": "adverb", "meaning": "tuy nhiên (trang trọng)", "example": "L'étude est rigoureuse ; néanmoins, l'échantillon reste modeste.", "example_vi": "Nghiên cứu chặt chẽ; tuy nhiên mẫu khảo sát vẫn còn khiêm tốn."},
            {"word": "dès lors", "reading": "/dɛ lɔʁ/", "pos": "adverb", "meaning": "từ đó / do vậy", "example": "Dès lors, une réforme s'impose.", "example_vi": "Do vậy, một cuộc cải cách là tất yếu."},
            {"word": "nuancer", "reading": "/nɥɑ̃.se/", "pos": "verb", "meaning": "làm sắc thái hóa / tiết chế nhận định", "example": "Il convient de nuancer ce constat.", "example_vi": "Cần tiết chế nhận định này."},
        ],
        grammar=[
            {
                "title": "Articulation logique C1",
                "formula": "Certes... néanmoins... | Dès lors... | Il convient de + Infinitif",
                "usage": "Tạo mạch lập luận khách quan, học thuật trong bài synthèse và essai argumenté.",
                "examples": ["Certes, l'outil accélère la recherche ; néanmoins, il exige un esprit critique."],
                "common_mistakes": ["Trong bài synthèse DALF C1, tuyệt đối không dùng 'je' hay thêm ý ngoài tài liệu."],
            }
        ],
        reading={"passage": "Certes, l'automatisation accroît la productivité ; néanmoins, elle redéfinit les compétences attendues. Dès lors, la formation continue devient un levier stratégique.", "translation_hint": "Quả thực tự động hóa tăng năng suất; tuy nhiên nó định nghĩa lại kỹ năng cần thiết, do vậy đào tạo liên tục trở thành đòn bẩy chiến lược."},
        listening={"audio_text": "Il convient de nuancer cette hypothèse : si les résultats initiaux sont prometteurs, néanmoins la généralisation reste prématurée.", "script": ["Chercheur: Il convient de nuancer cette hypothèse : si les résultats initiaux sont prometteurs, néanmoins la généralisation reste prématurée."], "speaker_notes": "Chú ý sắc thái học thuật của 'Il convient de nuancer'."},
        speaking={"topic": "Trình bày tổng hợp hai quan điểm trái chiều", "prompts": ["Comment nuancer un débat technologique ?"], "sample_dialogue": ["A: Faut-il tout numériser ?", "B: Certes les gains sont réels, néanmoins l'accompagnement humain reste irremplaçable."], "tips": "Tránh lặp lại 'mais' quá nhiều; luân phiên 'néanmoins', 'toutefois', 'en revanche'."},
        writing={"prompt": "Viết đoạn 100 từ tổng hợp hai mặt của tự động hóa (phong cách khách quan).", "instructions": "Dùng Certes... néanmoins và Dès lors, không dùng đại từ 'je'.", "sample_answer": "Certes, les outils numériques simplifient l'accès au savoir ; néanmoins, ils exposent les apprenants à la surcharge cognitive. Dès lors, une médiation pédagogique structurée s'avère indispensable.", "rubric": ["Khách quan hoàn toàn", "Liên từ C1 chuẩn xác"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Từ nối nào mang nghĩa 'từ đó / do vậy' ở văn phong học thuật C1?", "payload": {"options": ["Dès lors", "Pourtant", "Malgré", "Quoique"]}, "correct_answer": {"value": "Dès lors"}, "explanation": "'Dès lors' diễn tả hệ quả logic trực tiếp trong văn học thuật."},
            {"exercise_type": "vocabulary_practice", "prompt": "Động từ 'nuancer' trong lập luận nghĩa là gì?", "payload": {"options": ["Tiết chế / làm sắc thái hóa nhận định", "Phủ nhận hoàn toàn", "Sao chép nguyên văn", "Kết thúc đột ngột"]}, "correct_answer": {"value": "Tiết chế / làm sắc thái hóa nhận định"}, "explanation": "Nuancer = đưa thêm sắc thái, tránh khẳng định cực đoan."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Trong bài synthèse DALF C1, thí sinh nên chèn trải nghiệm cá nhân bằng 'Je'.", "payload": {"statement": "Dùng 'Je' trong synthèse DALF C1"}, "correct_answer": {"value": "false"}, "explanation": "Sai — synthèse đòi hỏi tính khách quan tuyệt đối, chỉ tổng hợp từ nguồn tài liệu."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final French C1] Theo đoạn đọc, điều gì trở thành đòn bẩy chiến lược?", "payload": {"options": ["Đào tạo liên tục (la formation continue)", "Ngừng tự động hóa", "Cắt giảm nghiên cứu", "Giữ nguyên kỹ năng cũ"]}, "correct_answer": {"value": "Đào tạo liên tục (la formation continue)"}, "explanation": "Đoạn văn nêu: 'Dès lors, la formation continue devient un levier stratégique.'"},
        ],
    ),
    _pack(
        slug="fr-c2-rhetoric-mastery",
        lang="fr",
        level="C2",
        title="Tiếng Pháp C2 (DALF C2): Hùng biện, Sắc thái & Mise en relief",
        desc="Làm chủ diễn đạt sắc sảo, cấu trúc nhấn mạnh (mise en relief) và lập luận uyên bác bậc DALF C2.",
        hours=36,
        prereq="Hoàn thành Tiếng Pháp C1.",
        goals=["Vận dụng cấu trúc nhấn mạnh Ce qui... c'est / Non seulement... mais encore", "Kiểm soát sắc thái ngôn ngữ học thuật C2"],
        mod_title="Chương 1: Rhétorique & Précision (DALF C2)",
        unit_title="Unit 1.1: Mise en relief & Registre soutenu",
        lesson_slug="fr-c2-mise-en-relief",
        lesson_title="Cấu trúc nhấn mạnh (Mise en relief) và văn phong trang trọng DALF C2",
        objective="Tạo điểm nhấn tu từ trong bài viết và thuyết trình bậc C2 bằng câu chẻ và đảo ngữ văn chương.",
        vocab=[
            {"word": "force est de constater", "reading": "/fɔʁs ɛ də kɔ̃s.ta.te/", "pos": "expression", "meaning": "phải thừa nhận rằng", "example": "Force est de constater que la méthode porte ses fruits.", "example_vi": "Phải thừa nhận rằng phương pháp này mang lại kết quả."},
            {"word": "corollaire", "reading": "/kɔ.ʁɔ.lɛʁ/", "pos": "noun", "meaning": "hệ quả tất yếu", "example": "La rigueur a pour corollaire la crédibilité.", "example_vi": "Sự chặt chẽ có hệ quả tất yếu là uy tín."},
            {"word": "en l'occurrence", "reading": "/ɑ̃ l‿ɔ.ky.ʁɑ̃s/", "pos": "adverb", "meaning": "trong trường hợp cụ thể này", "example": "En l'occurrence, l'évaluation formative prime.", "example_vi": "Trong trường hợp này, đánh giá quá trình được ưu tiên."},
        ],
        grammar=[
            {
                "title": "Mise en relief & Force est de constater que",
                "formula": "Ce qui importe, c'est de + Infinitif | Force est de constater que + Indicatif",
                "usage": "Nâng tầm sắc thái hùng biện và chính xác trong diễn ngôn C2.",
                "examples": ["Ce qui fonde la maîtrise linguistique, c'est la précision pragmatique."],
                "common_mistakes": ["Không dùng Subjonctif sau 'Force est de constater que' (luôn dùng Indicatif)."],
            }
        ],
        reading={"passage": "Force est de constater que la maîtrise d'une langue ne se résume guère à l'accumulation lexicale ; ce qui distingue le niveau C2, c'est la finesse pragmatique et la cohérence rhétorique.", "translation_hint": "Phải thừa nhận rằng sự tinh thông ngôn ngữ không chỉ là tích lũy từ vựng; điều tạo nên bậc C2 chính là sự tinh tế ngữ dụng và mạch lạc tu từ."},
        listening={"audio_text": "En l'occurrence, ce qui importe avant tout, c'est la cohérence entre les objectifs pédagogiques et les critères d'évaluation.", "script": ["Conférencier: En l'occurrence, ce qui importe avant tout, c'est la cohérence entre les objectifs pédagogiques et les critères d'évaluation."], "speaker_notes": "Chú ý nhịp nghỉ sau 'En l'occurrence' và trước 'c'est'."},
        speaking={"topic": "Biện luận về chuẩn mực đánh giá ngoại ngữ", "prompts": ["Qu'est-ce qui distingue véritablement la maîtrise C2 ?"], "sample_dialogue": ["A: Suffit-il de connaître beaucoup de mots ?", "B: Force est de constater que non : en l'occurrence, la nuance prime."], "tips": "Sử dụng 'ne... guère' (hầu như không) thay cho 'ne... pas beaucoup' trong văn phong soutenu."},
        writing={"prompt": "Viết đoạn lập luận 120 từ về sự tinh tế trong diễn đạt ngoại ngữ bậc cao.", "instructions": "Dùng 'Force est de constater que' và 'Ce qui..., c'est...'.", "sample_answer": "Force est de constater que la traduction mot à mot trahit souvent le sens profond. Ce qui confère toute sa justesse à un discours, c'est l'adéquation culturelle et stylistique.", "rubric": ["Văn phong soutenu nhất quán", "Dùng đúng Indicatif sau Force est de constater que"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Cụm từ 'Force est de constater que' đi với thức nào?", "payload": {"options": ["Indicatif", "Subjonctif", "Impératif", "Infinitif"]}, "correct_answer": {"value": "Indicatif"}, "explanation": "'Force est de constater que' khẳng định sự thật hiển nhiên nên đi với Indicatif."},
            {"exercise_type": "vocabulary_practice", "prompt": "Danh từ 'corollaire' có nghĩa là gì?", "payload": {"options": ["Hệ quả tất yếu", "Nghịch lý", "Giả định sai", "Lời mở đầu"]}, "correct_answer": {"value": "Hệ quả tất yếu"}, "explanation": "Corollaire = hệ quả tất yếu kéo theo."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: 'En l'occurrence' nghĩa là 'trong trường hợp cụ thể này'.", "payload": {"statement": "En l'occurrence = trong trường hợp này"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — dùng để thu hẹp phạm vi về trường hợp đang xét."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final French C2] Theo đoạn đọc, điều gì phân biệt trình độ C2?", "payload": {"options": ["Chỉ học thuộc từ điển", "Sự tinh tế ngữ dụng và mạch lạc tu từ", "Nói thật nhanh", "Tránh dùng liên từ"]}, "correct_answer": {"value": "Sự tinh tế ngữ dụng và mạch lạc tu từ"}, "explanation": "Đoạn văn nêu: 'ce qui distingue le niveau C2, c'est la finesse pragmatique et la cohérence rhétorique.'"},
        ],
    ),

    # ── GERMAN CEFR A2 -> C2 (Goethe-Zertifikat) ──────────────────────────────
    _pack(
        slug="de-a2-perfekt-everyday",
        lang="de",
        level="A2",
        title="Tiếng Đức A2 (Goethe A2): Thì Quá khứ Perfekt",
        desc="Kể lại hoạt động hằng ngày đã qua bằng thì Perfekt (haben / sein + Partizip II ở cuối câu).",
        hours=20,
        prereq="Hoàn thành Tiếng Đức A1.",
        goals=["Nắm cấu trúc khung câu Satzklammer trong Perfekt", "Phân biệt động từ dùng haben và sein"],
        mod_title="Chương 1: Alltag in der Vergangenheit (Goethe A2)",
        unit_title="Unit 1.1: Perfekt mit haben & sein",
        lesson_slug="de-a2-perfekt-haben-sein",
        lesson_title="Thì quá khứ Perfekt với haben / sein và vị trí Partizip II",
        objective="Đặt câu quá khứ đúng khung câu tiếng Đức (trợ động từ vị trí 2, phân từ II cuối câu).",
        vocab=[
            {"word": "einkaufen", "reading": "/ˈaɪ̯nˌkaʊ̯fn̩/", "pos": "verb", "meaning": "đi mua sắm", "example": "Ich habe gestern im Supermarkt eingekauft.", "example_vi": "Hôm qua tôi đã đi mua sắm ở siêu thị."},
            {"word": "fahren", "reading": "/ˈfaːʁən/", "pos": "verb", "meaning": "đi (bằng phương tiện)", "example": "Wir sind nach Berlin gefahren.", "example_vi": "Chúng tôi đã đi Berlin."},
            {"word": "gestern", "reading": "/ˈɡɛstɐn/", "pos": "adverb", "meaning": "hôm qua", "example": "Gestern habe ich Deutsch gelernt.", "example_vi": "Hôm qua tôi đã học tiếng Đức."},
        ],
        grammar=[
            {
                "title": "Perfekt (Satzklammer)",
                "formula": "Vị trí 1 + haben/sein (Vị trí 2) + ... + Partizip II (Cuối câu)",
                "usage": "Dùng phổ biến nhất trong văn nói tiếng Đức để kể chuyện quá khứ; động từ chỉ chuyển động (gehen, fahren, fliegen) dùng sein.",
                "examples": ["Ich habe ein Buch gelesen.", "Er ist nach Hause gegangen."],
                "common_mistakes": ["Không đặt Partizip II ngay sau haben: Sai Ich habe gelernt Deutsch → Đúng Ich habe Deutsch gelernt."],
            }
        ],
        reading={"passage": "Am Samstag bin ich früh aufgestanden und mit dem Zug nach München gefahren. Dort habe ich meine Freunde getroffen und wir haben zusammen gegessen.", "translation_hint": "Thứ Bảy tôi dậy sớm đi tàu tới Munich, gặp bạn bè và ăn cùng nhau."},
        listening={"audio_text": "Was hast du am Wochenende gemacht? Ich bin ans Meer gefahren und habe viel geschwommen.", "script": ["A: Was hast du am Wochenende gemacht?", "B: Ich bin ans Meer gefahren und habe viel geschwommen."], "speaker_notes": "Chú ý Partizip II đứng cuối mỗi mệnh đề."},
        speaking={"topic": "Kể lại cuối tuần vừa qua", "prompts": ["Was haben Sie gestern gemacht?", "Wohin sind Sie gefahren?"], "sample_dialogue": ["A: Bist du gestern zu Hause geblieben?", "B: Nein, ich bin ins Kino gegangen."], "tips": "Nhớ đảo vị trí: khi trạng từ thời gian (Gestern) lên đầu, trợ động từ vẫn đứng vị trí số 2."},
        writing={"prompt": "Viết 4 câu kể về ngày hôm qua của bạn bằng Perfekt.", "instructions": "Dùng cả haben và sein.", "sample_answer": "Gestern bin ich um sieben Uhr aufgestanden. Danach habe ich Kaffee getrunken und zwei Stunden Deutsch gelernt.", "rubric": ["Partizip II đặt cuối câu", "Chọn đúng haben/sein"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn trợ động từ đúng: Wir ___ gestern nach Hamburg gefahren.", "payload": {"options": ["haben", "sind", "werden", "hatten"]}, "correct_answer": {"value": "sind"}, "explanation": "'fahren' là động từ chuyển động nên dùng trợ động từ 'sein' → Wir sind gefahren."},
            {"exercise_type": "sentence_ordering", "prompt": "Sắp xếp đúng trật tự khung câu Perfekt:", "payload": {"words": ["gelernt", "Ich", "Deutsch", "habe"]}, "correct_answer": {"order": ["Ich", "habe", "Deutsch", "gelernt"]}, "explanation": "Trợ động từ 'habe' vị trí 2, Partizip II 'gelernt' đứng cuối câu."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Trong câu Perfekt, Partizip II luôn đứng ở cuối mệnh đề chính.", "payload": {"statement": "Partizip II ở cuối mệnh đề chính"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — đây là quy tắc Satzklammer cốt lõi của tiếng Đức."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final German A2] Chọn câu đúng ngữ pháp:", "payload": {"options": ["Ich habe gestern ein Buch gelesen.", "Ich habe gelesen gestern ein Buch.", "Ich bin ein Buch gelesen.", "Gestern ich habe ein Buch gelesen."]}, "correct_answer": {"value": "Ich habe gestern ein Buch gelesen."}, "explanation": "Đúng trợ động từ haben và đúng vị trí Partizip II ở cuối câu."},
        ],
    ),
    _pack(
        slug="de-b1-nebensaetze",
        lang="de",
        level="B1",
        title="Tiếng Đức B1 (Goethe B1): Mệnh đề phụ (weil / obwohl / dass)",
        desc="Diễn đạt lý do, nhượng bộ và quan điểm với động từ chia đặt cuối mệnh đề phụ (Nebensatz).",
        hours=24,
        prereq="Hoàn thành Tiếng Đức A2.",
        goals=["Đặt động từ chia ở cuối câu trong mệnh đề weil / obwohl / dass", "Trình bày quan điểm trong bài thi nói/viết B1"],
        mod_title="Chương 1: Meinung & Begründung (Goethe B1)",
        unit_title="Unit 1.1: Nebensätze mit weil & obwohl",
        lesson_slug="de-b1-weil-obwohl",
        lesson_title="Mệnh đề phụ với weil (vì), obwohl (mặc dù) và dass (rằng)",
        objective="Xây dựng câu phức chuẩn trật tự động từ tiếng Đức B1.",
        vocab=[
            {"word": "weil", "reading": "/vaɪ̯l/", "pos": "conjunction", "meaning": "bởi vì (đẩy V cuối câu)", "example": "Ich lerne Deutsch, weil ich in Deutschland arbeiten möchte.", "example_vi": "Tôi học tiếng Đức vì muốn làm việc ở Đức."},
            {"word": "obwohl", "reading": "/ɔpˈvoːl/", "pos": "conjunction", "meaning": "mặc dù", "example": "Obwohl es regnet, gehen wir spazieren.", "example_vi": "Mặc dù trời mưa, chúng tôi vẫn đi dạo."},
            {"word": "Meinung", "reading": "/ˈmaɪ̯nʊŋ/", "pos": "noun", "meaning": "ý kiến, quan điểm", "example": "Meiner Meinung nach ist Übung wichtig.", "example_vi": "Theo ý kiến tôi, luyện tập rất quan trọng."},
        ],
        grammar=[
            {
                "title": "Nebensatz (Mệnh đề phụ đẩy động từ về cuối)",
                "formula": "Hauptsatz, + weil/obwohl/dass + S + ... + Verb (đã chia ở cuối)",
                "usage": "Nếu Nebensatz đứng trước, động từ của mệnh đề chính đứng ngay sau dấu phẩy (Verb-Verb).",
                "examples": ["Ich glaube, dass dieser Kurs hilfreich ist.", "Obwohl die Aufgabe schwer ist, macht sie Spaß."],
                "common_mistakes": ["Quên dấu phẩy trước weil/obwohl/dass hoặc quên đẩy động từ về cuối."],
            }
        ],
        reading={"passage": "Viele Berufstätige lernen online, weil sie zeitlich flexibel bleiben möchten. Obwohl Selbstlernen Disziplin erfordert, erreichen sie oft sehr gute Ergebnisse.", "translation_hint": "Nhiều người đi làm học online vì muốn linh hoạt thời gian; dù tự học đòi hỏi kỷ luật nhưng họ thường đạt kết quả rất tốt."},
        listening={"audio_text": "Warum lernst du Deutsch? Weil ich nächstes Jahr an einer deutschen Universität studieren möchte.", "script": ["A: Warum lernst du Deutsch?", "B: Weil ich nächstes Jahr an einer deutschen Universität studieren möchte."], "speaker_notes": "Chú ý động từ khuyết thiếu 'möchte' đứng cuối cùng."},
        speaking={"topic": "Trình bày lý do học ngoại ngữ", "prompts": ["Warum lernen Sie Deutsch?", "Was finden Sie schwierig, obwohl es interessant ist?"], "sample_dialogue": ["A: Findest du Grammatik schwer?", "B: Ja, obwohl sie logisch ist, braucht man viel Übung."], "tips": "Tách rõ mệnh đề chính và phụ bằng nhịp nghỉ ngắn tại dấu phẩy."},
        writing={"prompt": "Viết đoạn 60–80 từ nêu quan điểm về học trực tuyến.", "instructions": "Dùng đủ 3 liên từ: weil, obwohl và dass.", "sample_answer": "Ich finde, dass Online-Kurse sehr praktisch sind, weil man überall lernen kann. Obwohl man manchmal müde ist, hilft ein fester Lernplan.", "rubric": ["Động từ chia nằm đúng cuối Nebensatz", "Có dấu phẩy chuẩn"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn vế mệnh đề phụ đúng chuẩn B1: Ich bleibe zu Hause, weil ___.", "payload": {"options": ["ich bin müde", "ich müde bin", "bin ich müde", "müde ich bin"]}, "correct_answer": {"value": "ich müde bin"}, "explanation": "Sau 'weil', động từ chia 'bin' phải đẩy xuống cuối mệnh đề."},
            {"exercise_type": "fill_blank", "prompt": "Điền liên từ nghĩa 'mặc dù': ___ es kalt ist, joggt er im Park.", "payload": {"hint": "Obwohl"}, "correct_answer": {"value": "Obwohl"}, "explanation": "'Obwohl' diễn tả sự tương phản (mặc dù) và đẩy động từ về cuối."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Sau liên từ 'dass', động từ chia đứng ở vị trí thứ 2.", "payload": {"statement": "Sau dass động từ ở vị trí 2"}, "correct_answer": {"value": "false"}, "explanation": "Sai — 'dass' là liên từ phụ thuộc nên đẩy động từ chia xuống cuối mệnh đề."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final German B1] Chọn câu đúng ngữ pháp:", "payload": {"options": ["Obwohl er wenig Zeit hat, lernt er täglich.", "Obwohl er hat wenig Zeit, er lernt täglich.", "Weil es regnet, wir bleiben hier.", "Ich denke, dass er ist klug."]}, "correct_answer": {"value": "Obwohl er wenig Zeit hat, lernt er täglich."}, "explanation": "Nebensatz đẩy 'hat' về cuối; Hauptsatz đảo 'lernt' ngay sau dấu phẩy."},
        ],
    ),
    _pack(
        slug="de-b2-passiv-konjunktiv",
        lang="de",
        level="B2",
        title="Tiếng Đức B2 (Goethe B2): Câu Bị động (Passiv) & Konjunktiv II",
        desc="Sử dụng Vorgangspassiv (werden + Partizip II) và Konjunktiv II lịch sự trong môi trường công sở.",
        hours=28,
        prereq="Hoàn thành Tiếng Đức B1.",
        goals=["Đặt câu bị động hiện tại/quá khứ với werden", "Đưa ra đề xuất lịch sự bằng könnte / sollte / würde"],
        mod_title="Chương 1: Beruf & Argumentation (Goethe B2)",
        unit_title="Unit 1.1: Vorgangspassiv & Konjunktiv II",
        lesson_slug="de-b2-passiv-konjunktiv2",
        lesson_title="Câu bị động (Vorgangspassiv) & Đề xuất lịch sự Konjunktiv II",
        objective="Mô tả quy trình công việc bằng câu bị động và đề xuất giải pháp lịch sự bậc B2.",
        vocab=[
            {"word": "werden", "reading": "/ˈveːɐ̯dn̩/", "pos": "aux verb", "meaning": "được / bị (trợ động từ bị động)", "example": "Der Bericht wird heute geprüft.", "example_vi": "Báo cáo được kiểm tra hôm nay."},
            {"word": "Vorschlag", "reading": "/ˈfoːɐ̯ʃlaːk/", "pos": "noun", "meaning": "đề xuất", "example": "Ich hätte einen Vorschlag.", "example_vi": "Tôi có một đề xuất."},
            {"word": "umsetzen", "reading": "/ˈʊmˌzɛtsn̩/", "pos": "verb", "meaning": "triển khai, thực thi", "example": "Die Idee sollte bald umgesetzt werden.", "example_vi": "Ý tưởng nên sớm được triển khai."},
        ],
        grammar=[
            {
                "title": "Vorgangspassiv & Konjunktiv II",
                "formula": "Passiv: S + werden (chia) + ... + Partizip II | Konjunktiv II: könnte / sollte / hätte / wäre",
                "usage": "Passiv tập trung vào hành động/quy trình; Konjunktiv II làm mềm lời đề nghị và diễn tả giả định.",
                "examples": ["Das Projekt wird erfolgreich umgesetzt.", "Man sollte mehr Zeit für die Prüfung einplanen."],
                "common_mistakes": ["Không nhầm trợ động từ Passiv (werden) với Perfekt (haben/sein)."],
            }
        ],
        reading={"passage": "In modernen Unternehmen werden Daten regelmäßig ausgewertet, damit Prozesse verbessert werden können. Zudem sollte das Team offen über Risiken sprechen.", "translation_hint": "Trong doanh nghiệp hiện đại dữ liệu được phân tích định kỳ để cải thiện quy trình; ngoài ra nhóm nên trao đổi cởi mở về rủi ro."},
        listening={"audio_text": "Könnten wir den Termin auf Donnerstag verschieben? Natürlich, die Einladung wird sofort aktualisiert.", "script": ["A: Könnten wir den Termin auf Donnerstag verschieben?", "B: Natürlich, die Einladung wird sofort aktualisiert."], "speaker_notes": "Chú ý kết hợp Konjunktiv II (Könnten) và Passiv (wird aktualisiert)."},
        speaking={"topic": "Đề xuất cải tiến quy trình làm việc", "prompts": ["Was sollte im Team verbessert werden?"], "sample_dialogue": ["A: Wie wird die Qualität geprüft?", "B: Jede Lektion wird vor der Veröffentlichung kontrolliert."], "tips": "Dùng 'Meiner Ansicht nach sollte...' để nêu khuyến nghị chuyên nghiệp."},
        writing={"prompt": "Viết đoạn 80 từ đề xuất cải thiện giao thông công cộng.", "instructions": "Dùng ít nhất 1 câu Passiv và 2 động từ Konjunktiv II.", "sample_answer": "Die Buslinien sollten häufiger fahren. Außerdem könnten digitale Fahrkarten eingeführt werden, damit Zeit gespart wird.", "rubric": ["Đúng cấu trúc Passiv với werden", "Dùng Konjunktiv II tự nhiên"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn câu bị động hiện tại đúng: Der Antrag ___ morgen bearbeitet.", "payload": {"options": ["wird", "hat", "ist", "wurden"]}, "correct_answer": {"value": "wird"}, "explanation": "Vorgangspassiv hiện tại ngôi thứ 3 số ít: werden → wird + Partizip II."},
            {"exercise_type": "fill_blank", "prompt": "Điền động từ Konjunktiv II nghĩa 'nên' (ngôi man): Man ___ täglich üben.", "payload": {"hint": "sollte"}, "correct_answer": {"value": "sollte"}, "explanation": "Konjunktiv II của sollen là 'sollte'."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: 'Das Buch wird gelesen' là câu bị động ở thì hiện tại.", "payload": {"statement": "Das Buch wird gelesen"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — wird + Partizip II (gelesen)."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final German B2] Theo đoạn văn, dữ liệu được phân tích định kỳ để làm gì?", "payload": {"options": ["Để cải thiện quy trình (damit Prozesse verbessert werden können)", "Để xóa báo cáo", "Để tăng họp hành", "Để giảm nhân sự"]}, "correct_answer": {"value": "Để cải thiện quy trình (damit Prozesse verbessert werden können)"}, "explanation": "Đoạn văn nêu rõ mục đích: 'damit Prozesse verbessert werden können.'"},
        ],
    ),
    _pack(
        slug="de-c1-nominalisierung",
        lang="de",
        level="C1",
        title="Tiếng Đức C1 (Goethe C1): Nominalisierung & Văn phong Học thuật",
        desc="Chuyển đổi câu động từ sang cụm danh từ (Nominalstil) và cấu trúc phân từ mở rộng bậc C1.",
        hours=32,
        prereq="Hoàn thành Tiếng Đức B2.",
        goals=["Chuyển Verbalstil sang Nominalstil với giới từ Genitiv (aufgrund, trotz, während)", "Đọc hiểu văn bản khoa học và báo chí C1"],
        mod_title="Chương 1: Wissenschaftssprache & Nominalstil",
        unit_title="Unit 1.1: Nominalisierung & Genitivpräpositionen",
        lesson_slug="de-c1-nominalstil-genitiv",
        lesson_title="Danh từ hóa (Nominalisierung) và Giới từ Genitiv (aufgrund / trotz)",
        objective="Viết câu cô đọng theo văn phong học thuật Đức bằng cụm danh từ và cách Genitiv.",
        vocab=[
            {"word": "aufgrund", "reading": "/aʊ̯fˈɡʁʊnt/", "pos": "preposition (+Gen)", "meaning": "do bởi / căn cứ vào", "example": "Aufgrund der hohen Nachfrage wurde der Kurs erweitert.", "example_vi": "Do nhu cầu cao, khóa học đã được mở rộng."},
            {"word": "trotz", "reading": "/tʁɔts/", "pos": "preposition (+Gen)", "meaning": "bất chấp / mặc dù", "example": "Trotz des Zeitdrucks blieb die Qualität hoch.", "example_vi": "Bất chấp áp lực thời gian, chất lượng vẫn cao."},
            {"word": "Erweiterung", "reading": "/ɛɐ̯ˈvaɪ̯təʁʊŋ/", "pos": "noun (die)", "meaning": "sự mở rộng", "example": "Die Erweiterung des Lehrplans ist abgeschlossen.", "example_vi": "Việc mở rộng giáo trình đã hoàn tất."},
        ],
        grammar=[
            {
                "title": "Verbalstil → Nominalstil",
                "formula": "weil + S + V → aufgrund + Genitiv | obwohl + S + V → trotz + Genitiv",
                "usage": "Rất phổ biến trong báo cáo kỹ thuật, văn bản pháp lý và bài thi Goethe C1.",
                "examples": ["Weil die Kosten steigen → Aufgrund der steigenden Kosten.", "Obwohl es regnet → Trotz des Regens."],
                "common_mistakes": ["Chú ý biến cách Genitiv: der (f/pl), des + -(e)s (m/n)."],
            }
        ],
        reading={"passage": "Aufgrund der zunehmenden Globalisierung gewinnt Mehrsprachigkeit an Bedeutung. Trotz anfänglicher Hürden führt kontinuierliches Training zu nachhaltigem Erfolg.", "translation_hint": "Do toàn cầu hóa gia tăng, đa ngôn ngữ ngày càng quan trọng; bất chấp trở ngại ban đầu, rèn luyện bền bỉ dẫn tới thành công lâu dài."},
        listening={"audio_text": "Trotz des knappen Zeitplans konnte die vollständige Überarbeitung der Inhalte fristgerecht abgeschlossen werden.", "script": ["Projektleiter: Trotz des knappen Zeitplans konnte die vollständige Überarbeitung der Inhalte fristgerecht abgeschlossen werden."], "speaker_notes": "Chú ý cụm danh từ 'die vollständige Überarbeitung der Inhalte'."},
        speaking={"topic": "Trình bày tóm tắt báo cáo nghiên cứu", "prompts": ["Welche Vorteile bietet Mehrsprachigkeit im Beruf?"], "sample_dialogue": ["A: Warum wurde das Programm erweitert?", "B: Aufgrund der steigenden Nachfrage nach höheren Niveaustufen."], "tips": "Trong văn nói nên cân bằng giữa Nominalstil và Verbalstil để tránh quá khô cứng."},
        writing={"prompt": "Viết lại 2 câu sau sang Nominalstil với 'aufgrund' và 'trotz'.", "instructions": "Chuyển đổi chính xác cách Genitiv.", "sample_answer": "Aufgrund der klaren Struktur lernen Studierende effizienter. Trotz hoher Anforderungen steigt die Abschlussquote.", "rubric": ["Đúng cách Genitiv", "Danh từ viết hoa chuẩn"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn cụm Genitiv đúng sau 'trotz': Trotz ___ (der Regen) gingen sie raus.", "payload": {"options": ["des Regens", "dem Regen", "den Regen", "die Regen"]}, "correct_answer": {"value": "des Regens"}, "explanation": "der Regen (giống đực) ở cách Genitiv là 'des Regens'."},
            {"exercise_type": "grammar_practice", "prompt": "Giới từ Genitiv nào tương đương với 'weil' khi chuyển sang Nominalstil?", "payload": {"options": ["aufgrund", "trotz", "während", "anstatt"]}, "correct_answer": {"value": "aufgrund"}, "explanation": "aufgrund (+ Genitiv) diễn tả nguyên nhân tương đương 'weil'."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Mọi danh từ hóa trong tiếng Đức đều phải viết hoa chữ cái đầu.", "payload": {"statement": "Danh từ hóa phải viết hoa"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — quy tắc bắt buộc trong chính tả tiếng Đức."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final German C1] Chọn câu Nominalstil đúng nghĩa 'Do nhu cầu cao':", "payload": {"options": ["Aufgrund der hohen Nachfrage", "Aufgrund die hohe Nachfrage", "Trotz der hohen Nachfrage", "Weil der hohen Nachfrage"]}, "correct_answer": {"value": "Aufgrund der hohen Nachfrage"}, "explanation": "die Nachfrage (giống cái) ở Genitiv là 'der hohen Nachfrage'."},
        ],
    ),
    _pack(
        slug="de-c2-konjunktiv1-rhetoric",
        lang="de",
        level="C2",
        title="Tiếng Đức C2 (Goethe C2): Konjunktiv I & Diễn ngôn Báo chí",
        desc="Làm chủ lời nói gián tiếp trung lập (Konjunktiv I) và sắc thái lập luận tinh thông bậc Goethe C2.",
        hours=36,
        prereq="Hoàn thành Tiếng Đức C1.",
        goals=["Dùng chuẩn Konjunktiv I (sei, habe, könne) trong trích dẫn báo chí", "Phân biệt khi nào chuyển sang Konjunktiv II để tránh trùng Indicatif"],
        mod_title="Chương 1: Indirekte Rede & Stilistische Präzision (Goethe C2)",
        unit_title="Unit 1.1: Konjunktiv I in Medien & Wissenschaft",
        lesson_slug="de-c2-konjunktiv1-medien",
        lesson_title="Thức Konjunktiv I trong tường thuật khách quan (sei / habe / werde)",
        objective="Tường thuật lại phát biểu của chuyên gia với độ trung lập tuyệt đối chuẩn báo chí Đức C2.",
        vocab=[
            {"word": "betonen", "reading": "/bəˈtoːnən/", "pos": "verb", "meaning": "nhấn mạnh", "example": "Die Expertin betonte, die Methode sei wirksam.", "example_vi": "Chuyên gia nhấn mạnh rằng phương pháp có hiệu quả."},
            {"word": "demnach", "reading": "/ˈdeːmnaːx/", "pos": "adverb", "meaning": "theo đó", "example": "Demnach habe sich die Lernzeit verkürzt.", "example_vi": "Theo đó, thời gian học đã rút ngắn."},
            {"word": "unerlässlich", "reading": "/ˌʊnʔɛɐ̯ˈlɛslɪç/", "pos": "adjective", "meaning": "tối cần thiết", "example": "Quellenkritik sei unerlässlich.", "example_vi": "Phê phán nguồn tin là tối cần thiết."},
        ],
        grammar=[
            {
                "title": "Konjunktiv I (Indirekte Rede)",
                "formula": "Gốc nguyên mẫu + -e / -est / -e / -en / -et / -en (sein → sei)",
                "usage": "Thể hiện khoảng cách trung lập của người tường thuật (không khẳng định cũng không phủ nhận); nếu trùng Indicatif thì chuyển sang Konjunktiv II.",
                "examples": ["Er erklärte, er habe keine Bedenken.", "Sie sagte, der Plan sei realistisch."],
                "common_mistakes": ["Chú ý 'sein' ở Konjunktiv I ngôi 1/3 số ít là 'sei' (không có -e)."],
            }
        ],
        reading={"passage": "In dem Bericht heißt es, die neue Lernarchitektur sei deutlich nachhaltiger. Zudem habe die systematische Rückmeldung die Fehlerquote spürbar gesenkt.", "translation_hint": "Báo cáo cho biết kiến trúc học mới bền vững hơn hẳn; ngoài ra phản hồi có hệ thống đã giảm đáng kể tỷ lệ lỗi."},
        listening={"audio_text": "Der Sprecher betonte, eine langfristige Qualitätskontrolle sei unerlässlich und werde konsequent fortgeführt.", "script": ["Nachrichtensprecher: Der Sprecher betonte, eine langfristige Qualitätskontrolle sei unerlässlich und werde konsequent fortgeführt."], "speaker_notes": "Chú ý hai động từ Konjunktiv I: 'sei' và 'werde'."},
        speaking={"topic": "Tóm tắt quan điểm chuyên gia một cách khách quan", "prompts": ["Wie gibt man Expertenmeinungen neutral wieder?"], "sample_dialogue": ["A: Was sagte die Studie?", "B: Demnach sei regelmäßiges Feedback der entscheidende Faktor."], "tips": "Sử dụng Konjunktiv I không cần 'dass' giúp câu báo chí gọn và chuẩn C2 hơn."},
        writing={"prompt": "Viết đoạn tường thuật 100 từ tóm tắt một bài phát biểu về chất lượng giáo dục.", "instructions": "Dùng ít nhất 3 động từ ở Konjunktiv I (sei, habe, könne).", "sample_answer": "Die Bildungsforscherin betonte, echte Sprachkompetenz sei das Ergebnis bewusster Praxis. Zudem habe sie beobachtet, dass digitales Feedback Lernende gezielt unterstützen könne.", "rubric": ["Chia chuẩn Konjunktiv I", "Giọng văn trung lập khách quan"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn dạng Konjunktiv I đúng của 'sein' (ngôi er/sie/es): Sie sagte, der Text ___ klar.", "payload": {"options": ["ist", "sei", "wäre", "war"]}, "correct_answer": {"value": "sei"}, "explanation": "Konjunktiv I ngôi thứ 3 số ít của 'sein' là 'sei'."},
            {"exercise_type": "fill_blank", "prompt": "Chia Konjunktiv I của 'haben' (ngôi er): Er betonte, er ___ alle Daten geprüft.", "payload": {"hint": "habe"}, "correct_answer": {"value": "habe"}, "explanation": "Konjunktiv I ngôi thứ 3 số ít của 'haben' là 'habe'."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Khi dạng Konjunktiv I trùng với Indicatif (ví dụ 'sie haben'), tiếng Đức dùng Konjunktiv II ('sie hätten') để thay thế.", "payload": {"statement": "Thay bằng Konjunktiv II khi trùng Indicatif"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — quy tắc thay thế (Ersatzregel) chuẩn của Konjunktiv I."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final German C2] Theo đoạn báo cáo, yếu tố nào đã giúp giảm tỷ lệ lỗi?", "payload": {"options": ["Phản hồi có hệ thống (systematische Rückmeldung)", "Tăng thời lượng thi", "Giảm số bài tập", "Học thuộc lòng"]}, "correct_answer": {"value": "Phản hồi có hệ thống (systematische Rückmeldung)"}, "explanation": "Đoạn văn nêu: 'die systematische Rückmeldung die Fehlerquote spürbar gesenkt.'"},
        ],
    ),

    # ── SPANISH CEFR A2 -> C2 (DELE) ──────────────────────────────────────────
    _pack(
        slug="es-a2-preterito-indefinido",
        lang="es",
        level="A2",
        title="Tiếng Tây Ban Nha A2 (DELE A2): Pretérito indefinido & Đời sống",
        desc="Kể lại sự kiện đã hoàn tất trong quá khứ bằng Pretérito indefinido và động từ phản thân.",
        hours=20,
        prereq="Hoàn thành Tiếng Tây Ban Nha A1.",
        goals=["Chia động từ có quy tắc -ar/-er/-ir ở Pretérito indefinido", "Sử dụng dấu hiệu thời gian ayer, la semana pasada"],
        mod_title="Chương 1: Experiencias pasadas (DELE A2)",
        unit_title="Unit 1.1: Pretérito indefinido",
        lesson_slug="es-a2-indefinido-viajes",
        lesson_title="Thì quá khứ đơn Pretérito indefinido trong kể chuyện",
        objective="Kể lại các mốc sự kiện đã kết thúc trong quá khứ với đuôi chia đúng dấu trọng âm.",
        vocab=[
            {"word": "ayer", "reading": "/aˈʝeɾ/", "pos": "adverb", "meaning": "hôm qua", "example": "Ayer estudié dos horas.", "example_vi": "Hôm qua tôi đã học hai tiếng."},
            {"word": "visitar", "reading": "/bisiˈtaɾ/", "pos": "verb", "meaning": "tham quan, thăm", "example": "Visitamos el museo del Prado.", "example_vi": "Chúng tôi đã tham quan bảo tàng Prado."},
            {"word": "ir (fui)", "reading": "/fwi/", "pos": "verb (irreg)", "meaning": "đã đi", "example": "El año pasado fui a Madrid.", "example_vi": "Năm ngoái tôi đã đi Madrid."},
        ],
        grammar=[
            {
                "title": "Pretérito indefinido (Động từ có quy tắc)",
                "formula": "-ar: -é, -aste, -ó, -amos, -aron | -er/-ir: -í, -iste, -ió, -imos, -ieron",
                "usage": "Diễn tả hành động đã hoàn tất tại mốc thời gian xác định trong quá khứ.",
                "examples": ["Hablé con mi profesora ayer.", "Ella comió paella en Valencia."],
                "common_mistakes": ["Đừng quên dấu trọng âm ở ngôi yo (-é/-í) và él/ella (-ó/-ió): 'hablo' (hiện tại) khác 'habló' (quá khứ)."],
            }
        ],
        reading={"passage": "La semana pasada viajé a Sevilla con mis amigos. Visitamos la catedral, caminamos por el centro y probamos tapas deliciosas.", "translation_hint": "Tuần trước tôi đi Sevilla với bạn bè, thăm nhà thờ lớn, dạo phố trung tâm và thử món tapas."},
        listening={"audio_text": "¿Qué hiciste ayer? Por la mañana trabajé y por la tarde fui al cine con mi hermana.", "script": ["A: ¿Qué hiciste ayer?", "B: Por la mañana trabajé y por la tarde fui al cine con mi hermana."], "speaker_notes": "Chú ý nhấn trọng âm cuối ở trabajé."},
        speaking={"topic": "Kể lại chuyến đi cuối tuần", "prompts": ["¿Adónde fuiste el fin de semana pasado?", "¿Qué comiste?"], "sample_dialogue": ["A: ¿Te gustó el viaje?", "B: Sí, me encantó. Saqué muchas fotos."], "tips": "Nhấn rõ âm tiết có dấu sắc (-é, -ó, -í) để phân biệt với thì hiện tại."},
        writing={"prompt": "Viết 4 câu kể về ngày hôm qua bằng Pretérito indefinido.", "instructions": "Dùng ít nhất 3 động từ quá khứ khác nhau.", "sample_answer": "Ayer me levanté temprano. Desayuné en casa, estudié español una hora y luego fui al parque.", "rubric": ["Chia đúng dấu trọng âm quá khứ", "Câu mạch lạc"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn dạng đúng ngôi 'yo' của 'estudiar' ở quá khứ: Ayer ___ mucho.", "payload": {"options": ["estudio", "estudié", "estudió", "estudiaba"]}, "correct_answer": {"value": "estudié"}, "explanation": "Động từ -ar ở Pretérito indefinido ngôi 'yo' có đuôi -é: estudié."},
            {"exercise_type": "fill_blank", "prompt": "Điền quá khứ ngôi 'yo' của động từ bất quy tắc 'ir': El mes pasado ___ a Barcelona.", "payload": {"hint": "fui"}, "correct_answer": {"value": "fui"}, "explanation": "Quá khứ đơn của 'ir' ở ngôi 'yo' là 'fui'."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: 'hablo' và 'habló' có cùng nghĩa và cùng thì.", "payload": {"statement": "hablo = habló"}, "correct_answer": {"value": "false"}, "explanation": "Sai — 'hablo' là hiện tại ngôi yo; 'habló' là quá khứ ngôi él/ella."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final Spanish A2] Chọn câu đúng nghĩa 'Hôm qua cô ấy ăn cơm tối ở nhà':", "payload": {"options": ["Ayer ella cenó en casa.", "Ayer ella ceno en casa.", "Ayer ella cené en casa.", "Ayer ella cenaron en casa."]}, "correct_answer": {"value": "Ayer ella cenó en casa."}, "explanation": "Ngôi 'ella' đuôi -ar ở quá khứ là -ó → cenó."},
        ],
    ),
    _pack(
        slug="es-b1-imperfecto-narracion",
        lang="es",
        level="B1",
        title="Tiếng Tây Ban Nha B1 (DELE B1): Imperfecto vs Indefinido",
        desc="Kể chuyện quá khứ tự nhiên bằng sự kết hợp giữa Pretérito imperfecto và Indefinido.",
        hours=24,
        prereq="Hoàn thành Tiếng Tây Ban Nha A2.",
        goals=["Phân biệt bối cảnh/thói quen (Imperfecto) với hành động chính (Indefinido)", "Kể chuyện đời sống mạch lạc bậc B1"],
        mod_title="Chương 1: Narración en el pasado (DELE B1)",
        unit_title="Unit 1.1: Imperfecto & Indefinido",
        lesson_slug="es-b1-imperfecto-indefinido",
        lesson_title="Kết hợp Pretérito imperfecto và Pretérito indefinido khi kể chuyện",
        objective="Mô tả bối cảnh, thói quen quá khứ và lồng ghép sự kiện cắt ngang chính xác.",
        vocab=[
            {"word": "mientras", "reading": "/ˈmjentɾas/", "pos": "conjunction", "meaning": "trong khi", "example": "Mientras estudiaba, sonó el teléfono.", "example_vi": "Trong khi tôi đang học thì điện thoại reo."},
            {"word": "de repente", "reading": "/de reˈpente/", "pos": "adverb", "meaning": "đột nhiên", "example": "De repente empezó a llover.", "example_vi": "Đột nhiên trời bắt đầu mưa."},
            {"word": "soler", "reading": "/soˈleɾ/", "pos": "verb", "meaning": "thường hay", "example": "Antes solía correr por la mañana.", "example_vi": "Trước đây tôi thường chạy bộ buổi sáng."},
        ],
        grammar=[
            {
                "title": "Imperfecto (-aba / -ía) vs Indefinido",
                "formula": "Mientras + Imperfecto (hành động nền), + Indefinido (hành động cắt ngang)",
                "usage": "Imperfecto cho tuổi tác, giờ giấc, thời tiết, thói quen; Indefinido cho biến cố cụ thể.",
                "examples": ["Cuando era niño, vivía cerca del mar.", "Caminábamos por la plaza cuando vimos a Juan."],
                "common_mistakes": ["Ba động từ bất quy tắc duy nhất ở Imperfecto: ser (era), ir (iba), ver (veía)."],
            }
        ],
        reading={"passage": "Cuando era estudiante, siempre iba a la biblioteca por las tardes. Un martes, mientras preparaba un examen, conocí a mi mejor amigo.", "translation_hint": "Khi còn là sinh viên tôi luôn đi thư viện buổi chiều; một thứ Ba đang ôn thi thì tôi quen người bạn thân nhất."},
        listening={"audio_text": "¿Qué hacías cuando empezó la tormenta? Volvía a casa en autobús.", "script": ["A: ¿Qué hacías cuando empezó la tormenta?", "B: Volvía a casa en autobús."], "speaker_notes": "Chú ý đuôi -ía ở hacías và volvía."},
        speaking={"topic": "Kể lại cuộc gặp gỡ đáng nhớ", "prompts": ["¿Qué hacías cuando eras niño?", "¿Cómo conociste a tu mejor amigo?"], "sample_dialogue": ["A: ¿Dónde vivías antes?", "B: Vivía en un pueblo pequeño y todos los días iba en bici."], "tips": "Dùng 'mientras' + Imperfecto để tạo khung cảnh tự nhiên."},
        writing={"prompt": "Viết đoạn 60–80 từ kể lại một kỷ niệm bất ngờ.", "instructions": "Kết hợp ít nhất 2 động từ Imperfecto và 2 Indefinido.", "sample_answer": "Hacía mucho sol y la playa estaba tranquila. Mientras leía una novela, de repente escuché una música preciosa cerca del muelle.", "rubric": ["Phân biệt chuẩn Imperfecto / Indefinido", "Mạch lạc, giàu hình ảnh"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Mientras yo ___ (cocinar), llegó mi hermano.", "payload": {"options": ["cocinaba", "cociné", "cocinaré", "cocino"]}, "correct_answer": {"value": "cocinaba"}, "explanation": "Hành động đang diễn ra sau 'Mientras' dùng Imperfecto: cocinaba."},
            {"exercise_type": "fill_blank", "prompt": "Chia Imperfecto ngôi 'yo' của động từ bất quy tắc 'ir': Antes siempre ___ al gimnasio.", "payload": {"hint": "iba"}, "correct_answer": {"value": "iba"}, "explanation": "Imperfecto bất quy tắc của 'ir' là 'iba'."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: 'ser', 'ir' và 'ver' là 3 động từ bất quy tắc ở thì Imperfecto.", "payload": {"statement": "ser, ir, ver bất quy tắc ở Imperfecto"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — era, iba, veía."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final Spanish B1] Người kể chuyện quen bạn thân nhất trong hoàn cảnh nào?", "payload": {"options": ["Khi đang ôn thi ở thư viện", "Khi đi du lịch biển", "Khi chạy bộ sáng", "Khi đi xe buýt"]}, "correct_answer": {"value": "Khi đang ôn thi ở thư viện"}, "explanation": "Đoạn văn nêu: 'mientras preparaba un examen, conocí a mi mejor amigo.'"},
        ],
    ),
    _pack(
        slug="es-b2-subjuntivo-opinions",
        lang="es",
        level="B2",
        title="Tiếng Tây Ban Nha B2 (DELE B2): Presente de Subjuntivo",
        desc="Diễn đạt mong muốn, lời khuyên, cảm xúc và nghi ngờ bằng thức Subjuntivo bậc DELE B2.",
        hours=28,
        prereq="Hoàn thành Tiếng Tây Ban Nha B1.",
        goals=["Chia chuẩn Presente de Subjuntivo (đổi nguyên âm -ar→-e, -er/-ir→-a)", "Dùng Subjuntivo sau Recomiendo que / Es importante que"],
        mod_title="Chương 1: Consejos, Emociones y Debate (DELE B2)",
        unit_title="Unit 1.1: Presente de Subjuntivo",
        lesson_slug="es-b2-subjuntivo-consejos",
        lesson_title="Thức Presente de Subjuntivo trong lời khuyên và đánh giá",
        objective="Sử dụng chính xác thức Subjuntivo khi hai mệnh đề có hai chủ ngữ khác nhau.",
        vocab=[
            {"word": "recomendar", "reading": "/rekomenˈdaɾ/", "pos": "verb", "meaning": "khuyên, đề xuất", "example": "Te recomiendo que practiques cada día.", "example_vi": "Tôi khuyên bạn nên luyện tập mỗi ngày."},
            {"word": "ojalá", "reading": "/oxaˈla/", "pos": "interjection", "meaning": "ước gì / mong rằng (+ subj)", "example": "¡Ojalá apruebes el examen!", "example_vi": "Mong là bạn sẽ đỗ kỳ thi!"},
            {"word": "imprescindible", "reading": "/impɾesθinˈdible/", "pos": "adjective", "meaning": "không thể thiếu", "example": "Es imprescindible que escuches audios reales.", "example_vi": "Việc bạn nghe audio thật là không thể thiếu."},
        ],
        grammar=[
            {
                "title": "Presente de Subjuntivo",
                "formula": "Chủ ngữ 1 + V(khuyên/mong muốn/đánh giá) + que + Chủ ngữ 2 + V(Subjuntivo)",
                "usage": "Đuôi -ar đổi sang -e (hable); đuôi -er/-ir đổi sang -a (coma, viva).",
                "examples": ["Es importante que tengas constancia.", "Espero que disfrutes el curso."],
                "common_mistakes": ["Khi chỉ có 1 chủ ngữ hoặc nói chung không có 'que', dùng nguyên mẫu: 'Es importante estudiar'."],
            }
        ],
        reading={"passage": "Para alcanzar un buen nivel en español, es fundamental que los estudiantes participen activamente y que no teman cometer errores al hablar.", "translation_hint": "Để đạt trình độ tiếng Tây Ban Nha tốt, điều cốt yếu là học viên tham gia chủ động và không sợ mắc lỗi khi nói."},
        listening={"audio_text": "¿Qué me aconsejas para mejorar mi pronunciación? Te sugiero que leas en voz alta diez minutos cada día.", "script": ["A: ¿Qué me aconsejas para mejorar mi pronunciación?", "B: Te sugiero que leas en voz alta diez minutos cada día."], "speaker_notes": "Chú ý 'leas' là Subjuntivo của 'leer'."},
        speaking={"topic": "Đưa lời khuyên học ngoại ngữ cho bạn bè", "prompts": ["¿Qué recomiendas para preparar el DELE B2?"], "sample_dialogue": ["A: Me cuesta hablar fluido.", "B: Te aconsejo que practiques diálogos cortos cada noche."], "tips": "Kiểm tra nguyên âm ngược: hablar → hable; comer → coma."},
        writing={"prompt": "Viết đoạn 80 từ đưa ra 3 lời khuyên cho người mới học tiếng Tây Ban Nha.", "instructions": "Dùng 'Te recomiendo que', 'Es importante que' và 'Ojalá' với Subjuntivo.", "sample_answer": "Te recomiendo que escuches pódcasts sencillos cada mañana. También es importante que anotes frases útiles. ¡Ojalá alcances tus metas muy pronto!", "rubric": ["Chia đúng Subjuntivo", "Từ vựng tự nhiên chuẩn B2"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Es necesario que tú ___ (hablar) más despacio.", "payload": {"options": ["hablas", "hables", "hablarás", "hablaste"]}, "correct_answer": {"value": "hables"}, "explanation": "Sau 'Es necesario que', động từ -ar (hablar) chuyển nguyên âm sang -e → hables."},
            {"exercise_type": "fill_blank", "prompt": "Chia Subjuntivo ngôi 'tú' của 'tener': Espero que ___ un buen día.", "payload": {"hint": "tengas"}, "correct_answer": {"value": "tengas"}, "explanation": "Từ gốc ngôi yo 'tengo' đổi sang đuôi -as → tengas."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Sau 'Ojalá' luôn dùng thức Subjuntivo.", "payload": {"statement": "Ojalá + Subjuntivo"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — Ojalá luôn đi với Subjuntivo."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final Spanish B2] Chọn câu dùng đúng Subjuntivo:", "payload": {"options": ["Te sugiero que comas más fruta.", "Te sugiero que comes más fruta.", "Ojalá tienes suerte.", "Es importante que estudias hoy."]}, "correct_answer": {"value": "Te sugiero que comas más fruta."}, "explanation": "comer (-er) chia Subjuntivo ngôi tú là 'comas'."},
        ],
    ),
    _pack(
        slug="es-c1-condicionales-discurso",
        lang="es",
        level="C1",
        title="Tiếng Tây Ban Nha C1 (DELE C1): Câu điều kiện nâng cao & Diễn ngôn",
        desc="Lập luận giả thiết phức hợp bằng Imperfecto/Pluscuamperfecto de Subjuntivo và liên từ học thuật C1.",
        hours=32,
        prereq="Hoàn thành Tiếng Tây Ban Nha B2.",
        goals=["Dùng chuẩn câu điều kiện loại 3 (Si hubiera..., habría...)", "Vận dụng liên từ lập luận no obstante, por consiguiente"],
        mod_title="Chương 1: Hipótesis y Argumentación (DELE C1)",
        unit_title="Unit 1.1: Condicionales irreales & Conectores C1",
        lesson_slug="es-c1-condicionales-conectores",
        lesson_title="Câu điều kiện không có thật (Si hubiera…) & Liên từ No obstante",
        objective="Phân tích giả thiết quá khứ và xây dựng bài luận sắc sảo bằng liên từ học thuật C1.",
        vocab=[
            {"word": "no obstante", "reading": "/no oβsˈtante/", "pos": "adverb", "meaning": "tuy nhiên (trang trọng)", "example": "La propuesta es ambiciosa; no obstante, resulta viable.", "example_vi": "Đề xuất đầy tham vọng; tuy nhiên vẫn khả thi."},
            {"word": "por consiguiente", "reading": "/poɾ konsiˈɣjente/", "pos": "adverb", "meaning": "do đó / hệ quả là", "example": "Faltan datos; por consiguiente, aplazamos la decisión.", "example_vi": "Thiếu dữ liệu; do đó chúng tôi hoãn quyết định."},
            {"word": "viable", "reading": "/ˈbjaβle/", "pos": "adjective", "meaning": "khả thi", "example": "Buscamos una solución viable a largo plazo.", "example_vi": "Chúng tôi tìm giải pháp khả thi dài hạn."},
        ],
        grammar=[
            {
                "title": "Oraciones condicionales del pasado (Loại 3)",
                "formula": "Si + hubiera/hubiese + Participio, + habría + Participio",
                "usage": "Giả định ngược lại sự thật đã xảy ra trong quá khứ.",
                "examples": ["Si hubiéramos revisado el guion antes, habríamos evitado ese error."],
                "common_mistakes": ["Tuyệt đối không dùng Condicional ('habría') ngay sau 'Si' trong mệnh đề điều kiện."],
            }
        ],
        reading={"passage": "Si las instituciones hubieran invertido antes en evaluación formativa, la deserción escolar habría disminuido notablemente. No obstante, aún estamos a tiempo de corregir el rumbo.", "translation_hint": "Nếu các cơ sở đầu tư sớm hơn vào đánh giá quá trình, tỷ lệ bỏ học đã giảm rõ rệt; tuy nhiên vẫn kịp điều chỉnh hướng đi."},
        listening={"audio_text": "Si hubiéramos contado con una retroalimentación temprana, el diseño final habría sido mucho más sólido.", "script": ["Analista: Si hubiéramos contado con una retroalimentación temprana, el diseño final habría sido mucho más sólido."], "speaker_notes": "Chú ý âm tiết nhấn ở 'hubiéramos' và 'habría'."},
        speaking={"topic": "Phân tích rút kinh nghiệm từ một dự án", "prompts": ["¿Qué habría cambiado si hubieran empezado antes?"], "sample_dialogue": ["A: ¿Qué aprendieron del piloto?", "B: Si hubiéramos probado en móvil desde el inicio, habríamos ahorrado dos semanas."], "tips": "Kết hợp 'No obstante' và 'Por consiguiente' để tăng mạch lạc bài thuyết trình C1."},
        writing={"prompt": "Viết đoạn phân tích 100 từ rút kinh nghiệm về quản lý thời gian học tập.", "instructions": "Dùng 1 câu điều kiện loại 3 và 'no obstante'.", "sample_answer": "Si hubiera organizado un calendario semanal desde el primer mes, habría consolidado el vocabulario con mayor solidez. No obstante, la revisión sistemática actual ya muestra mejoras claras.", "rubric": ["Không dùng habría sau Si", "Văn phong C1 chuẩn"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Si ___ (saber) la noticia antes, te habría llamado.", "payload": {"options": ["hubiera sabido", "habría sabido", "supe", "sabía"]}, "correct_answer": {"value": "hubiera sabido"}, "explanation": "Mệnh đề điều kiện loại 3 sau 'Si' dùng Pluscuamperfecto de Subjuntivo: hubiera sabido."},
            {"exercise_type": "vocabulary_practice", "prompt": "Cụm liên từ nào có nghĩa 'do đó / vì vậy' trong văn học thuật?", "payload": {"options": ["por consiguiente", "no obstante", "a pesar de", "sin embargo"]}, "correct_answer": {"value": "por consiguiente"}, "explanation": "por consiguiente = do đó, hệ quả là."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Có thể nói 'Si habría tenido tiempo, habría ido'.", "payload": {"statement": "Si habría tenido tiempo"}, "correct_answer": {"value": "false"}, "explanation": "Sai — sau 'Si' không dùng Condicional ('habría'), phải dùng 'hubiera'."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final Spanish C1] Theo đoạn đọc, điều gì đã có thể giảm nếu đầu tư sớm vào đánh giá quá trình?", "payload": {"options": ["Tỷ lệ bỏ học (la deserción escolar)", "Số lượng giáo viên", "Chi phí sách", "Thời gian nghỉ hè"]}, "correct_answer": {"value": "Tỷ lệ bỏ học (la deserción escolar)"}, "explanation": "Đoạn văn nêu: 'la deserción escolar habría disminuido notablemente.'"},
        ],
    ),
    _pack(
        slug="es-c2-pragmatic-mastery",
        lang="es",
        level="C2",
        title="Tiếng Tây Ban Nha C2 (DELE C2): Ngữ dụng & Hùng biện Tinh thông",
        desc="Kiểm soát sắc thái ngữ dụng, cụm động từ (perífrasis verbales) và văn phong tinh tế bậc DELE C2.",
        hours=36,
        prereq="Hoàn thành Tiếng Tây Ban Nha C1.",
        goals=["Vận dụng thành thạo cấu trúc nhượng bộ nâng cao 'Por mucho que + Subjuntivo'", "Dùng chính xác cụm từ học thuật 'cabe destacar', 'a raíz de'"],
        mod_title="Chương 1: Matices Pragmáticos y Retórica (DELE C2)",
        unit_title="Unit 1.1: Por mucho que & Registro culto",
        lesson_slug="es-c2-por-mucho-que",
        lesson_title="Nhượng bộ nhấn mạnh 'Por mucho que' và diễn đạt học thuật DELE C2",
        objective="Diễn đạt lập luận sắc bén, giàu sắc thái và kiểm soát hoàn toàn thanh điệu văn phong C2.",
        vocab=[
            {"word": "cabe destacar", "reading": "/ˈkaβe destaˈkaɾ/", "pos": "expression", "meaning": "đáng chú ý là / cần nhấn mạnh", "example": "Cabe destacar la coherencia del currículo.", "example_vi": "Đáng chú ý là tính nhất quán của giáo trình."},
            {"word": "a raíz de", "reading": "/a raˈiθ de/", "pos": "preposition", "meaning": "bắt nguồn từ / nhân sự kiện", "example": "A raíz de la auditoría se corrigieron cinco fallos.", "example_vi": "Bắt nguồn từ cuộc kiểm toán, năm lỗi đã được sửa."},
            {"word": "riguroso", "reading": "/riɣuˈɾoso/", "pos": "adjective", "meaning": "chặt chẽ, nghiêm ngặt", "example": "Aplicamos un control riguroso.", "example_vi": "Chúng tôi áp dụng quy trình kiểm định nghiêm ngặt."},
        ],
        grammar=[
            {
                "title": "Por mucho / más que + Subjuntivo & Cabe destacar",
                "formula": "Por mucho/más que + V(Subjuntivo), + Mệnh đề chính | Cabe + Infinitif (destacar/señalar/subrayar)",
                "usage": "Cấu trúc đắt giá trong thuyết trình học thuật, xã luận và kỳ thi DELE C2.",
                "examples": ["Por mucho que evolucione la tecnología, el criterio humano sigue siendo clave."],
                "common_mistakes": ["'Cabe' chỉ dùng ở ngôi thứ 3 số ít + nguyên mẫu (cabe destacar, không chia caben)."],
            }
        ],
        reading={"passage": "A raíz de las recientes reformas educativas, cabe destacar que la excelencia lingüística exige una práctica constante. Por mucho que se multipliquen las herramientas, el discernimiento del aprendiz continúa siendo decisivo.", "translation_hint": "Từ các cải cách giáo dục gần đây, đáng chú ý là sự xuất sắc ngôn ngữ đòi hỏi rèn luyện bền bỉ; dù công cụ có nhân lên bao nhiêu thì năng lực phân định của người học vẫn mang tính quyết định."},
        listening={"audio_text": "Cabe subrayar que, por muy complejo que parezca un texto, su estructura argumentativa siempre obedece a una lógica interna.", "script": ["Catedrático: Cabe subrayar que, por muy complejo que parezca un texto, su estructura argumentativa siempre obedece a una lógica interna."], "speaker_notes": "Chú ý cấu trúc 'por muy + tính từ + que + Subjuntivo'."},
        speaking={"topic": "Tranh luận học thuật về vai trò của người học tự chủ", "prompts": ["¿Qué papel desempeña el criterio crítico en el dominio C2?"], "sample_dialogue": ["A: ¿Basta con usar aplicaciones?", "B: Cabe señalar que, por útiles que sean, la reflexión activa es irremplazable."], "tips": "Kết hợp 'Cabe destacar / Cabe señalar' để mở đầu luận điểm chính một cách trang trọng."},
        writing={"prompt": "Viết đoạn lập luận 120 từ về chất lượng nội dung trong nền tảng học ngôn ngữ.", "instructions": "Sử dụng 'Cabe destacar', 'a raíz de' và 'por mucho que + Subjuntivo'.", "sample_answer": "A raíz de la expansión digital, cabe destacar la urgencia de garantizar el rigor académico. Por mucho que crezca la oferta de cursos, solo los contenidos verificados generan un progreso duradero.", "rubric": ["Thanh điệu học thuật C2 chuẩn", "Chia đúng Subjuntivo sau por mucho que"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Por mucho que ___ (insistir), no cambiará los datos.", "payload": {"options": ["insistas", "insistes", "insistirás", "insististe"]}, "correct_answer": {"value": "insistas"}, "explanation": "Cấu trúc nhượng bộ 'Por mucho que' cho tình huống giả định/nhấn mạnh đi với Subjuntivo: insistas."},
            {"exercise_type": "vocabulary_practice", "prompt": "Cụm từ 'Cabe destacar' có nghĩa là gì?", "payload": {"options": ["Đáng chú ý / cần nhấn mạnh", "Không cần quan tâm", "Có thể bỏ qua", "Trái ngược hoàn toàn"]}, "correct_answer": {"value": "Đáng chú ý / cần nhấn mạnh"}, "explanation": "Cabe destacar = đáng chú ý là (văn phong học thuật trang trọng)."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: 'A raíz de' diễn tả nguyên nhân/điểm khởi phát của một sự việc.", "payload": {"statement": "A raíz de = bắt nguồn từ"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — 'a raíz de' nghĩa là 'bắt nguồn từ / do hậu quả của'."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final Spanish C2] Theo đoạn đọc, điều gì vẫn giữ vai trò quyết định dù công cụ ngày càng nhiều?", "payload": {"options": ["Năng lực phân định của người học (el discernimiento del aprendiz)", "Số lượng ứng dụng", "Tốc độ gõ phím", "Học thụ động"]}, "correct_answer": {"value": "Năng lực phân định của người học (el discernimiento del aprendiz)"}, "explanation": "Đoạn văn nêu: 'el discernimiento del aprendiz continúa siendo decisivo.'"},
        ],
    ),
]
