import pandas as pd
import psycopg2
import streamlit as st

st.set_page_config(layout="wide")
st.title("Футбольная статистика")
st.subheader("Рекорды и серии с 1950 года")
st.caption("Каждый вывод статистики списывает с вашей карточки 20BYN. Знатокам \"МС повезло\" - бесплатно")

# 1. Блок фильтров (виджеты для ввода параметров)
col_f1, col_f2, col_f3 = st.columns(3)

with col_f1:
    selected_league = st.selectbox(
        "Турнир", 
        ["Premier League", "La Liga", "Serie A", "Bundesliga", "League 1"]
    )

with col_f2:
    # Ползунок с двумя бегунками вернет кортеж (start_year, end_year)
    year_range = st.slider("Период (годы)", 1950, 2026, (1990, 2026))

with col_f3:
    min_streak = st.number_input("Мин. длина серии", min_value=2, max_value=50, value=5)

# Собираем все выбранные значения в один словарь
sql_params = {
    "league": selected_league,
    "year_from": year_range[0],
    "year_to": year_range[1],
    "min_streak": min_streak
}

# 2. Словарь SQL-запросов с плейсхолдерами %(имя)s
QUERIES = {
    "Самые длинные победные серии": """
        SELECT team, streak_length, start_date, end_date
        FROM streaks
        WHERE tournament = %(league)s
          AND season_year BETWEEN %(year_from)s AND %(year_to)s
          AND streak_length >= %(min_streak)s
        ORDER BY streak_length DESC
        LIMIT 20;
    """,
    "Самые длинные победные серии в определенном чемпионате": """
        SELECT team, streak_length, start_date, end_date
        FROM streaks
        WHERE tournament = %(league)s
          AND season_year BETWEEN %(year_from)s AND %(year_to)s
          AND streak_length >= %(min_streak)s
        ORDER BY streak_length DESC
        LIMIT 20;
    """,
    "Самые длинные победные серии определенной команды": """
        SELECT team, streak_length, start_date, end_date
        FROM streaks
        WHERE tournament = %(league)s
          AND season_year BETWEEN %(year_from)s AND %(year_to)s
          AND streak_length >= %(min_streak)s
        ORDER BY streak_length DESC
        LIMIT 20;
    """,
    "Самые результативные туры": """
        SELECT season_year, round, SUM(total_goals) AS goals
        FROM matches
        WHERE tournament = %(league)s
          AND season_year BETWEEN %(year_from)s AND %(year_to)s
        GROUP BY season_year, round
        ORDER BY goals DESC
        LIMIT 20;
    """,
    "Самые результативные туры в определенном чемпионате": """
        SELECT season_year, round, SUM(total_goals) AS goals
        FROM matches
        WHERE tournament = %(league)s
          AND season_year BETWEEN %(year_from)s AND %(year_to)s
        GROUP BY season_year, round
        ORDER BY goals DESC
        LIMIT 20;
    """
}

st.divider()

# 3. Кнопки и выполнение запроса с подстановкой параметров
COLS_COUNT = 3
cols = st.columns(COLS_COUNT)

for idx, (title, sql) in enumerate(QUERIES.items()):
    with cols[idx]:
        if st.button(title, use_container_width=True):
            conn = psycopg2.connect(st.secrets["DB_URL"])
            
            # Ключевой момент: передаем params=sql_params
            df = pd.read_sql(sql, conn, params=sql_params)
            conn.close()
            
            st.subheader(f"{title} ({selected_league}, {year_range[0]}–{year_range[1]})")
            st.dataframe(df, use_container_width=True)
