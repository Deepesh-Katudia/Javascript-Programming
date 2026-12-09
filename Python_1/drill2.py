"""
DAY 1 - PRACTICE SET 2
======================

Same patterns as day1.py, different problems. Nothing here needs an idea
you have not already met:

    pattern                      you saw it in
    ---------------------------  ------------------------------
    loop + condition + count     fizzbuzz
    peel digits with % and //    reverse_digits
    loop up to sqrt, exit early  is_prime
    carry a "best so far"        second_largest, max_profit
    build a new list as you go   fizzbuzz
    slicing                      rotate
    write pointer, in place      move_zeroes
    two pointers from both ends  is_palindrome, rotate_in_place
    nested loops over pairs      two_sum

How to use:

  1. Replace ONE `raise NotImplementedError` with your code.
  2. Run:  python3 drills2.py
  3. Write the WHOLE function before running it.
  4. Say the time and space complexity out loud, then fill in COMPLEXITY.

If a function fights you for 25 minutes, go back and re-read the day1.py
version of the same pattern - the answer is almost always sitting there.
"""


# =============================================================================
# WARM UP
# =============================================================================


def count_evens(nums):
    """Count how many numbers in the list are even.

    An even number divides by 2 with no remainder. Remember 0 is even,
    and negatives can be even too.

    count_evens([1, 2, 3, 4]) -> 2
    count_evens([0]) -> 1
    count_evens([]) -> 0

    Pattern: loop + condition + a counter.  (like fizzbuzz)
    COMPLEXITY: time ?, space ?
    """
    count = 0
    for num in nums:
        if num % 2 == 0:
            count += 1
    return count


def sum_digits(n):
    """Add up the digits of an integer. No string conversion.

    sum_digits(123) -> 6      (1 + 2 + 3)
    sum_digits(-45) -> 9      (sign is ignored)
    sum_digits(0) -> 0

    Pattern: peel digits with  n % 10  and  n // 10.  (like reverse_digits)
    Use abs(n) first so the negative case behaves.
    COMPLEXITY: time ?, space ?
    """
    n = abs(n)
    total = 0
    
    while n > 0:
        total += n % 10  # Extract the last digit and add to total
        n //= 10         # Remove the last digit
        
    return total


def is_perfect_square(n):
    """True if n is a whole number squared (0, 1, 4, 9, 16, 25, ...).

    is_perfect_square(16) -> True     (4 * 4)
    is_perfect_square(2) -> False
    is_perfect_square(0) -> True
    is_perfect_square(-4) -> False

    Pattern: count i upward while i * i <= n, return early.  (like is_prime)
    Do NOT use n ** 0.5 -- the whole point is the loop.
    COMPLEXITY: time ?, space ?
    """
    raise NotImplementedError


# =============================================================================
# CARRY SOMETHING AS YOU WALK
# =============================================================================


def smallest_positive(nums):
    """Return the smallest value that is greater than 0, or None if
    there isn't one.

    smallest_positive([3, -1, 0, 5, 2]) -> 2
    smallest_positive([-1, -2]) -> None
    smallest_positive([0]) -> None       (0 is not positive)
    smallest_positive([]) -> None

    Pattern: start at None, replace it when you find something better.
    (like second_largest)
    COMPLEXITY: time ?, space ?
    """
    raise NotImplementedError


def running_max(nums):
    """Return a NEW list where position i holds the largest value seen
    in nums from the start up to and including position i.

    running_max([3, 1, 4, 1, 5]) -> [3, 3, 4, 4, 5]
    running_max([-1, -5]) -> [-1, -1]
    running_max([]) -> []

    Pattern: carry a "best so far" AND append it every step.
    (max_profit's bookkeeping + fizzbuzz's list building)
    COMPLEXITY: time ?, space ?
    """
    raise NotImplementedError


def longest_run(nums):
    """Length of the longest stretch of EQUAL values sitting next to
    each other.

    longest_run([1, 1, 2, 2, 2, 3]) -> 3     (the three 2s)
    longest_run([1, 2, 3]) -> 1
    longest_run([4, 4, 4, 4]) -> 4
    longest_run([]) -> 0

    Pattern: a current counter and a best counter. When the value changes,
    the current run resets to 1.
    COMPLEXITY: time ?, space ?
    """
    raise NotImplementedError


def is_sorted(nums):
    """True if the list is in non-decreasing order (equal neighbours are
    allowed).

    is_sorted([1, 2, 2, 3]) -> True
    is_sorted([3, 1]) -> False
    is_sorted([]) -> True
    is_sorted([5]) -> True

    Pattern: compare each item with the one before it. One loop.
    Hint: loop i from 1, compare nums[i] against nums[i - 1].
    COMPLEXITY: time ?, space ?
    """
    raise NotImplementedError


