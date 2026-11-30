use aoc2025::{InputKind, read_input};

const DAY: &str = "03";

fn part1(input: &str) -> i64 {
    let mut result = 0i64;
    for line in input.lines() {
        let (mut left, mut right, mut candidate) = (0i64, 0i64, 0i64);
        for c in line.bytes() {
            let number: i64 = (c - b'0') as i64;
            if candidate > left {
                left = candidate;
                right = number;
            }
            if number > candidate {
                candidate = number;
            }
            if number > right {
                right = number;
            }
        }
        result += left * 10 + right;
    }
    result
}

fn part2(input: &str) -> i64 {
    let mut result = 0i64;
    for line in input.lines() {
        let mut set: Vec<i64> = line[..12].bytes().map(|c| (c - b'0') as i64).collect();
        for number in line[12..].bytes().map(|c| (c - b'0') as i64) {
            set.push(number);
            let i = set.windows(2).position(|w| w[1] > w[0]);
            if let Some(idx) = i {
                set.remove(idx);
            } else {
                set.pop();
            }
        }
        let out = set.into_iter().reduce(|acc, x| acc * 10 + x).unwrap();
        println!("{out}");
        result += out;
    }
    result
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
        assert_eq!(part1(&input), 357);
    }

    #[test]
    fn part2_example() {
        let input = read_input(DAY, InputKind::Test).unwrap();
        assert_eq!(part2(&input), 3121910778619);
    }
}
