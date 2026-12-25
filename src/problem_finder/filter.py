def filter_by_rating(problems, rating):
    """ Return the problems with the exact rating.
    Args:
    problems: list of problems.
    rating: the exact problem rating.

    Return:
    A list of problems.
    """
    matching_problems = [] # problems that passed all criteria
    for problem in problems:
        if "rating" not in problem:
            continue
        if problem["rating"] == rating:
            matching_problems.append(problem)

    return matching_problems


def remove_solved(problems, solved):
    """ Return the problems that are not solved.
    Args:
    problems: list of problems.
    solved: set of (contestId, index).

    Return:
    A list of problems.
    """
    unsolved_problems = []
    for problem in problems:
        key = (problem["contestId"], problem["index"])
        if key not in solved:
            unsolved_problems.append(problem)

    return unsolved_problems


def score_by_tags(problems, tags):
    """ Score each problem by how many tags it matches.
    Args:
    problems: list of problems.
    tags: Topics tag, ex(dp,math).

    Return:
    A list of problems sorted by score, highest first.
    """
    for problem in problems:
        problem["score"] = 0
        for tag in tags:
            if tag in problem["tags"]:
                problem["score"] += 1
    problems.sort(key=lambda problem: problem["score"], reverse=True)

    return problems


def keep_best(problems):
    """ Keep only the problems with the highest score.
    Args:
    problems: list of problems sorted by score, highest first.

    Return:
    A list of problems.
    """
    if len(problems) == 0:
        return []

    best_score = problems[0]["score"]
    best_problems = []
    for problem in problems:
        if problem["score"] == best_score:
            best_problems.append(problem)

    return best_problems


def filter_by_contest_id(problems):
    """ Return the problems from contests with an id at or above the given id, because contest ids increase over time.
    Args:
    problems: list of problems.

    Return:
    A list of problems.
    """
    min_contest_id = 1919 # early 2024 competiton
    best_problems = []

    for problem in problems:
        if problem["contestId"] >= min_contest_id:
            best_problems.append(problem)

    return best_problems




