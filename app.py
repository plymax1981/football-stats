import pandas as pd
import psycopg2
import streamlit as st
import streamlit.components.v1 as components
from queries import QUERIES

st.set_page_config(layout="wide")

st.markdown("""
    <style>
    /* Ширина по колонке, высота подстраивается под текст */
    div.stButton > button {
        width: 300px;
        height: auto !important;
        min-height: 45px; /* Минимальная высота для однострочных кнопок */
        white-space: normal !important;
        padding: 10px 14px !important;
    }
    
    /* Перенос текста внутри тега <p> */
    div.stButton > button p {
        white-space: normal !important;
        word-break: break-word !important;
        line-height: 1.3 !important;
        margin: 0 !important;
    }


    </style>
""", unsafe_allow_html=True)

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

st.divider()

# 2. Настраиваем сетку: создаем 1 колонку
COLS_COUNT = 1
cols = st.columns(COLS_COUNT)

selected_title = None
selected_query = None

# 3. Распределяем кнопки по колонкам сетки
for index, (title, sql) in enumerate(QUERIES.items()):
    with cols[index % COLS_COUNT]:
        # use_container_width=True растягивает кнопку на всю ширину ячейки сетки
        if st.button(title):
        #, use_container_width=True):
            selected_title = title
            selected_query = sql

            df = pd.DataFrame({
                "Команда": ["Real Madrid", "Barcelona", "Bayern Munich", "Arsenal"],
                "Турнир": ["La Liga", "La Liga", "Bundesliga", "Premier League"],
                "Серия побед": [13, 25, 16, 14],
                "Дата начала": pd.to_datetime(["2016-03-02", "2010-10-16", "2013-10-19", "2002-02-10"]),
                "Дата конца": pd.to_datetime(["2016-09-18", "2011-02-05", "2014-03-25", "2002-08-18"]),
            })

            # st.markdown('<div id="result-anchor"></div>', unsafe_allow_html=True)
            # Ставим якорь с отступом сверху (70px), чтобы заголовок не прятался под шапкой Streamlit
            st.markdown(
                '<div id="result-anchor" style="scroll-margin-top: 70px;"></div>',
                unsafe_allow_html=True
            )              

            st.caption("Результаты еще не загружены в базу")
            st.caption("Это тестовая таблица, просто чтобы показать общий интерфейс приложения")

            st.dataframe(
                 df,
                 use_container_width=True,
                  column_config={
                      "Дата начала": st.column_config.DateColumn("Дата начала", format="DD.MM.YYYY"),
                       "Дата конца": st.column_config.DateColumn("Дата конца", format="DD.MM.YYYY"),
                  }
            )

            components.html(
                """
                <script>
                    const anchor = window.parent.document.getElementById('result-anchor');
                        if (anchor) {
                            anchor.scrollIntoView({ behavior: 'smooth', block: 'start' });
                        }
                </script>
                """,
                height=0,
            )

st.divider() # Горизонтальная разделительная линия под сеткой

# 4. Если какая-то кнопка нажата — выполняем SQL и рисуем широкую таблицу внизу
if selected_query:
    st.markdown('<div id="result-anchor"></div>', unsafe_allow_html=True)

    # st.subheader(selected_title)
    # conn = psycopg2.connect(st.secrets["DB_URL"])
    # df = pd.read_sql(selected_query, conn)
    # conn.close()
    # st.dataframe(df, use_container_width=True)

    # st.caption("Результаты еще не загружены в базу")
    # st.caption("Это тестовая таблица, просто чтобы показать общий интерфейс приложения")
    
    # Временная заглушка вместо обращения к БД:
    # df = pd.DataFrame({
    #     "Команда": ["Real Madrid", "Barcelona", "Bayern Munich", "Arsenal"],
    #     "Турнир": ["La Liga", "La Liga", "Bundesliga", "Premier League"],
    #     "Серия побед": [13, 25, 16, 14],
    #     "Дата начала": pd.to_datetime(["2016-03-02", "2010-10-16", "2013-10-19", "2002-02-10"]),
    #     "Дата конца": pd.to_datetime(["2016-09-18", "2011-02-05", "2014-03-25", "2002-08-18"]),
    # })
    
    # st.dataframe(
    #     df,
    #     use_container_width=True,
    #     column_config={
    #         "Дата начала": st.column_config.DateColumn("Дата начала", format="DD.MM.YYYY"),
    #         "Дата конца": st.column_config.DateColumn("Дата конца", format="DD.MM.YYYY"),
    #     }
    # )

    # components.html(
    #     """
    #     <script>
    #         const anchor = window.parent.document.getElementById('result-anchor');
    #         if (anchor) {
    #             anchor.scrollIntoView({ behavior: 'smooth', block: 'start' });
    #         }
    #     </script>
    #     """,
    #     height=0,
    # )
