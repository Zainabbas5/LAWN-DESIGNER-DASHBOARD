#!/usr/bin/env python3
"""
=============================================================
  LAWN DESIGNER DASHBOARD  –  Diagram Generator
  Generates all 36 UML and UI diagrams as PNG files
  Output: Documentation/Diagrams/
  Run:    python generate_diagrams.py
=============================================================
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

OUT = "Documentation/Diagrams"
os.makedirs(OUT, exist_ok=True)

# ─────────────────────────────────────────────────────────────
# COLOUR PALETTE
# ─────────────────────────────────────────────────────────────
DB  = '#1F3564'   # dark navy blue
MB  = '#2772B4'   # medium blue
LB  = '#EBF3FB'   # pale blue fill
WH  = '#FFFFFF'
GY  = '#888888'
LGY = '#F0F0F0'
GRN = '#2E7D32'
GLD = '#F9A825'
OR  = '#E65100'
RD  = '#C62828'

# ─────────────────────────────────────────────────────────────
# FIGURE / SAVE UTILITIES
# ─────────────────────────────────────────────────────────────

def new_fig(w=14, h=10, title=''):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, w);  ax.set_ylim(0, h)
    ax.set_aspect('equal');  ax.axis('off')
    if title:
        fig.suptitle(title, fontsize=11, fontweight='bold',
                     color=DB, y=0.99, family='DejaVu Serif')
    fig.patch.set_facecolor(WH)
    return fig, ax

def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=150, bbox_inches='tight', facecolor=WH, edgecolor='none')
    plt.close(fig)
    print(f"  [OK]  {name}")

# ─────────────────────────────────────────────────────────────
# SHARED DRAWING PRIMITIVES
# ─────────────────────────────────────────────────────────────

def rect(ax, x, y, w, h, fill=LB, edge=DB, lw=1.5, radius=0, zorder=2, alpha=1.0):
    style = f'round,pad={radius}' if radius else 'square,pad=0'
    p = mpatches.FancyBboxPatch((x, y), w, h, boxstyle=style,
                                facecolor=fill, edgecolor=edge,
                                linewidth=lw, zorder=zorder, alpha=alpha)
    ax.add_patch(p);  return p

def txt(ax, x, y, s, size=9, color=DB, bold=False, italic=False,
        ha='center', va='center', zorder=5, wrap=False):
    ax.text(x, y, s, fontsize=size, color=color,
            fontweight='bold' if bold else 'normal',
            fontstyle='italic' if italic else 'normal',
            ha=ha, va=va, zorder=zorder, wrap=wrap,
            family='DejaVu Serif', multialignment='center')

def arrow(ax, x1, y1, x2, y2, color=DB, lw=1.3, dashed=False,
          head=0.25, zorder=4):
    style = 'dashed' if dashed else 'solid'
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1), zorder=zorder,
                arrowprops=dict(arrowstyle=f'->,head_length={head},head_width={head*0.6}',
                                color=color, lw=lw, linestyle=style))

def line(ax, x1, y1, x2, y2, color=DB, lw=1.3, dashed=False, zorder=3):
    ls = '--' if dashed else '-'
    ax.plot([x1, x2], [y1, y2], color=color, lw=lw, linestyle=ls, zorder=zorder)

def ellipse(ax, cx, cy, rw, rh, fill=LB, edge=DB, lw=1.5, zorder=2):
    p = mpatches.Ellipse((cx, cy), rw*2, rh*2,
                         facecolor=fill, edgecolor=edge, lw=lw, zorder=zorder)
    ax.add_patch(p)

def actor(ax, cx, cy, label, sz=0.35):
    """UML stick-figure actor."""
    ax.add_patch(plt.Circle((cx, cy), sz*0.38, color=LB, ec=DB, lw=1.5, zorder=4))
    line(ax, cx, cy-sz*0.38, cx, cy-sz*1.15)
    line(ax, cx-sz*0.55, cy-sz*0.7, cx+sz*0.55, cy-sz*0.7)
    line(ax, cx, cy-sz*1.15, cx-sz*0.45, cy-sz*1.75)
    line(ax, cx, cy-sz*1.15, cx+sz*0.45, cy-sz*1.75)
    txt(ax, cx, cy-sz*2.1, label, size=8, bold=True)

def lifeline_box(ax, cx, y_top, y_bot, label, fill=MB, w=1.7, box_h=0.45):
    rect(ax, cx-w/2, y_top-box_h, w, box_h, fill=fill, edge=DB, lw=1.5, zorder=4)
    txt(ax, cx, y_top-box_h/2, label, size=7.5, color=WH, bold=True)
    line(ax, cx, y_top-box_h, cx, y_bot, dashed=True)

def msg(ax, x1, x2, y, label, ret=False, color=DB):
    """Draw a message arrow between two lifelines."""
    arrow(ax, x1, y, x2, y, color=color, dashed=ret, lw=1.2)
    mx = (x1+x2)/2
    txt(ax, mx, y+0.13, label, size=7, italic=ret, color=color)

def activbox(ax, cx, y_top, y_bot, w=0.18):
    rect(ax, cx-w/2, y_bot, w, y_top-y_bot, fill=WH, edge=DB, lw=1, zorder=4)

# ═════════════════════════════════════════════════════════════
#  FIGURE 1.2  –  GANTT CHART
# ═════════════════════════════════════════════════════════════

def fig_gantt():
    fig, ax = plt.subplots(figsize=(16, 7))
    ax.set_facecolor(WH); fig.patch.set_facecolor(WH)
    ax.axis('off')
    fig.suptitle('Figure 1.2  –  Gantt Chart  |  Lawn Designer Dashboard',
                 fontsize=11, fontweight='bold', color=DB, y=1.0)

    tasks = [
        ("Requirement Identification", 0,  3,  MB),
        ("Defining Use Cases",          3,  7,  MB),
        ("Develop Domain Model",         7, 11,  MB),
        ("ERD Design",                   3,  6,  GRN),
        ("SRS Completion",               7,  9,  GRN),
        ("Develop Design",               9, 17,  OR),
        ("Develop Interfaces",          17, 23,  OR),
        ("Class Diagram Designing",     17, 23,  GLD),
        ("Sequence Diagrams",           23, 27,  GLD),
        ("Design Phase Verification",   27, 31,  GLD),
        ("Software Test Documentation", 31, 32,  RD),
        ("Implementation Phase",        32, 92,  DB),
    ]
    n = len(tasks)
    total_days = 92
    bar_h = 0.55
    y_positions = list(range(n, 0, -1))

    for i, (name, start, end, color) in enumerate(tasks):
        yi = y_positions[i]
        # Background bar
        ax.barh(yi, end-start, left=start, height=bar_h,
                color=color, alpha=0.85, edgecolor=WH, linewidth=0.8)
        # Task label
        ax.text(-0.5, yi, name, ha='right', va='center', fontsize=8.5,
                color=DB, family='DejaVu Serif')
        # Duration label
        ax.text(start + (end-start)/2, yi, f'{end-start}d',
                ha='center', va='center', fontsize=7, color=WH,
                fontweight='bold', family='DejaVu Serif')

    # Month markers
    months = ['Jun', 'Jul', 'Aug', 'Sep', 'Oct']
    month_starts = [0, 30, 61, 92, 122]
    for mx, ml in zip(month_starts[:4], months):
        ax.axvline(mx, color=GY, lw=0.7, linestyle='--', alpha=0.5)
        ax.text(mx, n+1.3, ml, ha='center', fontsize=9,
                color=DB, fontweight='bold', family='DejaVu Serif')

    ax.set_xlim(-14, total_days+2)
    ax.set_ylim(0, n+2)
    ax.set_xlabel('Days from Project Start', fontsize=9, color=DB, family='DejaVu Serif')

    # Legend
    legend_items = [
        mpatches.Patch(color=MB,  label='Requirements Phase'),
        mpatches.Patch(color=GRN, label='Analysis / SRS'),
        mpatches.Patch(color=OR,  label='Design Phase'),
        mpatches.Patch(color=GLD, label='Diagram Design'),
        mpatches.Patch(color=RD,  label='Test Docs'),
        mpatches.Patch(color=DB,  label='Implementation'),
    ]
    ax.legend(handles=legend_items, loc='lower right', fontsize=8,
              prop={'family': 'DejaVu Serif'})

    fig.tight_layout()
    save(fig, 'Figure_1.2_Gantt_Chart.png')


# ═════════════════════════════════════════════════════════════
#  FIGURE 2.1  –  USE CASE DIAGRAM
# ═════════════════════════════════════════════════════════════

def fig_usecase():
    fig, ax = new_fig(18, 13, 'Figure 2.1  –  Use Case Diagram  |  Lawn Designer Dashboard')

    # System boundary
    rect(ax, 3.5, 0.5, 12, 12, fill='#F8FBFF', edge=DB, lw=2.5, radius=0.15, zorder=1)
    txt(ax, 9.5, 12.25, 'Lawn Designer Dashboard System', size=11, bold=True)

    # Use cases (cx, cy, label)
    use_cases = [
        (9.5, 11.2, 'Sign Up'),
        (9.5, 10.0, 'Login'),
        (9.5,  8.8, 'Create Lawn Profile'),
        (9.5,  7.6, 'Get Plant Recommendations'),
        (9.5,  6.4, 'Generate Design Layout'),
        (9.5,  5.2, 'Calculate Cost Estimate'),
        (9.5,  4.0, 'Schedule Maintenance'),
        (9.5,  2.8, 'Provide Feedback'),
        (9.5,  1.6, 'View Analytics / Progress'),
        (13.5, 9.4, 'Manage Users\n(Admin)'),
        (13.5, 7.0, 'Review Feedback\n(Admin)'),
        (13.5, 4.6, 'View System Stats\n(Admin)'),
        (6.5,  1.6, 'Logout'),
    ]
    for cx, cy, lbl in use_cases:
        ellipse(ax, cx, cy, 1.6, 0.55, fill=LB, edge=MB, lw=1.8)
        txt(ax, cx, cy, lbl, size=7.5)

    # Actors
    actor(ax, 1.6, 8.5, 'User',  sz=0.38)
    actor(ax, 1.6, 3.0, 'User',  sz=0.38)
    actor(ax, 16.5, 7.0,'Admin', sz=0.38)

    # User → use case connections
    user_ucs_top = [(1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (8, 0), (9, 0)]
    for idx, _ in user_ucs_top[:5]:
        cy = use_cases[idx][1]
        line(ax, 2.1, 8.5 if idx < 5 else 3.0, 7.9, cy, color=GY, lw=1)
    # Connect user (top) to top UCs
    for idx in range(5):
        cy = use_cases[idx][1]
        line(ax, 2.2, 8.3, 7.9, cy, color=GY, lw=1)
    # Connect user (bottom) to bottom UCs
    for idx in range(5, 9):
        cy = use_cases[idx][1]
        line(ax, 2.2, 3.2, 7.9, cy, color=GY, lw=1)
    line(ax, 2.2, 3.0, 4.9, 1.6, color=GY, lw=1)   # Logout

    # Admin → admin UCs
    for idx in [9, 10, 11]:
        cy = use_cases[idx][1]
        line(ax, 16.0, 7.0, 11.9+1.6, cy, color=GY, lw=1)
    # Admin can also Login
    line(ax, 16.0, 7.2, 11.1, 10.0, color=GY, lw=1)

    # <<include>> arrows from Login/Signup to system
    ax.annotate('', xy=(7.9, 11.2), xytext=(3.5+0.5, 11.2),
                arrowprops=dict(arrowstyle='->', color=GY, lw=0.9, linestyle='dashed'))

    save(fig, 'Figure_2.1_Use_Case_Diagram.png')


# ═════════════════════════════════════════════════════════════
#  SSD  GENERIC BUILDER  (Figures 2.2 – 2.11)
# ═════════════════════════════════════════════════════════════

def build_ssd(fname, title, actor_label, system_label, messages):
    """
    messages: list of (label, is_return)
    is_return=False → solid arrow actor→system
    is_return=True  → dashed arrow system→actor
    """
    n = len(messages)
    h = max(7, n * 0.85 + 2.5)
    fig, ax = new_fig(12, h, title)

    ax_cx  = 2.0    # actor lifeline x
    sys_cx = 9.5    # system lifeline x
    top_y  = h - 1.2
    bot_y  = 0.8

    # Actor (stick figure) at top
    actor(ax, ax_cx, top_y - 0.1, actor_label, sz=0.32)

    # System box lifeline
    lifeline_box(ax, sys_cx, top_y, bot_y, f':{system_label}', w=2.5)

    # Draw messages
    for i, (lbl, ret) in enumerate(messages):
        y = top_y - 1.0 - i * 0.82
        if not ret:
            msg(ax, ax_cx, sys_cx-1.25, y, lbl, ret=False)
        else:
            msg(ax, sys_cx-1.25, ax_cx+0.05, y, lbl, ret=True)

    # Vertical dashed actor line
    line(ax, ax_cx, top_y - 1.25, ax_cx, bot_y, dashed=True)

    save(fig, fname)


SSD_DATA = [
    ('Figure_2.2_Signup_SSD.png',
     'Figure 2.2 – Sign Up  |  System Sequence Diagram',
     'User', 'System',
     [('signup(username, email, password)', False),
      ('validate credentials', False),
      ('user registered successfully', True)]),

    ('Figure_2.3_Login_SSD.png',
     'Figure 2.3 – Login  |  System Sequence Diagram',
     'User / Admin', 'System',
     [('login(email, password)', False),
      ('validateCredentials()', False),
      ('displays dashboard', True)]),

    ('Figure_2.4_CreateLawnProfile_SSD.png',
     'Figure 2.4 – Create Lawn Profile  |  System Sequence Diagram',
     'User', 'System',
     [('createLawnProfile(name, dimensions,\nsoilType, zone, budget)', False),
      ('validate profile data', False),
      ('profile created successfully', True)]),

    ('Figure_2.5_PlantRecommendations_SSD.png',
     'Figure 2.5 – Get Plant Recommendations  |  System Sequence Diagram',
     'User', 'System',
     [('getRecommendations(profileId)', False),
      ('query plant database', False),
      ('returns recommendations list', True)]),

    ('Figure_2.6_DesignLayout_SSD.png',
     'Figure 2.6 – Generate Design Layout  |  System Sequence Diagram',
     'User', 'System',
     [('generateDesign(profileId, selectedPlants)', False),
      ('create grid layout', False),
      ('design layout displayed', True)]),

    ('Figure_2.7_CostEstimate_SSD.png',
     'Figure 2.7 – Calculate Cost Estimate  |  System Sequence Diagram',
     'User', 'System',
     [('calculateCost(designId, profileId)', False),
      ('apply pricing model', False),
      ('cost breakdown displayed', True)]),

    ('Figure_2.8_Maintenance_SSD.png',
     'Figure 2.8 – Schedule Maintenance  |  System Sequence Diagram',
     'User', 'System',
     [('scheduleMaintenance(tasks, frequency, startDate)', False),
      ('validate schedule data', False),
      ('schedule saved, reminders activated', True)]),

    ('Figure_2.9_Feedback_SSD.png',
     'Figure 2.9 – Provide Feedback  |  System Sequence Diagram',
     'User', 'System',
     [('provideFeedback(rating, comment)', False),
      ('store feedback in database', False),
      ('feedback stored successfully', True)]),

    ('Figure_2.10_AdminManageUsers_SSD.png',
     'Figure 2.10 – Admin Manage Users  |  System Sequence Diagram',
     'Admin', 'System',
     [('manageUsers()', False),
      ('retrieve user list from DB', False),
      ('updated users management successfully', True)]),

    ('Figure_2.11_Logout_SSD.png',
     'Figure 2.11 – Logout  |  System Sequence Diagram',
     'User', 'System',
     [('logout()', False),
      ('terminateSession()', False),
      ('displays login screen', True)]),
]


# ═════════════════════════════════════════════════════════════
#  FIGURE 2.12  –  DOMAIN MODEL
# ═════════════════════════════════════════════════════════════

def draw_domain_box(ax, x, y, title, attrs, tw=3.0, rh=0.32, title_h=0.48):
    n = len(attrs)
    total_h = title_h + n * rh
    rect(ax, x, y, tw, title_h, fill=MB, edge=DB, lw=1.5, zorder=3)
    txt(ax, x+tw/2, y+title_h/2, title, size=8.5, bold=True, color=WH)
    for i, a in enumerate(attrs):
        bg = LB if i % 2 == 0 else WH
        rect(ax, x, y+title_h+i*rh, tw, rh, fill=bg, edge=DB, lw=0.8, zorder=3)
        txt(ax, x+0.12, y+title_h+(i+0.5)*rh, a, size=7, ha='left', color=DB)
    return total_h


def fig_domain_model():
    fig, ax = new_fig(20, 14, 'Figure 2.12  –  Domain Model  |  Lawn Designer Dashboard')
    W = 3.0  # box width

    # ── positions (x, y_bottom)
    pos = {
        'User':         (0.3,  8.0),
        'Admin':        (5.0,  9.0),
        'LawnProfile':  (9.8,  8.2),
        'PlantDatabase':(14.5, 9.5),
        'DesignLayout': (14.5, 5.5),
        'CostEstimate': (9.8,  5.0),
        'Maintenance':  (9.8,  1.5),
        'Feedback':     (4.5,  3.5),
        'Session':      (0.3,  3.5),
    }

    boxes = {
        'User': ['user_id : Integer (PK)', 'username : String', 'email : String',
                 'password_hash : String', 'role : String', 'created_at : Timestamp'],
        'Admin': ['id : Integer (PK)', 'username : String', 'email : String',
                  'password_hash : String', 'role : String'],
        'LawnProfile': ['profile_id : Integer (PK)', 'user_id : Integer (FK)',
                        'name : String', 'width : Float', 'length : Float',
                        'soil_type : String', 'climate_zone : String', 'budget : Float'],
        'PlantDatabase': ['plant_id : Integer (PK)', 'name : String', 'type : String',
                          'climate_zone : String', 'soil_type : String',
                          'water_needs : String', 'sun_exposure : String'],
        'DesignLayout': ['layout_id : Integer (PK)', 'profile_id : Integer (FK)',
                         'grid_data : JSON', 'total_coverage : Float',
                         'created_at : Timestamp'],
        'CostEstimate': ['estimate_id : Integer (PK)', 'profile_id : Integer (FK)',
                         'setup_cost : Float', 'maintenance_cost : Float',
                         'breakdown : JSON', 'created_at : Timestamp'],
        'Maintenance':  ['schedule_id : Integer (PK)', 'profile_id : Integer (FK)',
                         'task_name : String', 'frequency : String',
                         'next_due : Date', 'is_completed : Boolean'],
        'Feedback':     ['feedback_id : Integer (PK)', 'user_id : Integer (FK)',
                         'rating : Integer', 'comment : Text',
                         'created_at : Timestamp'],
        'Session':      ['user_id : Integer (FK)', 'token : String',
                         'login_time : DateTime', 'logout_time : DateTime'],
    }

    heights = {}
    for name, (x, y) in pos.items():
        h = draw_domain_box(ax, x, y, name, boxes[name], tw=W)
        heights[name] = h

    # ── relationships (lines + labels)
    def mid(name):
        x, y = pos[name]
        return x + W/2, y + heights[name]/2

    def conn(a, b, lbl_a='', lbl_b='', color=GY):
        ax1, ay1 = mid(a);  bx1, by1 = mid(b)
        line(ax, ax1, ay1, bx1, by1, color=color, lw=1.0, dashed=False)
        mx, my = (ax1+bx1)/2, (ay1+by1)/2
        if lbl_a or lbl_b:
            txt(ax, ax1+(bx1-ax1)*0.15, ay1+(by1-ay1)*0.15, lbl_a, size=7, color=GY, bold=True)
            txt(ax, ax1+(bx1-ax1)*0.85, ay1+(by1-ay1)*0.85, lbl_b, size=7, color=GY, bold=True)

    conn('User', 'LawnProfile', '1', '*')
    conn('User', 'Feedback',    '1', '*')
    conn('User', 'Session',     '1', '1')
    conn('Admin', 'User',       '1', '*')
    conn('LawnProfile', 'DesignLayout',  '1', '*')
    conn('LawnProfile', 'CostEstimate',  '1', '*')
    conn('LawnProfile', 'Maintenance',   '1', '*')
    conn('DesignLayout', 'PlantDatabase','*', '*')
    conn('Feedback', 'LawnProfile',      '*', '1')

    save(fig, 'Figure_2.12_Domain_Model.png')


# ═════════════════════════════════════════════════════════════
#  FIGURE 2.13  –  ENTITY RELATIONSHIP DIAGRAM
# ═════════════════════════════════════════════════════════════

def erd_box(ax, x, y, title, fields, w=3.2, rh=0.32, th=0.46):
    n = len(fields)
    rect(ax, x, y, w, th, fill=DB, edge=DB, lw=1.5, zorder=3)
    txt(ax, x+w/2, y+th/2, title, size=8.5, bold=True, color=WH)
    for i, f in enumerate(fields):
        is_pk  = '(PK)' in f
        is_fk  = '(FK)' in f
        bg = '#FFF9C4' if is_pk else ('#E8F5E9' if is_fk else (LB if i%2==0 else WH))
        rect(ax, x, y+th+i*rh, w, rh, fill=bg, edge=DB, lw=0.7, zorder=3)
        txt(ax, x+0.1, y+th+(i+0.5)*rh, f, size=7, ha='left', color=DB)
    return th + n*rh


def fig_erd():
    fig, ax = new_fig(20, 14, 'Figure 2.13  –  Entity Relationship Diagram  |  Lawn Designer Dashboard')
    W = 3.2

    pos = {
        'users':                (0.2,  7.5),
        'lawn_profiles':        (5.2,  7.5),
        'plants':               (14.5, 9.0),
        'recommendations':      (9.8,  9.0),
        'design_layouts':       (14.5, 4.8),
        'cost_estimates':       (9.8,  5.5),
        'maintenance_schedules':(9.8,  1.5),
        'feedback':             (4.8,  2.5),
    }

    tables = {
        'users': ['user_id VARCHAR(50) (PK)', 'username VARCHAR(50)',
                  'email VARCHAR(100)', 'password_hash VARCHAR(200)',
                  'role VARCHAR(20)', 'created_at TIMESTAMP'],
        'lawn_profiles': ['profile_id VARCHAR(50) (PK)', 'user_id VARCHAR(50) (FK)',
                          'name VARCHAR(100)', 'width FLOAT',
                          'length FLOAT', 'soil_type VARCHAR(50)',
                          'climate_zone VARCHAR(50)', 'budget FLOAT'],
        'plants': ['plant_id INTEGER (PK)', 'name VARCHAR(100)',
                   'type VARCHAR(50)', 'climate_zone VARCHAR(50)',
                   'soil_type VARCHAR(50)', 'water_needs VARCHAR(50)',
                   'sun_exposure VARCHAR(50)'],
        'recommendations': ['rec_id INTEGER (PK)', 'profile_id VARCHAR(50) (FK)',
                             'plant_id INTEGER (FK)', 'score FLOAT',
                             'created_at TIMESTAMP'],
        'design_layouts': ['layout_id VARCHAR(50) (PK)', 'profile_id VARCHAR(50) (FK)',
                           'grid_data TEXT', 'total_coverage FLOAT',
                           'created_at TIMESTAMP'],
        'cost_estimates': ['estimate_id VARCHAR(50) (PK)', 'profile_id VARCHAR(50) (FK)',
                           'setup_cost FLOAT', 'maintenance_cost FLOAT',
                           'breakdown TEXT', 'created_at TIMESTAMP'],
        'maintenance_schedules': ['schedule_id VARCHAR(50) (PK)', 'profile_id VARCHAR(50) (FK)',
                                   'task_name VARCHAR(100)', 'frequency VARCHAR(50)',
                                   'next_due DATE', 'is_completed BOOLEAN'],
        'feedback': ['feedback_id VARCHAR(50) (PK)', 'user_id VARCHAR(50) (FK)',
                     'profile_id VARCHAR(50) (FK)', 'rating INTEGER',
                     'comment TEXT', 'created_at TIMESTAMP'],
    }

    heights = {}
    for name, (x, y) in pos.items():
        h = erd_box(ax, x, y, name, tables[name], w=W)
        heights[name] = h

    def centre(name):
        x, y = pos[name]
        return x+W/2, y+heights[name]/2

    def erd_conn(a, b, card_a='1', card_b='*'):
        ax1, ay1 = centre(a);  bx1, by1 = centre(b)
        line(ax, ax1, ay1, bx1, by1, color=GY, lw=1.0)
        txt(ax, ax1+(bx1-ax1)*0.12, ay1+(by1-ay1)*0.12, card_a, size=8, bold=True, color=OR)
        txt(ax, ax1+(bx1-ax1)*0.88, ay1+(by1-ay1)*0.88, card_b, size=8, bold=True, color=OR)

    erd_conn('users', 'lawn_profiles')
    erd_conn('users', 'feedback')
    erd_conn('lawn_profiles', 'recommendations')
    erd_conn('lawn_profiles', 'design_layouts')
    erd_conn('lawn_profiles', 'cost_estimates')
    erd_conn('lawn_profiles', 'maintenance_schedules')
    erd_conn('plants', 'recommendations')
    erd_conn('feedback', 'lawn_profiles', '*', '1')

    # Legend
    legend_items = [
        mpatches.Patch(color='#FFF9C4', ec=DB, label='Primary Key (PK)'),
        mpatches.Patch(color='#E8F5E9', ec=DB, label='Foreign Key (FK)'),
    ]
    ax.legend(handles=legend_items, loc='lower right', fontsize=8,
              prop={'family':'DejaVu Serif'})

    save(fig, 'Figure_2.13_ERD.png')


# ═════════════════════════════════════════════════════════════
#  DETAILED SEQUENCE DIAGRAMS  (Figures 3.1 – 3.10)
# ═════════════════════════════════════════════════════════════

def build_seq(fname, title, participants, messages):
    """
    participants : list of (label, fill_color)
    messages     : list of (from_idx, to_idx, label, is_return)
    """
    n_msg  = len(messages)
    n_part = len(participants)
    w      = max(16, n_part * 3.5)
    h      = max(9,  n_msg  * 0.85 + 3.0)

    fig, ax = new_fig(w, h, title)

    top_y  = h - 1.2
    bot_y  = 0.6
    xs = [1.5 + i * (w - 2.0) / (n_part - 1) for i in range(n_part)]

    # Draw lifelines
    for i, (lbl, fill) in enumerate(participants):
        lifeline_box(ax, xs[i], top_y, bot_y, lbl, fill=fill, w=2.0)

    # Draw messages top→down
    for mi, (fi, ti, lbl, ret) in enumerate(messages):
        y = top_y - 1.1 - mi * 0.82
        msg(ax, xs[fi], xs[ti], y, lbl, ret=ret)
        # activation on target
        activbox(ax, xs[ti], y+0.05, y-0.45)

    save(fig, fname)


SEQ_DATA = [
    ('Figure_3.1_Signup_Sequence.png',
     'Figure 3.1 – Signup Sequence Diagram',
     [('User',         DB),
      (':controller',  MB),
      (':signup',      GRN),
      (':Database',    OR)],
     [(0,1,'signup(email, uname, pass, confirmPass)',False),
      (1,2,'signup(email, uname, pass, confirmPass)',False),
      (2,3,'signup(email, uname, pass, confirmPass)',False),
      (3,2,'Signup Successfully',True),
      (2,1,'Signedup Successfully',True),
      (1,0,'password not matched / user exists (Error)',True)]),

    ('Figure_3.2_Login_Sequence.png',
     'Figure 3.2 – Login Sequence Diagram',
     [('User/Admin',   DB),
      (':controller',  MB),
      (':login',       GRN),
      (':Database',    OR)],
     [(0,1,'Login(userName, password)',False),
      (1,2,'Login(userName, password)',False),
      (2,3,'validateCredentials()',False),
      (3,2,'credentials verified',True),
      (2,1,'[if User] displayDashboard()',True),
      (2,1,'[if Admin] displayAdminDashboard()',True),
      (1,0,'logged in successfully',True),
      (2,1,'invalid credentials/role (Error)',True)]),

    ('Figure_3.3_CreateLawnProfile_Sequence.png',
     'Figure 3.3 – Create Lawn Profile Sequence Diagram',
     [('User',         DB),
      (':controller',  MB),
      (':LawnProfile', GRN),
      (':Database',    OR)],
     [(0,1,'createProfile(name, dims, soil, zone, budget)',False),
      (1,2,'validateData(data)',False),
      (2,3,'save(data)',False),
      (3,2,'data stored successfully',True),
      (2,1,'profile created',True),
      (1,0,'profile created successfully',True),
      (2,1,'invalid data / missing fields (Error)',True)]),

    ('Figure_3.4_PlantRecommendations_Sequence.png',
     'Figure 3.4 – Get Plant Recommendations Sequence Diagram',
     [('User',           DB),
      (':controller',    MB),
      (':RecommendEngine',GRN),
      (':PlantDatabase', OR)],
     [(0,1,'getRecommendations(profileId)',False),
      (1,2,'analyseProfile(profileId)',False),
      (2,3,'queryPlants(zone, soil)',False),
      (3,2,'plant list returned',True),
      (2,2,'filterAndRank(plants)',False),
      (2,1,'ranked recommendations',True),
      (1,0,'display recommendations list',True)]),

    ('Figure_3.5_DesignLayout_Sequence.png',
     'Figure 3.5 – Generate Design Layout Sequence Diagram',
     [('User',            DB),
      (':controller',     MB),
      (':DesignGenerator',GRN),
      (':Database',       OR)],
     [(0,1,'generateDesign(profileId, selectedPlants)',False),
      (1,2,'createGrid(width, length)',False),
      (2,2,'placePlants(selectedPlants)',False),
      (2,2,'calculateCoverage()',False),
      (2,3,'saveLayout(gridData)',False),
      (3,2,'layout saved',True),
      (2,1,'design layout ready',True),
      (1,0,'display design layout',True)]),

    ('Figure_3.6_CostEstimate_Sequence.png',
     'Figure 3.6 – Calculate Cost Estimate Sequence Diagram',
     [('User',            DB),
      (':controller',     MB),
      (':CostCalculator', GRN),
      (':Database',       OR)],
     [(0,1,'calculateCost(designId, profileId)',False),
      (1,2,'getFacialData()',False),       # re-used naming, semantically: getDesignData()
      (2,3,'getPricing(elements)',False),
      (3,2,'pricing data returned',True),
      (2,2,'computeSetupCost()',False),
      (2,2,'computeMaintenanceCost()',False),
      (2,3,'saveEstimate(costs)',False),
      (3,2,'saved',True),
      (2,1,'cost estimate ready',True),
      (1,0,'display cost breakdown',True)]),

    ('Figure_3.7_Maintenance_Sequence.png',
     'Figure 3.7 – Schedule Maintenance Sequence Diagram',
     [('User',               DB),
      (':controller',        MB),
      (':MaintenanceManager',GRN),
      (':Database',          OR)],
     [(0,1,'scheduleMaintenance(tasks, frequency, start)',False),
      (1,2,'validateSchedule(data)',False),
      (2,3,'saveSchedule(data)',False),
      (3,2,'schedule saved',True),
      (2,2,'activateReminders()',False),
      (2,1,'schedule created successfully',True),
      (1,0,'schedule saved, reminders activated',True)]),

    ('Figure_3.8_Feedback_Sequence.png',
     'Figure 3.8 – Provide Feedback Sequence Diagram',
     [('User',        DB),
      (':controller', MB),
      (':feedback',   GRN),
      (':Database',   OR)],
     [(0,1,'provideFeedback(profileId, rating, comment)',False),
      (1,2,'provideFeedback(profileId, rating, comment)',False),
      (2,3,'storeFeedback(profileId, rating, comment)',False),
      (3,2,'feedback stored successfully',True),
      (2,1,'feedback submitted successfully',True),
      (1,0,'Thank you for your feedback!',True)]),

    ('Figure_3.9_AdminManageUsers_Sequence.png',
     'Figure 3.9 – Admin Manage Users Sequence Diagram',
     [('Admin',       DB),
      (':controller', MB),
      (':User',       GRN),
      (':Database',   OR)],
     [(0,1,'manageUsers()',False),
      (1,2,'getUserList()',False),
      (2,3,'retrieveUsers()',False),
      (3,2,'user list returned',True),
      (0,1,'deleteUser(userId)',False),
      (1,2,'deleteUser(userId)',False),
      (2,3,'updateUsers()',False),
      (3,2,'updated successfully',True),
      (2,1,'users managed successfully',True),
      (1,0,'users managed successfully',True)]),

    ('Figure_3.10_Logout_Sequence.png',
     'Figure 3.10 – Logout Sequence Diagram',
     [('User',        DB),
      (':controller', MB),
      (':session',    GRN)],
     [(0,1,'logout()',False),
      (1,2,'terminateSession()',False),
      (2,1,'session terminated',True),
      (1,0,'displays login screen',True)]),
]


# ═════════════════════════════════════════════════════════════
#  FIGURE 3.11  –  CLASS DIAGRAM
# ═════════════════════════════════════════════════════════════

def class_box(ax, x, y, name, attrs, methods, w=3.2, nh=0.45, rh=0.28):
    attr_h   = max(0.35, len(attrs)   * rh)
    meth_h   = max(0.35, len(methods) * rh)
    # Name
    rect(ax, x, y, w, nh, fill=MB, edge=DB, lw=1.5, zorder=3)
    txt(ax, x+w/2, y+nh/2, name, size=8, bold=True, color=WH)
    # Attrs
    rect(ax, x, y+nh, w, attr_h, fill=LB, edge=DB, lw=1, zorder=3)
    for i, a in enumerate(attrs):
        txt(ax, x+0.1, y+nh+(i+0.5)*rh, f'+ {a}', size=6.5, ha='left', color=DB)
    # Methods
    rect(ax, x, y+nh+attr_h, w, meth_h, fill=WH, edge=DB, lw=1, zorder=3)
    for i, m in enumerate(methods):
        txt(ax, x+0.1, y+nh+attr_h+(i+0.5)*rh, f'+ {m}', size=6.5, ha='left', color=DB)
    return nh + attr_h + meth_h


def fig_class_diagram():
    fig, ax = new_fig(22, 16, 'Figure 3.11  –  Class Diagram  |  Lawn Designer Dashboard')

    W = 3.2
    classes = {
        'User': {
            'x': 0.3, 'y': 9.5,
            'attrs': ['user_id : Integer', 'username : String',
                      'email : String', 'password : String',
                      'role : String', 'created_at : Date'],
            'methods': ['register(username, email, password)',
                        'login(email, password)', 'logout()',
                        'createProfile(data)', 'getRecommendations(profileId)',
                        'provideFeedback(rating, comment)'],
        },
        'Admin': {
            'x': 0.3, 'y': 3.5,
            'attrs': ['id : Integer', 'username : String',
                      'email : String', 'role : String'],
            'methods': ['manageUsers()', 'reviewFeedback()',
                        'deleteUser(userId)', 'updateUser(userId, data)'],
        },
        'LawnProfile': {
            'x': 5.0, 'y': 9.5,
            'attrs': ['profile_id : Integer', 'user_id : Integer',
                      'name : String', 'width : Float',
                      'length : Float', 'soil_type : String',
                      'climate_zone : String', 'budget : Float'],
            'methods': ['createProfile(data)', 'updateProfile(data)',
                        'deleteProfile()', 'getArea()'],
        },
        'PlantDatabase': {
            'x': 9.8, 'y': 11.0,
            'attrs': ['plant_id : Integer', 'name : String',
                      'type : String', 'climate_zone : String',
                      'soil_type : String', 'water_needs : String'],
            'methods': ['getPlants()', 'filterByZone(zone)',
                        'filterBySoil(soil)', 'search(query)'],
        },
        'DesignGenerator': {
            'x': 14.5, 'y': 11.0,
            'attrs': ['layout_id : Integer', 'profile_id : Integer',
                      'grid_data : JSON', 'coverage : Float'],
            'methods': ['createGrid(width, length)',
                        'placePlants(plants)',
                        'calculateCoverage()',
                        'saveDesign()', 'exportPNG()'],
        },
        'CostCalculator': {
            'x': 18.5, 'y': 9.5,
            'attrs': ['estimate_id : Integer', 'profile_id : Integer',
                      'setup_cost : Float', 'maintenance_cost : Float'],
            'methods': ['calculateSetup(design)',
                        'calculateMaintenance(profile)',
                        'getBreakdown()', 'checkBudget(budget)'],
        },
        'MaintenanceManager': {
            'x': 14.5, 'y': 5.5,
            'attrs': ['schedule_id : Integer', 'profile_id : Integer',
                      'task_name : String', 'frequency : String',
                      'next_due : Date'],
            'methods': ['createSchedule(data)', 'getUpcoming()',
                        'markComplete(taskId)', 'sendReminder()'],
        },
        'FeedbackManager': {
            'x': 9.8, 'y': 5.0,
            'attrs': ['feedback_id : Integer', 'user_id : Integer',
                      'rating : Integer', 'comment : Text'],
            'methods': ['submitFeedback(rating, comment)',
                        'getFeedback()', 'deleteFeedback(id)'],
        },
        'Session': {
            'x': 5.0, 'y': 3.5,
            'attrs': ['user_id : Integer', 'token : String',
                      'login_time : DateTime'],
            'methods': ['startSession(userId)',
                        'terminateSession()', 'isValid()'],
        },
    }

    heights = {}
    for name, d in classes.items():
        h = class_box(ax, d['x'], d['y'], name,
                      d['attrs'], d['methods'], w=W)
        heights[name] = h

    def mid(name):
        d = classes[name]
        return d['x']+W/2, d['y']+heights[name]/2

    def assoc(a, b, style='-', lbl=''):
        ax1, ay1 = mid(a);  bx1, by1 = mid(b)
        ls = '--' if style == '--' else '-'
        ax.plot([ax1, bx1], [ay1, by1], color=GY, lw=1.0, linestyle=ls, zorder=2)
        if lbl:
            txt(ax, (ax1+bx1)/2, (ay1+by1)/2+0.1, lbl, size=7, color=GY)

    # Relationships
    assoc('User',       'LawnProfile')
    assoc('User',       'FeedbackManager')
    assoc('User',       'Session')
    assoc('Admin',      'User', lbl='manages')
    assoc('LawnProfile','PlantDatabase')
    assoc('LawnProfile','DesignGenerator')
    assoc('LawnProfile','CostCalculator')
    assoc('LawnProfile','MaintenanceManager')
    assoc('DesignGenerator','PlantDatabase')
    assoc('FeedbackManager','LawnProfile')

    save(fig, 'Figure_3.11_Class_Diagram.png')


# ═════════════════════════════════════════════════════════════
#  FIGURE 3.12  –  SWIMLANE DIAGRAM
# ═════════════════════════════════════════════════════════════

def fig_swimlane():
    fig, ax = new_fig(16, 26,
        'Figure 3.12  –  Swimlane Diagram  |  Lawn Designer Dashboard')

    lane_w = 5.0
    lanes  = ['User', 'System', 'Database']
    colors = ['#D6EAF8', '#D5F5E3', '#FDEBD0']

    for i, (lbl, col) in enumerate(zip(lanes, colors)):
        x = 0.3 + i * lane_w
        rect(ax, x, 0.3, lane_w-0.1, 25.4, fill=col, edge=GY, lw=1.0, alpha=0.4, zorder=0)
        txt(ax, x+(lane_w-0.1)/2, 25.4, lbl, size=10, bold=True, color=DB)

    # ── helper
    def box(lane, y, lbl, fill=LB):
        x  = 0.3 + lane*lane_w + 0.3
        bw = lane_w - 0.7
        rect(ax, x, y, bw, 0.6, fill=fill, edge=DB, lw=1.3, radius=0.06, zorder=3)
        txt(ax, x+bw/2, y+0.3, lbl, size=7.5)
        return x+bw/2, y+0.3  # centre

    def frow(y, lbl, fill=LB):
        return box(0, y, lbl, fill)

    def srow(y, lbl, fill='#D5F5E3'):
        return box(1, y, lbl, fill)

    def drow(y, lbl, fill='#FDEBD0'):
        return box(2, y, lbl, fill)

    def vline(cx, y1, y2, dashed=False):
        line(ax, cx, y1, cx, y2, color=DB, lw=1.0, dashed=dashed)

    def harrow(x1, x2, y, lbl=''):
        arrow(ax, x1, y, x2, y, color=DB, lw=1.1)
        if lbl:
            txt(ax, (x1+x2)/2, y+0.12, lbl, size=7, italic=True)

    # ── flow steps  (bottom to top)
    # Row y-positions from bottom upward
    ys = [i*1.0 + 0.8 for i in range(22)]   # 22 rows

    # Row definitions: (row_idx, lane, label, is_diamond)
    flow = [
        (0,  0, 'Create Account',         False),
        (1,  1, 'Validate Details',        False),
        (2,  2, 'Store Credentials',       False),
        (3,  0, 'Sign In',                 False),
        (4,  2, 'Retrieve Session',        False),
        (5,  0, 'Create Lawn Profile',     False),
        (6,  1, 'Validate Profile Data',   False),
        (7,  2, 'Save Profile',            False),
        (8,  0, 'Get Recommendations',     False),
        (9,  1, 'Query Plant Database',    False),
        (10, 2, 'Return Plant List',       False),
        (11, 0, 'Select Plants / Design',  False),
        (12, 1, 'Generate Design Grid',    False),
        (13, 2, 'Save Layout',             False),
        (14, 0, 'Calculate Cost Estimate', False),
        (15, 1, 'Apply Pricing Model',     False),
        (16, 2, 'Store Estimate',          False),
        (17, 0, 'Schedule Maintenance',    False),
        (18, 1, 'Save Schedule',           False),
        (19, 2, 'Store Schedule',          False),
        (20, 0, 'Provide Feedback',        False),
        (21, 1, 'Store Feedback',          False),
    ]

    centers = {}
    for (ri, lane, lbl, _) in flow:
        cx, cy = box(lane, ys[ri], lbl,
                     fill=[LB, '#D5F5E3', '#FDEBD0'][lane])
        centers[ri] = (cx, cy, lane)

    # ── vertical connectors within same lane
    pairs = [(0,1),(1,2),(3,4),(5,6),(6,7),(8,9),(9,10),(11,12),(12,13),
             (14,15),(15,16),(17,18),(18,19),(20,21)]
    for a2, b2 in pairs:
        cx_a = centers[a2][0];  cy_a = centers[a2][1]
        cx_b = centers[b2][0];  cy_b = centers[b2][1]
        vline(cx_a, cy_a - 0.3, cy_b + 0.3)

    # ── horizontal hand-offs (User→System, System→Database)
    h_pairs = [(0, 1), (5, 6), (8, 9), (11, 12), (14, 15), (17, 18), (20, 21)]
    for a2, b2 in h_pairs:
        ax1_ = centers[a2][0] + (lane_w-0.7)/2 - 0.3
        bx1_ = centers[b2][0] - (lane_w-0.7)/2 + 0.3
        harrow(ax1_, bx1_, centers[a2][1])

    # DB to next user step arrows
    db_to_user = [(2, 3), (4, 5), (7, 8), (10, 11), (13, 14), (16, 17), (19, 20)]
    for db_row, usr_row in db_to_user:
        cy_ = (ys[db_row] + ys[usr_row]) / 2
        # Vertical arrow from DB row down to next User row
        vline(centers[db_row][0], centers[db_row][1]-0.3, ys[usr_row]+0.6, dashed=True)

    save(fig, 'Figure_3.12_Swimlane_Diagram.png')


# ═════════════════════════════════════════════════════════════
#  INTERFACE MOCKUPS  (Figures 3.13 – 3.22)
# ═════════════════════════════════════════════════════════════

def browser_frame(ax, title):
    """Draw a browser frame."""
    # browser bar
    rect(ax, 0.2, 8.8, 13.6, 0.8, fill='#EEEEEE', edge='#CCCCCC', lw=1.5, zorder=1)
    # back/fwd buttons
    for xi, ch in [(0.55, '◀'), (0.9, '▶')]:
        txt(ax, xi, 9.2, ch, size=9, color=GY)
    # URL bar
    rect(ax, 1.2, 8.95, 9.5, 0.5, fill=WH, edge='#CCCCCC', lw=1, zorder=2)
    txt(ax, 1.3, 9.2, f'http://127.0.0.1:5000/{title.lower().replace(" ","_")}',
        size=7.5, ha='left', color=GY)
    # Page title on tab
    rect(ax, 0.2, 9.6, 5.0, 0.5, fill=WH, edge='#CCCCCC', lw=1, radius=0.05, zorder=2)
    txt(ax, 2.7, 9.85, f'{title} – Lawn Dashboard', size=8, color=DB)
    # Sidebar
    rect(ax, 0.2, 0.2, 2.5, 8.6, fill='#1A237E', edge='#1A237E', lw=1, zorder=2)
    txt(ax, 1.45, 8.4, '🌿 LawnDesign', size=9, bold=True, color=WH)

def nav_items(ax, items):
    for i, item in enumerate(items):
        yp = 7.8 - i*0.7
        txt(ax, 1.45, yp, item, size=8, color='#BBDEFB')

def input_field(ax, x, y, w, label, placeholder='', val=''):
    txt(ax, x, y+0.5, label, size=8, ha='left', bold=True, color=DB)
    rect(ax, x, y, w, 0.42, fill=WH, edge='#BBBBBB', lw=1, zorder=3)
    if val:
        txt(ax, x+0.15, y+0.21, val,         size=8, ha='left', color=DB)
    elif placeholder:
        txt(ax, x+0.15, y+0.21, placeholder, size=7.5, ha='left', color=GY, italic=True)

def btn(ax, x, y, w, label, fill=MB):
    rect(ax, x, y, w, 0.48, fill=fill, edge=fill, lw=1, radius=0.05, zorder=3)
    txt(ax, x+w/2, y+0.24, label, size=9, color=WH, bold=True)


def fig_login_interface():
    fig, ax = new_fig(14, 11, 'Figure 3.13  –  Login Interface')
    browser_frame(ax, 'Login')
    # login card
    rect(ax, 3.8, 1.5, 6.0, 7.0, fill=WH, edge='#DDDDDD', lw=1.5, radius=0.1, zorder=2)
    txt(ax, 6.8, 8.0, 'Welcome Back', size=14, bold=True, color=DB)
    txt(ax, 6.8, 7.5, 'Sign in to your account', size=9, color=GY)
    input_field(ax, 4.2, 6.4, 5.2, 'Email Address', 'Enter your email')
    input_field(ax, 4.2, 5.4, 5.2, 'Password',      'Enter your password')
    # remember me
    rect(ax, 4.2, 5.0, 0.3, 0.3, fill=WH, edge=DB, lw=1, zorder=3)
    txt(ax, 5.2, 5.15, 'Remember me', size=8, ha='left', color=DB)
    btn(ax, 4.2, 4.3, 5.2, 'Sign In  →')
    txt(ax, 6.8, 3.9, "Don't have an account?  Register >",
        size=8.5, color=MB)
    save(fig, 'Figure_3.13_Login_Interface.png')


def fig_signup_interface():
    fig, ax = new_fig(14, 11, 'Figure 3.14  –  Signup Interface')
    browser_frame(ax, 'Signup')
    rect(ax, 3.8, 1.0, 6.0, 7.5, fill=WH, edge='#DDDDDD', lw=1.5, radius=0.1, zorder=2)
    txt(ax, 6.8, 8.0, 'Create Account', size=14, bold=True, color=DB)
    txt(ax, 6.8, 7.5, 'Sign up to get started', size=9, color=GY)
    input_field(ax, 4.2, 6.6, 5.2, 'Username',         'Enter username (3–32 chars)')
    input_field(ax, 4.2, 5.7, 5.2, 'Email Address',    'Enter your email')
    input_field(ax, 4.2, 4.8, 5.2, 'Password',         'Enter password (8–32 chars)')
    input_field(ax, 4.2, 3.9, 5.2, 'Confirm Password', 'Confirm your password')
    btn(ax, 4.2, 3.2, 5.2, 'Sign Up  →')
    txt(ax, 6.8, 2.8, 'Already have an account?  Sign In >', size=8.5, color=MB)
    save(fig, 'Figure_3.14_Signup_Interface.png')


def fig_dashboard():
    fig, ax = new_fig(14, 11, 'Figure 3.15  –  Dashboard Interface')
    browser_frame(ax, 'Dashboard')
    nav_items(ax, ['🏡 Dashboard','📋 My Profiles','🌿 Recommendations',
                   '🎨 Design Layout','💰 Cost Estimator','📅 Maintenance',
                   '📊 Analytics','💬 Lawn Tips','⚙ Settings','🚪 Logout'])
    # main content area
    rect(ax, 2.9, 0.2, 11.1, 8.6, fill=LGY, edge='#DDDDDD', lw=1, zorder=1)
    txt(ax, 7.0, 8.0, 'Welcome back, Zain Abbas!', size=11, bold=True, color=DB)
    # stat cards
    for i, (lbl, val) in enumerate([('Total Profiles','3'),
                                     ('Avg Budget','Rs 45,000'),
                                     ('Scheduled Tasks','8')]):
        xi = 3.2 + i*3.5
        rect(ax, xi, 6.5, 3.0, 1.2, fill=WH, edge=MB, lw=1.5, radius=0.08, zorder=3)
        txt(ax, xi+1.5, 7.3, val, size=13, bold=True, color=MB)
        txt(ax, xi+1.5, 6.85, lbl, size=8, color=GY)
    # Upload zone
    rect(ax, 3.2, 0.5, 10.5, 5.7, fill=WH, edge='#DDDDDD', lw=1.5, radius=0.08, zorder=2)
    txt(ax, 8.45, 3.5, 'Drag and drop lawn photo here or click to browse',
        size=9, color=GY, italic=True)
    txt(ax, 8.45, 3.0, 'Supported formats: JPG, PNG, JPEG  (Max 10 MB)',
        size=8, color=GY)
    btn(ax, 7.0, 1.5, 2.9, '📋 Browse Files', fill=MB)
    save(fig, 'Figure_3.15_Dashboard_Interface.png')


def fig_lawnprofile():
    fig, ax = new_fig(14, 11, 'Figure 3.16  –  Lawn Profile Creation Interface')
    browser_frame(ax, 'Create Profile')
    nav_items(ax, ['🏡 Dashboard','📋 My Profiles','🌿 Recommendations',
                   '🎨 Design Layout','💰 Cost Estimator',
                   '📅 Maintenance','📊 Analytics','🚪 Logout'])
    rect(ax, 2.9, 0.2, 11.1, 8.6, fill=LGY, edge='#DDDDDD', lw=1, zorder=1)
    txt(ax, 8.0, 8.0, '+ Create New Lawn Profile', size=11, bold=True, color=DB)
    input_field(ax, 3.3, 7.0, 4.8, 'Lawn Name', 'e.g. My Front Garden')
    # dimensions side by side
    input_field(ax, 3.3, 6.1, 2.2, 'Width (m)', '10')
    input_field(ax, 6.0, 6.1, 2.1, 'Length (m)', '8')
    # dropdowns
    for yi, lbl, val in [(5.1,'Soil Type','Clay'),
                         (4.1,'Climate Zone','Temperate'),
                         (3.1,'Sun Exposure','Partial Shade')]:
        input_field(ax, 3.3, yi, 10.3, lbl, val=val)
    input_field(ax, 3.3, 2.1, 10.3, 'Budget (Rs)', '50,000')
    btn(ax, 7.0, 1.2, 3.2, 'Save Profile')
    save(fig, 'Figure_3.16_LawnProfile_Interface.png')


def fig_recommendations():
    fig, ax = new_fig(14, 11, 'Figure 3.17  –  Plant Recommendations Interface')
    browser_frame(ax, 'Recommendations')
    nav_items(ax, ['🏡 Dashboard','📋 My Profiles','🌿 Recommendations',
                   '🎨 Design Layout','💰 Cost Estimator',
                   '📅 Maintenance','📊 Analytics','🚪 Logout'])
    rect(ax, 2.9, 0.2, 11.1, 8.6, fill=LGY, edge='#DDDDDD', lw=1, zorder=1)
    txt(ax, 8.0, 8.0, '🌿 Recommended Plants for "My Garden"', size=10, bold=True, color=DB)
    # plant cards grid 2x3
    plants = [
        ('Bermuda Grass',  'Full Sun | Clay',  '★★★★★', GRN),
        ('Lavender',       'Partial | Loamy',  '★★★★☆', MB),
        ('Buffalo Grass',  'Full Sun | Sandy', '★★★★☆', GRN),
        ('Rosemary',       'Full Sun | Clay',  '★★★☆☆', OR),
        ('Fescue Grass',   'Shade | Clay',     '★★★★★', GRN),
        ('Salvia',         'Full Sun | Loamy', '★★★☆☆', MB),
    ]
    for i, (name, details, stars, col) in enumerate(plants):
        xi = 3.2 + (i%3)*3.6
        yi = 5.5 if i < 3 else 2.2
        rect(ax, xi, yi, 3.2, 2.9, fill=WH, edge=col, lw=2, radius=0.1, zorder=3)
        rect(ax, xi, yi+2.0, 3.2, 0.9, fill=col, edge=col, lw=1, radius=0.08, zorder=4)
        txt(ax, xi+1.6, yi+2.45, name,    size=8,   bold=True, color=WH)
        txt(ax, xi+1.6, yi+1.5,  details, size=7.5, color=DB)
        txt(ax, xi+1.6, yi+0.85, stars,   size=9,   color=GLD)
        btn(ax, xi+0.5, yi+0.15, 2.2, 'Add to Design', fill=col)
    save(fig, 'Figure_3.17_PlantRecommendations_Interface.png')


def fig_design_layout():
    fig, ax = new_fig(14, 11, 'Figure 3.18  –  Design Layout Interface')
    browser_frame(ax, 'Design')
    nav_items(ax, ['🏡 Dashboard','📋 My Profiles','🌿 Recommendations',
                   '🎨 Design Layout','💰 Cost Estimator',
                   '📅 Maintenance','📊 Analytics','🚪 Logout'])
    rect(ax, 2.9, 0.2, 11.1, 8.6, fill=LGY, edge='#DDDDDD', lw=1, zorder=1)
    txt(ax, 8.0, 8.0, '🎨 Design Layout  –  My Garden (10m × 8m)', size=10, bold=True, color=DB)
    # Grid
    gx, gy, gcols, grows = 3.2, 1.0, 10, 7
    cell_w = 0.9;  cell_h = 0.7
    grid_fills = {
        (0,0):'#A5D6A7',(0,1):'#A5D6A7',(1,0):'#A5D6A7',
        (3,3):'#FFCC80',(3,4):'#FFCC80',
        (6,2):'#CE93D8',(6,3):'#CE93D8',
        (2,5):'#80DEEA',(2,6):'#80DEEA',
        (8,1):'#EF9A9A',(8,2):'#EF9A9A',
    }
    for r in range(grows):
        for c in range(gcols):
            fill = grid_fills.get((c, r), WH)
            rect(ax, gx+c*cell_w, gy+r*cell_h, cell_w, cell_h,
                 fill=fill, edge='#CCCCCC', lw=0.7, zorder=3)
    # Legend
    legend_data = [
        ('Bermuda Grass', '#A5D6A7'),
        ('Lavender',      '#CE93D8'),
        ('Rosemary',      '#FFCC80'),
        ('Fescue',        '#80DEEA'),
        ('Salvia',        '#EF9A9A'),
    ]
    for i, (nm, col) in enumerate(legend_data):
        rect(ax, 12.5, 6.5-i*0.55, 0.35, 0.35, fill=col, edge=DB, lw=1, zorder=3)
        txt(ax, 12.95, 6.67-i*0.55, nm, size=7.5, ha='left', color=DB)
    txt(ax, 13.1, 1.2, 'Coverage: 65%', size=8, bold=True, color=GRN)
    save(fig, 'Figure_3.18_DesignLayout_Interface.png')


def fig_cost_estimation():
    fig, ax = new_fig(14, 11, 'Figure 3.19  –  Cost Estimation Interface')
    browser_frame(ax, 'Cost')
    nav_items(ax, ['🏡 Dashboard','📋 My Profiles','🌿 Recommendations',
                   '🎨 Design Layout','💰 Cost Estimator',
                   '📅 Maintenance','📊 Analytics','🚪 Logout'])
    rect(ax, 2.9, 0.2, 11.1, 8.6, fill=LGY, edge='#DDDDDD', lw=1, zorder=1)
    txt(ax, 8.0, 8.0, '💰 Cost Estimation  –  My Garden', size=10, bold=True, color=DB)

    rows = [
        ('Item',         'Qty', 'Unit Cost', 'Total',   True),
        ('Bermuda Grass','5 kg','Rs 500',    'Rs 2,500',False),
        ('Lavender',     '10',  'Rs 350',    'Rs 3,500',False),
        ('Rosemary',     '8',   'Rs 280',    'Rs 2,240',False),
        ('Topsoil (bag)','12',  'Rs 400',    'Rs 4,800',False),
        ('Fertiliser',  '4',   'Rs 600',    'Rs 2,400',False),
        ('Labour (day)', '3',   'Rs 4,500',  'Rs 13,500',False),
        ('Total Setup', '',    '',           'Rs 28,940',True),
        ('Annual Maint','',    '',           'Rs 8,200', True),
    ]
    cols_x = [3.2, 6.5, 8.8, 11.2]
    for ri, row in enumerate(rows):
        yi = 7.2 - ri * 0.62
        bg = '#D6E4F0' if row[4] else (LB if ri%2==0 else WH)
        rect(ax, 3.2, yi-0.22, 10.4, 0.55, fill=bg, edge='#CCCCCC', lw=0.7, zorder=3)
        for ci, val in enumerate(row[:4]):
            align = 'right' if ci > 1 else 'left'
            txt(ax, cols_x[ci]+(1.5 if ci<2 else 0), yi+0.05, val,
                size=8, ha=align, bold=row[4], color=DB if not row[4] else MB)

    # budget bar
    rect(ax, 3.2, 0.5, 10.4, 0.5, fill='#E8F5E9', edge=GRN, lw=1.5, zorder=3)
    rect(ax, 3.2, 0.5, 10.4*0.578, 0.5, fill=GRN, edge=GRN, lw=1.5, zorder=4, alpha=0.7)
    txt(ax, 8.45, 0.75, 'Budget Used: Rs 28,940 / Rs 50,000  (57.8%)',
        size=8, bold=True, color=WH)
    save(fig, 'Figure_3.19_CostEstimation_Interface.png')


def fig_maintenance():
    fig, ax = new_fig(14, 11, 'Figure 3.20  –  Maintenance Schedule Interface')
    browser_frame(ax, 'Maintenance')
    nav_items(ax, ['🏡 Dashboard','📋 My Profiles','🌿 Recommendations',
                   '🎨 Design Layout','💰 Cost Estimator',
                   '📅 Maintenance','📊 Analytics','🚪 Logout'])
    rect(ax, 2.9, 0.2, 11.1, 8.6, fill=LGY, edge='#DDDDDD', lw=1, zorder=1)
    txt(ax, 8.0, 8.0, '📅 Maintenance Schedule', size=10, bold=True, color=DB)

    tasks = [
        ('Mowing',             'Weekly',   'Jun 7, 2025',  'Pending',   GLD),
        ('Watering',           'Daily',    'Jun 3, 2025',  'Completed', GRN),
        ('Fertilising',        'Monthly',  'Jun 15, 2025', 'Pending',   GLD),
        ('Weed Removal',       'Bi-weekly','Jun 10, 2025', 'Pending',   GLD),
        ('Pest Control Spray', 'Monthly',  'Jun 20, 2025', 'Upcoming',  MB),
        ('Aeration',           'Quarterly','Jul 1, 2025',  'Upcoming',  MB),
    ]
    hdrs = ['Task', 'Frequency', 'Next Due', 'Status']
    xs_t = [3.3, 6.2, 8.6, 11.0]
    # header
    rect(ax, 3.2, 7.0, 10.4, 0.5, fill=DB, edge=DB, lw=1, zorder=3)
    for xi, h2 in zip(xs_t, hdrs):
        txt(ax, xi, 7.25, h2, size=8.5, bold=True, color=WH, ha='left')

    for ri, (task, freq, due, status, col) in enumerate(tasks):
        yi = 6.3 - ri * 0.68
        bg = LB if ri % 2 == 0 else WH
        rect(ax, 3.2, yi-0.24, 10.4, 0.62, fill=bg, edge='#CCCCCC', lw=0.6, zorder=3)
        for xi, val in zip(xs_t, [task, freq, due, '']):
            txt(ax, xi, yi+0.07, val, size=8, ha='left', color=DB)
        # status badge
        rect(ax, 11.0, yi-0.12, 1.8, 0.42, fill=col, edge=col, lw=1, radius=0.08, zorder=4)
        txt(ax, 11.9, yi+0.09, status, size=7.5, bold=True, color=WH)

    btn(ax, 3.5, 0.4, 3.0, '+ Add Task', fill=GRN)
    save(fig, 'Figure_3.20_MaintenanceSchedule_Interface.png')


def fig_analytics():
    fig, ax = new_fig(14, 11, 'Figure 3.21  –  Analytics Dashboard Interface')
    browser_frame(ax, 'Analytics')
    nav_items(ax, ['🏡 Dashboard','📋 My Profiles','🌿 Recommendations',
                   '🎨 Design Layout','💰 Cost Estimator',
                   '📅 Maintenance','📊 Analytics','🚪 Logout'])
    rect(ax, 2.9, 0.2, 11.1, 8.6, fill=LGY, edge='#DDDDDD', lw=1, zorder=1)
    txt(ax, 8.0, 8.0, '📊 Analytics Dashboard', size=10, bold=True, color=DB)

    # stat cards
    stats = [('Profiles', '3', MB), ('Tasks Done', '12', GRN), ('Budget Used', '57%', OR)]
    for i, (lbl, val, col) in enumerate(stats):
        xi = 3.2 + i*3.5
        rect(ax, xi, 6.5, 3.0, 1.2, fill=WH, edge=col, lw=2, radius=0.08, zorder=3)
        txt(ax, xi+1.5, 7.3, val, size=14, bold=True, color=col)
        txt(ax, xi+1.5, 6.85, lbl, size=8, color=GY)

    # Bar chart (cost by month)
    bar_data = [('Apr', 8500), ('May', 12000), ('Jun', 28940), ('Jul', 5000)]
    bar_max  = 30000;  bar_w = 0.6;  bar_xs = [3.6, 5.4, 7.2, 9.0]
    for bx, (mo, val) in zip(bar_xs, bar_data):
        bh = val / bar_max * 4.5
        rect(ax, bx, 1.8, bar_w, bh, fill=MB, edge=MB, lw=1, zorder=3, alpha=0.85)
        txt(ax, bx+bar_w/2, 1.8+bh+0.15, f'Rs {val//1000}k', size=7, color=DB)
        txt(ax, bx+bar_w/2, 1.5, mo, size=8, bold=True, color=DB)
    txt(ax, 6.3, 6.2, 'Monthly Expenditure', size=9, bold=True, color=DB)
    # x-axis line
    line(ax, 3.2, 1.8, 11.5, 1.8, color=GY, lw=1)

    save(fig, 'Figure_3.21_Analytics_Interface.png')


def fig_admin():
    fig, ax = new_fig(14, 11, 'Figure 3.22  –  Admin Dashboard Interface')
    browser_frame(ax, 'Admin')
    # Admin sidebar (darker)
    rect(ax, 0.2, 0.2, 2.5, 8.6, fill='#4A148C', edge='#4A148C', lw=1, zorder=2)
    txt(ax, 1.45, 8.4, 'ADMIN PANEL', size=8.5, bold=True, color=WH)
    for i, item in enumerate(['👥 Users','📊 Analyses','💬 Feedback','🌿 Plants DB','🚪 Logout']):
        txt(ax, 1.45, 7.7-i*0.6, item, size=8, color='#E1BEE7')

    rect(ax, 2.9, 0.2, 11.1, 8.6, fill=LGY, edge='#DDDDDD', lw=1, zorder=1)
    txt(ax, 8.0, 8.0, 'Admin Dashboard', size=11, bold=True, color='#4A148C')

    # admin stat cards
    for i, (lbl, val, col) in enumerate([('Total Users','25', MB),
                                          ('Total Profiles','67',GRN),
                                          ('Pending Feedback','8', OR)]):
        xi = 3.2 + i*3.5
        rect(ax, xi, 6.5, 3.0, 1.2, fill=WH, edge=col, lw=2, radius=0.08, zorder=3)
        txt(ax, xi+1.5, 7.3, val, size=13, bold=True, color=col)
        txt(ax, xi+1.5, 6.85, lbl, size=8, color=GY)

    # user table
    txt(ax, 8.0, 6.1, 'Recent Users', size=9, bold=True, color=DB)
    hdrs2 = ['ID', 'Username', 'Email', 'Role', 'Actions']
    xs2   = [3.2, 3.9, 5.9, 9.4, 11.1]
    rect(ax, 3.2, 5.4, 10.4, 0.5, fill='#4A148C', edge='#4A148C', lw=1, zorder=3)
    for xi, h3 in zip(xs2, hdrs2):
        txt(ax, xi, 5.65, h3, size=8, bold=True, color=WH, ha='left')

    users_t = [
        ('1','zainabbas','zain@example.com','user'),
        ('2','ahmadali','ahmad@example.com','user'),
        ('3','sarahjones','sarah@example.com','user'),
        ('4','admin_sys','admin@lawn.com','admin'),
    ]
    for ri, (uid, uname, email, role) in enumerate(users_t):
        yi = 4.7 - ri*0.6
        bg = LB if ri%2==0 else WH
        rect(ax, 3.2, yi-0.2, 10.4, 0.55, fill=bg, edge='#CCCCCC', lw=0.6, zorder=3)
        for xi, val in zip(xs2, [uid, uname, email, role]):
            txt(ax, xi, yi+0.075, val, size=7.5, ha='left', color=DB)
        # Edit/Delete buttons
        btn(ax, 11.1, yi-0.1, 0.9, 'Edit',   fill=MB)
        btn(ax, 12.1, yi-0.1, 0.9, 'Del',    fill=RD)

    save(fig, 'Figure_3.22_Admin_Interface.png')


# ═════════════════════════════════════════════════════════════
#  MAIN
# ═════════════════════════════════════════════════════════════

def main():
    print("\nLawn Designer Dashboard – Diagram Generator")
    print("=" * 48)
    print(f"Output: {os.path.abspath(OUT)}\n")

    print("── Gantt Chart ──────────────────────────────")
    fig_gantt()

    print("\n── Use Case Diagram ─────────────────────────")
    fig_usecase()

    print("\n── System Sequence Diagrams (2.2–2.11) ──────")
    for fname, title, act, sys_, msgs in SSD_DATA:
        build_ssd(fname, title, act, sys_, msgs)

    print("\n── Domain Model  &  ERD ─────────────────────")
    fig_domain_model()
    fig_erd()

    print("\n── Detailed Sequence Diagrams (3.1–3.10) ────")
    for fname, title, parts, msgs in SEQ_DATA:
        build_seq(fname, title, parts, msgs)

    print("\n── Class Diagram ────────────────────────────")
    fig_class_diagram()

    print("\n── Swimlane Diagram ─────────────────────────")
    fig_swimlane()

    print("\n── Interface Mockups (3.13–3.22) ────────────")
    fig_login_interface()
    fig_signup_interface()
    fig_dashboard()
    fig_lawnprofile()
    fig_recommendations()
    fig_design_layout()
    fig_cost_estimation()
    fig_maintenance()
    fig_analytics()
    fig_admin()

    print("\n" + "=" * 48)
    total = len(os.listdir(OUT))
    print(f"Done!  {total} PNG files saved in:  {OUT}/")
    print("=" * 48 + "\n")


if __name__ == "__main__":
    main()
