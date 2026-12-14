#!/usr/bin/python3

from pathlib import Path
import shlex
import subprocess

from gi.repository import Gio


def main():
    media = Gio.Settings.new("org.gnome.settings-daemon.plugins.media-keys")
    schema = "org.gnome.settings-daemon.plugins.media-keys.custom-keybinding"
    entries_key = "custom-keybindings"
    path = "/org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/chrome-claude-layout/"
    shortcut = Gio.Settings.new_with_path(schema, path)
    entries = media.get_strv(entries_key)
    destination = Path.home() / ".local/libexec/mx4-claude-chrome"
    command = shlex.quote(str(destination))
    binding = "F9"

    for entry in entries:
        existing = Gio.Settings.new_with_path(schema, entry)
        if entry != path and existing.get_string("binding").casefold() == binding.casefold():
            raise SystemExit(f"{binding} is already assigned to {existing.get_string('name') or entry}")
    if path in entries and shortcut.get_string("command") not in {str(destination), command}:
        raise SystemExit("The Chrome and Claude shortcut is already used by another command")

    keys = ("name", "command", "binding")
    if not media.is_writable(entries_key) or not all(shortcut.is_writable(key) for key in keys):
        raise SystemExit("GNOME shortcut settings are read-only")

    source = Path(__file__).resolve().parents[1] / "files/libexec/mx4-claude-chrome"
    if not destination.is_file() or destination.read_bytes() != source.read_bytes():
        subprocess.run(["install", "-Dm755", str(source), str(destination)], check=True)
    else:
        destination.chmod(0o755)

    shortcut.delay()
    for key, value in zip(keys, ("Show Chrome and Claude (corp)", command, binding)):
        if not shortcut.set_string(key, value):
            raise SystemExit(f"Could not set GNOME shortcut {key}")
    shortcut.apply()
    if path not in entries and not media.set_strv(entries_key, [*entries, path]):
        raise SystemExit("Could not register the GNOME shortcut")
    Gio.Settings.sync()
    print(f"{binding}: {destination}")


if __name__ == "__main__":
    main()
