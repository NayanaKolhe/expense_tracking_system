import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# ── colour palette ──────────────────────────────────────────────────────────
C_BROWSER   = '#1e3a5f'   # deep navy  – browser / Angular layer
C_GUARD     = '#7b2d8b'   # purple     – guard / auth
C_SERVICE   = '#0e6655'   # teal       – services
C_BACKEND   = '#7d6608'   # gold       – backend / proxy
C_COMP      = '#1a5276'   # blue       – components
C_ENV       = '#424949'   # grey       – environment
C_ARROW     = '#2c3e50'
C_BG        = '#f8f9fa'
C_WHITE     = '#ffffff'

# ── helpers ─────────────────────────────────────────────────────────────────
def box(ax, x, y, w, h, label, color, fontsize=8.5, text_color='white', style='round,pad=0.1'):
    b = FancyBboxPatch((x - w/2, y - h/2), w, h,
                       boxstyle=style, linewidth=1.2,
                       edgecolor='white', facecolor=color, zorder=3)
    ax.add_patch(b)
    ax.text(x, y, label, ha='center', va='center',
            fontsize=fontsize, color=text_color,
            fontweight='bold', zorder=4,
            multialignment='center',
            wrap=True)

def diamond(ax, x, y, w, h, label, color, fontsize=8):
    pts = [(x, y+h/2), (x+w/2, y), (x, y-h/2), (x-w/2, y)]
    poly = plt.Polygon(pts, closed=True, facecolor=color,
                       edgecolor='white', linewidth=1.2, zorder=3)
    ax.add_patch(poly)
    ax.text(x, y, label, ha='center', va='center',
            fontsize=fontsize, color='white', fontweight='bold', zorder=4,
            multialignment='center')

def arrow(ax, x1, y1, x2, y2, label='', color=C_ARROW):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', color=color,
                                lw=1.4, connectionstyle='arc3,rad=0.0'),
                zorder=2)
    if label:
        mx, my = (x1+x2)/2, (y1+y2)/2
        ax.text(mx+0.05, my+0.05, label, fontsize=7, color=color, zorder=5)

def curved_arrow(ax, x1, y1, x2, y2, label='', rad=0.3, color=C_ARROW):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', color=color, lw=1.4,
                                connectionstyle=f'arc3,rad={rad}'),
                zorder=2)
    if label:
        mx, my = (x1+x2)/2, (y1+y2)/2
        ax.text(mx+0.1, my+0.1, label, fontsize=7, color=color, zorder=5)

def section_bg(ax, x, y, w, h, title, color):
    rect = FancyBboxPatch((x, y), w, h,
                          boxstyle='round,pad=0.05', linewidth=1.5,
                          edgecolor=color, facecolor=color+'18', zorder=1)
    ax.add_patch(rect)
    ax.text(x + 0.15, y + h - 0.22, title, fontsize=8, color=color,
            fontweight='bold', zorder=2)

# ════════════════════════════════════════════════════════════════════════════
#  DIAGRAM 1 – Overall Application Flow
# ════════════════════════════════════════════════════════════════════════════
fig1, ax1 = plt.subplots(figsize=(18, 13))
ax1.set_xlim(0, 18); ax1.set_ylim(0, 13)
ax1.axis('off')
fig1.patch.set_facecolor(C_BG)
ax1.set_facecolor(C_BG)
ax1.set_title('Expense Tracking System – Overall Application Flow',
              fontsize=14, fontweight='bold', color=C_BROWSER, pad=12)

# ── row 1: startup ──────────────────────────────────────────────────────────
box(ax1,  2,  12, 2.8, 0.6, 'Browser\nLoads App', C_BROWSER)
arrow(ax1, 3.4, 12, 4.5, 12)
box(ax1,  5.5, 12, 2.0, 0.6, 'main.ts\nbootstrap', C_BROWSER)
arrow(ax1, 6.5, 12, 7.6, 12)
box(ax1,  8.5, 12, 2.0, 0.6, 'AppComponent\n(standalone)', C_COMP)
arrow(ax1, 9.5, 12, 10.6, 12)
box(ax1, 11.5, 12, 2.0, 0.6, 'app.config.ts\nRouter + HttpClient', C_SERVICE)
arrow(ax1, 12.5, 12, 13.6, 12)
box(ax1, 14.5, 12, 2.8, 0.6, 'app.routes.ts\nRoute table', C_ENV)

