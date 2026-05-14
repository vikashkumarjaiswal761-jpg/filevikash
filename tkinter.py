import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from pathlib import Path
import os
import shutil


# ── Colour palette ─────────────────────────────────────────────────────────────
BG        = "#0f0f11"
SURFACE   = "#18181c"
SURFACE2  = "#1e1e25"
BORDER    = "#2a2a32"
ACCENT    = "#7c6af7"
ACCENT_H  = "#9b8df9"
ACCENT2   = "#f7c26a"
TEXT      = "#e8e8f0"
MUTED     = "#888898"
SUCCESS   = "#4ade80"
DANGER    = "#f87171"


# ── Helper ─────────────────────────────────────────────────────────────────────

def get_all_files():
    return [str(f) for f in Path('.').rglob('*') if f.is_file()]

def get_all_dirs():
    return [str(d) for d in Path('.').rglob('*') if d.is_dir()]

def get_tree_lines():
    items = sorted(Path('.').rglob('*'))
    lines = []
    for item in items:
        depth  = len(item.parts) - 1
        indent = "  " * depth
        icon   = "📁" if item.is_dir() else "📄"
        lines.append(f"{indent}{icon} {item}")
    return lines or ["(empty)"]


# ── Main App ───────────────────────────────────────────────────────────────────

class FileManagerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🗂️  CRUD File Manager")
        self.geometry("1100x700")
        self.minsize(900, 600)
        self.configure(bg=BG)
        self._apply_styles()
        self._build_ui()
        self.current_panel = None
        self._show_panel("view")

    # ── ttk styles ──────────────────────────────────────────────────────────
    def _apply_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure(".",
            background=BG, foreground=TEXT,
            font=("Consolas", 11),
            troughcolor=SURFACE, borderwidth=0)

        style.configure("Sidebar.TFrame",  background=SURFACE)
        style.configure("Main.TFrame",     background=BG)
        style.configure("Card.TFrame",     background=SURFACE2)
        style.configure("TLabel",          background=BG,      foreground=TEXT, font=("Segoe UI", 11))
        style.configure("Muted.TLabel",    background=SURFACE, foreground=MUTED, font=("Consolas", 10))
        style.configure("Title.TLabel",    background=BG,      foreground=TEXT, font=("Segoe UI", 16, "bold"))
        style.configure("Heading.TLabel",  background=SURFACE2, foreground=ACCENT2, font=("Segoe UI", 12, "bold"))

        # Accent button
        style.configure("Accent.TButton",
            background=ACCENT, foreground="#ffffff",
            font=("Segoe UI", 11, "bold"),
            relief="flat", padding=(16, 8))
        style.map("Accent.TButton",
            background=[("active", ACCENT_H), ("pressed", ACCENT)],
            foreground=[("active", "#ffffff")])

        # Danger button
        style.configure("Danger.TButton",
            background=DANGER, foreground="#ffffff",
            font=("Segoe UI", 11, "bold"),
            relief="flat", padding=(16, 8))
        style.map("Danger.TButton",
            background=[("active", "#f87171"), ("pressed", "#ef4444")])

        # Sidebar nav buttons
        style.configure("Nav.TButton",
            background=SURFACE, foreground=TEXT,
            font=("Segoe UI", 10),
            relief="flat", padding=(12, 9), anchor="w")
        style.map("Nav.TButton",
            background=[("active", BORDER), ("pressed", ACCENT)],
            foreground=[("active", TEXT)])

        style.configure("NavActive.TButton",
            background=ACCENT, foreground="#ffffff",
            font=("Segoe UI", 10, "bold"),
            relief="flat", padding=(12, 9), anchor="w")

        # Entry / Combobox
        style.configure("TEntry",
            fieldbackground=SURFACE, foreground=TEXT,
            insertcolor=TEXT, borderwidth=1, relief="flat", padding=6)
        style.configure("TCombobox",
            fieldbackground=SURFACE, foreground=TEXT,
            selectbackground=ACCENT, selectforeground="#fff")
        style.map("TCombobox", fieldbackground=[("readonly", SURFACE)])

        # Scrollbar
        style.configure("TScrollbar",
            background=BORDER, troughcolor=SURFACE, relief="flat", width=8)

    # ── Layout ───────────────────────────────────────────────────────────────
    def _build_ui(self):
        # ── Sidebar ──────────────────────────────────────────────────────────
        self.sidebar = ttk.Frame(self, style="Sidebar.TFrame", width=230)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Brand
        brand = tk.Label(self.sidebar,
            text="🗂️  File Manager",
            bg=SURFACE, fg=TEXT,
            font=("Segoe UI", 14, "bold"),
            pady=20)
        brand.pack(fill="x", padx=12)

        sep = tk.Frame(self.sidebar, bg=BORDER, height=1)
        sep.pack(fill="x", padx=12, pady=(0, 12))

        # Nav items: (label, panel_id)
        self.nav_buttons = {}
        nav_items = [
            ("📋  View All",              "view"),
            ("📝  Create File",           "create_file"),
            ("📖  Read File",             "read_file"),
            ("✏️   Update File",           "update_file"),
            ("🗑️   Delete File",           "delete_file"),
            ("🔄  Rename File",           "rename_file"),
            ("📁  Create Folder",         "create_folder"),
            ("💣  Delete Folder",         "delete_folder"),
            ("📂  Create File in Folder", "file_in_folder"),
        ]
        for label, pid in nav_items:
            btn = tk.Button(
                self.sidebar, text=label,
                bg=SURFACE, fg=TEXT,
                font=("Segoe UI", 10),
                relief="flat", anchor="w",
                padx=14, pady=9,
                cursor="hand2",
                activebackground=BORDER, activeforeground=TEXT,
                command=lambda p=pid: self._show_panel(p)
            )
            btn.pack(fill="x")
            self.nav_buttons[pid] = btn

        sep2 = tk.Frame(self.sidebar, bg=BORDER, height=1)
        sep2.pack(fill="x", padx=12, pady=12)

        tk.Label(self.sidebar,
            text="Working dir:\n" + str(Path('.').resolve()),
            bg=SURFACE, fg=MUTED,
            font=("Consolas", 8),
            wraplength=200, justify="left"
        ).pack(padx=14, fill="x")

        # ── Right area ───────────────────────────────────────────────────────
        right = tk.Frame(self, bg=BG)
        right.pack(side="left", fill="both", expand=True)

        # Title bar
        self.title_label = tk.Label(right,
            text="", bg=BG, fg=TEXT,
            font=("Segoe UI", 16, "bold"),
            pady=16, padx=24, anchor="w")
        self.title_label.pack(fill="x")

        sep3 = tk.Frame(right, bg=BORDER, height=1)
        sep3.pack(fill="x", padx=24)

        # Content + tree pane
        content_area = tk.Frame(right, bg=BG)
        content_area.pack(fill="both", expand=True, padx=24, pady=16)

        # Left: form panel (takes most space)
        self.form_frame = tk.Frame(content_area, bg=BG)
        self.form_frame.pack(side="left", fill="both", expand=True, padx=(0, 16))

        # Right: file tree
        tree_card = tk.Frame(content_area, bg=SURFACE2, bd=0)
        tree_card.pack(side="right", fill="y", ipadx=12, ipady=8)

        tk.Label(tree_card, text="🌳 Directory Tree",
            bg=SURFACE2, fg=ACCENT2,
            font=("Segoe UI", 11, "bold"),
            pady=8, padx=12).pack(anchor="w")

        self.tree_text = scrolledtext.ScrolledText(
            tree_card,
            width=30, height=28,
            bg=SURFACE, fg=MUTED,
            font=("Consolas", 9),
            relief="flat", bd=0,
            insertbackground=TEXT,
            state="disabled")
        self.tree_text.pack(fill="both", expand=True, padx=8, pady=(0, 8))

        self._refresh_tree()

    # ── Tree refresh ──────────────────────────────────────────────────────────
    def _refresh_tree(self):
        self.tree_text.config(state="normal")
        self.tree_text.delete("1.0", "end")
        for line in get_tree_lines():
            color = ACCENT2 if "📁" in line else TEXT
            self.tree_text.insert("end", line + "\n")
        self.tree_text.config(state="disabled")

    # ── Nav highlight ─────────────────────────────────────────────────────────
    def _highlight_nav(self, active_pid):
        for pid, btn in self.nav_buttons.items():
            if pid == active_pid:
                btn.config(bg=ACCENT, fg="#ffffff", font=("Segoe UI", 10, "bold"))
            else:
                btn.config(bg=SURFACE, fg=TEXT, font=("Segoe UI", 10))

    # ── Clear form ────────────────────────────────────────────────────────────
    def _clear_form(self):
        for w in self.form_frame.winfo_children():
            w.destroy()

    # ── Status display ────────────────────────────────────────────────────────
    def _show_status(self, msg, kind="success"):
        color = SUCCESS if kind == "success" else (DANGER if kind == "error" else ACCENT2)
        icon  = "✅" if kind == "success" else ("❌" if kind == "error" else "⚠️")
        lbl = tk.Label(self.form_frame,
            text=f"{icon}  {msg}",
            bg=BG, fg=color,
            font=("Segoe UI", 11),
            pady=8)
        lbl.pack(anchor="w", pady=(8, 0))

    # ── Reusable widgets ──────────────────────────────────────────────────────
    def _label(self, text, parent=None):
        parent = parent or self.form_frame
        tk.Label(parent, text=text,
            bg=BG, fg=MUTED,
            font=("Segoe UI", 10)).pack(anchor="w", pady=(10, 2))

    def _entry(self, parent=None):
        parent = parent or self.form_frame
        e = tk.Entry(parent,
            bg=SURFACE, fg=TEXT, insertbackground=TEXT,
            relief="flat", font=("Consolas", 11),
            highlightthickness=1,
            highlightbackground=BORDER,
            highlightcolor=ACCENT)
        e.pack(fill="x", ipady=6)
        return e

    def _text_area(self, parent=None, height=6):
        parent = parent or self.form_frame
        t = scrolledtext.ScrolledText(parent,
            bg=SURFACE, fg=TEXT, insertbackground=TEXT,
            relief="flat", font=("Consolas", 11),
            highlightthickness=1,
            highlightbackground=BORDER,
            highlightcolor=ACCENT,
            height=height)
        t.pack(fill="x", pady=(0, 4))
        return t

    def _combo(self, values, parent=None):
        parent = parent or self.form_frame
        v = tk.StringVar()
        c = ttk.Combobox(parent, textvariable=v, values=values,
            state="readonly", font=("Consolas", 11))
        c.pack(fill="x", ipady=4)
        if values:
            c.current(0)
        return c

    def _btn(self, text, cmd, kind="accent", parent=None):
        parent = parent or self.form_frame
        bg  = ACCENT  if kind == "accent"  else DANGER
        abg = ACCENT_H if kind == "accent" else "#ef4444"
        b = tk.Button(parent, text=text,
            bg=bg, fg="#ffffff",
            font=("Segoe UI", 11, "bold"),
            relief="flat", cursor="hand2",
            padx=20, pady=8,
            activebackground=abg, activeforeground="#fff",
            command=cmd)
        b.pack(anchor="w", pady=(14, 0))
        return b

    # ═══════════════════════════════════════════════════════════════════════════
    # Panel dispatcher
    # ═══════════════════════════════════════════════════════════════════════════
    def _show_panel(self, pid):
        self._clear_form()
        self._highlight_nav(pid)
        self._refresh_tree()
        panels = {
            "view":          ("📋  View All",               self._panel_view),
            "create_file":   ("📝  Create File",            self._panel_create_file),
            "read_file":     ("📖  Read File",              self._panel_read_file),
            "update_file":   ("✏️   Update File",            self._panel_update_file),
            "delete_file":   ("🗑️   Delete File",            self._panel_delete_file),
            "rename_file":   ("🔄  Rename File",            self._panel_rename_file),
            "create_folder": ("📁  Create Folder",          self._panel_create_folder),
            "delete_folder": ("💣  Delete Folder",          self._panel_delete_folder),
            "file_in_folder":("📂  Create File in Folder",  self._panel_file_in_folder),
        }
        title, fn = panels[pid]
        self.title_label.config(text=title)
        fn()

    # ── Panels ────────────────────────────────────────────────────────────────

    def _panel_view(self):
        lines = get_tree_lines()
        tk.Label(self.form_frame,
            text=f"Found {len(lines)} item(s) in current directory.",
            bg=BG, fg=SUCCESS, font=("Segoe UI", 11)).pack(anchor="w", pady=(8, 16))
        box = scrolledtext.ScrolledText(self.form_frame,
            bg=SURFACE, fg=TEXT, font=("Consolas", 10),
            relief="flat", height=20,
            highlightthickness=1, highlightbackground=BORDER)
        box.pack(fill="both", expand=True)
        for ln in lines:
            box.insert("end", ln + "\n")
        box.config(state="disabled")

    def _panel_create_file(self):
        self._label("File name (e.g. notes.txt)")
        e_name = self._entry()
        self._label("File content")
        e_content = self._text_area(height=8)

        def do_create():
            name = e_name.get().strip()
            if not name:
                self._show_status("Please enter a file name.", "warn")
                return
            p = Path(name)
            if p.exists():
                self._show_status("File already exists!", "error")
                return
            try:
                p.write_text(e_content.get("1.0", "end-1c"))
                self._show_status("File created successfully!")
                self._refresh_tree()
            except Exception as ex:
                self._show_status(str(ex), "error")

        self._btn("Create File", do_create)

    def _panel_read_file(self):
        files = get_all_files()
        if not files:
            self._show_status("No files found.", "warn"); return
        self._label("Select a file")
        combo = self._combo(files)
        output = scrolledtext.ScrolledText(self.form_frame,
            bg=SURFACE, fg=TEXT, font=("Consolas", 10),
            relief="flat", height=14,
            highlightthickness=1, highlightbackground=BORDER)
        output.pack(fill="both", expand=True, pady=(12, 0))
        output.config(state="disabled")

        def do_read():
            p = Path(combo.get())
            if p.exists() and p.is_file():
                try:
                    content = p.read_text()
                    output.config(state="normal")
                    output.delete("1.0", "end")
                    output.insert("end", content)
                    output.config(state="disabled")
                except Exception as ex:
                    self._show_status(str(ex), "error")
            else:
                self._show_status("File not found!", "error")

        self._btn("Read File", do_read)

    def _panel_update_file(self):
        files = get_all_files()
        if not files:
            self._show_status("No files found.", "warn"); return
        self._label("Select a file")
        combo = self._combo(files)
        self._label("Update mode")
        mode_var = tk.StringVar(value="overwrite")
        row = tk.Frame(self.form_frame, bg=BG)
        row.pack(anchor="w", pady=(2, 6))
        for text, val in [("Overwrite", "overwrite"), ("Append", "append")]:
            tk.Radiobutton(row, text=text, variable=mode_var, value=val,
                bg=BG, fg=TEXT, selectcolor=ACCENT,
                activebackground=BG, activeforeground=TEXT,
                font=("Segoe UI", 10)).pack(side="left", padx=(0, 12))
        self._label("Content")
        e_content = self._text_area(height=8)

        def do_update():
            p = Path(combo.get())
            if not p.exists():
                self._show_status("File does not exist!", "error"); return
            try:
                txt = e_content.get("1.0", "end-1c")
                if mode_var.get() == "overwrite":
                    p.write_text(txt)
                    self._show_status("File updated successfully!")
                else:
                    with open(p, 'a') as f:
                        f.write(txt)
                    self._show_status("Content appended successfully!")
                self._refresh_tree()
            except Exception as ex:
                self._show_status(str(ex), "error")

        self._btn("Update File", do_update)

    def _panel_delete_file(self):
        files = get_all_files()
        if not files:
            self._show_status("No files found.", "warn"); return
        self._label("Select a file to delete")
        combo = self._combo(files)
        tk.Label(self.form_frame,
            text="⚠️  This action is permanent.",
            bg=BG, fg=ACCENT2,
            font=("Segoe UI", 10)).pack(anchor="w", pady=(8, 0))

        def do_delete():
            fname = combo.get()
            if not messagebox.askyesno("Confirm Delete", f"Delete '{fname}'? This cannot be undone."):
                return
            p = Path(fname)
            if p.exists() and p.is_file():
                try:
                    os.remove(p)
                    self._show_status("File deleted successfully!")
                    self._refresh_tree()
                    self._show_panel("delete_file")
                except Exception as ex:
                    self._show_status(str(ex), "error")
            else:
                self._show_status("File not found!", "error")

        self._btn("Delete File", do_delete, kind="danger")

    def _panel_rename_file(self):
        files = get_all_files()
        if not files:
            self._show_status("No files found.", "warn"); return
        self._label("Select a file to rename")
        combo = self._combo(files)
        self._label("New file name")
        e_new = self._entry()

        def do_rename():
            new_name = e_new.get().strip()
            if not new_name:
                self._show_status("Please enter a new name.", "warn"); return
            p = Path(combo.get())
            if p.exists():
                try:
                    p.rename(new_name)
                    self._show_status("File renamed successfully!")
                    self._refresh_tree()
                    self._show_panel("rename_file")
                except Exception as ex:
                    self._show_status(str(ex), "error")
            else:
                self._show_status("File not found!", "error")

        self._btn("Rename File", do_rename)

    def _panel_create_folder(self):
        self._label("Folder name")
        e_name = self._entry()

        def do_create():
            name = e_name.get().strip()
            if not name:
                self._show_status("Please enter a folder name.", "warn"); return
            p = Path(name)
            if p.exists():
                self._show_status("Folder already exists!", "error"); return
            try:
                p.mkdir(parents=True)
                self._show_status("Folder created successfully!")
                self._refresh_tree()
            except Exception as ex:
                self._show_status(str(ex), "error")

        self._btn("Create Folder", do_create)

    def _panel_delete_folder(self):
        dirs = get_all_dirs()
        if not dirs:
            self._show_status("No folders found.", "warn"); return
        self._label("Select a folder to delete")
        combo = self._combo(dirs)
        tk.Label(self.form_frame,
            text="⚠️  This will delete the folder and ALL its contents!",
            bg=BG, fg=DANGER,
            font=("Segoe UI", 10)).pack(anchor="w", pady=(8, 0))

        def do_delete():
            dname = combo.get()
            if not messagebox.askyesno("Confirm Delete", f"Delete folder '{dname}' and all its contents?"):
                return
            p = Path(dname)
            if p.exists() and p.is_dir():
                try:
                    shutil.rmtree(p)
                    self._show_status("Folder deleted successfully!")
                    self._refresh_tree()
                    self._show_panel("delete_folder")
                except Exception as ex:
                    self._show_status(str(ex), "error")
            else:
                self._show_status("Folder not found!", "error")

        self._btn("Delete Folder", do_delete, kind="danger")

    def _panel_file_in_folder(self):
        dirs = get_all_dirs()
        if not dirs:
            self._show_status("No folders found. Create a folder first.", "warn"); return
        self._label("Select target folder")
        combo = self._combo(dirs)
        self._label("File name")
        e_name = self._entry()
        self._label("File content")
        e_content = self._text_area(height=7)

        def do_create():
            fname = e_name.get().strip()
            if not fname:
                self._show_status("Please enter a file name.", "warn"); return
            folder_path = Path(combo.get())
            if folder_path.exists() and folder_path.is_dir():
                file_path = folder_path / fname
                if file_path.exists():
                    self._show_status("File already exists in this folder!", "error"); return
                try:
                    file_path.write_text(e_content.get("1.0", "end-1c"))
                    self._show_status(f"File created inside '{combo.get()}'!")
                    self._refresh_tree()
                except Exception as ex:
                    self._show_status(str(ex), "error")
            else:
                self._show_status("Folder not found!", "error")

        self._btn("Create File in Folder", do_create)


# ── Entry point ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = FileManagerApp()
    app.mainloop()