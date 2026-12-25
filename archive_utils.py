"""Helpers for safe archive extraction and app-local paths."""

import os
import shutil
import sys
import zipfile


def app_data_dir():
    """Return the directory that should hold config and cache files."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


def is_within_directory(directory, target):
    """Return True if target is directory itself or a path inside it."""
    directory = os.path.abspath(directory)
    target = os.path.abspath(target)
    try:
        return os.path.commonpath([directory, target]) == directory
    except ValueError:
        return False


def validate_archive_member(dest_dir, member_name):
    """Raise ValueError if an archive member would extract outside dest_dir."""
    if member_name is None:
        raise ValueError("Archive member is missing a name")
    # Zip members always use forward slashes; also reject Windows separators.
    normalized = member_name.replace("\\", "/")
    if normalized.startswith("/") or os.path.isabs(member_name):
        raise ValueError(f"Unsafe path in archive: {member_name}")
    target = os.path.abspath(os.path.join(dest_dir, member_name))
    if not is_within_directory(dest_dir, target):
        raise ValueError(f"Unsafe path in archive: {member_name}")
    return target


def safe_extract_zip(archive_path, dest_dir):
    """Extract a zip file, rejecting members that escape dest_dir."""
    dest_dir = os.path.abspath(dest_dir)
    os.makedirs(dest_dir, exist_ok=True)
    with zipfile.ZipFile(archive_path, "r") as zip_ref:
        for info in zip_ref.infolist():
            validate_archive_member(dest_dir, info.filename)
        zip_ref.extractall(dest_dir)


def safe_extract_rar(archive_path, dest_dir):
    """Extract a RAR file with rarfile, rejecting members that escape dest_dir."""
    import rarfile

    dest_dir = os.path.abspath(dest_dir)
    os.makedirs(dest_dir, exist_ok=True)
    with rarfile.RarFile(archive_path) as rar_ref:
        for info in rar_ref.infolist():
            validate_archive_member(dest_dir, info.filename)
        rar_ref.extractall(dest_dir)


def copy_tree_safely(src_dir, dest_dir):
    """Copy files from src_dir into dest_dir, skipping anything that escapes dest_dir."""
    src_dir = os.path.abspath(src_dir)
    dest_dir = os.path.abspath(dest_dir)
    os.makedirs(dest_dir, exist_ok=True)

    for root, dirs, files in os.walk(src_dir):
        rel_root = os.path.relpath(root, src_dir)
        target_root = dest_dir if rel_root == "." else os.path.join(dest_dir, rel_root)
        if not is_within_directory(dest_dir, target_root):
            raise ValueError(f"Unsafe path in extracted files: {rel_root}")
        os.makedirs(target_root, exist_ok=True)

        # Do not follow directory symlinks out of the staging folder.
        dirs[:] = [
            name for name in dirs
            if is_within_directory(src_dir, os.path.join(root, name))
            and not os.path.islink(os.path.join(root, name))
        ]

        for name in files:
            src_file = os.path.join(root, name)
            dest_file = os.path.join(target_root, name)
            if os.path.islink(src_file):
                continue
            if not is_within_directory(src_dir, src_file):
                raise ValueError(f"Unsafe path in extracted files: {name}")
            if not is_within_directory(dest_dir, dest_file):
                raise ValueError(f"Unsafe path in extracted files: {name}")
            shutil.copy2(src_file, dest_file)


def backup_folder_path(game_path, mod_name):
    """Return the backup folder for a mod, rejecting path traversal in the name."""
    if not isinstance(mod_name, str) or not mod_name.strip():
        raise ValueError("Invalid mod name")
    if any(sep and sep in mod_name for sep in ("/", "\\", os.sep, os.altsep)):
        raise ValueError("Invalid mod name")
    if mod_name.strip() in (".", ".."):
        raise ValueError("Invalid mod name")
    folder = os.path.abspath(os.path.join(game_path, f"{mod_name}.backup"))
    if not is_within_directory(game_path, folder):
        raise ValueError("Invalid mod name")
    return folder