# ── row 2: route decision ───────────────────────────────────────────────────
arrow(ax1, 9.5, 11.7, 9.5, 10.9)
diamond(ax1, 9.5, 10.5, 3.0, 0.7, 'URL?', C_GUARD)

#  left branch: /login
arrow(ax1, 8.0, 10.5, 6.5, 10.5, '/ or /login')
box(ax1,  5.0, 10.5, 2.4, 0.6, 'Lazy load\nLoginModule', C_COMP)
arrow(ax1, 5.0, 10.2, 5.0, 9.5)
box(ax1,  5.0,  9.1, 2.4, 0.6, 'LoginComponent\n/login', C_COMP)

# right branch: /expenses/*
arrow(ax1, 11.0, 10.5, 12.5, 10.5, '/expenses/*')
diamond(ax1, 13.5, 10.5, 2.8, 0.7, 'AuthGuard\ntoken?', C_GUARD)
arrow(ax1, 14.9, 10.5, 16.0, 10.5, 'YES')
box(ax1, 16.8, 10.5, 2.2, 0.6, 'Lazy load\nExpensesModule', C_COMP)
curved_arrow(ax1, 13.5, 10.15, 5.0, 9.85, 'NO → /login', -0.25, '#c0392b')

# ── row 3: expenses pages ────────────────────────────────────────────────────
arrow(ax1, 16.8, 10.2, 16.8, 9.5)
box(ax1, 16.8,  9.1, 2.2, 0.6, 'ExpensesModule\nroutes', C_COMP)
arrow(ax1, 16.8, 8.8, 16.8, 8.2)

for i, (lbl, col) in enumerate([
        ('Dashboard\n/expenses/dashboard', C_COMP),
        ('Add Expense\n/expenses/add',     C_COMP),
        ('Analytics\n/expenses/analytics', C_COMP),
        ('Report\n/expenses/report',       C_COMP)]):
    xi = 12.5 + i * 1.6
    box(ax1, xi, 7.7, 1.4, 0.7, lbl, col, fontsize=7.5)
    arrow(ax1, 16.8, 8.1, xi, 8.05)

# ── row 4: service layer ────────────────────────────────────────────────────
section_bg(ax1, 0.3, 5.5, 17.4, 1.8, 'Service Layer', C_SERVICE)

box(ax1,  2.5, 6.5, 2.6, 0.7, 'EnvironmentService\napiUrl from env file', C_SERVICE)
box(ax1,  6.5, 6.5, 2.6, 0.7, 'AuthService\nJWT token management', C_SERVICE)
box(ax1, 11.0, 6.5, 2.6, 0.7, 'ExpenseService\nCRUD + normalize', C_SERVICE)
box(ax1, 15.5, 6.5, 2.6, 0.7, 'AuthGuard\nroute protection', C_SERVICE)

# ── row 5: environment / proxy / backend ────────────────────────────────────
section_bg(ax1, 0.3, 3.8, 8.5, 1.5, 'Configuration', C_ENV)
section_bg(ax1, 9.0, 3.8, 8.7, 1.5, 'Backend', C_BACKEND)

box(ax1,  2.0, 4.6, 2.6, 0.7, 'environment.ts\napiUrl=/api (dev)', C_ENV, fontsize=8)
box(ax1,  5.5, 4.6, 2.6, 0.7, 'environment.prod.ts\napiUrl=server (prod)', C_ENV, fontsize=8)
box(ax1, 10.5, 4.6, 2.8, 0.7, 'proxy.conf.json\n/api/* → :8080 (dev)', C_BACKEND, fontsize=8)
box(ax1, 14.5, 4.6, 2.8, 0.7, 'Python API\n:8080 /login /expenses', C_BACKEND, fontsize=8)

arrow(ax1,  2.5, 6.15,  2.5, 5.0)
arrow(ax1,  6.5, 6.15,  6.5, 6.15)
arrow(ax1, 11.0, 6.15, 10.5, 5.0)
arrow(ax1, 10.5, 4.25, 14.5, 4.25, 'forwarded request')
arrow(ax1, 15.5, 6.15, 15.5, 6.15)