# =============================================================================
# SLICING
# =============================================================================


def last_k(items, k):
    """Return a NEW list with the last k items, in their original order.

    last_k([1, 2, 3, 4, 5], 2) -> [4, 5]
    last_k([1, 2, 3], 0) -> []
    last_k([1, 2, 3], 10) -> [1, 2, 3]    (k bigger than the list)
    last_k([], 3) -> []

    Pattern: slicing.  (like rotate)
    CAREFUL: items[-0:] is items[0:], which is the WHOLE list, not an
    empty one. k = 0 needs handling. This is the trap rotate dodged by
    accident - here it bites.
    COMPLEXITY: time ?, space ?
    """
    raise NotImplementedError


# =============================================================================
# IN PLACE - change the caller's list, do NOT build a new one
# =============================================================================


def reverse_in_place(nums):
    """Reverse the list IN PLACE. Return None.

    nums = [1, 2, 3]; reverse_in_place(nums)  ->  nums is [3, 2, 1]

    Pattern: two pointers from both ends, swap, walk inward.
    (the reverse_part helper from rotate_in_place)
    Do not use nums.reverse() or nums[::-1] -- write the loop.
    COMPLEXITY: time ?, space ?
    """
    raise NotImplementedError


def remove_value(nums, val):
    """Remove every copy of `val` IN PLACE. Return the number of items
    that remain. The first `k` slots of nums must hold the survivors in
    their original order. Whatever sits past slot k does not matter.

    nums = [3, 2, 2, 3]; remove_value(nums, 3) -> 2, nums starts [2, 2]
    nums = [2, 2];       remove_value(nums, 2) -> 0
    nums = [1, 2, 3];    remove_value(nums, 4) -> 3, nums starts [1, 2, 3]

    Pattern: the write pointer.  (exactly move_zeroes, minus pass 2)
    This is LeetCode 27 "Remove Element" - a real interview question.
    COMPLEXITY: time ?, space ?
    """
    raise NotImplementedError


# =============================================================================
# PAIRS AND TWO POINTERS
# =============================================================================


def has_pair_with_sum(nums, target):
    """True if SOME two DIFFERENT positions hold values adding to target.

    has_pair_with_sum([1, 2, 3, 4], 7) -> True    (3 + 4)
    has_pair_with_sum([1, 2, 3], 100) -> False
    has_pair_with_sum([5], 5) -> False            (needs two positions)
    has_pair_with_sum([3, 3], 6) -> True

    Pattern: nested loops, inner starts at i + 1, return early.
    (like two_sum, but returning True/False instead of indexes)
    COMPLEXITY: time ?, space ?
    """
    raise NotImplementedError


def sorted_squares(nums):
    """STRETCH. nums is sorted ascending and may contain negatives.
    Return a NEW list of their squares, sorted ascending.

    sorted_squares([-4, -1, 0, 3, 10]) -> [0, 1, 9, 16, 100]
    sorted_squares([-7, -3, 2, 3, 11]) -> [4, 9, 9, 49, 121]
    sorted_squares([]) -> []

    The easy way: square everything, then sort. O(n log n). Do that first.

    Then the two-pointer way, O(n): the BIGGEST square is always at one
    end or the other (most negative, or most positive). Put a pointer at
    each end, compare the two squares, take the bigger one, and fill the
    result list from the BACK forwards.

    COMPLEXITY: time ?, space ?
    """
    raise NotImplementedError


# =============================================================================
# TEST RUNNER - nothing below here needs editing.
# =============================================================================

