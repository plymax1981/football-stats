SQL_WIN_STREAKS = """
    SELECT ...
"""

SQL_NO_LOST_STREAKS = """
    SELECT ...
"""

SQL_WIN_STREAKS_TEAM = """
    SELECT ...
"""

SQL_NO_LOST_STREAKS_TEAM = """
    SELECT ...
"""

SQL_LOST_STREAKS = """
    SELECT ...
"""

SQL_NO_WIN_STREAKS = """
    SELECT ...
"""

SQL_LOST_STREAKS_TEAM = """
    SELECT ...
"""

SQL_NO_WIN_STREAKS_TEAM = """
    SELECT ...
"""

SQL_GOALS_TOUR = """
    SELECT ...
"""

SQL_GOALS_TOUR_TEAMS = """
    SELECT ...
"""

QUERIES = {
    "Победные серии в определенном турнире": SQL_WIN_STREAKS,
    "Беспроигрышные серии в определенном турнире": SQL_NO_LOST_STREAKS,
    "Победные серии команды в определенных турнирах": SQL_WIN_STREAKS_TEAM,
    "Беспроигрышные серии команды в определенных турнирах": SQL_NO_LOST_STREAKS_TEAM,
    "Проигрышные серии в определенном турнире": SQL_LOST_STREAKS,
    "Безвыигрышные серии в определенном турнире": SQL_NO_WIN_STREAKS,
    "Проигрышные серии команды в определенных турнирах": SQL_LOST_STREAKS_TEAM,
    "Безвыигрышные серии команды в определенных турнирах": SQL_NO_WIN_STREAKS_TEAM,
    "Наибольшее количество голов в туре определенного турнира": SQL_GOALS_TOUR,
    "Количество голов для определенного количества команд в туре": SQL_GOALS_TOUR_TEAMS,
}
