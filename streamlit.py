import streamlit as st
from pathlib import Path
import shutil

# ─────────────────────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="CRUD File Manager",
    page_icon="🗂️",
    layout="wide"
)

# ─────────────────────────────────────────────────────────────
# SAFE WORKSPACE
# ─────────────────────────────────────────────────────────────

BASE_DIR = Path("workspace").resolve()
BASE_DIR.mkdir(exist_ok=True)

EXCLUDED_DIRS = {"__pycache__", ".git", "venv"}

# ─────────────────────────────────────────────────────────────
# SAFE PATH FUNCTION
# ─────────────────────────────────────────────────────────────

def safe_path(user_path: str):
    path = (BASE_DIR / user_path).resolve()

    if BASE_DIR not in path.parents and path != BASE_DIR:
        raise ValueError("Invalid path!")

    return path

# ─────────────────────────────────────────────────────────────
# GET FILE TREE
# ─────────────────────────────────────────────────────────────

def get_all_items():
    items = []

    for item in BASE_DIR.rglob("*"):

        # Skip hidden/system folders
        if any(part.startswith(".") for part in item.parts):
            continue

        if any(part in EXCLUDED_DIRS for part in item.parts):
            continue

        items.append(item)

    return sorted(items)

def get_file_tree():

    items = get_all_items()

    if not items:
        return "<div>— empty —</div>"

    lines = []

    for item in items:

        relative = item.relative_to(BASE_DIR)

        depth = len(relative.parts) - 1

        indent = "&nbsp;" * 4 * depth

        icon = "📁" if item.is_dir() else "📄"

        color = "#f7c26a" if item.is_dir() else "#e8e8f0"

        lines.append(
            f'<div style="color:{color}">'
            f'{indent}{icon} {relative}'
            f'</div>'
        )

    return "\n".join(lines)

# ─────────────────────────────────────────────────────────────
# ALERTS
# ─────────────────────────────────────────────────────────────

def success(msg):
    st.success(f"✅ {msg}")

def error(msg):
    st.error(f"❌ {msg}")

def warn(msg):
    st.warning(f"⚠️ {msg}")

# ─────────────────────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────────────────────

