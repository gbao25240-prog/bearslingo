"""Group 9: Spanish CEFR (A1-C2 / DELE-PCIC) Core Curriculum Expansion."""

from __future__ import annotations

from app.services.curriculum_packs.part16_groups.helpers import (
    fill,
    grammar,
    lesson,
    mcq,
    tf,
    vocab,
)

GROUP9_ES_CEFR: dict[str, dict] = {
    "es-a1-dele-starter": {
        "modules": [
            {
                "title": "Chương 2: Phân biệt Ser vs Estar & Động từ Hiện tại -ar/-er/-ir (Spanish A1)",
                "description": "Nắm vững ranh giới sống còn giữa ser (bản chất, nghề nghiệp, xuất xứ) và estar (vị trí, trạng thái tạm thời) cùng 3 nhóm động từ hiện tại.",
                "objectives": ["Chọn đúng ser vs estar trong các câu mô tả người, cảm xúc và địa điểm", "Chia động từ quy tắc nhóm -ar, -er, -ir ở Hiện tại đơn"],
                "units": [
                    {
                        "title": "Unit 2.1: Ser vs Estar & Presente de Indicativo",
                        "description": "Trụ cột ngữ pháp DELE A1.",
                        "lessons": [
                            lesson(
                                "es-a1-l01-ser-vs-estar-presente",
                                "Phân biệt Ser và Estar & Động từ Hiện tại (-ar / -er / -ir)",
                                "grammar",
                                "Sử dụng chính xác ser cho đặc điểm cố định và estar cho vị trí địa lý lẫn trạng thái tạm thời.",
                                {
                                    "vocabulary": [
                                        vocab("cansado/a", "/kanˈsa.ðo/", "adjective", "mệt mỏi (trạng thái → estar)", "Hoy estoy muy cansado.", "Hôm nay tôi rất mệt."),
                                        vocab("ubicado / estar en", "/esˈtaɾ en/", "phrase", "nằm ở (vị trí → luôn dùng estar)", "El museo está cerca de la plaza.", "Bảo tàng nằm gần quảng trường."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Ser vs Estar (A1)",
                                            "SER (soy/eres/es/somos/sois/son): quốc tịch, nghề nghiệp, bản chất, giờ | ESTAR (estoy/estás/está/estamos/estáis/están): vị trí (kể cả thành phố!), cảm xúc, trạng thái",
                                            "Mẹo kinh điển: Vị trí địa lý của tòa nhà/thành phố TUY cố định nhưng tiếng Tây Ban Nha LUÔN dùng 'estar' (Madrid está en España).",
                                            ["Mi hermana es médica.", "Hanói está en el norte de Vietnam."],
                                            ["Sai: Madrid es en España → Đúng: Madrid está en España."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn động từ đúng chỉ vị trí địa lý: 'La farmacia ___ al lado del banco.'", ["es", "está", "son", "están"], "está", "Chỉ vị trí địa điểm luôn dùng 'estar' → La farmacia está.", "grammar_practice"),
                                    mcq("Chọn câu đúng cho 'Hôm nay tôi hơi mệt':", ["Hoy soy un poco cansado.", "Hoy estoy un poco cansado.", "Hoy eres un poco cansado.", "Hoy está un poco cansado."], "Hoy estoy un poco cansado.", "Trạng thái tạm thời (mệt mỏi hôm nay) dùng 'estar' → estoy.", "grammar_practice"),
                                    fill("Nosotros ______ (hablar) español en clase todos los días.", ["hablamos"], "Động từ nhóm -ar chia ngôi 'nosotros' là -amos → hablamos.", "habl..."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 ES A1] Mis padres ___ de Đà Nẵng, pero ahora ___ en Ciudad Ho Chi Minh.", ["están / son", "son / están", "es / está", "son / son"], "son / están", "Xuất xứ dùng 'ser' (son de...); vị trí hiện tại dùng 'estar' (están en...)."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final Spanish A1] ¿Dónde ___ los libros? (vị trí số nhiều)", ["son", "están", "es", "está"], "están", "Hỏi vị trí của danh từ số nhiều 'los libros' dùng 'están'."),
        ],
    },
    "es-a2-preterito-indefinido": {
        "modules": [
            {
                "title": "Chương 2: Quá khứ Bất quy tắc (fui, tuve, hice) & Por vs Para cơ bản (Spanish A2)",
                "description": "Chia các động từ bất quy tắc tần suất cao ở Pretérito Indefinido và phân biệt mục đích (para) với nguyên nhân/khoảng thời gian (por).",
                "objectives": ["Dùng chính xác ir/ser (fui/fue), tener (tuve), hacer (hice) ở quá khứ đơn", "Phân biệt por và para trong giao tiếp du lịch và đời sống A2"],
                "units": [
                    {
                        "title": "Unit 2.1: Indefinido Bất quy tắc & Por vs Para",
                        "description": "Hai điểm ngữ pháp quan trọng nhất của DELE A2.",
                        "lessons": [
                            lesson(
                                "es-a2-l01-indefinido-por-para",
                                "Quá khứ Bất quy tắc (ir/hacer/tener) & Giới từ Por vs Para",
                                "grammar",
                                "Kể lại sự kiện quá khứ rõ mốc thời gian và chọn đúng por hay para theo chức năng.",
                                {
                                    "vocabulary": [
                                        vocab("anoche / el mes pasado", "/aˈno.tʃe/", "adverb", "tối qua / tháng trước", "Anoche hice una paella deliciosa.", "Tối qua tôi đã nấu một món paella rất ngon."),
                                        vocab("para / por", "/ˈpa.ɾa/ /poɾ/", "preposition", "để, cho (đích) / vì, qua, trong khoảng", "Estudio español para viajar por América Latina.", "Tôi học tiếng Tây Ban Nha để đi du lịch khắp Mỹ Latinh."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Por vs Para (A2)",
                                            "PARA: mục đích (para + V), người nhận, hạn chót (para el lunes) | POR: nguyên nhân (por la lluvia), khoảng thời gian, di chuyển qua (por el parque), giá tiền",
                                            "Trong Pretérito Indefinido, 'ir' (đi) và 'ser' (là) có cùng dạng chia: fui, fuiste, fue, fuimos, fuisteis, fueron.",
                                            ["El informe es para el viernes.", "Gracias por tu ayuda."],
                                            ["Sai: Gracias para tu ayuda → Đúng: Gracias por tu ayuda."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn giới từ đúng: 'Compré este regalo ___ mi madre.' (người nhận)", ["por", "para", "de", "en"], "para", "Chỉ người nhận món quà luôn dùng 'para'.", "grammar_practice"),
                                    mcq("Chia đúng động từ 'ir' ở quá khứ đơn với ngôi 'nosotros': 'El verano pasado nosotros ___ a Valencia.'", ["vamos", "fuimos", "ibamos", "hemos ido"], "fuimos", "Quá khứ đơn Pretérito Indefinido của 'ir' ngôi nosotros là 'fuimos'.", "grammar_practice"),
                                    fill("Muchas gracias ______ tu paciencia. (por / para)", ["por"], "Cảm ơn vì điều gì luôn đi với 'por': Gracias por...", "p..."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 ES A2] Ayer no ___ (poder) ir a clase ___ el tráfico.", ["pude / por", "puedo / para", "pude / para", "podía / por"], "pude / por", "'Ayer' dùng Indefinido (pude); nguyên nhân tắc đường dùng 'por'."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final Spanish A2] Necesito terminar este trabajo ___ mañana a las diez. (hạn chót)", ["por", "para", "en", "desde"], "para", "Hạn chót (deadline) trong tiếng Tây Ban Nha luôn dùng 'para'."),
        ],
    },
    "es-b1-imperfecto-narracion": {
        "modules": [
            {
                "title": "Chương 2: Kể chuyện Phối hợp Imperfecto – Indefinido & Nhập môn Subjuntivo (Spanish B1)",
                "description": "Phối hợp bối cảnh quá khứ (Pretérito Imperfecto) với sự kiện chính (Indefinido) và bước đầu dùng Presente de Subjuntivo sau mong muốn/khuyên nhủ.",
                "objectives": ["Phân biệt bối cảnh/thói quen (Imperfecto) với hành động hoàn tất (Indefinido)", "Dùng Subjuntivo sau quiero que, espero que, te recomiendo que"],
                "units": [
                    {
                        "title": "Unit 2.1: Kể chuyện Quá khứ & Subjuntivo Khởi đầu B1",
                        "description": "Chuyển tiếp vững chắc từ DELE A2 lên DELE B1.",
                        "lessons": [
                            lesson(
                                "es-b1-l01-imperfecto-subjuntivo-intro",
                                "Imperfecto vs Indefinido & Subjuntivo sau Quiero que / Espero que",
                                "grammar",
                                "Tạo câu kể chuyện tự nhiên và chia Presente de Subjuntivo khi hai vế khác chủ ngữ.",
                                {
                                    "vocabulary": [
                                        vocab("mientras", "/ˈmjen.tɾas/", "conjunction", "trong khi", "Mientras cocinaba, sonó el timbre.", "Trong khi tôi đang nấu ăn thì chuông cửa reo."),
                                        vocab("ojalá", "/o.xaˈla/", "interjection", "ước gì, mong sao (+ Subjuntivo)", "Ojalá tengas un buen viaje.", "Mong sao bạn có một chuyến đi tốt đẹp."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Subjuntivo khi khác chủ ngữ (B1)",
                                            "Cùng chủ ngữ: Quiero + Infinitivo (Quiero descansar) | Khác chủ ngữ: Quiero que + Subjuntivo (Quiero que descanses)",
                                            "Quy tắc đổi nguyên âm ở Presente de Subjuntivo: nhóm -ar đổi sang -e (hable), nhóm -er/-ir đổi sang -a (coma, viva).",
                                            ["Espero que disfrutes del curso.", "Te recomiendo que leas el artículo."],
                                            ["Sai: Quiero que vienes mañana → Đúng: Quiero que vengas mañana."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chia đúng động từ 'venir' sau 'Espero que': 'Espero que tú ___ a nuestra presentación.'", ["vienes", "vengas", "vendrás", "viniste"], "vengas", "Khác chủ ngữ sau động từ mong muốn 'esperar que' bắt buộc dùng Subjuntivo → vengas.", "grammar_practice"),
                                    mcq("Chọn cặp thì đúng cho câu kể chuyện: 'Cuando ___ (caminar) por el parque, ___ (encontrar) una cartera.'", ["caminaba / encontré", "caminé / encontraba", "camino / encontré", "caminaba / encontraba"], "caminaba / encontré", "Hành động nền đang đi dạo (Imperfecto: caminaba) bị sự việc nhặt thấy ví cắt ngang (Indefinido: encontré).", "grammar_practice"),
                                    fill("Te recomiendo que ______ (estudiar) veinte minutos cada día.", ["estudies"], "Nhóm -ar chuyển sang đuôi -es ở ngôi 'tú' của Subjuntivo → estudies.", "estudi..."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 ES B1] Ojalá ___ buen tiempo este fin de semana. (hacer)", ["hace", "haga", "hará", "hizo"], "haga", "'Ojalá' luôn đi với Subjuntivo → hacer chia là 'haga'."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final Spanish B1] Mi jefe quiere que nosotros ___ el proyecto antes del viernes. (terminar)", ["terminamos", "terminemos", "terminaremos", "terminábamos"], "terminemos", "Khác chủ ngữ sau 'quiere que' dùng Subjuntivo ngôi nosotros (-ar → -emos): terminemos."),
        ],
    },
    "es-b2-subjuntivo-opinions": {
        "modules": [
            {
                "title": "Chương 2: Aunque + Indicativo vs Subjuntivo & Lập luận Tranh luận (Spanish B2)",
                "description": "Phân biệt sắc thái tinh tế khi dùng Indicativo (sự thật đã biết) so với Subjuntivo (giả định/chưa biết) sau aunque và mệnh đề quan hệ.",
                "objectives": ["Phân biệt aunque + Indicativo vs aunque + Subjuntivo", "Tranh luận hai chiều bằng sin embargo, no obstante, a pesar de que"],
                "units": [
                    {
                        "title": "Unit 2.1: Sắc thái Aunque & Mệnh đề Quan hệ Subjuntivo B2",
                        "description": "Điểm ngữ pháp phân loại chuẩn DELE B2.",
                        "lessons": [
                            lesson(
                                "es-b2-l01-aunque-indicativo-subjuntivo",
                                "Phân biệt Aunque + Indicativo (Thực tế) vs Subjuntivo (Giả định)",
                                "grammar",
                                "Điều khiển chính xác sắc thái thực tế/giả định trong tranh luận và tìm kiếm đối tượng chưa xác định.",
                                {
                                    "vocabulary": [
                                        vocab("no obstante", "/no opsˈtan.te/", "connector", "tuy nhiên (trang trọng)", "El coste es alto; no obstante, la inversión resulta rentable.", "Chi phí cao; tuy nhiên khoản đầu tư mang lại hiệu quả."),
                                        vocab("imprescindible", "/im.pɾes.θinˈdi.βle/", "adjective", "không thể thiếu", "Es imprescindible que evaluemos todas las opciones.", "Điều không thể thiếu là chúng ta đánh giá mọi phương án."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Aunque + Indicativo vs Subjuntivo (B2)",
                                            "Aunque + Indicativo = sự thật đang/đã xảy ra (Aunque llueve, salgo) | Aunque + Subjuntivo = giả định tương lai / không chắc chắn (Aunque llueva mañana, saldré)",
                                            "Tương tự trong mệnh đề quan hệ: đối tượng đã xác định dùng Indicativo; đối tượng đang tìm chưa biết có tồn tại không dùng Subjuntivo (Busco un piso que tenga balcón).",
                                            ["Busco una profesora que hable vietnamita y español."],
                                            ["Sai: Busco un candidato que tiene 5 años (nếu chưa biết ai cụ thể) → Chuẩn B2: Busco un candidato que tenga 5 años de experiencia."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Bạn đang tuyển dụng một ứng viên bất kỳ (chưa xác định cụ thể là ai) có kinh nghiệm. Chọn câu chuẩn DELE B2:", ["Buscamos un diseñador que sabe usar Figma.", "Buscamos un diseñador que sepa usar Figma.", "Buscamos un diseñador que sabrá usar Figma.", "Buscamos un diseñador que supo usar Figma."], "Buscamos un diseñador que sepa usar Figma.", "Đối tượng tìm kiếm chưa xác định cụ thể trong mệnh đề quan hệ dùng Subjuntivo → 'sepa'.", "grammar_practice"),
                                    mcq("Chọn câu diễn tả giả định tương lai ('Dù ngày mai có mưa đi nữa, tôi vẫn sẽ chạy bộ'):", ["Aunque llueve mañana, correré.", "Aunque llueva mañana, correré.", "Aunque llovió mañana, correré.", "Aunque lloverá mañana, correré."], "Aunque llueva mañana, correré.", "Sự việc tương lai chưa chắc chắn sau 'aunque' dùng Subjuntivo ('llueva').", "grammar_practice"),
                                    tf("Đúng hay Sai: Sau 'No creo que' (phủ định quan điểm), tiếng Tây Ban Nha chuẩn dùng Subjuntivo.", "No creo que + Subjuntivo.", True, "Đúng — khẳng định 'Creo que' dùng Indicativo, phủ định 'No creo que' dùng Subjuntivo."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 ES B2] No creo que esa medida ___ el problema de fondo. (resolver)", ["resuelve", "resuelva", "resolverá", "resolvió"], "resuelva", "Phủ định quan điểm 'No creo que' yêu cầu Subjuntivo: resolver → resuelva."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final Spanish B2] Necesitamos una herramienta que nos ___ analizar los datos en tiempo real. (permitir)", ["permite", "permita", "permitirá", "permitía"], "permita", "Đối tượng chưa xác định cụ thể sau 'Necesitamos una herramienta que...' dùng Subjuntivo → permita."),
        ],
    },
    "es-c1-condicionales-discurso": {
        "modules": [
            {
                "title": "Chương 2: Điều kiện Loại 3 (Pluscuamperfecto de Subjuntivo) & Liên kết Học thuật (Spanish C1)",
                "description": "Vận dụng Si hubiera/hubiese + participio, condicional compuesto và các liên từ lập luận cấp độ DELE C1 (si bien, dado que, por consiguiente).",
                "objectives": ["Chia chính xác câu điều kiện trái quá khứ và điều kiện hỗn hợp tiếng Tây Ban Nha", "Sử dụng 'si bien' và 'por consiguiente' trong bài luận phân tích C1"],
                "units": [
                    {
                        "title": "Unit 2.1: Si hubiera + Participio & Conectores C1",
                        "description": "Chuẩn mực diễn ngôn học thuật và nghề nghiệp DELE C1.",
                        "lessons": [
                            lesson(
                                "es-c1-l01-condicional-compuesto-conectores",
                                "Câu điều kiện Trái quá khứ (Si hubiera...) & Liên từ Si bien / Por consiguiente",
                                "grammar",
                                "Phân tích giả thiết quá khứ và nối lập luận sắc bén không lặp từ cơ bản.",
                                {
                                    "vocabulary": [
                                        vocab("si bien", "/si ˈβjen/", "conjunction", "tuy rằng, mặc dù (+ Indicativo)", "Si bien el informe aporta datos valiosos, omite factores regionales.", "Tuy báo cáo đưa ra dữ liệu giá trị, nó bỏ sót yếu tố vùng miền."),
                                        vocab("por consiguiente", "/poɾ kon.siˈɣjen.te/", "connector", "do đó, hệ quả là", "La demanda superó la oferta; por consiguiente, subieron las tarifas.", "Cầu vượt cung; do đó biểu phí đã tăng."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Condicional Irreal del Pasado (C1)",
                                            "Si + hubiera/hubiese + Participio, S + habría + Participio (hoặc Condicional Simple nếu kết quả ở hiện tại)",
                                            "Lưu ý: Tuyệt đối không dùng Condicional ('habría') ngay trong mệnh đề 'Si'.",
                                            ["Si hubiéramos revisado el contrato, habríamos evitado la penalización.", "Si hubiera aceptado aquella beca, hoy viviría en Madrid."],
                                            ["Sai: Si habría sabido... → Đúng: Si hubiera sabido..."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu điều kiện loại 3 đúng chuẩn tiếng Tây Ban Nha C1:", ["Si habría llegado antes, habría visto la presentación.", "Si hubiera llegado antes, habría visto la presentación.", "Si llegaba antes, habría visto la presentación.", "Si haya llegado antes, vería la presentación."], "Si hubiera llegado antes, habría visto la presentación.", "Mệnh đề 'Si' loại 3 dùng Pluscuamperfecto de Subjuntivo ('hubiera llegado'), mệnh đề chính dùng Condicional Compuesto ('habría visto').", "grammar_practice"),
                                    mcq("Điền liên từ nhượng bộ học thuật đi với Indicativo: '___ los resultados iniciales son modestos, la tendencia es positiva.'", ["Si bien", "Para que", "Antes de que", "Sin que"], "Si bien", "'Si bien' (= mặc dù, tuy rằng) luôn đi với Indicativo trong văn phong trang trọng C1.", "grammar_practice"),
                                    fill("Si nosotros ______ (tener) más tiempo ayer, habríamos terminado el anexo.", ["hubiéramos tenido", "hubiésemos tenido"], "Pluscuamperfecto de Subjuntivo ngôi nosotros: hubiéramos/hubiésemos + tenido.", "hubiéramos ..."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 ES C1] Si ella ___ el aviso a tiempo, hoy no estaría renegociando el plazo.", ["habría leído", "hubiera leído", "haya leído", "leerá"], "hubiera leído", "Điều kiện hỗn hợp (quá khứ → hiện tại): Si + hubiera leído, hoy no estaría..."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final Spanish C1] Los indicadores muestran estancamiento; ___, urge revisar la estrategia.", ["por consiguiente", "si bien", "a pesar de", "aunque"], "por consiguiente", "Liên từ chỉ hệ quả tất yếu chuẩn văn viết C1: 'por consiguiente'."),
        ],
    },
    "es-c2-pragmatic-mastery": {
        "modules": [
            {
                "title": "Chương 2: Sắc thái Ngữ dụng, Cấu trúc Nhượng bộ Kép & Biên tập DELE C2",
                "description": "Làm chủ cấu trúc nhượng bộ lặp động từ ở Subjuntivo (pase lo que pase, digan lo que digan) và văn phong chính sách tinh chuẩn bậc C2.",
                "objectives": ["Vận dụng cấu trúc nhượng bộ lặp Subjuntivo trong phản biện sắc sảo", "Biên tập và tổng hợp đa văn bản với độ chính xác ngữ dụng cao nhất (DELE C2)"],
                "units": [
                    {
                        "title": "Unit 2.1: Estructuras Reduplicativas & Registro C2",
                        "description": "Đặc trưng ngôn ngữ bản xứ tinh thông theo chuẩn PCIC C2.",
                        "lessons": [
                            lesson(
                                "es-c2-l01-reduplicativas-pragmatica",
                                "Cấu trúc Nhượng bộ Kép (V-subj + lo que + V-subj) & Thanh ghi Học thuật C2",
                                "reading",
                                "Sử dụng linh hoạt các cấu trúc nhượng bộ nhấn mạnh và thành ngữ học thuật chuẩn DELE C2.",
                                {
                                    "vocabulary": [
                                        vocab("pase lo que pase", "/ˈpa.se lo ke ˈpa.se/", "expression", "dù có chuyện gì xảy ra đi nữa", "Mantendremos los estándares de calidad, pase lo que pase.", "Chúng tôi sẽ giữ vững tiêu chuẩn chất lượng dù chuyện gì xảy ra."),
                                        vocab("cabe señalar que", "/ˈka.βe se.ɲaˈlaɾ ke/", "expression", "cần lưu ý / đáng chú ý rằng", "Cabe señalar que la muestra excluye zonas rurales.", "Đáng lưu ý là mẫu khảo sát chưa bao gồm khu vực nông thôn."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Nhượng bộ Kép ở Subjuntivo (C2)",
                                            "V(Subjuntivo) + lo que / quien / donde / como + V(Subjuntivo)",
                                            "Diễn tả lập trường kiên định hoặc tính phổ quát tuyệt đối (cueste lo que cueste, sea cual sea el resultado).",
                                            ["Digan lo que digan los críticos, los datos respaldan la reforma.", "Sea cual sea la decisión final, debe garantizarse la transparencia."],
                                            ["Sai: Sea cual es el resultado → Đúng: Sea cual sea el resultado (cả hai động từ đều ở Subjuntivo)."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu dùng đúng cấu trúc nhượng bộ kép bậc C2:", ["Sea cual es el enfoque elegido, conviene medir su eficacia.", "Sea cual sea el enfoque elegido, conviene medir su eficacia.", "Es cual sea el enfoque elegido, conviene medir su eficacia.", "Sea cual será el enfoque elegido, conviene medir su eficacia."], "Sea cual sea el enfoque elegido, conviene medir su eficacia.", "Cả hai vế của cấu trúc nhượng bộ kép đều bắt buộc chia ở Subjuntivo ('Sea cual sea').", "grammar_practice"),
                                    mcq("Cụm từ mở đầu nhận định khách quan chuẩn học thuật C2 ('Đáng lưu ý rằng...') là:", ["Cabe señalar que...", "Tengo ganas de decir que...", "Pues mira que...", "Va a ser que..."], "Cabe señalar que...", "'Cabe señalar / destacar que...' là cụm văn viết học thuật chuẩn mực DELE C2.", "vocabulary_practice"),
                                    tf("Đúng hay Sai: Cấu trúc 'Por mucho que insistan, la normativa no cambiará' sử dụng Subjuntivo ('insistan') để nhấn mạnh sự nhượng bộ mạnh mẽ.", "Por mucho que + Subjuntivo.", True, "Đúng — 'por mucho que + Subjuntivo' = cho dù có ... đến mấy đi nữa."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 ES C2] ___ lo que ___, el comité publicará el dictamen íntegro.", ["Digan / digan", "Dicen / dicen", "Dirán / digan", "Digan / dicen"], "Digan / digan", "Cấu trúc nhượng bộ kép yêu cầu cả hai động từ đều ở Subjuntivo: 'Digan lo que digan'."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final Spanish C2] ___ señalar que las conclusiones preliminares requieren validación longitudinal.", ["Cabe", "Queda", "Pone", "Lleva"], "Cabe", "Cụm cố định học thuật: 'Cabe señalar que...' (= Cần/đáng lưu ý rằng...)."),
        ],
    },
}
