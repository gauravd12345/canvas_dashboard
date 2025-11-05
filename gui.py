import tkinter as tk
from tkinter import font as tkfont
from main import assignments  # your dict: {course_name: [assignments...]}

# --------------------------------------------------
# Main window
# --------------------------------------------------
root = tk.Tk()
root.title("Canvas Dashboard")
root.geometry("1200x700")
root.configure(bg="#0a0a0a")  # Dark background

# Modern fonts
try:
    heading_font = ("SF Pro Display", 24, "bold")
    subheading_font = ("SF Pro Display", 16, "bold")
    body_font = ("SF Pro Text", 13)
    small_font = ("SF Pro Text", 11)
except:
    heading_font = ("Helvetica Neue", 24, "bold")
    subheading_font = ("Helvetica Neue", 16, "bold")
    body_font = ("Helvetica Neue", 13)
    small_font = ("Helvetica Neue", 11)

# Color palette
BG_DARK = "#0a0a0a"
CARD_BG = "#1a1a1a"
CARD_HOVER = "#252525"
ACCENT = "#0a84ff"
ACCENT_HOVER = "#0077ed"
TEXT_PRIMARY = "#ffffff"
TEXT_SECONDARY = "#a0a0a0"
DIVIDER = "#2a2a2a"

# --------------------------------------------------
# Helper functions
# --------------------------------------------------
def clear_assignments():
    for w in right_frame.winfo_children():
        w.destroy()

