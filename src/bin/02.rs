use aoc2025::{InputKind, read_input};

const DAY: &str = "02";

//d is the number of digits of n. trivial to calculate, but we need it for the iterating, so we might as well pass it in
fn is_repeated(n: u64, d: u64, k: u64) -> bool {
    if !d.is_multiple_of(k) {
        return false;
    }

    let p = 10u64.pow((d / k).try_into().unwrap());
    let first = n % p;
    let mut m = n;
    for _ in 0..k {
        if m % p != first {
            return false;
        }
        m /= p;
    }
    true
}

fn part1(input: &str) -> i64 {
    let mut count = 0;
    for (a, b) in input.trim().split(",").map(|r| r.split_once("-").unwrap()) {
        let lower: u64 = a.parse().unwrap();
        let upper: u64 = b.parse().unwrap();
        for i in lower..=upper {
            let len = i.ilog10() + 1;
            if is_repeated(i, len.into(), 2) {
                count += i
            }
        }
    }
    count.try_into().unwrap()
}

fn part2(input: &str) -> i64 {
    let mut count = 0;
    for (a, b) in input.trim().split(",").map(|r| r.split_once("-").unwrap()) {
        let lower: u64 = a.parse().unwrap();
        let upper: u64 = b.parse().unwrap();
        for i in lower..=upper {
            let len: u64 = (i.ilog10() + 1).into();
            for s in 2..=len {
                if is_repeated(i, len, s) {
                    println!("{i}, {len}, {s}");
                    count += i;
                    break;
                }
            }
        }
    }
    count.try_into().unwrap()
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
        assert_eq!(part1(&input), 1227775554);
    }

    #[test]
    fn part2_example() {
        let input = read_input(DAY, InputKind::Test).unwrap();
        assert_eq!(part2(&input), 4174379265);
    }
}
