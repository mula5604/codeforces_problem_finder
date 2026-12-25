from problem_finder import fetch, filter

def test_filter_by_rating():
    rating = 1200
    problems = fetch.fetch_problems()

    filtered = filter.filter_by_rating(problems,rating)

    assert filtered != 0
    check = False
    for filtered_problem in filtered:
        if filtered_problem["rating"] >= rating:
            check = True
    assert check != False

def test_removed_solved():
    solved = fetch.fetch_solved(user="MoneyMula")
    problems = fetch.fetch_problems()

    solved_removed = filter.remove_solved(problems,solved)

    check = False
    for problem in solved_removed:
        if problem["name"] in solved:
            check = True

    assert check != True

def test_scoring_problems_by_matching_tags():
    tags = ["math","dp"]
    problems = fetch.fetch_problems()

    scored = filter.score_by_tags(problems,tags)

    assert scored[0]["score"] >= scored[1]["score"]

def test_keep_best_problems():
    tags = ["math","dp"]
    problems = filter.score_by_tags(fetch.fetch_problems(),tags)

    best = filter.keep_best(problems)

    check = True

    for problem in best:
        if problem["score"] != best[0]["score"]:
            check = False

    assert check != False
    
def test_sort_by_contest_id():
    min_contest_id = 1919
    problems = fetch.fetch_problems()

    filtered = filter.filter_by_contest_id(problems)

    check = True
    for problem in filtered:
        if problem["contestId"] < min_contest_id:
            check = False

    assert check != False