def show_assignments(course_name):
    clear_assignments()
    
    # Header with gradient effect (simulated with frames)
    header_frame = tk.Frame(right_frame, bg=BG_DARK, height=120)
    header_frame.pack(fill="x", pady=(0, 20))
    header_frame.pack_propagate(False)
    
    title = tk.Label(
        header_frame,
        text=course_name,
        bg=BG_DARK,
        fg=TEXT_PRIMARY,
        font=heading_font,
        anchor="w"
    )
    title.pack(anchor="w", padx=40, pady=(30, 5))
    
    subtitle = tk.Label(
        header_frame,
        text=f"{len(assignments.get(course_name, []))} assignments",
        bg=BG_DARK,
        fg=TEXT_SECONDARY,
        font=body_font,
        anchor="w"
    )
    subtitle.pack(anchor="w", padx=40)
    
    # Scrollable content area
    canvas = tk.Canvas(right_frame, bg=BG_DARK, highlightthickness=0)
    scrollbar = tk.Scrollbar(right_frame, orient="vertical", command=canvas.yview)
    content_frame = tk.Frame(canvas, bg=BG_DARK)
    
    content_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    canvas.create_window((0, 0), window=content_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    
    items = assignments.get(course_name, [])
    if not items:
        empty_frame = tk.Frame(content_frame, bg=BG_DARK)
        empty_frame.pack(expand=True, pady=100)
        
        tk.Label(
            empty_frame,
            text="🎉",
            bg=BG_DARK,
            fg=TEXT_PRIMARY,
            font=("Helvetica Neue", 48)
        ).pack(pady=(0, 10))
        
        tk.Label(
            empty_frame,
            text="No assignments found",
            bg=BG_DARK,
            fg=TEXT_SECONDARY,
            font=subheading_font
        ).pack()
    else:
        for i, task in enumerate(items):
            # Modern card with rounded corners effect
            card_container = tk.Frame(content_frame, bg=BG_DARK)
            card_container.pack(fill="x", padx=40, pady=8)
            
            card = tk.Frame(card_container, bg=CARD_BG, bd=0, highlightthickness=1, 
                          highlightbackground=DIVIDER)
            card.pack(fill="x", ipady=20, ipadx=25)
            
            # Assignment number badge
            badge_frame = tk.Frame(card, bg=ACCENT, width=40, height=40)
            badge_frame.pack(side="left", padx=(0, 20))
            badge_frame.pack_propagate(False)
            
            badge_label = tk.Label(
                badge_frame,
                text=str(i + 1),
                bg=ACCENT,
                fg="#ffffff",
                font=("Helvetica Neue", 14, "bold")
            )
            badge_label.place(relx=0.5, rely=0.5, anchor="center")
            
            # Assignment text
            text_frame = tk.Frame(card, bg=CARD_BG)
            text_frame.pack(side="left", fill="both", expand=True)
            
            lbl = tk.Label(
                text_frame,
                text=task,
                bg=CARD_BG,
                fg=TEXT_PRIMARY,
                font=body_font,
                anchor="w",
                justify="left",
                wraplength=650
            )
            lbl.pack(fill="x")
            
            # Hover effect
            def on_card_hover(e, c=card):
                c.config(bg=CARD_HOVER)
                for child in c.winfo_children():
                    if isinstance(child, tk.Frame) and child != badge_frame:
                        child.config(bg=CARD_HOVER)
                    elif isinstance(child, tk.Label) and child.cget("bg") == CARD_BG:
                        child.config(bg=CARD_HOVER)
            
            def on_card_leave(e, c=card):
                c.config(bg=CARD_BG)
                for child in c.winfo_children():
                    if isinstance(child, tk.Frame) and child != badge_frame:
                        child.config(bg=CARD_BG)
                    elif isinstance(child, tk.Label) and child.cget("bg") == CARD_HOVER:
                        child.config(bg=CARD_BG)
            
            card.bind("<Enter>", on_card_hover)
            card.bind("<Leave>", on_card_leave)
            lbl.bind("<Enter>", on_card_hover)
            lbl.bind("<Leave>", on_card_leave)

# --------------------------------------------------
# Left Sidebar
# --------------------------------------------------
sidebar = tk.Frame(root, bg=CARD_BG, width=380, bd=0, relief="flat")
sidebar.pack(side="left", fill="y")

# Header
header = tk.Frame(sidebar, bg=CARD_BG)
header.pack(fill="x", pady=(30, 20))

tk.Label(
    header,
    text="📚 Courses",
    bg=CARD_BG,
    fg=TEXT_PRIMARY,
    font=heading_font,
    anchor="w"
).pack(anchor="w", padx=30)

tk.Label(
    header,
    text="Select a course to view details",
    bg=CARD_BG,
    fg=TEXT_SECONDARY,
    font=small_font,
    anchor="w"
).pack(anchor="w", padx=30, pady=(5, 0))

# Divider
tk.Frame(sidebar, bg=DIVIDER, height=1).pack(fill="x", padx=30, pady=20)

# Scrollable course area
course_canvas = tk.Canvas(sidebar, bg=CARD_BG, highlightthickness=0)
scrollbar = tk.Scrollbar(sidebar, orient="vertical", command=course_canvas.yview, 
                        bg=CARD_BG, troughcolor=CARD_BG, activebackground=ACCENT)
scrollable_frame = tk.Frame(course_canvas, bg=CARD_BG)

scrollable_frame.bind(
    "<Configure>",
    lambda e: course_canvas.configure(scrollregion=course_canvas.bbox("all"))
)
course_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
course_canvas.configure(yscrollcommand=scrollbar.set)
course_canvas.pack(side="left", fill="both", expand=True, padx=(0, 5))
scrollbar.pack(side="right", fill="y")

# Course cards with modern design
selected_course = [None]

def on_course_click(course_name, card):
    if selected_course[0]:
        selected_course[0].config(bg=CARD_BG, highlightbackground=DIVIDER)
        for child in selected_course[0].winfo_children():
            if isinstance(child, tk.Label):
                child.config(bg=CARD_BG, fg=TEXT_PRIMARY)
    
    card.config(bg=ACCENT, highlightbackground=ACCENT)
    for child in card.winfo_children():
        if isinstance(child, tk.Label):
            child.config(bg=ACCENT, fg="#ffffff")
    
    selected_course[0] = card
    show_assignments(course_name)

def on_course_hover(e, card):
    if card != selected_course[0]:
        card.config(highlightbackground=ACCENT)

def on_course_leave(e, card):
    if card != selected_course[0]:
        card.config(highlightbackground=DIVIDER)

for name in assignments.keys():
    card = tk.Frame(scrollable_frame, bg=CARD_BG, bd=0, 
                   highlightthickness=2, highlightbackground=DIVIDER)
    card.pack(fill="x", padx=25, pady=6, ipadx=20, ipady=15)
    
    lbl = tk.Label(
        card,
        text=name,
        bg=CARD_BG,
        fg=TEXT_PRIMARY,
        font=subheading_font,
        justify="left",
        wraplength=280,
        cursor="hand2",
        anchor="w"
    )
    lbl.pack(anchor="w", fill="x")
    
    # Assignment count
    count = len(assignments.get(name, []))
    count_lbl = tk.Label(
        card,
        text=f"{count} assignment{'s' if count != 1 else ''}",
        bg=CARD_BG,
        fg=TEXT_SECONDARY,
        font=small_font,
        justify="left",
        anchor="w"
    )
    count_lbl.pack(anchor="w", pady=(5, 0))
    
    card.bind("<Button-1>", lambda e, c=name, cd=card: on_course_click(c, cd))
    card.bind("<Enter>", lambda e, cd=card: on_course_hover(e, cd))
    card.bind("<Leave>", lambda e, cd=card: on_course_leave(e, cd))
    lbl.bind("<Button-1>", lambda e, c=name, cd=card: on_course_click(c, cd))
    count_lbl.bind("<Button-1>", lambda e, c=name, cd=card: on_course_click(c, cd))

# --------------------------------------------------
# Right Content Area
# --------------------------------------------------
right_frame = tk.Frame(root, bg=BG_DARK, bd=0, relief="flat")
right_frame.pack(side="right", fill="both", expand=True)

# Default state with modern empty state
empty_state = tk.Frame(right_frame, bg=BG_DARK)
empty_state.pack(expand=True)

tk.Label(
    empty_state,
    text="👈",
    bg=BG_DARK,
    fg=TEXT_PRIMARY,
    font=("Helvetica Neue", 64)
).pack(pady=(0, 20))

tk.Label(
    empty_state,
    text="Select a course to get started",
    bg=BG_DARK,
    fg=TEXT_PRIMARY,
    font=heading_font
).pack()

tk.Label(
    empty_state,
    text="Choose from your courses on the left",
    bg=BG_DARK,
    fg=TEXT_SECONDARY,
    font=body_font
).pack(pady=(10, 0))

# --------------------------------------------------
root.mainloop()