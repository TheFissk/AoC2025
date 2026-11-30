use std::{fs, path::Path, str::FromStr};
pub mod utils;

pub enum InputKind {
    Test,
    Input,
}

impl InputKind {
    fn folder(self) -> &'static str {
        match self {
            InputKind::Test => "tests",
            InputKind::Input => "inputs",
        }
    }
}

impl FromStr for InputKind {
    type Err = String;

    fn from_str(s: &str) -> Result<Self, Self::Err> {
        match s {
            "test" => Ok(InputKind::Test),
            "input" => Ok(InputKind::Input),
            other => Err(format!("unknown input kind '{other}'")),
        }
    }
}

pub fn read_input(day: &str, kind: InputKind) -> Result<String, String> {
    let path = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("data")
        .join(kind.folder())
        .join(format!("{day}.txt"));
    fs::read_to_string(&path)
        .map_err(|err| format!("couldn't read {}: {err}", path.display()))
        .map(|s| s.replace("\r\n", "\n"))
}
