use aoc2025::{InputKind, read_input};

const DAY: &str = "01";

fn parse_input(input: &str) -> (&str, i64) {
    let (dir, num) = input.split_at(1);
    let n: i64 = num.parse().unwrap();
    match dir {
        "L" => (dir, -n),
        "R" => (dir, n),
        other => panic!("unrecognized {other}{n}"),
    }
}

fn part1(input: &str) -> i64 {
    let mut position: i64 = 50;
    let mut count = 0;
    for (_, n) in input.lines().map(parse_input) {
        position += n;
        if position % 100 == 0 {
            count += 1;
        }
    }
    count
}

fn part2(input: &str) -> i64 {
    let mut position: i64 = 50;
    let mut count = 0;
    for (dir, n) in input.lines().map(parse_input) {
        let was_zero = position == 0;
        position += n;
        let c = (position / 100).abs();
        position = position - (position / 100) * 100;

        let c_bef = count;
        match position {
            ..0 => {
                count += c;
                if !was_zero {
                    count += 1
                }
                position = 100 + position;
            }
            0 if n < 0 => count += c + 1,
            0.. => count += c,
        }

        // if n <= 100 && n >= -100 {
        //     continue;
        // }
        print!("the dial is rotated {dir}{n} to point at {position}.");
        if count != c_bef {
            print!(" c = {}", count - c_bef);
        }
        println!(" count = {count}");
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
        assert_eq!(part2(&input), 6);
    }
}
