use std::collections::{BTreeMap, HashSet};

use aoc2025::{run, utils::Grid};

const DAY: &str = "07";

fn part1(input: &str) -> i64 {
    let mut count = 0;
    let mut beams: HashSet<usize> = HashSet::new();
    // every other line has no ^
    let mut lines = input.trim().lines().step_by(2);

    beams.insert(lines.next().unwrap().find('S').unwrap());
    for line in lines {
        let mut next_beams: HashSet<usize> = HashSet::new();
        for beam in beams.iter().copied() {
            if line.as_bytes()[beam] == b'^' {
                count += 1;
                if beam > 0 {
                    next_beams.insert(beam - 1);
                }
                if beam < line.len() - 1 {
                    next_beams.insert(beam + 1);
                }
            } else {
                next_beams.insert(beam);
            }
        }
        beams = next_beams;
    }
    count
}

// There is a caching strategy here that would speed this up,
// but even on the input there are only thousands of splits
// to trace which takes a trivial amount of time to compute
// NVM this apparently doesn't take a trivial amount of time
fn part2(input: &str) -> i64 {
    let mut count = 0;
    let mut beams: BTreeMap<(usize, usize), i64> = BTreeMap::new();
    let mut lines = input.trim().lines().step_by(2);
    *beams
        .entry((0, lines.next().unwrap().find('S').unwrap()))
        .or_insert(0) += 1;
    let grid: Grid<bool> = Grid::parse(lines, |f| f == b'^');
    while let Some(((y, x), point_count)) = beams.pop_first() {
        if y >= grid.height {
            count += point_count;
            continue;
        }
        if grid[(x, y)] {
            *beams.entry((y + 1, x + 1)).or_insert(0) += point_count;
            *beams.entry((y + 1, x - 1)).or_insert(0) += point_count;
        } else {
            *beams.entry((y + 1, x)).or_insert(0) += point_count;
        }
    }
    count
}

fn main() {
    run(DAY, part1, part2);
}

#[cfg(test)]
mod tests {
    use super::*;
    use aoc2025::{InputKind, read_input};

    #[test]
    fn part1_example() {
        let input = read_input(DAY, InputKind::Test).unwrap();
        assert_eq!(part1(&input), 21);
    }

    #[test]
    fn part2_example() {
        let input = read_input(DAY, InputKind::Test).unwrap();
        assert_eq!(part2(&input), 40);
    }
}
