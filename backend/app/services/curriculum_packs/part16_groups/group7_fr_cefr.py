"""Group 7: French CEFR (A1-C2 / DELF-DALF) Core Curriculum Expansion."""

from __future__ import annotations

from app.services.curriculum_packs.part16_groups.helpers import (
    fill,
    grammar,
    lesson,
    mcq,
    tf,
    vocab,
)

GROUP7_FR_CEFR: dict[str, dict] = {
    "fr-a1-delf-starter": {
        "modules": [
            {
                "title": "Chương 2: Mạo từ, Động từ nhóm -er & Sinh hoạt hằng ngày (French A1)",
                "description": "Phân biệt giống đực/cái (le/la/un/une), chia động từ quy tắc đuôi -er và câu phủ định ne...pas.",
                "objectives": ["Chọn đúng mạo từ xác định và bất định theo giống danh từ", "Chia động từ nhóm 1 (-er) và đặt câu phủ định ne...pas"],
                "units": [
                    {
                        "title": "Unit 2.1: Động từ nhóm -er & Phủ định ne...pas",
                        "description": "Nền tảng đặt câu giao tiếp DELF A1.",
                        "lessons": [
                            lesson(
                                "fr-a1-l01-er-verbs-negation",
                                "Chia động từ nhóm -er (parler, habiter) & Phủ định ne...pas",
                                "grammar",
                                "Chia 6 ngôi hiện tại của động từ nhóm -er và kẹp ne...pas (hoặc n'...pas) quanh động từ.",
                                {
                                    "vocabulary": [
                                        vocab("habiter", "/a.bi.te/", "verb", "sống, cư trú", "J'habite à Hanoï.", "Tôi sống ở Hà Nội."),
                                        vocab("parler", "/paʁ.le/", "verb", "nói (ngôn ngữ)", "Nous parlons un peu français.", "Chúng tôi nói một chút tiếng Pháp."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Hiện tại nhóm -er & Phủ định ne...pas",
                                            "je -e | tu -es | il/elle -e | nous -ons | vous -ez | ils/elles -ent | Phủ định: S + ne/n' + V + pas",
                                            "Trước nguyên âm hoặc 'h' câm, 'ne' rút gọn thành 'n'' (Je n'habite pas à Paris).",
                                            ["Elle travaille dans une banque.", "Je ne bois pas de café le soir."],
                                            ["Sai: Je ne parle français pas → Đúng: Je ne parle pas français."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chia đúng động từ 'parler' với ngôi 'vous': 'Vous ___ français ?'", ["parle", "parles", "parlons", "parlez"], "parlez", "Ngôi 'vous' của động từ nhóm -er luôn kết thúc bằng -ez → parlez.", "grammar_practice"),
                                    mcq("Chọn câu phủ định đúng cho 'J'habite à Lyon':", ["Je ne habite pas à Lyon.", "Je n'habite pas à Lyon.", "J'habite ne pas à Lyon.", "Je pas habite à Lyon."], "Je n'habite pas à Lyon.", "'habite' bắt đầu bằng h câm nên 'ne' rút gọn thành 'n''.", "grammar_practice"),
                                    fill("Nous ______ (travailler) du lundi au vendredi.", ["travaillons"], "Ngôi 'nous' chia đuôi -ons → travaillons.", "travaill..."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 FR A1] Ils ___ à Paris depuis septembre.", ["habite", "habites", "habitons", "habitent"], "habitent", "Ngôi số nhiều 'Ils' chia đuôi -ent (âm câm): habitent."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final French A1] Tu ___ au café avec nous ? (aller)", ["vais", "vas", "va", "allez"], "vas", "Động từ bất quy tắc 'aller' chia với 'tu' là 'vas'."),
        ],
    },
    "fr-a2-passe-compose": {
        "modules": [
            {
                "title": "Chương 2: Passé Composé với Être vs Avoir & Kế hoạch Futur Proche (French A2)",
                "description": "Phân biệt trợ động từ avoir và être (nhóm động từ chuyển động DR MRS VANDERTRAMP) và hợp giống số quá khứ phân từ.",
                "objectives": ["Chọn đúng trợ động từ être cho aller/venir/partir/arriver", "Hợp giống/số quá khứ phân từ khi dùng être"],
                "units": [
                    {
                        "title": "Unit 2.1: Passé Composé với Être & Futur Proche",
                        "description": "Kể lại chuyến đi và kế hoạch sắp tới chuẩn DELF A2.",
                        "lessons": [
                            lesson(
                                "fr-a2-l01-passe-compose-etre-accord",
                                "Passé Composé với Être & Hợp giống số (Accord)",
                                "grammar",
                                "Chia đúng Passé Composé với trợ động từ être và thêm -e / -s / -es cho phân từ theo chủ ngữ.",
                                {
                                    "vocabulary": [
                                        vocab("partir", "/paʁ.tiʁ/", "verb", "khởi hành, rời đi", "Elle est partie tôt ce matin.", "Cô ấy đã khởi hành sớm sáng nay."),
                                        vocab("arriver", "/a.ʁi.ve/", "verb", "đến nơi", "Nous sommes arrivés à la gare à 9h.", "Chúng tôi đã đến ga lúc 9 giờ."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Accord với Être ở Passé Composé",
                                            "S + suis/es/est/sommes/êtes/sont + Participe Passé (+ e giống cái / + s số nhiều)",
                                            "Các động từ di chuyển cơ bản (aller, venir, arriver, partir, entrer, sortir, rester) và động từ phản thân luôn đi với être.",
                                            ["Marie est allée à Nice.", "Mes amis sont venus hier soir."],
                                            ["Sai: Elle a allé au marché → Đúng: Elle est allée au marché."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu Passé Composé đúng cho chủ ngữ giống cái 'Sophie':", ["Sophie a allé à Lyon.", "Sophie est allé à Lyon.", "Sophie est allée à Lyon.", "Sophie est allés à Lyon."], "Sophie est allée à Lyon.", "'aller' đi với trợ động từ être và hợp giống cái với Sophie (+e → allée).", "grammar_practice"),
                                    fill("Hier, nous ______ (aller) au musée avec la classe. (sommes allés / avons allé)", ["sommes allés", "sommes allées"], "'aller' luôn chia với être ('sommes allés').", "sommes ..."),
                                    tf("Đúng hay Sai: Cấu trúc Futur Proche (tương lai gần) là 'aller (hiện tại) + động từ nguyên mẫu' (ví dụ: Je vais voyager).", "Je vais voyager.", True, "Đúng — dùng để nói kế hoạch sắp thực hiện."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 FR A2] Elles ___ parties en train hier matin.", ["ont", "sont", "sommes", "avez"], "sont", "'partir' chia với trợ động từ être → Elles sont parties."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final French A2] Demain soir, nous ___ visiter le vieux quartier.", ["allons", "sommes", "avons", "irons allons"], "allons", "Futur Proche: aller (nous allons) + infinitif (visiter)."),
        ],
    },
    "fr-b1-imparfait-opinions": {
        "modules": [
            {
                "title": "Chương 2: Tương phản Passé Composé vs Imparfait & Đại từ Quan hệ (French B1)",
                "description": "Phối hợp hai thì quá khứ khi kể chuyện và nối câu bằng qui / que / où chuẩn DELF B1.",
                "objectives": ["Phân biệt bối cảnh/thói quen (Imparfait) với biến cố đột ngột (Passé Composé)", "Dùng đúng qui (chủ ngữ), que (tân ngữ trực tiếp) và où (nơi chốn/thời gian)"],
                "units": [
                    {
                        "title": "Unit 2.1: Imparfait vs Passé Composé & Qui/Que/Où",
                        "description": "Kể chuyện mạch lạc và trình bày quan điểm cá nhân bậc B1.",
                        "lessons": [
                            lesson(
                                "fr-b1-l01-imparfait-vs-pc-relatives",
                                "Phối hợp Imparfait – Passé Composé & Đại từ qui / que / où",
                                "grammar",
                                "Chọn đúng thì nền (Imparfait) và hành động cắt ngang (Passé Composé), cùng đại từ quan hệ không sai chức năng.",
                                {
                                    "vocabulary": [
                                        vocab("soudain", "/su.dɛ̃/", "adverb", "đột nhiên", "Il pleuvait quand soudain le train s'est arrêté.", "Trời đang mưa thì đột nhiên tàu dừng lại."),
                                        vocab("à mon avis", "/a mɔ̃.n‿a.vi/", "phrase", "theo ý kiến tôi", "À mon avis, les transports publics doivent être prioritaires.", "Theo tôi, giao thông công cộng cần được ưu tiên."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Qui vs Que (B1)",
                                            "qui + Động từ (làm chủ ngữ) | que (qu') + Chủ ngữ + Động từ (làm tân ngữ trực tiếp)",
                                            "Mẹo cực nhanh: ngay sau chỗ trống là ĐỘNG TỪ → chọn 'qui'; ngay sau là CHỦ NGỮ → chọn 'que'.",
                                            ["Le collègue qui travaille ici est bilingue.", "Le livre que j'ai lu est passionnant."],
                                            ["Sai: Le film qui j'ai vu → Đúng: Le film que j'ai vu."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn đại từ quan hệ đúng: 'C'est le rapport ___ nous avons préparé pour le client.'", ["qui", "que", "où", "dont"], "que", "Ngay sau chỗ trống là chủ ngữ 'nous' (tân ngữ trực tiếp của préparer) → chọn 'que'.", "grammar_practice"),
                                    mcq("Hoàn thành câu kể chuyện: 'Je ___ (lire) quand le téléphone ___ (sonner).'", ["lisais / a sonné", "ai lu / sonnait", "lisais / sonnait", "lis / a sonné"], "lisais / a sonné", "Hành động nền đang diễn ra (Imparfait: lisais) bị tiếng chuông cắt ngang (Passé Composé: a sonné).", "grammar_practice"),
                                    fill("La ville ______ je suis né est au bord de la mer. (qui / que / où)", ["où"], "Chỉ nơi chốn diễn ra sự việc dùng 'où'.", "où"),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 FR B1] L'étudiant ___ a posé cette question vient de Hué.", ["que", "qui", "où", "dont"], "qui", "Ngay sau chỗ trống là động từ 'a posé' nên đại từ quan hệ làm chủ ngữ → 'qui'."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final French B1] Quand j'étais enfant, je ___ souvent chez mes grands-parents.", ["suis allé", "allais", "vais", "irai"], "allais", "Thói quen lặp đi lặp lại trong quá khứ ('souvent') dùng Imparfait → allais."),
        ],
    },
    "fr-b2-subjonctif-debate": {
        "modules": [
            {
                "title": "Chương 2: Subjonctif Présent trong Tranh luận & Nhượng bộ (French B2)",
                "description": "Sử dụng Subjonctif sau các biểu thức ý chí, cảm xúc, nghi ngờ và liên từ bien que / quoique / avant que.",
                "objectives": ["Phân biệt khi nào dùng Indicatif (chắc chắn: je pense que) với Subjonctif (phủ định/nghi ngờ: je ne pense pas que, bien que)", "Lập luận tranh luận chuẩn DELF B2"],
                "units": [
                    {
                        "title": "Unit 2.1: Subjonctif vs Indicatif trong Tranh luận B2",
                        "description": "Tiêu chí ngữ pháp cốt lõi để đạt điểm cao viết & nói DELF B2.",
                        "lessons": [
                            lesson(
                                "fr-b2-l01-subjonctif-bien-que-opinion",
                                "Subjonctif sau bien que, il faut que & phủ định quan điểm",
                                "grammar",
                                "Chia chuẩn các động từ bất quy tắc ở Subjonctif (être → soit, avoir → ait, faire → fasse, pouvoir → puisse).",
                                {
                                    "vocabulary": [
                                        vocab("bien que", "/bjɛ̃ kə/", "conjunction", "mặc dù (+ Subjonctif)", "Bien que ce projet soit ambitieux, il reste réalisable.", "Mặc dù dự án này tham vọng, nó vẫn khả thi."),
                                        vocab("en revanche", "/ɑ̃ ʁə.vɑ̃ʃ/", "adverb", "ngược lại, bù lại", "Le loyer est élevé ; en revanche, le quartier est très sûr.", "Tiền thuê cao; bù lại khu phố rất an toàn."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Indicatif vs Subjonctif (B2)",
                                            "Je pense que + Indicatif | Je ne pense pas que / Bien que / Il faut que + Subjonctif",
                                            "Chú ý: 'bien que' luôn đòi hỏi Subjonctif, trong khi 'même si' luôn đi với Indicatif.",
                                            ["Il faut que nous fassions des efforts collectifs.", "Je ne crois pas qu'il puisse venir ce soir."],
                                            ["Sai: Bien qu'il est tard → Đúng: Bien qu'il soit tard."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chia đúng động từ 'être' sau 'Bien que': 'Bien que cette réforme ___ complexe, elle est nécessaire.'", ["est", "soit", "sera", "était"], "soit", "'Bien que' bắt buộc đi với Subjonctif → être chia ngôi 3 số ít là 'soit'.", "grammar_practice"),
                                    mcq("Chọn dạng đúng sau 'Il faut que': 'Il faut que l'équipe ___ une décision rapide.' (prendre)", ["prend", "prenne", "prendra", "a pris"], "prenne", "Subjonctif của 'prendre' ngôi 3 số ít là 'prenne'.", "grammar_practice"),
                                    tf("Đúng hay Sai: Sau 'je pense que' (khẳng định), tiếng Pháp chuẩn dùng Indicatif chứ không dùng Subjonctif.", "Je pense que + Indicatif.", True, "Đúng — chỉ khi phủ định ('je ne pense pas que') hoặc nghi vấn đảo ngữ mới chuyển sang Subjonctif."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 FR B2] Je doute qu'ils ___ terminer le rapport avant midi. (pouvoir)", ["peuvent", "puissent", "pourront", "pouvaient"], "puissent", "Động từ nghi ngờ 'douter que' kéo theo Subjonctif: pouvoir → puissent."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final French B2] Bien qu'elle ___ beaucoup d'expérience, elle continue à se former. (avoir)", ["a", "ait", "aura", "avait"], "ait", "Subjonctif của 'avoir' với ngôi 'elle' là 'ait'."),
        ],
    },
    "fr-c1-synthesis-connectors": {
        "modules": [
            {
                "title": "Chương 2: Tổng hợp Văn bản (Synthèse DALF C1) & Liên kết Học thuật",
                "description": "Kỹ thuật tổng hợp đa nguồn không sao chép nguyên văn (reformulation) và làm chủ các liên từ cao cấp (néanmoins, dès lors, en dépit de).",
                "objectives": ["Vận dụng chính xác liên từ hệ quả/nhượng bộ học thuật C1", "Diễn đạt lại luận điểm khách quan bằng cụm danh từ hóa"],
                "units": [
                    {
                        "title": "Unit 2.1: Reformulation & Connecteurs Logiques DALF C1",
                        "description": "Kỹ năng trung tâm của bài thi Synthèse de documents DALF C1.",
                        "lessons": [
                            lesson(
                                "fr-c1-l01-synthese-connecteurs",
                                "Liên từ Học thuật C1 (en dépit de, néanmoins, dès lors) & Reformulation",
                                "writing",
                                "Kết nối các nguồn tài liệu đối lập một cách khách quan mà không đưa ý kiến chủ quan vào bài Synthèse.",
                                {
                                    "vocabulary": [
                                        vocab("en dépit de", "/ɑ̃ de.pi də/", "preposition", "bất chấp (+ Danh từ)", "En dépit des obstacles budgétaires, l'étude a abouti.", "Bất chấp trở ngại ngân sách, nghiên cứu đã thành công."),
                                        vocab("dès lors", "/dɛ lɔʁ/", "adverb", "từ đó, vì lẽ đó", "Les données ont été publiées ; dès lors, le débat s'est intensifié.", "Dữ liệu đã được công bố; từ đó cuộc tranh luận trở nên gay gắt hơn."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Phân biệt cấu trúc nhượng bộ C1",
                                            "En dépit de / Malgré + Nom | Quoique / Bien que + Subjonctif | Néanmoins / Toutefois + Phrase",
                                            "Tránh lặp 'mais' và 'parce que' trong bài viết DALF C1; thay bằng chuỗi liên từ phân tầng rõ ràng.",
                                            ["Les résultats sont encourageants ; toutefois, des réserves subsistent."],
                                            ["Sai: En dépit qu'il pleuve → Đúng: En dépit de la pluie / Bien qu'il pleuve."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn liên từ đúng trước cụm danh từ 'les critiques initiales': '___ les critiques initiales, le dispositif a convaincu.'", ["Bien que", "En dépit de", "Quoique", "Pourvu que"], "En dépit de", "Theo sau là cụm danh từ nên dùng giới từ 'En dépit de' (= Malgré).", "grammar_practice"),
                                    tf("Đúng hay Sai: Trong bài thi Synthèse de documents (DALF C1), thí sinh KHÔNG được đưa quan điểm cá nhân 'À mon avis' mà chỉ tổng hợp khách quan từ các văn bản nguồn.", "La synthèse DALF C1 reste strictement objective.", True, "Đúng — đây là quy tắc chấm điểm cốt lõi của France Éducation international cho DALF C1."),
                                    fill("Les coûts ont chuté ; ______ (tuy nhiên / dẫu vậy), la qualité reste stable.", ["néanmoins", "toutefois", "cependant"], "Ba trạng từ tương phản học thuật chuẩn C1: néanmoins / toutefois / cependant.", "néan..."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 FR C1] Ce phénomène s'accentue ; ___, une régulation s'impose.", ["dès lors", "en dépit de", "quoique", "bien que"], "dès lors", "Diễn tả hệ quả logic tất yếu trong văn bản học thuật: 'dès lors'."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final French C1] ___ les avis divergent, un consensus minimal se dégage.", ["Malgré", "En dépit de", "Quoique", "Grâce à"], "Quoique", "Theo sau là mệnh đề đầy đủ ở Subjonctif ('les avis divergent') → dùng liên từ 'Quoique'."),
        ],
    },
    "fr-c2-rhetoric-mastery": {
        "modules": [
            {
                "title": "Chương 2: Sắc thái Tu từ, Đảo ngữ Văn chương & Phản biện DALF C2",
                "description": "Tinh chỉnh thanh ghi trang trọng cực đại với đảo ngữ sau trạng từ đầu câu (Aussi, Peut-être, Encore faut-il) và câu giả định tinh tế.",
                "objectives": ["Áp dụng đảo ngữ chủ–động từ sau 'Aussi' (= Vì vậy) và 'Encore faut-il'", "Kiểm soát sắc thái tinh vi trong diễn ngôn DALF C2"],
                "units": [
                    {
                        "title": "Unit 2.1: Đảo ngữ Trang trọng & Nuances DALF C2",
                        "description": "Ngôn ngữ lập luận chính sách và học thuật cấp cao nhất.",
                        "lessons": [
                            lesson(
                                "fr-c2-l01-inversion-aussi-encore-faut-il",
                                "Đảo ngữ sau Aussi (= Do đó) & Cấu trúc phản biện Encore faut-il",
                                "reading",
                                "Phân biệt 'aussi' giữa câu (= cũng) với 'Aussi + đảo ngữ' đầu câu (= Do đó, vì vậy) và dùng 'Encore faut-il que'.",
                                {
                                    "vocabulary": [
                                        vocab("Aussi + inversion", "/o.si/", "connector", "Do đó, vì vậy (đầu câu, văn phong trang trọng)", "Aussi convient-il de réévaluer ces hypothèses.", "Do đó, cần đánh giá lại các giả thuyết này."),
                                        vocab("Encore faut-il", "/ɑ̃.kɔʁ fo.t‿il/", "expression", "Thế nhưng vẫn còn phải...", "L'idée est séduisante ; encore faut-il en démontrer la viabilité.", "Ý tưởng rất hấp dẫn; thế nhưng vẫn cần chứng minh tính khả thi của nó."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Aussi + Inversion (C2)",
                                            "Aussi + V + -t- + pronom (Aussi faut-il / Aussi convient-il / Aussi avons-nous décidé)",
                                            "Rất phổ biến trong xã luận Le Monde, báo cáo chính sách và bài luận DALF C2.",
                                            ["Les écarts persistent ; aussi est-il urgent d'agir."],
                                            ["Sai: Aussi il faut agir (nghĩa 'vì vậy' bắt buộc đảo ngữ) → Đúng: Aussi faut-il agir."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu dùng đúng 'Aussi' mang nghĩa 'Do đó / Vì vậy' ở đầu câu bậc C2:", ["Aussi il convient de nuancer ce constat.", "Aussi convient-il de nuancer ce constat.", "Aussi que convient-il de nuancer ce constat.", "Aussi nous convenons de nuancer."], "Aussi convient-il de nuancer ce constat.", "'Aussi' đầu câu mang nghĩa hệ quả bắt buộc đảo ngữ 'convient-il'.", "grammar_practice"),
                                    mcq("Cấu trúc 'Encore faut-il que les acteurs ___ leurs engagements' đòi hỏi dạng nào của 'respecter'?", ["respectent (Subjonctif)", "respecteront", "respectaient", "ont respecté"], "respectent (Subjonctif)", "'Encore faut-il que' luôn kéo theo Subjonctif.", "grammar_practice"),
                                    tf("Đúng hay Sai: Cụm 'Force est de constater que...' mang nghĩa trang trọng 'Phải thừa nhận một thực tế rằng...'.", "Force est de constater que...", True, "Đúng — cấu trúc đặc trưng rất hay dùng trong bài luận DALF C2."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 FR C2] Ce modèle semble prometteur ; encore ___ en vérifier l'impact à long terme.", ["faut-il", "il faut", "fallait", "faudra il"], "faut-il", "Cấu trúc phản biện chuẩn C2 có đảo ngữ: 'encore faut-il + infinitif'."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final French C2] Les ressources s'amenuisent ; aussi ___ repenser nos priorités.", ["devons-nous", "nous devons", "nous devrons", "devons nous pas"], "devons-nous", "'Aussi' (= do đó) đứng đầu mệnh đề bắt buộc đảo ngữ 'devons-nous'."),
        ],
    },
}
