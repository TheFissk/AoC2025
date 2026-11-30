use aoc2025::{InputKind, read_input};

const DAY: &str = "05";

fn part1(input: &str) -> i64 {
    let (fresh_ranges_input, ingredients_input) = input.trim().split_once("\n\n").unwrap();

    let mut count: i64 = 0;
    let fresh_ranges: Vec<(u64, u64)> = fresh_ranges_input
        .lines()
        .map(|line| {
            let (a, b) = line.split_once("-").unwrap();
            (a.parse().unwrap(), b.parse().unwrap())
        })
        .collect();

    for ing_str in ingredients_input.lines() {
        let ing: u64 = ing_str.parse().unwrap();
        if fresh_ranges
            .iter()
            .find(|(l, u)| *l <= ing && ing <= *u)
            .is_some()
        {
            count += 1;
        }
    }
    count
}

fn part2(input: &str) -> i64 {
    let (fresh_ranges_input, _) = input.trim().split_once("\n\n").unwrap();

    let mut count: i64 = 0;
    let mut fresh_ranges: Vec<(u64, u64)> = fresh_ranges_input
        .lines()
        .map(|line| {
            let (a, b) = line.split_once("-").unwrap();
            (a.parse().unwrap(), b.parse().unwrap())
        })
        .collect();
    fresh_ranges.sort();
    assert_ne!(
        fresh_ranges[0].0, 0,
        "My algorithm assumes that the minimum >0"
    );
    for r in fresh_ranges.iter() {
        let (lo, hi) = r;
        println!("{lo}-{hi}");
    }
    println!("=======");
    let trimed = fresh_ranges
        .iter()
        .fold(Vec::new(), |mut vec: Vec<(u64, u64)>, &(low, high)| {
            let (_, last_hi) = vec.last().copied().unwrap_or((0u64, 0u64));
            if low <= last_hi && high >= last_hi {
                vec.last_mut().unwrap().1 = high;
            } else if low > last_hi {
                vec.push((low, high));
            }
            vec
        });
    for window in trimed.windows(2) {
        let (lo_lo, lo_hi) = window[0];
        let (hi_lo, hi_hi) = window[1];
        assert!(
            lo_lo < hi_lo,
            "Heck - ({lo_lo},{lo_hi}) - ({hi_lo},{hi_hi})"
        );
        assert!(
            lo_hi < hi_hi,
            "Heck - ({lo_lo},{lo_hi}) - ({hi_lo},{hi_hi})"
        );
        assert!(
            lo_hi < hi_lo,
            "Heck - ({lo_lo},{lo_hi}) - ({hi_lo},{hi_hi})"
        );
    }
    for r in trimed {
        let (lo, hi) = r;
        count += (hi - lo + 1) as i64;
        // println!("{lo}-{hi}");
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
        assert_eq!(part1(&input), 3);
    }

    #[test]
    fn part2_example() {
        let input = read_input(DAY, InputKind::Test).unwrap();
        assert_eq!(part2(&input), 14);
    }
}
