use std::{env, fs, path::Path};

/// Puts every page of ../_site into the exe, for when there is no internet. Build the site first: python garage_site.py
fn main() {
    embed_resource::compile("app.rc", embed_resource::NONE).manifest_optional().unwrap();
    let site = Path::new(&env::var("CARGO_MANIFEST_DIR").unwrap()).join("../_site");
    println!("cargo:rerun-if-changed={}", site.display());
    let mut pages = format!("(\"/\", include_str!({:?})),", site.join("index.html"));
    for car in fs::read_dir(&site).expect("run python garage_site.py first").flatten().filter(|e| e.path().is_dir()) {
        pages += &format!("({:?}, include_str!({:?})),", format!("/{}/", car.file_name().to_str().unwrap()), car.path().join("index.html"));
    }
    fs::write(Path::new(&env::var("OUT_DIR").unwrap()).join("pages.rs"), format!("&[{pages}]")).unwrap();
}