st.markdown("""
<style>

body {
    background-color: #0f0f11;
    color: white;
}

.file-tree {
    background: #18181c;
    border: 1px solid #2a2a32;
    border-radius: 10px;
    padding: 1rem;
    max-height: 400px;
    overflow-y: auto;
    font-family: monospace;
}

</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────

with st.sidebar:

    st.title("🗂️ File Manager")

    action = st.radio(
        "Select Operation",
        [
            "View Files",
            "Create File",
            "Read File",
            "Update File",
            "Delete File",
            "Rename File",
            "Create Folder",
            "Delete Folder",
            "Create File in Folder"
        ]
    )

# ─────────────────────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────────────────────

st.title(action)

st.caption(f"Workspace: {BASE_DIR}")

# ─────────────────────────────────────────────────────────────
# LAYOUT
# ─────────────────────────────────────────────────────────────

col1, col2 = st.columns([3, 2])

# ─────────────────────────────────────────────────────────────
# FILE TREE
# ─────────────────────────────────────────────────────────────

with col2:

    st.subheader("🌳 Directory")

    st.markdown(
        f'<div class="file-tree">{get_file_tree()}</div>',
        unsafe_allow_html=True
    )

# ─────────────────────────────────────────────────────────────
# MAIN CONTENT
# ─────────────────────────────────────────────────────────────

with col1:

    all_files = [
        str(f.relative_to(BASE_DIR))
        for f in get_all_items()
        if f.is_file()
    ]

    all_dirs = [
        str(f.relative_to(BASE_DIR))
        for f in get_all_items()
        if f.is_dir()
    ]

    # ─────────────────────────────────────────
    # VIEW
    # ─────────────────────────────────────────

    if action == "View Files":

        success(f"Found {len(get_all_items())} items")

    # ─────────────────────────────────────────
    # CREATE FILE
    # ─────────────────────────────────────────

    elif action == "Create File":

        file_name = st.text_input("File Name")

        content = st.text_area("Content")

        if st.button("Create File"):

            try:

                path = safe_path(file_name)

                if path.exists():
                    error("File already exists!")

                else:
                    path.write_text(content, encoding="utf-8")

                    success("File created successfully!")

                    st.rerun()

            except Exception as e:
                error(str(e))

    # ─────────────────────────────────────────
    # READ FILE
    # ─────────────────────────────────────────

    elif action == "Read File":

        if not all_files:

            warn("No files found.")

        else:

            selected = st.selectbox("Select File", all_files)

            if st.button("Read File"):

                try:

                    path = safe_path(selected)

                    content = path.read_text(encoding="utf-8")

                    st.code(content)

                    st.download_button(
                        "Download File",
                        content,
                        file_name=path.name
                    )

                except UnicodeDecodeError:

                    error("Binary file cannot be displayed.")

                except Exception as e:

                    error(str(e))

    # ─────────────────────────────────────────
    # UPDATE FILE
    # ─────────────────────────────────────────

    elif action == "Update File":

        if not all_files:

            warn("No files found.")

        else:

            selected = st.selectbox("Select File", all_files)

            mode = st.radio(
                "Mode",
                ["Overwrite", "Append"]
            )

            content = st.text_area("New Content")

            if st.button("Update File"):

                try:

                    path = safe_path(selected)

                    if mode == "Overwrite":

                        path.write_text(content, encoding="utf-8")

                    else:

                        with open(path, "a", encoding="utf-8") as f:
                            f.write(content)

                    success("File updated!")

                    st.rerun()

                except Exception as e:

                    error(str(e))

    # ─────────────────────────────────────────
    # DELETE FILE
    # ─────────────────────────────────────────

    elif action == "Delete File":

        if not all_files:

            warn("No files found.")

        else:

            selected = st.selectbox("Select File", all_files)

            confirm = st.checkbox("I confirm deletion")

            if st.button("Delete File"):

                if not confirm:

                    warn("Please confirm deletion.")

                else:

                    try:

                        path = safe_path(selected)

                        path.unlink()

                        success("File deleted!")

                        st.rerun()

                    except Exception as e:

                        error(str(e))

    # ─────────────────────────────────────────
    # RENAME FILE
    # ─────────────────────────────────────────

    elif action == "Rename File":

        if not all_files:

            warn("No files found.")

        else:

            selected = st.selectbox("Select File", all_files)

            new_name = st.text_input("New Name")

            if st.button("Rename File"):

                try:

                    old_path = safe_path(selected)

                    new_path = old_path.parent / new_name

                    old_path.rename(new_path)

                    success("File renamed!")

                    st.rerun()

                except Exception as e:

                    error(str(e))

    # ─────────────────────────────────────────
    # CREATE FOLDER
    # ─────────────────────────────────────────

    elif action == "Create Folder":

        folder_name = st.text_input("Folder Name")

        if st.button("Create Folder"):

            try:

                path = safe_path(folder_name)

                path.mkdir(parents=True, exist_ok=True)

                success("Folder created!")

                st.rerun()

            except Exception as e:

                error(str(e))

    # ─────────────────────────────────────────
    # DELETE FOLDER
    # ─────────────────────────────────────────

    elif action == "Delete Folder":

        if not all_dirs:

            warn("No folders found.")

        else:

            selected = st.selectbox("Select Folder", all_dirs)

            confirm = st.checkbox("Delete permanently")

            if st.button("Delete Folder"):

                if not confirm:

                    warn("Please confirm deletion.")

                else:

                    try:

                        path = safe_path(selected)

                        shutil.rmtree(path)

                        success("Folder deleted!")

                        st.rerun()

                    except Exception as e:

                        error(str(e))

    # ─────────────────────────────────────────
    # CREATE FILE IN FOLDER
    # ─────────────────────────────────────────

    elif action == "Create File in Folder":

        if not all_dirs:

            warn("No folders found.")

        else:

            folder = st.selectbox("Select Folder", all_dirs)

            file_name = st.text_input("File Name")

            content = st.text_area("Content")

            if st.button("Create File"):

                try:

                    folder_path = safe_path(folder)

                    file_path = folder_path / file_name

                    if file_path.exists():

                        error("File already exists!")

                    else:

                        file_path.write_text(
                            content,
                            encoding="utf-8"
                        )

                        success("File created!")

                        st.rerun()

                except Exception as e:

                    error(str(e))