"""
========================================================
  SnapGram — Snapchat + Instagram combined in Python
  Built with tkinter (comes built-in with Python)
  Easy to understand, fully commented
========================================================

FEATURES:
  📸 Post photos (with emoji art placeholders)
  ❤️  Like posts
  💬  Comment on posts
  👻  Stories (disappear after viewing — Snapchat style)
  🔍  Search users
  👤  User profiles
  📲  Follow / Unfollow users
  🔔  Notifications

HOW TO RUN:
  python social_app.py

NO extra libraries needed — only Python's built-in tkinter!
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import random
import datetime

# ──────────────────────────────────────────────────────────────
#  DATA STORAGE  (like a mini-database, stored in memory)
# ──────────────────────────────────────────────────────────────

# The logged-in user
CURRENT_USER = "you"

# All users in the app
USERS = {
    "you":      {"name": "You",           "bio": "Living my best life ✨", "followers": 120, "following": 85,  "avatar": "😎"},
    "alex":     {"name": "Alex Carter",   "bio": "Photographer 📷",        "followers": 843, "following": 210, "avatar": "🧑"},
    "priya":    {"name": "Priya Sharma",  "bio": "Food lover 🍕",          "followers": 512, "following": 300, "avatar": "👩"},
    "jake":     {"name": "Jake Miles",    "bio": "Gym rat 💪",             "followers": 230, "following": 190, "avatar": "🧔"},
    "sara":     {"name": "Sara Lee",      "bio": "Travel addict ✈️",       "followers": 990, "following": 450, "avatar": "👩‍🦱"},
}

# Who the current user follows
FOLLOWING = {"alex", "priya"}

# Posts feed  (Instagram-style — permanent posts)
POSTS = [
    {
        "id": 1,
        "user": "alex",
        "image": "🌅",           # emoji art as placeholder for real image
        "caption": "Golden hour hits different 🌇",
        "likes": 42,
        "liked_by_me": False,
        "comments": ["Beautiful!", "Love this 😍"],
        "time": "2 hours ago",
    },
    {
        "id": 2,
        "user": "priya",
        "image": "🍕",
        "caption": "Homemade pizza night! Recipe in bio 👩‍🍳",
        "likes": 87,
        "liked_by_me": False,
        "comments": ["Looks so good!", "Send me some 😂"],
        "time": "4 hours ago",
    },
    {
        "id": 3,
        "user": "jake",
        "image": "🏋️",
        "caption": "New PR today — 100kg bench press! 💪🔥",
        "likes": 55,
        "liked_by_me": True,
        "comments": ["Beast mode!", "Insane bro 🔥"],
        "time": "6 hours ago",
    },
    {
        "id": 4,
        "user": "sara",
        "image": "🗼",
        "caption": "Paris was a dream. Can't wait to go back 🥐",
        "likes": 201,
        "liked_by_me": False,
        "comments": ["So jealous!", "Paris is magical 🌹"],
        "time": "1 day ago",
    },
    {
        "id": 5,
        "user": "you",
        "image": "🎮",
        "caption": "Late night gaming session. No regrets 👾",
        "likes": 18,
        "liked_by_me": False,
        "comments": ["Same bro 😂", "What game?"],
        "time": "2 days ago",
    },
]

# Stories  (Snapchat-style — marked as viewed once opened)
STORIES = [
    {"user": "alex",  "content": "🏖️ Beach day!",        "viewed": False},
    {"user": "priya", "content": "☕ Morning coffee",      "viewed": False},
    {"user": "jake",  "content": "🏃 Morning run!",       "viewed": False},
    {"user": "sara",  "content": "🎨 Art museum visit",   "viewed": False},
    {"user": "you",   "content": "🌙 Can't sleep lol",    "viewed": False},
]

# Notifications
NOTIFICATIONS = [
    "❤️  alex liked your post",
    "💬  priya commented: 'Nice!'",
    "👤  jake started following you",
    "🔔  sara mentioned you in a story",
]

# ──────────────────────────────────────────────────────────────
#  COLOR THEME
# ──────────────────────────────────────────────────────────────
COLORS = {
    "bg":          "#0a0a0a",   # near-black background
    "card":        "#1a1a1a",   # dark card background
    "card2":       "#222222",   # slightly lighter card
    "accent":      "#ff4d8d",   # hot pink (Instagram-ish)
    "accent2":     "#fffc00",   # snapchat yellow
    "text":        "#ffffff",   # white text
    "text_dim":    "#888888",   # grey text
    "border":      "#333333",   # subtle border
    "green":       "#00e676",   # online/success
    "blue":        "#448aff",   # links/buttons
    "story_ring":  "#ff4d8d",   # story ring color
}

FONTS = {
    "title":    ("Helvetica", 20, "bold"),
    "heading":  ("Helvetica", 14, "bold"),
    "body":     ("Helvetica", 11),
    "small":    ("Helvetica", 9),
    "emoji":    ("Helvetica", 40),
    "nav":      ("Helvetica", 10, "bold"),
}


# ──────────────────────────────────────────────────────────────
#  MAIN APP CLASS
# ──────────────────────────────────────────────────────────────

class SnapGramApp:
    """
    The main application class.
    Think of this as the 'brain' that holds everything together.
    """

    def __init__(self, root):
        self.root = root
        self.root.title("SnapGram 📸")
        self.root.geometry("420x780")
        self.root.configure(bg=COLORS["bg"])
        self.root.resizable(False, False)

        # Track which page is currently showing
        self.current_page = "feed"

        # Build the app layout
        self.build_header()
        self.build_main_area()
        self.build_nav_bar()

        # Show the feed page first
        self.show_feed()

    # ── LAYOUT BUILDERS ────────────────────────────────────────

    def build_header(self):
        """Top bar with app name and notification bell."""
        header = tk.Frame(self.root, bg=COLORS["bg"], pady=8)
        header.pack(fill="x", padx=15)

        # App logo / name
        tk.Label(header, text="SnapGram", font=("Helvetica", 22, "bold"),
                 fg=COLORS["accent"], bg=COLORS["bg"]).pack(side="left")

        # Notification button (top right)
        notif_btn = tk.Button(header, text="🔔", font=("Helvetica", 16),
                              bg=COLORS["bg"], fg=COLORS["text"],
                              bd=0, cursor="hand2",
                              command=self.show_notifications)
        notif_btn.pack(side="right")

        # Search button
        search_btn = tk.Button(header, text="🔍", font=("Helvetica", 16),
                               bg=COLORS["bg"], fg=COLORS["text"],
                               bd=0, cursor="hand2",
                               command=self.show_search)
        search_btn.pack(side="right", padx=8)

        # Separator line
        tk.Frame(self.root, bg=COLORS["border"], height=1).pack(fill="x")

    def build_main_area(self):
        """Scrollable main content area in the middle."""
        # Container frame
        container = tk.Frame(self.root, bg=COLORS["bg"])
        container.pack(fill="both", expand=True)

        # Canvas allows scrolling
        self.canvas = tk.Canvas(container, bg=COLORS["bg"],
                                highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical",
                                  command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        # Inner frame that holds all the page content
        self.page_frame = tk.Frame(self.canvas, bg=COLORS["bg"])
        self.canvas_window = self.canvas.create_window(
            (0, 0), window=self.page_frame, anchor="nw"
        )

        # Update scroll region when content changes
        self.page_frame.bind("<Configure>", self._on_frame_configure)
        self.canvas.bind("<Configure>", self._on_canvas_configure)

        # Enable mouse wheel scrolling
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

    def _on_frame_configure(self, event):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def build_nav_bar(self):
        """Bottom navigation bar — like Instagram's tab bar."""
        tk.Frame(self.root, bg=COLORS["border"], height=1).pack(fill="x")

        nav = tk.Frame(self.root, bg=COLORS["card"], pady=6)
        nav.pack(fill="x")

        # Nav buttons: (label, emoji, page_name)
        nav_items = [
            ("Feed",    "🏠", "feed"),
            ("Stories", "👻", "stories"),
            ("Post",    "➕", "new_post"),
            ("Profile", "👤", "profile"),
        ]

        for label, emoji, page in nav_items:
            btn_frame = tk.Frame(nav, bg=COLORS["card"])
            btn_frame.pack(side="left", expand=True)

            btn = tk.Button(btn_frame,
                            text=f"{emoji}\n{label}",
                            font=FONTS["nav"],
                            bg=COLORS["card"], fg=COLORS["text"],
                            bd=0, cursor="hand2",
                            activebackground=COLORS["card"],
                            activeforeground=COLORS["accent"],
                            command=lambda p=page: self.navigate(p))
            btn.pack()

    # ── NAVIGATION ─────────────────────────────────────────────

    def navigate(self, page):
        """Switch between pages."""
        self.current_page = page
        self.canvas.yview_moveto(0)  # scroll back to top

        # Clear current content
        for widget in self.page_frame.winfo_children():
            widget.destroy()

        # Show the right page
        if page == "feed":
            self.show_feed()
        elif page == "stories":
            self.show_stories()
        elif page == "new_post":
            self.show_new_post()
        elif page == "profile":
            self.show_profile(CURRENT_USER)

    def clear_page(self):
        """Remove all widgets from the current page."""
        for widget in self.page_frame.winfo_children():
            widget.destroy()
        self.canvas.yview_moveto(0)

    # ──────────────────────────────────────────────────────────
    #  PAGE: FEED  (Instagram-style scrollable posts)
    # ──────────────────────────────────────────────────────────

    def show_feed(self):
        """Show the main photo feed."""
        self.clear_page()

        # Stories row at the top
        self.build_stories_row()

        # Separator
        tk.Frame(self.page_frame, bg=COLORS["border"],
                 height=1).pack(fill="x", pady=4)

        # Show each post
        for post in POSTS:
            self.build_post_card(post)

    def build_stories_row(self):
        """Horizontal row of story bubbles (like Instagram stories)."""
        stories_frame = tk.Frame(self.page_frame, bg=COLORS["bg"])
        stories_frame.pack(fill="x", padx=10, pady=8)

        tk.Label(stories_frame, text="Stories",
                 font=FONTS["heading"], fg=COLORS["text"],
                 bg=COLORS["bg"]).pack(anchor="w")

        # Horizontal scrollable area for stories
        row = tk.Frame(stories_frame, bg=COLORS["bg"])
        row.pack(fill="x", pady=5)

        for story in STORIES:
            user_info = USERS[story["user"]]
            viewed = story["viewed"]

            # Story bubble frame
            bubble = tk.Frame(row, bg=COLORS["bg"])
            bubble.pack(side="left", padx=6)

            # Ring color: pink if not viewed, grey if viewed
            ring_color = COLORS["text_dim"] if viewed else COLORS["accent"]

            # Avatar circle (simulated with colored frame)
            ring = tk.Frame(bubble, bg=ring_color,
                            width=58, height=58)
            ring.pack()
            ring.pack_propagate(False)

            avatar_frame = tk.Frame(ring, bg=COLORS["bg"],
                                    width=52, height=52)
            avatar_frame.place(relx=0.5, rely=0.5, anchor="center")
            avatar_frame.pack_propagate(False)

            # Avatar emoji
            avatar_btn = tk.Button(avatar_frame,
                                   text=user_info["avatar"],
                                   font=("Helvetica", 22),
                                   bg=COLORS["card"], bd=0,
                                   cursor="hand2",
                                   command=lambda s=story: self.view_story(s))
            avatar_btn.place(relx=0.5, rely=0.5, anchor="center")

            # Username label
            name = story["user"] if story["user"] != CURRENT_USER else "Your Story"
            tk.Label(bubble, text=name[:8],
                     font=FONTS["small"], fg=COLORS["text"],
                     bg=COLORS["bg"]).pack()

    def build_post_card(self, post):
        """Build one Instagram-style post card."""
        user = USERS[post["user"]]

        # Card container
        card = tk.Frame(self.page_frame, bg=COLORS["card"],
                        pady=0)
        card.pack(fill="x", pady=6, padx=8)

        # ── Post Header (avatar + username + follow button) ──
        header = tk.Frame(card, bg=COLORS["card"], pady=8, padx=10)
        header.pack(fill="x")

        # Avatar
        tk.Label(header, text=user["avatar"],
                 font=("Helvetica", 24),
                 bg=COLORS["card"]).pack(side="left")

        # Username and time
        info_frame = tk.Frame(header, bg=COLORS["card"])
        info_frame.pack(side="left", padx=8)

        tk.Label(info_frame, text=user["name"],
                 font=FONTS["heading"], fg=COLORS["text"],
                 bg=COLORS["card"]).pack(anchor="w")

        tk.Label(info_frame, text=post["time"],
                 font=FONTS["small"], fg=COLORS["text_dim"],
                 bg=COLORS["card"]).pack(anchor="w")

        # Follow button (only for other users)
        if post["user"] != CURRENT_USER:
            is_following = post["user"] in FOLLOWING
            follow_text = "Following ✓" if is_following else "Follow +"
            follow_color = COLORS["text_dim"] if is_following else COLORS["accent"]

            follow_btn = tk.Button(header,
                                   text=follow_text,
                                   font=FONTS["small"],
                                   fg=follow_color,
                                   bg=COLORS["card"], bd=1,
                                   relief="solid",
                                   cursor="hand2",
                                   command=lambda u=post["user"], b=None: self.toggle_follow(u, card))
            follow_btn.pack(side="right")

        # ── Post Image (emoji as art placeholder) ──
        image_frame = tk.Frame(card, bg=COLORS["card2"],
                               height=220)
        image_frame.pack(fill="x")
        image_frame.pack_propagate(False)

        tk.Label(image_frame, text=post["image"],
                 font=("Helvetica", 72),
                 bg=COLORS["card2"]).place(relx=0.5, rely=0.5, anchor="center")

        # ── Action Buttons (Like, Comment, Share) ──
        actions = tk.Frame(card, bg=COLORS["card"], pady=6, padx=10)
        actions.pack(fill="x")

        # Like button — toggles red heart
        like_text = "❤️" if post["liked_by_me"] else "🤍"
        like_btn = tk.Button(actions,
                             text=f" {like_text} {post['likes']}",
                             font=FONTS["body"],
                             bg=COLORS["card"], fg=COLORS["text"],
                             bd=0, cursor="hand2",
                             command=lambda p=post, c=card: self.toggle_like(p, c))
        like_btn.pack(side="left")

        # Comment button
        comment_btn = tk.Button(actions,
                                text=f" 💬 {len(post['comments'])}",
                                font=FONTS["body"],
                                bg=COLORS["card"], fg=COLORS["text"],
                                bd=0, cursor="hand2",
                                command=lambda p=post, c=card: self.show_comments(p, c))
        comment_btn.pack(side="left", padx=12)

        # Share button
        tk.Button(actions, text=" 📤 Share",
                  font=FONTS["body"],
                  bg=COLORS["card"], fg=COLORS["text"],
                  bd=0, cursor="hand2",
                  command=lambda: messagebox.showinfo("Share", "Link copied! 🔗")).pack(side="left")

        # ── Caption ──
        caption_frame = tk.Frame(card, bg=COLORS["card"], padx=10, pady=2)
        caption_frame.pack(fill="x")

        tk.Label(caption_frame,
                 text=f"{user['name']}  {post['caption']}",
                 font=FONTS["body"], fg=COLORS["text"],
                 bg=COLORS["card"],
                 wraplength=360, justify="left").pack(anchor="w")

        # ── Comments preview ──
        if post["comments"]:
            comments_frame = tk.Frame(card, bg=COLORS["card"],
                                      padx=10, pady=4)
            comments_frame.pack(fill="x")

            for comment in post["comments"][:2]:  # show max 2 comments
                tk.Label(comments_frame, text=f"💬 {comment}",
                         font=FONTS["small"], fg=COLORS["text_dim"],
                         bg=COLORS["card"]).pack(anchor="w")

        # Bottom padding
        tk.Frame(card, bg=COLORS["card"], height=6).pack()

    # ──────────────────────────────────────────────────────────
    #  PAGE: STORIES  (Snapchat-style)
    # ──────────────────────────────────────────────────────────

    def show_stories(self):
        """Stories page — full list of all stories."""
        self.clear_page()

        tk.Label(self.page_frame, text="👻  Stories",
                 font=FONTS["title"], fg=COLORS["accent2"],
                 bg=COLORS["bg"], pady=10).pack()

        tk.Label(self.page_frame,
                 text="Tap a story to view it.\nStories are marked as viewed once opened.",
                 font=FONTS["small"], fg=COLORS["text_dim"],
                 bg=COLORS["bg"]).pack(pady=2)

        tk.Frame(self.page_frame, bg=COLORS["border"],
                 height=1).pack(fill="x", pady=8)

        for story in STORIES:
            self.build_story_row(story)

    def build_story_row(self, story):
        """One row in the stories list."""
        user = USERS[story["user"]]
        viewed = story["viewed"]

        row = tk.Frame(self.page_frame, bg=COLORS["card"],
                       pady=10, padx=12, cursor="hand2")
        row.pack(fill="x", pady=3, padx=10)

        # Avatar with ring
        ring_color = COLORS["text_dim"] if viewed else COLORS["accent2"]
        tk.Label(row, text=user["avatar"],
                 font=("Helvetica", 28),
                 fg=ring_color,
                 bg=COLORS["card"]).pack(side="left")

        # User info
        info = tk.Frame(row, bg=COLORS["card"])
        info.pack(side="left", padx=10)

        tk.Label(info, text=user["name"],
                 font=FONTS["heading"], fg=COLORS["text"],
                 bg=COLORS["card"]).pack(anchor="w")

        status = "✅ Viewed" if viewed else "🔴 New Story"
        tk.Label(info, text=status,
                 font=FONTS["small"],
                 fg=COLORS["text_dim"] if viewed else COLORS["green"],
                 bg=COLORS["card"]).pack(anchor="w")

        # View button
        tk.Button(row, text="View 👀",
                  font=FONTS["small"],
                  bg=COLORS["accent2"], fg="#000000",
                  bd=0, padx=10, pady=4,
                  cursor="hand2",
                  command=lambda s=story: self.view_story(s)).pack(side="right")

    def view_story(self, story):
        """
        Open a story — Snapchat style!
        Once viewed, it's marked as 'seen'.
        """
        user = USERS[story["user"]]

        # Create a popup window
        popup = tk.Toplevel(self.root)
        popup.title("Story")
        popup.geometry("380x480")
        popup.configure(bg=COLORS["card"])
        popup.grab_set()   # lock focus to this window

        # Story header
        tk.Label(popup, text=f"{user['avatar']}  {user['name']}",
                 font=FONTS["heading"], fg=COLORS["text"],
                 bg=COLORS["card"], pady=15).pack()

        # Viewed indicator bar
        bar_color = COLORS["accent2"] if not story["viewed"] else COLORS["border"]
        tk.Frame(popup, bg=bar_color, height=3).pack(fill="x", padx=20)

        # Story content (big emoji)
        tk.Label(popup, text=story["content"],
                 font=("Helvetica", 36),
                 fg=COLORS["text"], bg=COLORS["card"],
                 pady=40).pack()

        if story["viewed"]:
            tk.Label(popup, text="(You've already viewed this story)",
                     font=FONTS["small"], fg=COLORS["text_dim"],
                     bg=COLORS["card"]).pack()

        # Reply box (Snapchat-style reply)
        tk.Label(popup, text="Send a reply:",
                 font=FONTS["small"], fg=COLORS["text_dim"],
                 bg=COLORS["card"]).pack(pady=(20, 4))

        reply_entry = tk.Entry(popup, font=FONTS["body"],
                               bg=COLORS["card2"], fg=COLORS["text"],
                               insertbackground="white",
                               relief="flat", width=30)
        reply_entry.pack(pady=4, ipady=6)

        def send_reply():
            msg = reply_entry.get().strip()
            if msg:
                messagebox.showinfo("Sent! 💌",
                    f"Your reply to {user['name']}:\n\"{msg}\"\nhas been sent!")
                popup.destroy()
            else:
                reply_entry.focus()

        tk.Button(popup, text="Send Reply 💌",
                  font=FONTS["body"],
                  bg=COLORS["accent"], fg="white",
                  bd=0, padx=20, pady=8,
                  cursor="hand2",
                  command=send_reply).pack(pady=10)

        tk.Button(popup, text="Close ✕",
                  font=FONTS["small"],
                  bg=COLORS["card2"], fg=COLORS["text_dim"],
                  bd=0, padx=10, pady=4,
                  cursor="hand2",
                  command=popup.destroy).pack()

        # Mark as viewed (Snapchat behaviour!)
        story["viewed"] = True

    # ──────────────────────────────────────────────────────────
    #  PAGE: NEW POST  (Instagram-style upload)
    # ──────────────────────────────────────────────────────────

    def show_new_post(self):
        """Create a new post."""
        self.clear_page()

        tk.Label(self.page_frame, text="➕  New Post",
                 font=FONTS["title"], fg=COLORS["accent"],
                 bg=COLORS["bg"], pady=10).pack()

        # Photo picker (emoji art)
        tk.Label(self.page_frame, text="Choose your photo:",
                 font=FONTS["body"], fg=COLORS["text"],
                 bg=COLORS["bg"]).pack(anchor="w", padx=15)

        emojis = ["🌅", "🍕", "🏋️", "🗼", "🎮", "🌊", "🎵",
                  "🌸", "🐶", "🚀", "🎨", "⛰️", "🎉", "🏖️"]

        self.selected_emoji = tk.StringVar(value="🌅")

        emoji_frame = tk.Frame(self.page_frame, bg=COLORS["card"],
                               pady=10)
        emoji_frame.pack(fill="x", padx=15, pady=6)

        # Grid of emoji choices
        row_frame = None
        for i, emoji in enumerate(emojis):
            if i % 7 == 0:
                row_frame = tk.Frame(emoji_frame, bg=COLORS["card"])
                row_frame.pack()

            btn = tk.Button(row_frame, text=emoji,
                            font=("Helvetica", 22),
                            bg=COLORS["card"], bd=0,
                            cursor="hand2",
                            command=lambda e=emoji: self.select_emoji(e))
            btn.pack(side="left", padx=4, pady=4)

        # Preview
        self.preview_label = tk.Label(self.page_frame,
                                      text=self.selected_emoji.get(),
                                      font=("Helvetica", 72),
                                      bg=COLORS["card2"],
                                      width=6, height=3)
        self.preview_label.pack(pady=8)

        # Caption input
        tk.Label(self.page_frame, text="Write a caption:",
                 font=FONTS["body"], fg=COLORS["text"],
                 bg=COLORS["bg"]).pack(anchor="w", padx=15)

        self.caption_entry = tk.Text(self.page_frame,
                                     font=FONTS["body"],
                                     bg=COLORS["card2"],
                                     fg=COLORS["text"],
                                     insertbackground="white",
                                     height=3, relief="flat",
                                     padx=8, pady=8)
        self.caption_entry.pack(fill="x", padx=15, pady=4)

        # Post button
        tk.Button(self.page_frame, text="Share Post 🚀",
                  font=FONTS["heading"],
                  bg=COLORS["accent"], fg="white",
                  bd=0, padx=20, pady=10,
                  cursor="hand2",
                  command=self.publish_post).pack(pady=12)

    def select_emoji(self, emoji):
        """Update the preview when an emoji is selected."""
        self.selected_emoji.set(emoji)
        self.preview_label.config(text=emoji)

    def publish_post(self):
        """Add the new post to the feed."""
        caption = self.caption_entry.get("1.0", "end").strip()
        emoji = self.selected_emoji.get()

        if not caption:
            messagebox.showwarning("Oops!", "Please write a caption first!")
            return

        # Create the new post and add to top of feed
        new_post = {
            "id": len(POSTS) + 1,
            "user": CURRENT_USER,
            "image": emoji,
            "caption": caption,
            "likes": 0,
            "liked_by_me": False,
            "comments": [],
            "time": "Just now",
        }
        POSTS.insert(0, new_post)

        messagebox.showinfo("Posted! 🎉",
            "Your post is now live!\nCheck the Feed to see it.")
        self.navigate("feed")

    # ──────────────────────────────────────────────────────────
    #  PAGE: PROFILE
    # ──────────────────────────────────────────────────────────

    def show_profile(self, username):
        """Show a user's profile page."""
        self.clear_page()
        user = USERS[username]
        is_me = (username == CURRENT_USER)

        # Profile header
        header = tk.Frame(self.page_frame, bg=COLORS["card"],
                          pady=20, padx=15)
        header.pack(fill="x", pady=4)

        # Big avatar
        tk.Label(header, text=user["avatar"],
                 font=("Helvetica", 52),
                 bg=COLORS["card"]).pack()

        tk.Label(header, text=user["name"],
                 font=FONTS["title"], fg=COLORS["text"],
                 bg=COLORS["card"]).pack()

        tk.Label(header, text=user["bio"],
                 font=FONTS["body"], fg=COLORS["text_dim"],
                 bg=COLORS["card"]).pack(pady=4)

        # Stats row: Followers / Following / Posts
        stats = tk.Frame(header, bg=COLORS["card"])
        stats.pack(pady=8)

        user_posts = [p for p in POSTS if p["user"] == username]

        for label, value in [
            ("Posts",     len(user_posts)),
            ("Followers", user["followers"]),
            ("Following", user["following"]),
        ]:
            col = tk.Frame(stats, bg=COLORS["card"])
            col.pack(side="left", padx=20)
            tk.Label(col, text=str(value),
                     font=("Helvetica", 16, "bold"),
                     fg=COLORS["text"], bg=COLORS["card"]).pack()
            tk.Label(col, text=label,
                     font=FONTS["small"], fg=COLORS["text_dim"],
                     bg=COLORS["card"]).pack()

        # Follow / Edit Profile button
        if is_me:
            tk.Button(header, text="✏️  Edit Profile",
                      font=FONTS["body"],
                      bg=COLORS["card2"], fg=COLORS["text"],
                      bd=1, relief="solid", padx=20, pady=6,
                      cursor="hand2",
                      command=self.edit_profile).pack(pady=6)
        else:
            is_following = username in FOLLOWING
            follow_text = "✓ Following" if is_following else "Follow +"
            follow_bg = COLORS["card2"] if is_following else COLORS["accent"]

            tk.Button(header, text=follow_text,
                      font=FONTS["body"],
                      bg=follow_bg, fg="white",
                      bd=0, padx=20, pady=6,
                      cursor="hand2",
                      command=lambda: self.toggle_follow(username, header)).pack(pady=6)

        # Posts grid
        tk.Label(self.page_frame, text="Posts",
                 font=FONTS["heading"], fg=COLORS["text"],
                 bg=COLORS["bg"], pady=6).pack()

        if user_posts:
            for post in user_posts:
                mini = tk.Frame(self.page_frame, bg=COLORS["card2"],
                                height=100)
                mini.pack(fill="x", padx=15, pady=3)
                mini.pack_propagate(False)

                tk.Label(mini, text=post["image"],
                         font=("Helvetica", 40),
                         bg=COLORS["card2"]).place(relx=0.15, rely=0.5, anchor="center")

                info = tk.Frame(mini, bg=COLORS["card2"])
                info.place(relx=0.35, rely=0.5, anchor="w")

                tk.Label(info, text=post["caption"][:40] + "...",
                         font=FONTS["body"], fg=COLORS["text"],
                         bg=COLORS["card2"],
                         wraplength=220, justify="left").pack(anchor="w")

                tk.Label(info, text=f"❤️ {post['likes']}  💬 {len(post['comments'])}  ⏱ {post['time']}",
                         font=FONTS["small"], fg=COLORS["text_dim"],
                         bg=COLORS["card2"]).pack(anchor="w")
        else:
            tk.Label(self.page_frame, text="No posts yet 📭",
                     font=FONTS["body"], fg=COLORS["text_dim"],
                     bg=COLORS["bg"]).pack(pady=20)

    def edit_profile(self):
        """Simple edit profile dialog."""
        new_bio = simpledialog.askstring(
            "Edit Bio",
            "Enter your new bio:",
            initialvalue=USERS[CURRENT_USER]["bio"]
        )
        if new_bio:
            USERS[CURRENT_USER]["bio"] = new_bio
            messagebox.showinfo("Saved!", "Your profile has been updated ✅")
            self.navigate("profile")

    # ──────────────────────────────────────────────────────────
    #  SEARCH PAGE
    # ──────────────────────────────────────────────────────────

    def show_search(self):
        """Search for users."""
        self.clear_page()

        tk.Label(self.page_frame, text="🔍  Search Users",
                 font=FONTS["title"], fg=COLORS["text"],
                 bg=COLORS["bg"], pady=10).pack()

        # Search bar
        search_frame = tk.Frame(self.page_frame, bg=COLORS["card"],
                                pady=6, padx=10)
        search_frame.pack(fill="x", padx=15, pady=4)

        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var,
                                font=FONTS["body"],
                                bg=COLORS["card2"], fg=COLORS["text"],
                                insertbackground="white",
                                relief="flat", width=28)
        search_entry.pack(side="left", ipady=6, padx=4)
        search_entry.focus()

        tk.Button(search_frame, text="Search",
                  font=FONTS["body"],
                  bg=COLORS["accent"], fg="white",
                  bd=0, padx=10, pady=4,
                  cursor="hand2",
                  command=self.do_search).pack(side="left")

        # Results area
        self.search_results_frame = tk.Frame(self.page_frame, bg=COLORS["bg"])
        self.search_results_frame.pack(fill="x", padx=15, pady=8)

        # Show all users by default
        self.display_search_results(list(USERS.keys()))

    def do_search(self):
        """Filter users by search term."""
        query = self.search_var.get().lower().strip()
        if not query:
            results = list(USERS.keys())
        else:
            results = [u for u in USERS
                       if query in u.lower()
                       or query in USERS[u]["name"].lower()]
        self.display_search_results(results)

    def display_search_results(self, usernames):
        """Show a list of user results."""
        for w in self.search_results_frame.winfo_children():
            w.destroy()

        if not usernames:
            tk.Label(self.search_results_frame, text="No users found 😕",
                     font=FONTS["body"], fg=COLORS["text_dim"],
                     bg=COLORS["bg"]).pack()
            return

        for username in usernames:
            user = USERS[username]
            row = tk.Frame(self.search_results_frame, bg=COLORS["card"],
                           pady=8, padx=12)
            row.pack(fill="x", pady=3)

            tk.Label(row, text=user["avatar"],
                     font=("Helvetica", 24),
                     bg=COLORS["card"]).pack(side="left")

            info = tk.Frame(row, bg=COLORS["card"])
            info.pack(side="left", padx=8)

            tk.Label(info, text=user["name"],
                     font=FONTS["heading"], fg=COLORS["text"],
                     bg=COLORS["card"]).pack(anchor="w")

            tk.Label(info, text=user["bio"],
                     font=FONTS["small"], fg=COLORS["text_dim"],
                     bg=COLORS["card"]).pack(anchor="w")

            tk.Button(row, text="View Profile",
                      font=FONTS["small"],
                      bg=COLORS["blue"], fg="white",
                      bd=0, padx=8, pady=4,
                      cursor="hand2",
                      command=lambda u=username: self.view_user_profile(u)).pack(side="right")

    def view_user_profile(self, username):
        """Navigate to a user's profile."""
        self.clear_page()
        self.show_profile(username)

    # ──────────────────────────────────────────────────────────
    #  NOTIFICATIONS PAGE
    # ──────────────────────────────────────────────────────────

    def show_notifications(self):
        """Show notification popup."""
        self.clear_page()

        tk.Label(self.page_frame, text="🔔  Notifications",
                 font=FONTS["title"], fg=COLORS["text"],
                 bg=COLORS["bg"], pady=10).pack()

        tk.Frame(self.page_frame, bg=COLORS["border"],
                 height=1).pack(fill="x", pady=4)

        for notif in NOTIFICATIONS:
            row = tk.Frame(self.page_frame, bg=COLORS["card"],
                           pady=10, padx=12)
            row.pack(fill="x", pady=3, padx=10)

            tk.Label(row, text=notif,
                     font=FONTS["body"], fg=COLORS["text"],
                     bg=COLORS["card"]).pack(anchor="w")

        # Random new notification button (for fun)
        tk.Button(self.page_frame, text="Load More 🔄",
                  font=FONTS["body"],
                  bg=COLORS["card2"], fg=COLORS["text"],
                  bd=0, padx=15, pady=8,
                  cursor="hand2",
                  command=self.add_random_notification).pack(pady=12)

    def add_random_notification(self):
        """Add a random fake notification — fun demo feature."""
        random_notifs = [
            "🔥  Your post is trending!",
            "👀  50 people viewed your story",
            "💌  You have a new message from sara",
            "🎉  Congratulations — 200 followers!",
            "⭐  Your post was featured",
        ]
        NOTIFICATIONS.insert(0, random.choice(random_notifs))
        self.show_notifications()

    # ──────────────────────────────────────────────────────────
    #  ACTIONS (Like, Comment, Follow)
    # ──────────────────────────────────────────────────────────

    def toggle_like(self, post, card):
        """Toggle like on a post."""
        if post["liked_by_me"]:
            post["liked_by_me"] = False
            post["likes"] -= 1
        else:
            post["liked_by_me"] = True
            post["likes"] += 1
        # Refresh the feed to show updated like count
        self.show_feed()

    def toggle_follow(self, username, parent_widget):
        """Follow or unfollow a user."""
        if username in FOLLOWING:
            FOLLOWING.remove(username)
            USERS[CURRENT_USER]["following"] -= 1
            USERS[username]["followers"] -= 1
            messagebox.showinfo("Unfollowed", f"You unfollowed {USERS[username]['name']}")
        else:
            FOLLOWING.add(username)
            USERS[CURRENT_USER]["following"] += 1
            USERS[username]["followers"] += 1
            messagebox.showinfo("Following! 🎉",
                f"You are now following {USERS[username]['name']}!")
        # Refresh current page
        self.navigate(self.current_page)

    def show_comments(self, post, card):
        """Open a comments popup."""
        popup = tk.Toplevel(self.root)
        popup.title("Comments 💬")
        popup.geometry("380x480")
        popup.configure(bg=COLORS["bg"])
        popup.grab_set()

        tk.Label(popup, text="💬  Comments",
                 font=FONTS["heading"], fg=COLORS["text"],
                 bg=COLORS["bg"], pady=10).pack()

        tk.Frame(popup, bg=COLORS["border"],
                 height=1).pack(fill="x")

        # Scrollable comments list
        comments_frame = tk.Frame(popup, bg=COLORS["bg"])
        comments_frame.pack(fill="both", expand=True, padx=10, pady=8)

        if post["comments"]:
            for comment in post["comments"]:
                row = tk.Frame(comments_frame, bg=COLORS["card"],
                               pady=6, padx=10)
                row.pack(fill="x", pady=2)
                tk.Label(row, text=f"💬  {comment}",
                         font=FONTS["body"], fg=COLORS["text"],
                         bg=COLORS["card"],
                         wraplength=300, justify="left").pack(anchor="w")
        else:
            tk.Label(comments_frame, text="No comments yet. Be first! 💬",
                     font=FONTS["body"], fg=COLORS["text_dim"],
                     bg=COLORS["bg"]).pack(pady=20)

        # Add comment area
        tk.Frame(popup, bg=COLORS["border"], height=1).pack(fill="x")
        add_frame = tk.Frame(popup, bg=COLORS["bg"], pady=8, padx=10)
        add_frame.pack(fill="x")

        comment_entry = tk.Entry(add_frame, font=FONTS["body"],
                                 bg=COLORS["card2"], fg=COLORS["text"],
                                 insertbackground="white",
                                 relief="flat", width=26)
        comment_entry.pack(side="left", ipady=6, padx=(0, 6))

        def post_comment():
            text = comment_entry.get().strip()
            if text:
                post["comments"].append(text)
                comment_entry.delete(0, "end")
                # Add to notifications
                NOTIFICATIONS.insert(0, f"💬  You commented on {USERS[post['user']]['name']}'s post")
                messagebox.showinfo("Posted!", "Your comment was added! 💬")
                popup.destroy()
                self.show_feed()
            else:
                comment_entry.focus()

        tk.Button(add_frame, text="Post",
                  font=FONTS["body"],
                  bg=COLORS["accent"], fg="white",
                  bd=0, padx=10, pady=6,
                  cursor="hand2",
                  command=post_comment).pack(side="left")


# ──────────────────────────────────────────────────────────────
#  RUN THE APP
# ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    root = tk.Tk()
    app = SnapGramApp(root)
    root.mainloop()