# legend
leg_items = [
    mpatches.Patch(facecolor=C_COMP,    label='Angular Components'),
    mpatches.Patch(facecolor=C_SERVICE, label='Services / Guards'),
    mpatches.Patch(facecolor=C_ENV,     label='Configuration'),
    mpatches.Patch(facecolor=C_BACKEND, label='Backend / Proxy'),
    mpatches.Patch(facecolor=C_GUARD,   label='Decision Points'),
]
ax1.legend(handles=leg_items, loc='lower left', fontsize=8,
           framealpha=0.85, edgecolor='#ccc', ncol=5)

fig1.tight_layout()
fig1.savefig('flow_overall.png', dpi=150, bbox_inches='tight',
             facecolor=C_BG)
print('Saved: flow_overall.png')

# ════════════════════════════════════════════════════════════════════════════
#  DIAGRAM 2 – Authentication Flow
# ════════════════════════════════════════════════════════════════════════════
fig2, ax2 = plt.subplots(figsize=(14, 11))
ax2.set_xlim(0, 14); ax2.set_ylim(0, 11)
ax2.axis('off')
fig2.patch.set_facecolor(C_BG)
ax2.set_facecolor(C_BG)
ax2.set_title('Authentication Flow  (Login · Register · Logout)',
              fontsize=13, fontweight='bold', color=C_GUARD, pad=10)

# start
box(ax2, 7, 10.3, 3, 0.6, 'User visits /login\nLoginComponent', C_COMP)
arrow(ax2, 7, 10.0, 7, 9.4)
diamond(ax2, 7, 9.0, 3.2, 0.7, 'isLoginMode?', C_GUARD)

# login left
arrow(ax2, 5.4, 9.0, 4.0, 9.0, 'true')
box(ax2, 2.8, 9.0, 2.2, 0.6, 'Login Form\nusername + password', C_COMP)
arrow(ax2, 2.8, 8.7, 2.8, 8.1)
diamond(ax2, 2.8, 7.7, 2.6, 0.7, 'form\nvalid?', C_GUARD)
arrow(ax2, 2.8, 7.35, 2.8, 6.7, 'YES')
box(ax2, 2.8, 6.4, 2.6, 0.55, 'POST /api/login', C_BACKEND)
arrow(ax2, 2.8, 6.1, 2.8, 5.4)
diamond(ax2, 2.8, 5.0, 2.8, 0.7, 'Response?', C_GUARD)

arrow(ax2, 2.8, 4.65, 2.8, 3.9, '200 + token')
box(ax2, 2.8, 3.6, 2.8, 0.55, 'Save token\nlocalStorage', C_SERVICE)
arrow(ax2, 2.8, 3.3, 2.8, 2.6)
box(ax2, 2.8, 2.3, 2.8, 0.55, 'authState = true\nNavigate →\n/expenses/dashboard', C_SERVICE, fontsize=7.5)

arrow(ax2, 4.2, 5.0, 5.5, 5.0, 'Error')
box(ax2, 6.5, 5.0, 2.0, 0.55, 'Show\nerrorMessage', '#c0392b')

arrow(ax2, 4.1, 7.7, 5.2, 7.7, 'NO')
box(ax2, 6.2, 7.7, 2.0, 0.55, 'Button\ndisabled', '#7f8c8d', text_color='white')

# register right
arrow(ax2, 8.6, 9.0, 10.2, 9.0, 'false')
box(ax2, 11.3, 9.0, 2.2, 0.7, 'Register Form\nusername + password\n+ email (opt)', C_COMP, fontsize=7.8)
arrow(ax2, 11.3, 8.65, 11.3, 8.1)
diamond(ax2, 11.3, 7.7, 2.6, 0.7, 'form\nvalid?', C_GUARD)
arrow(ax2, 11.3, 7.35, 11.3, 6.7, 'YES')
box(ax2, 11.3, 6.4, 2.6, 0.55, 'POST /api/register', C_BACKEND)
arrow(ax2, 11.3, 6.1, 11.3, 5.4)
diamond(ax2, 11.3, 5.0, 2.8, 0.7, 'Response?', C_GUARD)
arrow(ax2, 11.3, 4.65, 11.3, 3.9, '200 OK')
box(ax2, 11.3, 3.6, 2.8, 0.55, 'Show success\nSwitch → Login mode', C_SERVICE)