def _run():
    def copy_args(args):
        return [a[:] if isinstance(a, list) else a for a in args]

    def plain(fn):
        return lambda *args: fn(*args)

    def inplace(fn):
        """For functions that mutate and return None: report the list."""
        def wrapped(nums, *rest):
            data = nums[:]
            fn(data, *rest)
            return data
        return wrapped

    def inplace_count(fn):
        """For functions that mutate and return a count: report
        (count, surviving prefix)."""
        def wrapped(nums, *rest):
            data = nums[:]
            k = fn(data, *rest)
            if not isinstance(k, int):
                return ("expected an int, got {!r}".format(k), data)
            return (k, data[:k])
        return wrapped

    suites = [
        ("WARM UP", [
            ("count_evens", plain(count_evens), [
                (([1, 2, 3, 4],), 2), (([0],), 1), (([],), 0),
                (([-2, -3],), 1), (([1, 3, 5],), 0),
            ]),
            ("sum_digits", plain(sum_digits), [
                ((123,), 6), ((-45,), 9), ((0,), 0),
                ((1000,), 1), ((9,), 9), ((99999,), 45),
            ]),
            ("is_perfect_square", plain(is_perfect_square), [
                ((16,), True), ((2,), False), ((0,), True), ((1,), True),
                ((-4,), False), ((144,), True), ((10000,), True), ((99,), False),
            ]),
        ]),
        ("CARRY SOMETHING", [
            ("smallest_positive", plain(smallest_positive), [
                (([3, -1, 0, 5, 2],), 2), (([-1, -2],), None), (([0],), None),
                (([],), None), (([7],), 7), (([4, 4],), 4),
            ]),
            ("running_max", plain(running_max), [
                (([3, 1, 4, 1, 5],), [3, 3, 4, 4, 5]),
                (([-1, -5],), [-1, -1]), (([],), []), (([2],), [2]),
                (([5, 4, 3],), [5, 5, 5]),
            ]),
            ("longest_run", plain(longest_run), [
                (([1, 1, 2, 2, 2, 3],), 3), (([1, 2, 3],), 1),
                (([4, 4, 4, 4],), 4), (([],), 0), (([9],), 1),
                (([1, 1, 2, 1, 1, 1],), 3),
            ]),
            ("is_sorted", plain(is_sorted), [
                (([1, 2, 2, 3],), True), (([3, 1],), False), (([],), True),
                (([5],), True), (([1, 2, 1],), False), (([-3, -1, 0],), True),
            ]),
        ]),
        ("SLICING", [
            ("last_k", plain(last_k), [
                (([1, 2, 3, 4, 5], 2), [4, 5]),
                (([1, 2, 3], 0), []),
                (([1, 2, 3], 10), [1, 2, 3]),
                (([], 3), []),
                (([1, 2, 3], 3), [1, 2, 3]),
            ]),
        ]),
        ("IN PLACE", [
            ("reverse_in_place", inplace(reverse_in_place), [
                (([1, 2, 3],), [3, 2, 1]), (([1, 2],), [2, 1]),
                (([1],), [1]), (([],), []), (([1, 2, 3, 4],), [4, 3, 2, 1]),
            ]),
            ("remove_value", inplace_count(remove_value), [
                (([3, 2, 2, 3], 3), (2, [2, 2])),
                (([2, 2], 2), (0, [])),
                (([1, 2, 3], 4), (3, [1, 2, 3])),
                (([], 1), (0, [])),
                (([0, 1, 2, 2, 3, 0, 4, 2], 2), (5, [0, 1, 3, 0, 4])),
            ]),
        ]),
        ("PAIRS AND TWO POINTERS", [
            ("has_pair_with_sum", plain(has_pair_with_sum), [
                (([1, 2, 3, 4], 7), True), (([1, 2, 3], 100), False),
                (([5], 5), False), (([3, 3], 6), True), (([], 5), False),
                (([-1, 4], 3), True),
            ]),
            ("sorted_squares", plain(sorted_squares), [
                (([-4, -1, 0, 3, 10],), [0, 1, 9, 16, 100]),
                (([-7, -3, 2, 3, 11],), [4, 9, 9, 49, 121]),
                (([],), []), (([1],), [1]), (([-2],), [4]),
                (([-3, -2, -1],), [1, 4, 9]),
            ]),
        ]),
    ]

    done = attempted = total = 0
    for title, tests in suites:
        print("\n" + title)
        print("-" * 64)
        for name, fn, cases in tests:
            total += 1
            try:
                fn(*copy_args(cases[0][0]))
            except NotImplementedError:
                print("  ....  {:<22} not started".format(name))
                continue
            except Exception:
                pass
            attempted += 1
            failure = None
            for args, expected in cases:
                try:
                    got = fn(*copy_args(args))
                except Exception as exc:
                    failure = (args, "{}: {}".format(type(exc).__name__, exc))
                    break
                if got != expected:
                    failure = (args, "got {!r}, expected {!r}".format(got, expected))
                    break
            if failure is None:
                done += 1
                print("  PASS  {:<22} {} cases pass".format(name, len(cases)))
            else:
                args, why = failure
                print("  FAIL  {:<22} {}".format(name, why))
                print("        {:<22} input was {!r}".format("", args))

    print("\n" + "=" * 64)
    print("  {} / {} passing   ({} attempted, {} not started)".format(
        done, total, attempted, total - attempted))
    if done == total:
        print("  Set 2 complete. Day 1 is genuinely yours now - go to Day 2.")
    print("=" * 64 + "\n")


if __name__ == "__main__":
    _run()