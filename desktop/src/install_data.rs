use std::{fs, io, path::Path};

pub fn has_files(path: &Path) -> bool {
    match fs::read_dir(path) {
        Ok(mut entries) => entries.next().is_some(),
        Err(err) if err.kind() == io::ErrorKind::NotFound => fs::symlink_metadata(path).is_ok(),
        // An inaccessible entry or a file named data also needs to be preserved.
        Err(_) => true,
    }
}
