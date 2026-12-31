//! The garage in its own window. It shows the live website, so new cars appear by themselves, and without internet the copy inside the exe.
//! Build: python garage_site.py, then set CHECK_ENGINE_SITE to your garage's address, ending in /, and run cargo build --release.
//! The window title follows the file's name, so the same code serves every car.
#![windows_subsystem = "windows"]

use std::{borrow::Cow, env, error::Error, net::{TcpStream, ToSocketAddrs}, path::PathBuf, time::Duration};
use tao::{
    dpi::{LogicalSize, PhysicalSize},
    event::{Event, WindowEvent},
    event_loop::{ControlFlow, EventLoop},
    platform::windows::{IconExtWindows, WindowBuilderExtWindows},
    window::{Icon, Theme, WindowBuilder},
};
use windows::{
    Win32::UI::{
        Shell::ShellExecuteW,
        WindowsAndMessaging::{MB_ICONERROR, MessageBoxW, SW_SHOWNORMAL},
    },
    core::{HSTRING, w},
};
use wry::{NewWindowResponse, WebContext, WebViewBuilder, WebViewBuilderExtWindows, http::Response};

const ORIGIN: &str = "http://galaxy.localhost/"; // how WebView2 names the "galaxy" protocol below
const SITE: Option<&str> = option_env!("CHECK_ENGINE_SITE");
const PAGES: &[(&str, &str)] = include!(concat!(env!("OUT_DIR"), "/pages.rs"));
const SKY: (u8, u8, u8, u8) = (0, 0, 0, 255);

fn name() -> String {
    let exe = env::current_exe().unwrap_or_default();
    exe.file_stem().map_or("Check Engine".into(), |stem| stem.to_string_lossy().into_owned())
}

fn serve(path: &str) -> Response<Cow<'static, [u8]>> {
    let (status, body) = PAGES.iter().find(|(name, _)| *name == path).map_or((404, ""), |(_, page)| (200, *page));
    Response::builder()
        .status(status)
        .header("Content-Type", "text/html; charset=utf-8")
        .header("Cache-Control", "no-store") // a newer exe must never show an older page
        .header("Content-Security-Policy", "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:")
        .body(Cow::Borrowed(body.as_bytes()))
        .unwrap()
}

/// The website if it can be reached, otherwise the copy in the exe.
fn start() -> String {
    let online = |site: &&str| {
        let host = site.trim_start_matches("https://").split('/').next().unwrap_or_default();
        (host, 443).to_socket_addrs().is_ok_and(|mut found| found.any(|a| TcpStream::connect_timeout(&a, Duration::from_secs(2)).is_ok()))
    };
    format!("{}?last", SITE.filter(online).unwrap_or("galaxy://localhost/"))
}

/// Source links open in the normal web browser. Anything that is not a web address is ignored.
fn open_in_browser(url: &str) {
    if url.starts_with("https://") || url.starts_with("http://") {
        unsafe { ShellExecuteW(None, w!("open"), &HSTRING::from(url), None, None, SW_SHOWNORMAL) };
    }
}

fn run() -> Result<(), Box<dyn Error>> {
    let icon = |px| Icon::from_resource(1, Some(PhysicalSize::new(px, px))).ok();
    let events = EventLoop::new();
    let window = WindowBuilder::new()
        .with_title(name())
        .with_inner_size(LogicalSize::new(1280.0, 780.0))
        .with_min_inner_size(LogicalSize::new(480.0, 480.0))
        .with_maximized(true)
        .with_theme(Some(Theme::Dark))
        .with_background_color(SKY)
        .with_window_icon(icon(32))
        .with_taskbar_icon(icon(256))
        .build(&events)?;
    // Without this, WebView2 puts its cache in a folder next to the exe, on the desktop.
    let mut cache = WebContext::new(env::var_os("LOCALAPPDATA").map(|dir| PathBuf::from(dir).join(name())));
    let view = WebViewBuilder::new_with_web_context(&mut cache)
        .with_custom_protocol("galaxy".into(), |_, request| serve(request.uri().path()))
        .with_url(start())
        .with_background_color(SKY)
        .with_theme(wry::Theme::Dark)
        .with_hotkeys_zoom(true)
        .with_default_context_menus(false)
        .with_navigation_handler(|url| url.starts_with(ORIGIN) || SITE.is_some_and(|site| url.starts_with(site)))
        .with_new_window_req_handler(|url, _| {
            open_in_browser(&url);
            NewWindowResponse::Deny
        })
        .build(&window)?;
    events.run(move |event, _, flow| {
        *flow = ControlFlow::Wait;
        if let Event::WindowEvent { event, .. } = event {
            match event {
                WindowEvent::CloseRequested => *flow = ControlFlow::Exit,
                // A minimized window reports size 0: stop drawing until it is back.
                WindowEvent::Resized(size) => drop(view.set_visible(size.width > 0)),
                _ => {}
            }
        }
    })
}

fn main() {
    if let Err(problem) = run() {
        let text = format!("The app could not start: {problem}\n\nIt needs Microsoft Edge WebView2, which is part of Windows 11.");
        unsafe { MessageBoxW(None, &HSTRING::from(text), &HSTRING::from(name()), MB_ICONERROR) };
    }
}

#[cfg(test)]
mod tests {
    #[test]
    fn serves_only_the_page() {
        assert!(super::PAGES.len() > 1 && super::PAGES.iter().all(|(path, _)| super::serve(path).body().starts_with(b"<!DOCTYPE html>")));
        assert_eq!(super::serve("/../Cargo.toml").status(), 404);
    }
}