arrow(ax2, 9.9, 5.0, 8.5, 5.0, 'Error')

# toggle button
arrow(ax2, 7, 8.65, 7, 8.1)
box(ax2, 7, 7.8, 1.8, 0.55, 'Toggle button\ntoggleMode()', C_ENV)
curved_arrow(ax2, 7, 7.52, 7, 9.35, '', -0.5, '#5d6d7e')

# logout section
section_bg(ax2, 4.0, 0.3, 6.0, 1.5, 'Logout', C_GUARD)
box(ax2, 7, 1.1, 2.6, 0.6, 'AppComponent\nlogout()', C_COMP)
arrow(ax2, 7, 0.8, 7, 0.3)
box(ax2, 7, 0.15, 5.0, 0.55,
    'AuthService.logout  →  token=null  ·  clear localStorage  ·  authState=false  →  /login',
    C_SERVICE, fontsize=7.2)

fig2.tight_layout()
fig2.savefig('flow_auth.png', dpi=150, bbox_inches='tight', facecolor=C_BG)
print('Saved: flow_auth.png')

# ════════════════════════════════════════════════════════════════════════════
#  DIAGRAM 3 – Dashboard CRUD + Data Flow
# ════════════════════════════════════════════════════════════════════════════
fig3, ax3 = plt.subplots(figsize=(16, 11))
ax3.set_xlim(0, 16); ax3.set_ylim(0, 11)
ax3.axis('off')
fig3.patch.set_facecolor(C_BG)
ax3.set_facecolor(C_BG)
ax3.set_title('Dashboard CRUD Flow  &  Data Normalization',
              fontsize=13, fontweight='bold', color=C_COMP, pad=10)

# top: load
box(ax3, 3.5, 10.3, 3.2, 0.6, 'DashboardComponent\nngOnInit', C_COMP)
arrow(ax3, 3.5, 10.0, 3.5, 9.4)
box(ax3, 3.5,  9.1, 3.2, 0.6, 'ExpenseService\ngetExpenses()\nGET /api/expenses', C_SERVICE)
arrow(ax3, 3.5,  8.8, 3.5, 8.2)
box(ax3, 3.5,  7.9, 3.2, 0.6, 'Normalize response\namount · date · description', C_SERVICE, fontsize=8)
arrow(ax3, 3.5,  7.6, 3.5, 7.0)
box(ax3, 3.5,  6.7, 3.2, 0.6, 'Sort by date DESC\nDisplay table', C_COMP)

# action diamond
arrow(ax3, 3.5, 6.4, 3.5, 5.8)
diamond(ax3, 3.5, 5.4, 3.2, 0.7, 'User\naction?', C_GUARD)

# ─ EDIT branch ──────────────────────────────────────────────────────────────
arrow(ax3, 5.1, 5.4, 6.5, 5.4, 'Edit')
box(ax3, 7.7, 5.4, 2.2, 0.6, 'openEditPopup\npatch form', C_COMP)
arrow(ax3, 8.8, 5.4, 10.0, 5.4)
diamond(ax3, 11.0, 5.4, 2.0, 0.7, 'Save or\nCancel?', C_GUARD)
arrow(ax3, 11.0, 5.05, 11.0, 4.4, 'Save')
diamond(ax3, 11.0, 4.0, 2.0, 0.7, 'editForm\nvalid?', C_GUARD)
arrow(ax3, 11.0, 3.65, 11.0, 3.0, 'YES')
box(ax3, 11.0, 2.7, 2.8, 0.55, 'PUT /api/expenses/:id', C_BACKEND)
arrow(ax3, 11.0, 2.4, 11.0, 1.8)
box(ax3, 11.0, 1.5, 2.8, 0.55, 'closePopup\nreload expenses', C_COMP)

arrow(ax3, 12.0, 5.4, 13.5, 5.4, 'Cancel')
box(ax3, 14.5, 5.4, 1.8, 0.55, 'closePopup\nreset form', C_COMP)

