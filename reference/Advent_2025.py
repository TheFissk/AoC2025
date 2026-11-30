# Extracted from https://github.com/norvig/pytudes/blob/02168d24517003d2bdc602b1383c913a131fc6f3/ipynb/Advent-2025.ipynb
# Copyright (c) Peter Norvig, MIT License. Code cells only, unmodified.

# ---- cell 1
%run AdventUtils.ipynb
current_year = 2025

# ---- cell 4
rotations = parse(day=1, parser=lambda line: int(translate(line, 'LR', '-+')))

# ---- cell 6
def count_zeros(numbers, dial=100) -> int:
    """How many zeros (modulo `dial`) in the running partial sums of the numbers?"""
    return quantify(total % dial == 0 for total in accumulate(numbers, initial=50))

# ---- cell 7
count_zeros(rotations)

# ---- cell 9
answer(puzzle=1.1, solution=1182, code=lambda: 
       count_zeros(rotations))

# ---- cell 11
answer(1.2, 6907, lambda:
       count_zeros(flatten(abs(r) * [sign(r)] for r in rotations)))

# ---- cell 13
def count_all_zeros(rotations, position=50, dial=100) -> int:
    """How many times does any click cause the dial to point at 0?
    Count 1 if the rotation crosses the distance to 0,
    and for large rotations, count abs(r) // 100 more."""
    zeros = 0
    for r in rotations:
        full_circles, remainder = divmod(abs(r), dial)
        distance_to_0 = (dial - position if (r > 0 or position == 0) else position)
        zeros += full_circles + (remainder >= distance_to_0)
        position = (position + r) % dial
    return zeros

# ---- cell 14
answer(1.2, 6907, lambda:
       count_all_zeros(rotations))

# ---- cell 17
id_ranges = parse(day=2, parser=positive_ints, sections=lambda text: text.split(','))

# ---- cell 19
sum((hi - lo + 1) for lo, hi in id_ranges)

# ---- cell 21
def invalids_in_range(lo: int, hi: int) -> list[int]:
    """All the invalid IDs between lo and hi inclusive.
    An ID is invalid if it consists of a digit sequence repeated twice."""
    halves = range(first_half(lo), first_half(hi) + 1)
    return [id for half in halves
            if lo <= (id := int(str(half) * 2)) <= hi]

