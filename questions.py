"""Quiz question data, ported from questions.js. Kept separate from app.py so
questions can be added/edited without touching the app logic (see PRD 4.5)."""

CATEGORIES = [
    {"key": "korean-history", "name": "한국사", "icon": "🏯", "desc": "역사 속 인물과 사건"},
    {"key": "science", "name": "과학", "icon": "🔬", "desc": "우리 몸과 자연의 원리"},
    {"key": "geography", "name": "지리", "icon": "🌍", "desc": "세계와 대한민국의 지리"},
    {"key": "general", "name": "일반상식", "icon": "💡", "desc": "누구나 알아두면 좋은 상식"},
]

QUESTIONS = [
    # 한국사 (korean-history)
    {"category": "korean-history", "question": "조선을 건국한 인물은?", "choices": ["이성계", "왕건", "정도전", "이방원"], "answer_index": 0},
    {"category": "korean-history", "question": "고려를 건국한 인물은?", "choices": ["견훤", "왕건", "궁예", "이성계"], "answer_index": 1},
    {"category": "korean-history", "question": "세종대왕이 만든 문자는?", "choices": ["한자", "이두", "한글", "향찰"], "answer_index": 2},
    {"category": "korean-history", "question": "임진왜란이 일어난 세기는?", "choices": ["15세기", "17세기", "18세기", "16세기"], "answer_index": 3},
    {"category": "korean-history", "question": "신라의 마지막 왕은?", "choices": ["경순왕", "진성여왕", "문무왕", "선덕여왕"], "answer_index": 0},
    {"category": "korean-history", "question": "광개토대왕은 어느 나라의 왕인가?", "choices": ["백제", "고구려", "신라", "가야"], "answer_index": 1},
    {"category": "korean-history", "question": "삼국통일을 이룬 신라의 왕은?", "choices": ["진흥왕", "선덕여왕", "문무왕", "무열왕"], "answer_index": 2},
    {"category": "korean-history", "question": "훈민정음을 반포한 왕은?", "choices": ["태종", "영조", "정조", "세종"], "answer_index": 3},
    {"category": "korean-history", "question": "동학농민운동을 이끈 인물은?", "choices": ["전봉준", "김옥균", "홍경래", "최제우"], "answer_index": 0},
    {"category": "korean-history", "question": "을사조약이 체결된 연도는?", "choices": ["1897년", "1905년", "1910년", "1919년"], "answer_index": 1},
    {"category": "korean-history", "question": "병자호란이 일어난 연도는?", "choices": ["1592년", "1876년", "1636년", "1910년"], "answer_index": 2},
    {"category": "korean-history", "question": "강화도 조약이 체결된 연도는?", "choices": ["1863년", "1882년", "1897년", "1876년"], "answer_index": 3},
    {"category": "korean-history", "question": "대한제국이 선포된 연도는?", "choices": ["1894년", "1905년", "1897년", "1910년"], "answer_index": 2},
    {"category": "korean-history", "question": "임진왜란 당시 한산도 대첩을 승리로 이끈 장군은?", "choices": ["권율", "김시민", "곽재우", "이순신"], "answer_index": 3},
    {"category": "korean-history", "question": "목민심서를 저술한 조선 후기 실학자는?", "choices": ["박지원", "정약용", "홍대용", "유형원"], "answer_index": 1},

    # 과학 (science)
    {"category": "science", "question": "물의 화학식은?", "choices": ["H2O", "CO2", "NaCl", "O2"], "answer_index": 0},
    {"category": "science", "question": "태양계에서 가장 큰 행성은?", "choices": ["토성", "목성", "화성", "지구"], "answer_index": 1},
    {"category": "science", "question": "빛의 속도는 진공에서 약 몇 km/s인가?", "choices": ["3만km/s", "3천km/s", "30만km/s", "300만km/s"], "answer_index": 2},
    {"category": "science", "question": "사람의 정상 체온은 약 몇 도인가?", "choices": ["38도", "35도", "40도", "36.5도"], "answer_index": 3},
    {"category": "science", "question": "DNA의 구조는?", "choices": ["이중나선", "삼중나선", "단일나선", "사각형"], "answer_index": 0},
    {"category": "science", "question": "광합성을 하는 세포 소기관은?", "choices": ["미토콘드리아", "엽록체", "핵", "리보솜"], "answer_index": 1},
    {"category": "science", "question": "원소 기호 'Fe'는 무엇인가?", "choices": ["구리", "금", "철", "은"], "answer_index": 2},
    {"category": "science", "question": "뉴턴이 발견한 법칙은?", "choices": ["상대성이론", "진화론", "유전법칙", "만유인력의 법칙"], "answer_index": 3},
    {"category": "science", "question": "인체에서 산소를 운반하는 역할을 하는 것은?", "choices": ["적혈구", "백혈구", "혈소판", "혈장"], "answer_index": 0},
    {"category": "science", "question": "물이 끓는 온도는 표준 대기압에서 몇 도인가?", "choices": ["0도", "100도", "50도", "212도"], "answer_index": 1},
    {"category": "science", "question": "인간의 체세포에는 염색체가 총 몇 개 있는가?", "choices": ["23개", "44개", "46개", "48개"], "answer_index": 2},
    {"category": "science", "question": "아보가드로수는 약 얼마인가?", "choices": ["6.02×10^23", "3.0×10^8", "9.8×10^2", "1.6×10^-19"], "answer_index": 0},
    {"category": "science", "question": "지구 대기에서 질소가 차지하는 비율은 약 몇 %인가?", "choices": ["21%", "50%", "78%", "95%"], "answer_index": 2},
    {"category": "science", "question": "사람의 정상 혈액 pH는 약 얼마인가?", "choices": ["6.4", "7.0", "8.4", "7.4"], "answer_index": 3},
    {"category": "science", "question": "소리는 상온의 공기 중에서 초당 약 몇 m를 이동하는가?", "choices": ["150m", "1000m", "500m", "340m"], "answer_index": 3},

    # 지리 (geography)
    {"category": "geography", "question": "세계에서 가장 긴 강은?", "choices": ["나일강", "아마존강", "양쯔강", "미시시피강"], "answer_index": 0},
    {"category": "geography", "question": "대한민국의 수도는?", "choices": ["부산", "서울", "인천", "대구"], "answer_index": 1},
    {"category": "geography", "question": "해발고도가 세계에서 가장 높은 산은?", "choices": ["킬리만자로산", "몽블랑", "에베레스트산", "후지산"], "answer_index": 2},
    {"category": "geography", "question": "사하라 사막이 위치한 대륙은?", "choices": ["아시아", "남아메리카", "오세아니아", "아프리카"], "answer_index": 3},
    {"category": "geography", "question": "우리나라에서 가장 큰 섬은?", "choices": ["제주도", "거제도", "강화도", "울릉도"], "answer_index": 0},
    {"category": "geography", "question": "2024년 기준 세계에서 인구가 가장 많은 나라는?", "choices": ["중국", "인도", "미국", "인도네시아"], "answer_index": 1},
    {"category": "geography", "question": "태평양과 대서양을 잇는 운하는?", "choices": ["수에즈 운하", "코린트 운하", "파나마 운하", "키엘 운하"], "answer_index": 2},
    {"category": "geography", "question": "대한민국이 육상으로 국경을 접하고 있는 나라는?", "choices": ["중국", "러시아", "북한", "일본"], "answer_index": 2},
    {"category": "geography", "question": "세계에서 가장 작은 대륙은?", "choices": ["유럽", "남아메리카", "오세아니아", "남극"], "answer_index": 2},
    {"category": "geography", "question": "한반도에서 가장 높은 산은?", "choices": ["한라산", "백두산", "지리산", "설악산"], "answer_index": 1},
    {"category": "geography", "question": "일본의 수도는?", "choices": ["도쿄", "오사카", "교토", "요코하마"], "answer_index": 0},
    {"category": "geography", "question": "미국의 수도는?", "choices": ["뉴욕", "워싱턴 D.C.", "로스앤젤레스", "시카고"], "answer_index": 1},
    {"category": "geography", "question": "영토 면적 기준으로 세계에서 가장 넓은 나라는?", "choices": ["캐나다", "중국", "미국", "러시아"], "answer_index": 3},
    {"category": "geography", "question": "대한민국이 위치한 대륙은?", "choices": ["유럽", "아프리카", "오세아니아", "아시아"], "answer_index": 3},
    {"category": "geography", "question": "서울 도심을 가로지르는 강의 이름은?", "choices": ["한강", "낙동강", "금강", "영산강"], "answer_index": 0},

    # 일반상식 (general)
    {"category": "general", "question": "하루는 몇 시간인가?", "choices": ["24시간", "12시간", "48시간", "36시간"], "answer_index": 0},
    {"category": "general", "question": "1년은 몇 개월인가?", "choices": ["10개월", "12개월", "6개월", "24개월"], "answer_index": 1},
    {"category": "general", "question": "우리나라의 화폐 단위는?", "choices": ["엔", "위안", "원", "달러"], "answer_index": 2},
    {"category": "general", "question": "세계에서 가장 큰 대양은?", "choices": ["대서양", "인도양", "북극해", "태평양"], "answer_index": 3},
    {"category": "general", "question": "올림픽은 몇 년마다 열리는가?", "choices": ["4년", "2년", "3년", "5년"], "answer_index": 0},
    {"category": "general", "question": "대한민국의 국화(國花)는?", "choices": ["장미", "무궁화", "벚꽃", "국화"], "answer_index": 1},
    {"category": "general", "question": "컴퓨터의 두뇌라고 불리는 부품은?", "choices": ["RAM", "GPU", "CPU", "SSD"], "answer_index": 2},
    {"category": "general", "question": "세계에서 모국어 사용 인구가 가장 많은 언어는?", "choices": ["영어", "스페인어", "힌디어", "중국어"], "answer_index": 3},
    {"category": "general", "question": "크리스마스는 몇 월 며칠인가?", "choices": ["12월 25일", "1월 1일", "12월 31일", "11월 25일"], "answer_index": 0},
    {"category": "general", "question": "대한민국의 국기 이름은?", "choices": ["무궁화기", "태극기", "삼색기", "오성기"], "answer_index": 1},
]
