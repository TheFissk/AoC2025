use aoc2025::utils::Grid;
use aoc2025::{InputKind, read_input};

const DAY: &str = "04";

fn get_neighours<T>(grid: &Grid<T>, (x, y): (usize, usize)) -> impl Iterator<Item = &T> {
    let mut out: Vec<&T> = Vec::new();
    for x_off in [-1isize, 0, 1] {
        for y_off in [-1isize, 0, 1] {
            if x_off == 0 && y_off == 0 {
                continue;
            }
            if let Some(a) = x.checked_add_signed(x_off)
                && let Some(b) = y.checked_add_signed(y_off)
                && let Some(v) = grid.get(a, b)
            {
                out.push(v);
            }
        }
    }
    out.into_iter()
}

fn part1(input: &str) -> i64 {
    let grid = Grid::parse(input.lines(), |f| match f {
        b'.' => false,
        b'@' => true,
        _ => unreachable!(),
    });
    grid.iter_coords()
        .filter(|(_, x)| **x)
        .map(|(i, _)| get_neighours(&grid, i).copied().filter(|&f| f).count())
        .filter(|&f| f < 4)
        .count()
        .try_into()
        .unwrap()
}

fn part2(input: &str) -> i64 {
    let mut count: i64 = 0;
    let mut grid = Grid::parse(input.lines(), |f| match f {
        b'.' => false,
        b'@' => true,
        _ => unreachable!(),
    });

    let mut before = grid.iter().copied().filter(|&f| f).count() as i64;
    loop {
        grid = grid.map_coords(|c, &cell| {
            if !cell {
                return cell;
            }
            get_neighours(&grid, c).filter(|&&f| f).count() >= 4
        });

        let after = grid.iter().filter(|f| **f).count() as i64;

        if before == after {
            break;
        }
        count += before - after;
        before = after;
    }

    count
}

fn main() {
    let kind: InputKind = std::env::args()
        .nth(1)
        .unwrap_or_else(|| "input".to_string())
        .parse()
        .unwrap();
    let input = read_input(DAY, kind).unwrap();
    println!("Part 1: {}", part1(&input));
    println!("Part 2: {}", part2(&input));
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn part1_example() {
        let input = read_input(DAY, InputKind::Test).unwrap();
        assert_eq!(part1(&input), 13);
    }

    #[test]
    fn part2_example() {
        let input = read_input(DAY, InputKind::Test).unwrap();
        assert_eq!(part2(&input), 43);
    }
}
