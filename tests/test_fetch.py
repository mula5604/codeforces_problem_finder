from problem_finder import fetch

def test_fetch_problems():
    problems = fetch.fetch_problems()

    assert problems is not None
    assert len(problems) > 1000

def test_fetch_problems_completed_by_user():
    handle = "tourist"
    solved_problems = fetch.fetch_solved(handle)

    assert solved_problems != None
    assert len(solved_problems) > 3000 # because tourist has solved over 3000 problems

def test_is_a_link_created():
    problem = {"contestId": 4, "index": "A"}
    assert fetch.make_link(problem) == "https://codeforces.com/problemset/problem/4/A"

def test_problem_finder():
    tag = "math"
    rating = 1200
    handle = "MoneyMula"

    found_problem = fetch.find_problem(tag,rating=rating,user=handle)
    solved_problems = fetch.fetch_solved(handle)

    assert found_problem != None
    assert found_problem["contestId"] not in solved_problems
    assert tag in found_problem["tags"]

    
    