arrow(ax3, 12.0, 4.0, 13.5, 4.0, 'NO')
box(ax3, 14.5, 4.0, 1.8, 0.55, 'Show\nerror', '#c0392b')

# ─ DELETE branch ────────────────────────────────────────────────────────────
arrow(ax3, 1.9, 5.4, 0.8, 5.4, 'Delete')
box(ax3, 0.8, 4.8, 1.4, 0.55, 'confirm()\ndialog', C_GUARD, fontsize=8)
arrow(ax3, 0.8, 4.5, 0.8, 3.9, 'OK')
box(ax3, 0.8, 3.6, 1.8, 0.55, 'DELETE\n/api/expenses/:id', C_BACKEND, fontsize=8)
arrow(ax3, 0.8, 3.3, 0.8, 2.7)
box(ax3, 0.8, 2.4, 1.8, 0.55, 'reload\nexpenses', C_COMP, fontsize=8)
curved_arrow(ax3, 0.8, 4.2, 3.5, 6.45, 'Cancel', 0.3, '#c0392b')

# ─ ADD branch ───────────────────────────────────────────────────────────────
arrow(ax3, 3.5, 5.05, 3.5, 4.4, 'Add Expense')
box(ax3, 3.5, 4.1, 2.8, 0.55, 'Navigate →\n/expenses/add', C_COMP)
arrow(ax3, 3.5, 3.8, 3.5, 3.2)
box(ax3, 3.5, 2.9, 2.8, 0.55, 'AddExpenseComponent\nFill form + submit', C_COMP)
arrow(ax3, 3.5, 2.6, 3.5, 2.0)
box(ax3, 3.5, 1.7, 2.8, 0.55, 'POST /api/expenses', C_BACKEND)
arrow(ax3, 3.5, 1.4, 3.5, 0.8)
box(ax3, 3.5, 0.5, 2.8, 0.55, 'Success → navigate\n→ /expenses/dashboard', C_COMP, fontsize=8)

# data flow annotation on right
section_bg(ax3, 5.5, 0.3, 4.0, 2.8, 'Data Flow', C_BACKEND)
box(ax3, 7.5, 2.7, 3.4, 0.55, 'Angular :4200\nGET /api/expenses', C_BROWSER, fontsize=8)
arrow(ax3, 7.5, 2.4, 7.5, 1.9)
box(ax3, 7.5, 1.6, 3.4, 0.55, 'proxy.conf.json\nstrip /api → :8080', C_BACKEND, fontsize=8)
arrow(ax3, 7.5, 1.3, 7.5, 0.8)
box(ax3, 7.5, 0.5, 3.4, 0.55, 'Python API :8080\n→ JSON response', C_BACKEND, fontsize=8)

fig3.tight_layout()
fig3.savefig('flow_dashboard.png', dpi=150, bbox_inches='tight', facecolor=C_BG)
print('Saved: flow_dashboard.png')

# ════════════════════════════════════════════════════════════════════════════
#  DIAGRAM 4 – Analytics & Report Flow
# ════════════════════════════════════════════════════════════════════════════
fig4, ax4 = plt.subplots(figsize=(16, 10))
ax4.set_xlim(0, 16); ax4.set_ylim(0, 10)
ax4.axis('off')
fig4.patch.set_facecolor(C_BG)
ax4.set_facecolor(C_BG)
ax4.set_title('Analytics & Report Flow',
              fontsize=13, fontweight='bold', color=C_COMP, pad=10)

# ── ANALYTICS (left half) ────────────────────────────────────────────────────
section_bg(ax4, 0.2, 0.3, 7.2, 9.3, 'Analytics  (/expenses/analytics)', C_COMP)

box(ax4, 3.8, 9.2, 3.0, 0.55, 'AnalyticsComponent\nngOnInit', C_COMP)
arrow(ax4, 3.8, 8.9, 3.8, 8.3)
box(ax4, 3.8, 8.0, 3.0, 0.55, 'getExpenses()\nGET /api/expenses', C_SERVICE)
arrow(ax4, 3.8, 7.7, 3.8, 7.1)
box(ax4, 3.8, 6.8, 3.0, 0.55, 'Sort by date DESC\nStore expenses', C_COMP)
arrow(ax4, 3.8, 6.5, 3.8, 5.9)
box(ax4, 3.8, 5.6, 3.2, 0.6, 'applyDateFilter\nfilter by startDate / endDate', C_GUARD, fontsize=8)
arrow(ax4, 3.8, 5.3, 3.8, 4.7)
box(ax4, 3.8, 4.4, 3.0, 0.55, 'filteredExpenses', C_COMP)

