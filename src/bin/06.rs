use aoc2025::run;

const DAY: &str = "06";

fn part1(input: &str) -> i64 {
    let mut count = 0;
    let lines: Vec<Vec<&str>> = input
        .trim()
        .lines()
        .map(|l| l.split_whitespace().collect())
        .collect();
    for x in 0..lines[0].len() {
        let op = lines.last().unwrap()[x];
        let out = lines[..lines.len() - 1]
            .iter()
            .fold(1i64, |acc, p| match op {
                "+" => acc + p[x].parse::<i64>().unwrap(),
                "*" => acc * p[x].parse::<i64>().unwrap(),
                _ => unreachable!(),
            });
        count += out;
        if op == "+" {
            count -= 1;
        }
    }
    count
}

fn part2(input: &str) -> i64 {
    _ = input;
    0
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
        assert_eq!(part1(&input), 4277556);
    }

    #[test]
    fn part2_example() {
        let input = read_input(DAY, InputKind::Test).unwrap();
        assert_eq!(part2(&input), 0);
    }
}
