use aoc2025::run;

const DAY: &str = "06";

fn part1(input: &str) -> i64 {
    let mut count = 0;
    let lines: Vec<Vec<&str>> = input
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
    let mut count = 0;
    let lines: Vec<&str> = input.lines().collect();
    let mut operators = lines.last().unwrap().split_whitespace();
    let numbers = &lines[..lines.len() - 1];
    let mut problem: Vec<i64> = Vec::new();
    let max_width = numbers.into_iter().map(|l| l.len()).max().unwrap_or(0);

    for x in 0..max_width {
        let mut number: i64 = 0;
        for num in numbers {
            if x >= num.len() {
                continue;
            }
            let n = num.as_bytes()[x];
            match n {
                b'0'..=b'9' => {
                    number = number * 10 + (n - b'0') as i64;
                }
                _ => continue,
            }
        }
        if number > 0 {
            problem.push(number);
        } else {
            if problem.len() == 0 {
                continue;
            }
            let row = match operators.next() {
                Some("+") => problem.iter().copied().reduce(|a, n| a + n).unwrap_or(0),
                Some("*") => problem.iter().copied().reduce(|a, n| a * n).unwrap_or(0),
                Some(other) => panic!("unknown operator {other}"),
                None => panic!("ran out of operators before we ran out of rows"),
            };
            count += row;
            eprint!("{row} = {}", problem[0]);
            for p in &problem[1..] {
                eprint!(" + {p}");
            }
            eprintln!("");
            problem.clear();
        }
    }
    if problem.len() != 0 {
        let row = match operators.next() {
            Some("+") => problem.iter().copied().reduce(|a, n| a + n).unwrap_or(0),
            Some("*") => problem.iter().copied().reduce(|a, n| a * n).unwrap_or(0),
            Some(other) => panic!("unknown operator {other}"),
            None => panic!("ran out of operators before we ran out of rows"),
        };
        count += row;
        eprint!("{row} = {}", problem[0]);
        for p in &problem[1..] {
            eprint!(" + {p}");
        }
        eprintln!("");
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
        assert_eq!(part1(&input), 4277556);
    }

    #[test]
    fn part2_example() {
        let input = read_input(DAY, InputKind::Test).unwrap();
        assert_eq!(part2(&input), 3263827);
    }
}