# outputs
for i, (label, color) in enumerate([
        ('getCategoryData\ngroup by category\n% of total',    C_SERVICE),
        ('getBarChartData\ngroup by month\n% of max',         C_SERVICE),
        ('getTotalSpent\nsum amounts',                        C_ENV),
        ('getAverageDaily\ntotal ÷ unique days',              C_ENV)]):
    xi = 1.2 + i * 1.65
    arrow(ax4, 3.8, 4.15, xi, 3.45)
    box(ax4, xi, 3.1, 1.5, 0.65, label, color, fontsize=7.2)

# chart renders
box(ax4, 1.5, 1.8, 1.4, 0.55, 'Pie Chart\n(CSS conic)', C_COMP, fontsize=7.5)
box(ax4, 3.0, 1.8, 1.4, 0.55, 'Bar Chart\n(CSS width%)', C_COMP, fontsize=7.5)
box(ax4, 4.5, 1.8, 1.3, 0.55, 'Total\nSpent', C_COMP, fontsize=7.5)
box(ax4, 6.0, 1.8, 1.3, 0.55, 'Avg\nDaily', C_COMP, fontsize=7.5)
for xi in [1.5, 3.0, 4.5, 6.0]:
    arrow(ax4, xi, 2.77, xi, 2.12)

box(ax4, 3.8, 0.6, 3.2, 0.55, 'Date range controls\nstartDate / endDate inputs', C_ENV, fontsize=8)
curved_arrow(ax4, 2.2, 0.6, 3.4, 5.35, 'filter change', -0.2, '#5d6d7e')

# ── REPORT (right half) ──────────────────────────────────────────────────────
section_bg(ax4, 8.0, 0.3, 7.6, 9.3, 'Report  (/expenses/report)', C_BACKEND)

box(ax4, 11.8, 9.2, 3.0, 0.55, 'ReportComponent\nngOnInit', C_COMP)
arrow(ax4, 11.8, 8.9, 11.8, 8.3)
box(ax4, 11.8, 8.0, 3.0, 0.55, 'getExpenses()\nGET /api/expenses', C_SERVICE)
arrow(ax4, 11.8, 7.7, 11.8, 7.1)
box(ax4, 11.8, 6.8, 3.0, 0.55, 'Sort by date DESC', C_COMP)
arrow(ax4, 11.8, 6.5, 11.8, 5.9)
box(ax4, 11.8, 5.6, 3.2, 0.6, 'applyFilter\nfilter by startDate / endDate', C_GUARD, fontsize=8)
arrow(ax4, 11.8, 5.3, 11.8, 4.7)
box(ax4, 11.8, 4.4, 3.0, 0.55, 'filtered array\nDisplay in table', C_COMP)
arrow(ax4, 11.8, 4.1, 11.8, 3.5)
box(ax4, 11.8, 3.2, 3.0, 0.55, 'getTotal()\nSum filtered amounts', C_ENV)

# action row
arrow(ax4, 11.8, 2.9, 11.8, 2.3)
diamond(ax4, 11.8, 1.9, 3.2, 0.7, 'User action?', C_GUARD)

for i, (lbl, col) in enumerate([
        ('Print\nwindow.print()', C_COMP),
        ('Export PDF\njsPDF\n.save()', C_COMP),
        ('Clear Filter\nreset dates', C_COMP)]):
    xi = 9.5 + i * 2.0
    arrow(ax4, 11.8, 1.55, xi, 0.9)
    box(ax4, xi, 0.6, 1.7, 0.6, lbl, col, fontsize=7.5)

fig4.tight_layout()
fig4.savefig('flow_analytics_report.png', dpi=150, bbox_inches='tight', facecolor=C_BG)
print('Saved: flow_analytics_report.png')

print('\nAll 4 diagrams generated successfully.')