def first_half(lo: int) -> int:
    """The first half of a digit string, or the next power of 10."""
    digit_string = str(lo)
    N = len(digit_string)
    return int(digit_string[:N//2]) if (N % 2 == 0) else 10 ** (N // 2)

def invalids(id_ranges) -> set[int]:
    """Invalid IDs, according to any one of the list of invalid ID ranges."""
    return union(invalids_in_range(lo, hi)
                 for (lo, hi) in id_ranges)

# ---- cell 22
assert invalids([(11, 22)]) == {11, 22}
assert first_half(1234)     == 12
assert first_half(12345)    == 100
assert first_half(1)        == 1

# ---- cell 23
answer(2.1, 23560874270, lambda:
       sum(invalids(id_ranges)))

# ---- cell 25
def invalids_in_range(lo: int, hi: int, repeat=2) -> list[int]:
    """The invalid IDs between lo and hi inclusive, which consist
    of a digit sequence repeated exactly `repeat` times."""
    halves = range(first_half(lo, repeat), first_half(hi, repeat) + 1)
    return [id for half in halves
            if lo <= (id := int(str(half) * repeat)) <= hi]

def first_half(lo: int, repeat=2) -> int:
    """The first half of a digit string, or the next power of 10."""
    digit_string = str(lo)
    N = len(digit_string)
    return int(digit_string[:N//repeat]) if (N % repeat == 0) else 10 ** (N // repeat)

def all_invalids(id_ranges) -> set[int]:
    """All Invalid IDs, for all ID ranges, with any number of repeats."""
    return union(invalids_in_range(lo, hi, repeat)
                 for (lo, hi) in id_ranges
                 for repeat in range(2, len(str(hi)) + 1))

# ---- cell 27
assert invalids_in_range(2121212118, 2121212124, 5) == [2121212121]
assert all_invalids([(11, 22), (95, 115)]) == {11, 22, 99, 111}
assert first_half(123456, 3) == 12
assert first_half(1234567, 3) == 100

# ---- cell 29
answer(2.1, 23560874270, lambda:
       sum(invalids(id_ranges)))

# ---- cell 30
answer(2.2, 44143124633, lambda:
       sum(all_invalids(id_ranges)))

# ---- cell 33
banks = parse(day=3)

# ---- cell 35
def max_joltage(bank: str) -> str:
    """The maximum possible joltage by turning on 2 batteries in the bank.
    Pick the biggest first digit, then the biggest digit that follows."""
    first  = max(bank[:-1]) # The first digit can't be the last character
    second = max(bank[bank.index(first) + 1:]) # The second digit must come after the first
    return first + second

def total_joltage(banks: list[str]) -> int:
    """The maximum possible total joltage from all the banks."""
    return sum(int(max_joltage(bank)) for bank in banks)

# ---- cell 36
assert max_joltage("8647") == "87"
assert max_joltage("1239") == "39"

# ---- cell 37
answer(3.1, 17085, lambda:
       total_joltage(banks))

# ---- cell 39
def max_joltage(bank: str, n=2) -> str:
    """The maximum possible joltage by turning on `n` batteries in the bank.
    Pick the first digit, then the maximum joltage from the rest of the bank."""
    if n == 1:
        return max(bank)
    else:
        first = max(bank[:-(n - 1)]) # The first digit can't be the last n-1 characters
        rest  = bank[bank.index(first) + 1:]
        return first + max_joltage(rest, n - 1)

def total_joltage(banks: list[str], n=2) -> int:
    """The maximum possible joltage from all the banks,
    when `n` batteries are turned on per bank."""
    return sum(int(max_joltage(bank, n)) for bank in banks)

# ---- cell 40
assert max_joltage("811111111111119", 2)  == '89'
assert max_joltage("818181911112111", 5)  == '92111'
assert max_joltage("818181911112111", 12) == '888911112111'

# ---- cell 42
answer(3.1, 17085, lambda:
       total_joltage(banks))

# ---- cell 43
answer(3.2, 169408143086082, lambda:
       total_joltage(banks, 12))

# ---- cell 45
paper_grid = Grid(parse(day=4), directions=directions8)

# ---- cell 47
def accessible_rolls(grid: Grid) -> list[Point]:
    """The positions of all the accessible rolls of paper on the grid."""
    return [p for p in grid if is_accessible(p, grid)]

def is_accessible(p: Point, grid: Grid) -> bool:
    """A roll of paper is accessible if there are fewer than 
    four rolls of paper in the eight adjacent positions."""
    return grid[p] == '@' and grid.neighbor_contents(p).count('@') < 4

# ---- cell 49
answer(4.1, 1569, lambda:
       len(accessible_rolls(paper_grid)))

# ---- cell 51
def removable_rolls(grid: Grid) -> Iterable[Point]:
    """The positions of paper rolls that can be removed, in any nuber of iterations."""
    grid2 = grid.copy() # To avoid mutating the original input grid
    while (points := accessible_rolls(grid2)):
        yield from points
        grid2.update({p: '.' for p in points})

# ---- cell 52
answer(4.2, 9280, lambda:
       quantify(removable_rolls(paper_grid)))     

# ---- cell 54
def removable_rolls(grid: Grid) -> Iterable[Point]:
    """The positions of paper rolls that can be removed, in any number of iterations."""
    grid2 = grid.copy()   # To avoid mutating the original input grid
    Q = grid2.findall('@') # A queue of possibly removable positions in the grid
    while Q:
        p = Q.pop()
        if is_accessible(p, grid2):
            yield p
            grid2[p] = '.'
            Q.extend(grid2.neighbors(p))

# ---- cell 55
answer(4.2, 9280, lambda:
       quantify(removable_rolls(paper_grid)))

# ---- cell 57
before = set(paper_grid.findall('@'))
after  = before - set(removable_rolls(paper_grid))

naked_plot(before, 'o', markersize=2)
naked_plot(after,  'o', markersize=2)

# ---- cell 59
def parse_ingredients(text: str) -> tuple:
    """Parse either ranges like "3-5", or integers like "8"."""
    if '-' in text:
        return mapt(positive_ints, lines(text))
    return mapt(positive_ints, lines(text)) if '-' in text else ints(text)
                                                   
fresh_ranges, available_ingredient_ids = parse(day=5, parser=parse_ingredients, sections=paragraphs)

# ---- cell 61
def count_fresh_ingredients(fresh_ranges, available_ingredient_ids) -> int:
    """How many of the available ingredient IDs are in one of the fresh ranges?"""
    return quantify(any(lo <= id <= hi for (lo, hi) in fresh_ranges)
                    for id in available_ingredient_ids)

# ---- cell 62
answer(5.1, 635, lambda:
       count_fresh_ingredients(fresh_ranges, available_ingredient_ids))

# ---- cell 64
sum(hi - lo for (lo, hi) in fresh_ranges)

# ---- cell 66
def count_fresh_ids(fresh_ranges) -> int:
    """How many IDs are contained in the union of the ranges?"""
    fresh_count = 0 # The number of fresh IDs found so far
    unexplored  = 0 # The highest ID number that we haven't considered yet
    for (lo, hi) in sorted(fresh_ranges):
        start = max(unexplored, lo)
        fresh_count += len(range(start, hi + 1))
        unexplored = max(unexplored, hi + 1)
    return fresh_count

# ---- cell 67
answer(5.2, 369761800782619, lambda:
       count_fresh_ids(fresh_ranges))

# ---- cell 69
worksheet = parse(6, str)

# ---- cell 71
def grand_total(worksheet):
    """The sum of the individual sum/product problems, where each column is a problem."""
    columns = T(map(str.split, worksheet)) # Columns are the transpose of the rows; `T` is transpose
    operations = {'*': prod, '+': sum}
    return sum(operations[op](mapt(int, numbers)) 
               for (*numbers, op) in columns)

# ---- cell 72
answer(6.1, 5877594983578, lambda:
       grand_total(worksheet))

# ---- cell 74
def grand_total2(worksheet: list[str]):
    """Solve the problem in each column with cephalopodish math and return the sum."""
    problems = T(break_into_columns(worksheet))
    return sum(map(cephalopodish_math, problems))

def break_into_columns(worksheet: list[str]) -> list[list[str]]:
    """Break a whole worksheet into columns where each operator position starts a column."""
    *number_lines, operator_line = worksheet
    operator_line = operator_line.ljust(len(worksheet[0])) + ' *'
    column_starts = [i for i, ch in enumerate(operator_line) if ch != ' ']
    return [break_line_into_columns(line, column_starts) for line in worksheet]

def break_line_into_columns(line: str, column_starts: list[int]) -> list[str]:
    """Break one line into columns, as specified by the list of `blanks` positions."""
    return [line[column_starts[i]:column_starts[i + 1]-1] 
            for i in range(len(column_starts) - 1)]

def cephalopodish_math(problem) -> int:
    """Return the sum or product of the vertically-arranged numbers."""
    *numbers, op = problem
    sum_or_prod = (sum if op.strip() == '+' else prod)
    return sum_or_prod(vertically(numbers))

def vertically(numbers: list[str]) -> list[int]:
    """Return a list of integers found by reading numbers vertically by column."""
    return [int(cat(digits)) for digits in T(numbers)]

# ---- cell 75
answer(6.2, 11159825706149, lambda:
       grand_total2(worksheet))

# ---- cell 77
example = lines("""\
123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +""")

break_into_columns(example)

# ---- cell 78
T(break_into_columns(example))

# ---- cell 79
vertically(['123', 
            ' 45', 
            '  6'])

# ---- cell 80
assert cephalopodish_math(('123', 
                           ' 45', 
                           '  6', 
                           '*  ')) == 1 * 24 * 356 == 8544

# ---- cell 82
manifold = parse(7)

# ---- cell 84
def count_splits(manifold: list[str]) -> int:
    """How many beam split events occur as the beams make their way through the manifold?"""
    start = manifold[0].index('S')
    beams = {start}
    split_count = 0
    for line in manifold:
        for b in list(beams):
            if line[b] == '^': # Replace the beam position with one on each side and count a split
                split_count += 1
                beams.remove(b)
                beams.update({b - 1, b + 1})
    return split_count

# ---- cell 85
answer(7.1, 1681, lambda:
       count_splits(manifold))

# ---- cell 87
def count_timelines(manifold: list[str]) -> int:
    """How many possible paths are there to the final line of the manifold?"""
    start = manifold[0].index('S')
    beams = Counter({start: 1})
    for line in manifold:
        for (b, n) in list(beams.items()):
            if line[b] == '^':
                beams[b - 1] += n
                beams[b]     -= n
                beams[b + 1] += n
    return sum(beams.values())

# ---- cell 88
answer(7.2, 422102272495018, lambda:
       count_timelines(manifold))

# ---- cell 90
junction_boxes = parse(8, ints)

# ---- cell 92
def largest_circuits(boxes, n=1000, k=3) -> list[int]: 
    """Lengths of the `k` largest circuits (ones with the most boxes) after connecting `n` closest boxes."""
    circuits = greedy_connect(boxes, n).values()
    return heapq.nlargest(k, map(len, unique(circuits)))
    
def greedy_connect(boxes: tuple[Point], n=1000) -> dict:
    """Go through the `n` closest pairs of boxes, shortest first.
    If two boxes can be connected to form a new circuit, do it."""
    circuits = {B: (B,) for B in boxes} # A dict of {box: circuit_that_box_is_in}
    for (A, B) in closest_pairs(boxes, n):
        if circuits[A] != circuits[B]:
            new_circuit = circuits[A] + circuits[B]
            for C in new_circuit: # Keep the circuits table up to date
                circuits[C] = new_circuit
    return circuits

def closest_pairs(points, n=1000) -> list[tuple[Point, Point]]:
    "Return the `n` closest pairs of points, sorted shortest first."
    pairs = combinations(points, 2)
    return heapq.nsmallest(n, pairs, key=lambda link: distance_squared(*link))

def distance_squared(P: Point, Q: Point) -> float:
    """The square of the distance between 3D points P and Q."""
    # We only care about sorting, so the distance squared is cheaper to compute than distance
    return (P[0] - Q[0]) ** 2 + (P[1] - Q[1]) ** 2 + (P[2] - Q[2]) ** 2

# ---- cell 93
answer(8.1, 24360, lambda:
       prod(largest_circuits(junction_boxes)))

# ---- cell 95
largest_circuits(junction_boxes)

# ---- cell 97
def last_connected(boxes, n=10000) -> tuple[Point, Point]:
    """Go through pairs of boxes, in closest first order. 
    Return the last two boxes that finally make it all one big circuit."""
    circuits = {B: [B] for B in boxes} # A dict of {box: circuit}
    for (A, B) in closest_pairs(boxes, n):
        if circuits[A] != circuits[B]:
            new_circuit = circuits[A] + circuits[B]
            if len(new_circuit) == len(boxes):
                return (A, B)
            for C in new_circuit:
                circuits[C] = new_circuit
    return last_connected(boxes, 2 * n) # If above didn't return then `n` was too small; try again

# ---- cell 98
answer(8.2, 2185817796, lambda:
       prod(Xs(last_connected(junction_boxes))))

# ---- cell 100
red_tiles = parse(9, ints)

# ---- cell 102
Rectangle = tuple[Point, Point] # Type: a rectangle is defined by two opposite corners

def tile_area(rect: Rectangle):
    """Area, in tiles, of a rectangle defined by two opposite corner positions."""
    (x1, y1), (x2, y2) = rect
    dx, dy = abs(x1 - x2), abs(y1 - y2)
    return (dx + 1) * (dy + 1)

# ---- cell 104
answer(9.1, 4772103936, lambda:
       max(map(tile_area, combinations(red_tiles, 2))))

# ---- cell 106
def plot_tiles(red_tiles: Sequence[Point], figsize=(7, 7)) -> None:
    """Plot the red tiles (as dots) and the green border (as lines), but not the green interior."""
    red_tiles = red_tiles + red_tiles[:1] # Close the loop
    plt.figure(figsize=figsize) 
    plt.axis('equal')
    plt.plot(*T(red_tiles), 'g-')
    plt.plot(*T(red_tiles), 'r.')

plot_tiles(red_tiles)

# ---- cell 109
GAP = 10000 # How big a gap between red tiles to put in a "breadcrumb" red tile

def find_obstacles(red_tiles: Sequence[Point], d:int=GAP) -> set[Point]:
    """Obstacles are tiles that, when found inside a rectangle, disqualify that rectangle.
    They are the set of red tiles with breadcrumbs added, minus the adjacent tiles with 180° turns."""
    return (set(red_tiles) | set(breadcrumbs(red_tiles, d))) - adjacent_180_tiles(red_tiles)
    
def breadcrumbs(red_tiles: Sequence[Point], d:int=GAP) -> Iterator[Point]:
    """Extra obstacles to lay down along the trail when the gap between red tiles is too big."""
    for (p, q) in sliding_window(red_tiles, 2):
        if distance(p, q) > d: 
            dx, dy = d * sign(X_(p) - X_(q)), d * sign(Y_(p) - Y_(q))
            for i in range(1, distance(p, q) // d + 1):
                yield (X_(q) + i * dx, Y_(q) + i * dy)

def adjacent_180_tiles(red_tiles: Collection[Point]) -> set[Point]:
    """Yield all adjacent points that form a 180 degree U-turn."""
    return union({q, r} for (p, q, r, s) in sliding_window(red_tiles, 4)
                 if distance(q, r) == 1 and direction(p, q) == direction(s, r))

def find_2_corners(red_tiles, d:int=GAP) -> list[Point] | None:
    """Find two adjacent corners, separated on each side by a gap of at least `d`."""
    return first([q, r] for [p, q, r, s] in sliding_window(red_tiles, 4)
                 if distance(p, q) > d and distance(r, s) > d)

def direction(p: Point, q: Point) -> Point:
    """A unit vector in the orthogonal direction from p to q."""
    ((x1, y1), (x2, y2)) = p, q
    return (sign(x2 - x1), sign(y2 - y1))

# ---- cell 111
plot_tiles(red_tiles)
plt.plot(*T(breadcrumbs(red_tiles)), 'bs');
plt.plot(*T(find_2_corners(red_tiles)), 'kD');

# ---- cell 113
def biggest_rectangle(red_tiles, second_corners=None, d:int=GAP) -> Rectangle:
    """Find the biggest rectangle that stays within the interior-and-border of the red tiles.
    You can pass in a hint for `second_corners`, or they can default to `red_tiles`."""
    obstacles = find_obstacles(red_tiles, d)
    rectangles = cross_product(second_corners or red_tiles, red_tiles)
    for rect in sorted(rectangles, key=tile_area, reverse=True):
        if not any_intrusions(obstacles, rect):
            return rect
    raise ValueError('No rectangle') # Shouldn't get here unless there are no corners

def any_intrusions(obstacles: list[Point], rect: Rectangle) -> bool:
    """Does any ostacle point intrude inside the rectangle?"""
    # OK for an obstacle to be on border or just one square in, but not 2 squares in
    xlo, xhi = min(Xs(rect)) + 2, max(Xs(rect)) - 2
    ylo, yhi = min(Ys(rect)) + 2, max(Ys(rect)) - 2
    return any(xlo <= x <= xhi and ylo <= y <= yhi
               for (x, y) in obstacles)

# ---- cell 115
answer(9.2, 1529675217, lambda:
       tile_area(biggest_rectangle(red_tiles, find_2_corners(red_tiles))))

# ---- cell 117
def plot_rect(rect: Rectangle, fmt='b:') -> None:
    """Plot a rectangle."""
    ((x1, y1), (x2, y2)) = rect
    plt.plot([x1, x1, x2, x2, x1], [y1, y2, y2, y1, y1], fmt)
    
plot_tiles(red_tiles, figsize=(12, 12))
plot_rect(biggest_rectangle(red_tiles, find_2_corners(red_tiles)))

# ---- cell 119
R = red_tiles

%time tile_area(biggest_rectangle(R, R)) == tile_area(biggest_rectangle(R, find_2_corners(R)))

# ---- cell 121
points = [(-16, 3), (-16, 24), (-17, 24), (-17, 39), (-17, 32), (-5, 32), (-5, 33), (-17, 33), 
          (-17, 39), (6, 39), (6, 40), (41, 40), (41, 0), 
          (40, 0), (40, 27), (18, 27), (18, 26), (34, 26), (34, 3), (16, 3), (16, 15), 
          (30, 15), (30, 16), (10, 16), (10, -3), (2, -3), (2, 27), (1, 27), (1, 3)]

plot_tiles(points)                             # Green dots and red lines
plt.plot(*T(adjacent_180_tiles(points)), 'mo') # The eliminated obstacles are magenta dots
plot_rect(biggest_rectangle(points))           # Rectangle is blue dotted line

# ---- cell 124
Machine = namedtuple('Machine', 'lights, buttons, joltage')

def parse_machine(line: str) -> tuple:
    """Parse a line into lights, buttons, joltage."""
    lights, *buttons, joltage = line.split()
    return Machine(lights[1:-1], mapt(ints, buttons), ints(joltage) )
    
machines = parse(10, parse_machine)

# ---- cell 126
def minimal_button_presses(machine) -> int:
    """How many button presses to configure lights on this machine?
    First try all ways of pressing 1 button, then all ways of pressing 2 buttons, ...
    Return as soon as one way matches the goal configuration of lights."""
    light_goals = [int(ch == '#') for ch in machine.lights] # e.g., goal = [0, 1, 1, 0] for '.##.'
    for pressed in powerset(machine.buttons):
        # Check that total presses for each light mod 2 is equal to goal for that light
        toggles = Counter(flatten(pressed))
        if all(toggles[light] % 2 == goal for (light, goal) in enumerate(light_goals)):
            return len(pressed)
    return inf # Couldn't solve; return infinity

# ---- cell 127
answer(10.1, 441, lambda:
       sum(map(minimal_button_presses, machines)))

# ---- cell 129
mean(len(m.buttons) for m in machines)

# ---- cell 131
mean(sum(m.joltage) / mean(map(len, m.buttons)) for m in machines)

# ---- cell 133
from scipy.optimize import milp, LinearConstraint
import numpy as np

def minimal_joltage_presses(machine) -> int:
    """The minimal number of button presses to set the joltages on this machine."""
    A = [[int(i in button) for button in machine.buttons]
         for i in range(len(machine.lights))]
    ones = [1] * len(machine.buttons)
    b = machine.joltage
    x = milp(c=ones, 
             integrality=ones,
             constraints=LinearConstraint(A, lb=b, ub=b)).x
    return round(sum(x))

# ---- cell 135
answer(10.2, 18559, lambda:
       sum(map(minimal_joltage_presses, machines)))

# ---- cell 137
Counter(sign(len(m.lights) - len(m.buttons)) for m in machines)

# ---- cell 139
Counter(len(m.lights) - len(m.buttons) for m in machines)

# ---- cell 142
machine = parse_machine('[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}')
assert 3 == minimal_button_presses(machine)
assert 12 == minimal_joltage_presses(machine)

# ---- cell 144
devices = parse(11, atoms)

# ---- cell 146
def count_paths(devices, start='you', end='out'):
    """How many distinct paths are there from start to end?"""
    lookup_table = {device: outputs for (device, *outputs) in devices}
    @cache
    def count(here, there) -> int:
        if here == there:
            return 1
        else:
            return sum(count(mid, there) for mid in lookup_table[here])
    return count(start, end)

# ---- cell 148
answer(11.1, 574, lambda:
       count_paths(devices))

# ---- cell 150
def count_constrained_paths(devices, start='svr', end='out', others=frozenset({'dac', 'fft'})):
    """How many distinct paths are there from start to end, visiting all the others?"""
    lookup_table = {device: outputs for (device, *outputs) in devices}
    @cache
    def count(here, there, others) -> int:
        others -= {here}
        if here == there:
            return (1 if not others else 0)
        else:
            return sum(count(mid, there, others) for mid in lookup_table[here])
    return count(start, end, others)

# ---- cell 151
answer(11.2, 306594217920240, lambda:
       count_constrained_paths(devices))

# ---- cell 153
Region = namedtuple('Region', 'W, L, quantities') # width, length, and list of quantities of each present shape

def parse_presents(text: str):
    """Parse either a single present (e.g. "5: ###...") or list of regions (e.g. "12x5: 1 0 1 0 2 2\n...")."""
    if 'x' in text:
        return [Region(W, L, quantities) for (W, L, *quantities) in map(ints, text.splitlines())]
    else:
        id, *shape = text.splitlines()
        return shape
    
*shapes, regions = parse(12, parse_presents, paragraphs, show=33)

# ---- cell 155
mean(region.W * region.L for region in regions)

# ---- cell 157
mean(sum(region.quantities) for region in regions)

# ---- cell 159
def boxes(region: Region) -> int: 
    """Number of 3x3 boxes that can fit into the region."""
    return (region.W // 3) * (region.L // 3)
    
occupancy_ratios = [sum(region.quantities) / boxes(region) for region in regions]
plt.hist(occupancy_ratios, bins=120);

# ---- cell 161
def triage(regions, shapes) -> Iterator[int | str]:
    """Count how many regions fit, fail to fit, or are uncertain at first glance."""
    shape_area = [cat(shape).count('#') for shape in shapes] # total number of '#' in each shape
    for region in regions:
        yield (1  if sum(region.quantities) <= boxes(region) else
               0  if dotproduct(shape_area, region.quantities) > region.W * region.L else
               '?')

# ---- cell 163
Counter(triage(regions, shapes))

# ---- cell 165
answer(12.1, 454, lambda:
       sum(triage(regions, shapes)))

# ---- cell 167
def boxes(region, shapes=shapes) -> int: 
    """Number of boxes that can fit into a region. Compute the box dimensions from `shapes`."""
    def dimensions(shape) -> tuple[int, int]: return len(shape), len(shape[0])
    shape_S = max(min(dimensions(shape) for shape in shapes)) # The smallest dimension of each box
    shape_L = max(max(dimensions(shape) for shape in shapes)) # The largest dimension of each box
    # Try to fit the boxes into the region both ways (i.e. one turned 90 degrees)
    return max((region.W // shape_S) * (region.L // shape_L),
               (region.W // shape_L) * (region.L // shape_S))

# ---- cell 169
summary(answers)

