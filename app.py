"""상식퀴즈 게임 — Streamlit 버전.

원본은 index.html/script.js/questions.js로 만든 순수 HTML/CSS/JS 앱이며,
이 파일은 같은 PRD(PRD.md)를 기준으로 Streamlit으로 다시 구현한 것이다.

브라우저의 localStorage 대신, 로컬 파일(best_scores.json)에 카테고리별
최고 기록을 저장한다 — `streamlit run app.py`를 실행하는 로컬 환경에서만
동작하는 영속성이다(배포 환경에 따라 파일시스템이 초기화될 수 있음에 유의).
"""

import json
import random
from datetime import datetime
from pathlib import Path

import streamlit as st

from questions import CATEGORIES, QUESTIONS

QUESTIONS_PER_QUIZ = 10
POINTS_PER_QUESTION = 10
BEST_SCORES_PATH = Path(__file__).parent / "best_scores.json"

st.set_page_config(page_title="상식퀴즈 게임", page_icon="🧠", layout="centered")


# ---------- 로컬 저장 (best_scores.json) ----------

def _load_all_records() -> dict:
    try:
        with open(BEST_SCORES_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return {}


def get_best_record(category: str) -> dict | None:
    record = _load_all_records().get(category)
    if not isinstance(record, dict):
        return None
    score = record.get("score")
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        return None
    return record


def save_best_record_if_higher(category: str, score: int, correct_count: int):
    previous = get_best_record(category)
    previous_score = previous["score"] if previous else None
    is_new_best = previous_score is None or score > previous_score
    if is_new_best:
        data = _load_all_records()
        record = {
            "score": score,
            "correctCount": correct_count,
            "playedAt": datetime.now().isoformat(),
        }
        data[category] = record
        try:
            with open(BEST_SCORES_PATH, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except OSError:
            pass  # 저장 실패해도 게임 진행에는 영향 없음
        return True, record
    return False, previous


# ---------- 세션 상태 ----------

def init_state():
    defaults = {
        "screen": "category",
        "category": None,
        "questions": [],
        "index": 0,
        "correct_count": 0,
        "answered": False,
        "selected_index": None,
        "result": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def start_quiz(category_key: str):
    pool = [q for q in QUESTIONS if q["category"] == category_key]
    sample_size = min(QUESTIONS_PER_QUIZ, len(pool))
    st.session_state.category = category_key
    st.session_state.questions = random.sample(pool, sample_size)
    st.session_state.index = 0
    st.session_state.correct_count = 0
    st.session_state.answered = False
    st.session_state.selected_index = None
    st.session_state.result = None
    st.session_state.screen = "quiz"


def go_to_next_question():
    st.session_state.index += 1
    st.session_state.answered = False
    st.session_state.selected_index = None
    if st.session_state.index >= len(st.session_state.questions):
        finish_quiz()


def finish_quiz():
    total = len(st.session_state.questions)
    correct_count = st.session_state.correct_count
    score = correct_count * POINTS_PER_QUESTION
    accuracy = round(correct_count / total * 100) if total else 0
    is_new_best, best_record = save_best_record_if_higher(
        st.session_state.category, score, correct_count
    )
    st.session_state.result = {
        "total": total,
        "correct_count": correct_count,
        "score": score,
        "accuracy": accuracy,
        "is_new_best": is_new_best,
        "best_score": best_record["score"],
    }
    st.session_state.screen = "result"


# ---------- 화면 ----------

def render_category_screen():
    st.title("🧠 상식퀴즈 게임")
    st.caption("카테고리를 선택하고 10문제에 도전해보세요")

    cols = st.columns(2)
    for i, cat in enumerate(CATEGORIES):
        record = get_best_record(cat["key"])
        best_text = f"최고 점수: {record['score']}점" if record else "최고 점수: -"
        with cols[i % 2]:
            with st.container(border=True):
                st.markdown(f"#### {cat['icon']} {cat['name']}")
                st.caption(cat["desc"])
                st.caption(best_text)
                if st.button("시작하기", key=f"start-{cat['key']}", use_container_width=True):
                    start_quiz(cat["key"])
                    st.rerun()


def render_quiz_screen():
    questions = st.session_state.questions
    idx = st.session_state.index
    total = len(questions)
    q = questions[idx]
    answer_index = q["answer_index"]
    answered = st.session_state.answered
    selected = st.session_state.selected_index

    top_left, top_right = st.columns([3, 1])
    with top_left:
        st.write(f"**{idx + 1}/{total}**")
        st.progress(idx / total)
    with top_right:
        st.write(f"정답: {st.session_state.correct_count}")

    st.subheader(q["question"])

    cols = st.columns(2)
    for i, choice in enumerate(q["choices"]):
        label = choice
        if answered:
            if i == answer_index:
                label = f"✅ {choice}"
            elif i == selected:
                label = f"❌ {choice}"
        with cols[i % 2]:
            clicked = st.button(
                label,
                key=f"choice-{idx}-{i}",
                disabled=answered,
                use_container_width=True,
            )
            if clicked and not answered:
                st.session_state.answered = True
                st.session_state.selected_index = i
                if i == answer_index:
                    st.session_state.correct_count += 1
                st.rerun()

    if answered:
        if selected == answer_index:
            st.success("정답입니다!")
        else:
            st.error(f'오답입니다! 정답은 "{q["choices"][answer_index]}"입니다.')
        if st.button("다음 문제 →", key=f"next-{idx}", type="primary", use_container_width=True):
            go_to_next_question()
            st.rerun()


def render_result_screen():
    result = st.session_state.result

    st.header("결과")
    if result["is_new_best"]:
        st.markdown("### 🎉 New Best! 🎉")
    st.subheader(f"{result['total']}문제 중 {result['correct_count']}개 정답 / {result['score']}점")
    st.write(f"정답률: {result['accuracy']}%")
    st.write(f"🏆 최고 기록: {result['best_score']}점")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("다시 풀기", type="primary", use_container_width=True):
            start_quiz(st.session_state.category)
            st.rerun()
    with col2:
        if st.button("카테고리 선택으로", use_container_width=True):
            st.session_state.screen = "category"
            st.rerun()


# ---------- 실행 ----------

init_state()

if st.session_state.screen == "category":
    render_category_screen()
elif st.session_state.screen == "quiz":
    render_quiz_screen()
elif st.session_state.screen == "result":
    render_result_screen()
